import time
import logging
import threading
import sys
from datetime import datetime

import hid



#===============================================================================
# Logging config
#===============================================================================

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)-8s %(message)s",
    datefmt="%H:%M:%S",
)

logger = logging.getLogger(__name__)



#===============================================================================
# Device config
#===============================================================================

KEYBOARD = {
    "name": "Keyboard",
    "vendor_id": 0x4653,
    "product_id": 0x0001,
    "usage_page": 0xFF60,
    "usage": 0x61,
    "report_length": 32,
}

TRACKBALL = {
    "name": "Trackball",
    "vendor_id": 0x5043,
    "product_id": 0x4CE5,
    "usage_page": 0xFF60,
    "usage": 0x61,
    "report_length": 32,
}



#===============================================================================
# Runtime config
#===============================================================================

RECONNECT_INTERVAL = 0.5
ENUMERATION_INTERVAL = 1.0

# HID read timeout. Allows prompt shutdown without busy polling
READ_TIMEOUT_MS = 100

TIME_SEND_INTERVAL = 10

running = threading.Event()



#===============================================================================
# Utils
#===============================================================================

def log_data(prefix, data):
    hexdata = " ".join(f"{b:02X}" for b in data)
    ascii_str = "".join(chr(b) if 32 <= b <= 126 else "." for b in data)
    logger.debug("%s: %s | %s", prefix, ascii_str, hexdata)


def log_time(prefix, data):
    dec = ":".join(f"{b:02d}" for b in data[1:4])
    logger.debug("%s: Time %s", prefix, dec)


def make_report(data, length):
    buf = [0x00] * (length + 1)
    buf[1:1 + len(data)] = data
    return bytes(buf)


def time_format(dt):
    return bytes([
        0x54,
        dt.hour,
        dt.minute,
        dt.second,
    ])


def find_device(cfg):
    for entry in hid.enumerate():
        if (
            entry["vendor_id"] == cfg["vendor_id"]
            and entry["product_id"] == cfg["product_id"]
            and entry.get("usage_page") == cfg["usage_page"]
            and entry.get("usage") == cfg["usage"]
        ):
            return entry

    return None



#===============================================================================
# Device slots
#===============================================================================

class DeviceSlot:
    """
    Manages a single HID device. The slot owns the device handle and provides
    thread-safe writes. Reader threads are associated with a particular handle,
    so reconnecting cannot accidentally make an old reader operate on a new handle.
    """

    def __init__(self, cfg):
        self.cfg = cfg
        self.name = cfg["name"]

        self.device = None
        self.lock = threading.Lock()

    def connected(self):
        with self.lock:
            return self.device is not None

    def get_device(self):
        with self.lock:
            return self.device

    def attach(self, device):
        with self.lock:
            if self.device is not None:
                return False

            self.device = device
            return True

    def detach(self, device):
        """
        Detach only if the supplied handle is still the current handle.
        """

        with self.lock:
            if self.device is not device:
                return False

            self.device = None

        try:
            device.close()
        except Exception:
            logger.debug("Error closing %s.", self.name, exc_info=True)

        logger.warning("%s disconnected.", self.name)
        return True

    def write(self, device, report):
        """
        Write only if the handle is still current.
        """

        with self.lock:
            if self.device is not device:
                return False

            try:
                device.write(report)
                return True

            except Exception:
                logger.debug(
                    "Write failed on %s.",
                    self.name,
                    exc_info=True,
                )

                self.device = None

        try:
            device.close()
        except Exception:
            logger.debug("Error closing %s.", self.name, exc_info=True)

        logger.warning("%s disconnected.", self.name)
        return False

    def close(self):
        device = self.get_device()

        if device is not None:
            self.detach(device)



#===============================================================================
# Processing hooks
#===============================================================================

def process_A_to_B(data):
    return data


def process_B_to_A(data):
    return data



#===============================================================================
# HID reader threads
#===============================================================================

def reader_loop(source, destination, transform, destination_cfg):
    """
    Blocking reader for one device.

    Each device gets its own reader thread, allowing both HID endpoints
    to receive reports independently.
    """

    device = source.get_device()

    if device is None:
        return

    logger.info("%s reader started.", source.name)

    while running.is_set() and source.get_device() is device:

        try:
            data = device.read(
                source.cfg["report_length"],
                READ_TIMEOUT_MS,
            )

        except Exception:
            logger.debug(
                "Read failed on %s.",
                source.name,
                exc_info=True,
            )

            source.detach(device)
            break

        # Empty reports indicate a timeout, not a disconnect.
        if not data:
            continue

        if not destination.connected():
            continue

        report = make_report(
            transform(data),
            destination_cfg["report_length"],
        )

        destination_device = destination.get_device()

        if destination_device is None:
            continue

        if destination.write(destination_device, report):
            log_data(
                f"{source.name} → {destination.name}",
                report[1:],
            )

    logger.debug("%s reader exited.", source.name)



#===============================================================================
# Device connection
#===============================================================================

def connect_device(slot, destination, transform, destination_cfg):
    """
    Enumerate and connect a device if its slot is empty.
    """

    if slot.connected():
        return

    try:
        info = find_device(slot.cfg)

    except Exception:
        logger.debug("HID enumeration failed.", exc_info=True)
        return

    if info is None:
        return

    try:
        device = hid.Device(path=info["path"])

    except Exception:
        logger.debug(
            "Failed to open %s.",
            slot.name,
            exc_info=True,
        )
        return

    if not slot.attach(device):
        try:
            device.close()
        except Exception:
            pass

        return

    try:
        logger.info(
            "Connected: %s — %s",
            device.manufacturer,
            device.product,
        )

    except Exception:
        logger.info("Connected: %s.", slot.name)

    threading.Thread(
        target=reader_loop,
        args=(slot, destination, transform, destination_cfg),
        daemon=True,
        name=f"{slot.name}-reader",
    ).start()



#===============================================================================
# Clock synchronisation
#===============================================================================

def send_time(slot):
    device = slot.get_device()

    if device is None:
        return

    report = make_report(
        time_format(datetime.now()),
        slot.cfg["report_length"],
    )

    if slot.write(device, report):
        log_time("Host → KB", report[1:])



#===============================================================================
# Main bridge supervisor
#===============================================================================

def pass_messages():
    slot_a = DeviceSlot(KEYBOARD)
    slot_b = DeviceSlot(TRACKBALL)

    last_time_sent = 0.0
    next_enumeration = 0.0

    logger.info("Pass-through started.")

    try:
        while running.is_set():

            now = time.monotonic()

            # Only enumerate periodically when a device is missing.
            if now >= next_enumeration:
                if not slot_a.connected():
                    connect_device(
                        slot_a,
                        slot_b,
                        process_A_to_B,
                        TRACKBALL,
                    )

                if not slot_b.connected():
                    connect_device(
                        slot_b,
                        slot_a,
                        process_B_to_A,
                        KEYBOARD,
                    )

                next_enumeration = (
                    time.monotonic() + ENUMERATION_INTERVAL
                )

            # Synchronise the keyboard clock.
            now = time.monotonic()

            if slot_a.connected() and (
                now - last_time_sent >= TIME_SEND_INTERVAL
            ):
                last_time_sent = now
                send_time(slot_a)

            # Sleep until the next supervisory task.
            # Reader threads handle incoming reports independently.
            running.wait(0.01)

    finally:
        slot_a.close()
        slot_b.close()

        logger.info("Pass-through stopped.")



#===============================================================================
# Tray mode
#===============================================================================

def run_tray_mode():
    import pystray
    from pystray import MenuItem as item
    from PIL import Image, ImageDraw

    def make_icon(colour):
        img = Image.new("RGB", (64, 64), "black")
        draw = ImageDraw.Draw(img)
        draw.rectangle([16, 16, 48, 48], fill=colour)
        return img

    ICON_RUNNING = make_icon("white")
    ICON_STOPPED = make_icon("red")

    worker = None

    def update_icon(icon, running_flag):
        icon.icon = ICON_RUNNING if running_flag else ICON_STOPPED
        icon.visible = True

    def start(icon=None, _=None):
        nonlocal worker

        if running.is_set():
            return

        running.set()

        worker = threading.Thread(
            target=pass_messages,
            daemon=True,
            name="HID-bridge",
        )

        worker.start()

        if icon:
            update_icon(icon, True)

        logger.info("Pass-through started.")

    def stop(icon=None, _=None):
        running.clear()

        if icon:
            update_icon(icon, False)

        logger.info("Pass-through stop requested.")

    def exit_app(icon, _):
        running.clear()
        update_icon(icon, False)
        logger.info("Exiting.")
        icon.stop()

    menu = (
        item("Start", start),
        item("Stop", stop),
        item("Exit", exit_app),
    )

    icon = pystray.Icon(
        "DevicePassThrough",
        ICON_STOPPED,
        "Device Pass-through",
        menu,
    )

    start(icon)
    icon.run()



#===============================================================================
# Entry point
#===============================================================================

if __name__ == "__main__":

    has_console = sys.stdout and sys.stdout.isatty()
    silent = "--silent" in sys.argv
    verbose = "--verbose" in sys.argv

    if verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    if has_console or silent:
        running.set()

        try:
            pass_messages()

        except KeyboardInterrupt:
            running.clear()
            logger.info("Interrupted by user.")

    else:
        run_tray_mode()
