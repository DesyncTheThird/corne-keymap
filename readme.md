# Desync's Keymap
![Layout](images/dark_layout.png?raw=true)

<img src="./images/left.gif" width="110"> <img src="./images/right.jpg" width="113"> <img src="./images/base display.png" width="110"> <img src="./images/edit display.png" width="110"> <img src="./images/waves.png" width="180"> <img src="./images/pro_micro.png" width="180">

See also [here](https://github.com/DesyncTheThird/OLED-art) for more OLED art.

---

# Overview

- [Base layer](#base) is a [magic](#dynamic-keys) modded [graphite](https://github.com/rdavison/graphite-layout)/[gallium](https://github.com/GalileoBlues/Gallium) layout. ([Alternative base layers](#alt-base-layer) available.)
- Many common symbols and punctuation are accessible through [combos](#combos), and smart autocompletion with [contextual keys](#contextual-keys).
- Home row mods selectively available on most layers.
- [Rollback feature](#rollbacks) for magic outputs and macros.
- [Case Lock](#case-lock) for easy `snake_case`, `kebab-case`, `camelCase`, etc.
- [Mouse emulation](#mouse) accessible on pinky key combo; movement keys in same position as arrow keys on navigation layer, scrolling underneath in vim arrow layout.
- [Auto-mouse layer](#auto-mouse-layer) that enables mouse keys when trackball activity is detected, and can transmit a drag scroll state to the trackball.
- Media control on [Utility layer](#utility).
- [Control key overrides](#control-overlay) for easier left-hand only use; overrides disabled on home row mods.
- Locking numpad and Steno (GeminiPR) layers accessible through combos.

### [⬇️ Download compiled binaries (for RP2040-CE)](/compiled/)



# Features

> [!TIP]
> If you ever get trapped in an unfamiliar state, consult the layer stack and layout reference on the OLED menu.
> Otherwise, rapidly tapping `Esc` three times will reset all internal states to the defaults.

## Dynamic Keys

![Base](images/base.png?raw=true)

This keymap features four *dynamic keys* that emit different characters depending on the surrounding context. Two are on the home thumb keys, and two are under the vowel cluster on the right hand.

---

The `Repeat` key generally repeats the last key pressed, while the `Magic` key generally swaps the first and second rows, along with various keys on the index columns (with some exceptions, listed below). This eliminates many SFBs and double-taps, turning them into alternations and rolls.

The most common use-case for the swapping-rows behaviour is for the vowel block on the right side, turning the `OE`, `EO`, `IU`, and `UI` SFBs into rolls and alternations, as well as eliminating various index finger SFBs on both sides (i.e., in the words `T[YP]E`, `[SC]IENCE`, `[HYP]HEN`, etc.).

Letters that are not commonly repeated (i.e. `I`, `U`, `A`) are overridden and instead return common n-grams. (Some letters uncommonly repeated in prose are still common in LaTeX commands and have not been overridden.)



### Magic Key

Left hand keys:
|     |     |     |     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Prev  | `Z` | `L` | `D` | `C` | `B`       | `N`  | `R`     | `T`   | `S` | `G` | `Q` | `X` | `M`   | `W` | `V` |
| Magic | `N` | `R` | `G` | `S` | `ECAUSE⎵` | `'T` | `PHISM` | `ION` | `C` | `S` | `U` | `C` | `ENT` | `S` | `S` |

Right hand overrides:
|     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Prev  | `J`   | `O` | `U` | `Y` | `H`   | `E` | `I`  | `A`   | `K`   | `P` |
| Magic | `ECT` | `E` | `I` | `P` | `ERE` | `O` | `ON` | `ND⎵` | `NOW` | `Y` |

(Other right hand keys are repeated.)

Other:
|     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
| `Non-alpha` | `Undo` | `Redo` | `⎵`         | `,`     | `.`             | `'`   |
| `OSM Shift` | `Redo` | `Undo` | `OSM Shift` | `⎵AND⎵` | `⎵`+`OSM Shift` | `VE⎵` |

All other symbol keys (including combos) are also repeated.

### Repeat Key

Right hand keys:
|     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Prev   | `J`   | `F` | `O` | `U` | `Y` | `H` | `E` | `I`   | `A`  | `K` | `P` |
| Repeat | `UST` | `Y` | `O` | `I` | `P` | `Y` | `E` | `NG⎵` | `PH` | `Y` | `H` |

Left hand overrides:
|     |     |     |     |
| --- | --- | --- | --- |
| Prev   | `X`  | `V`  | `W`   |
| Repeat | `ES` | `ER` | `ITH` |

(Other left hand keys are repeated.)

Other:
|     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
| `Non-alpha` | `Undo` | `Redo` | `⎵`   | `,`     | `.`   | `'`   |
| `THE`       | `Undo` | `Redo` | `THE` | `⎵BUT⎵` | `COM` | `RE⎵` |

All other symbol keys (including combos) are also repeated.

> [!NOTE]
> These outputs can be adjusted in the `magic_outputs_t` tables.

> [!NOTE]
> In QWERTY and Basic modes, both dynamic keys are overridden to only have repeat functionality. This behaviour can be changed in `magic_[left|right]_rules` tables, though the default output tables as above will not make much sense for QWERTY layouts and will need to be manually optimised.

---

### Details

Pressing any key that is not listed above resets the key to the default `Non-alpha` state (i.e. `OSM Shift`/`THE`).

> `b ENT [Rep]` produces `b ENT the`

Modifiers are not tracked:

> `[Shift] b [Release shift] [Magic]` produces `B b`

but the dynamic keys themselves may be modified:

> `[Shift] b [Rep]` produces `B B`
>
> `[Shift] b [Magic]` produces `BECAUSE`

However, if the dynamic output is more than one character, `Ctrl`, `Alt`, and `GUI` mods will be ignored:

> `[Ctrl] b [Magic]` produces `^b ecause`

Additionally, the repeat default output `the` will only capitalise the leading `t` if shifted:

> `[Shift] [Rep]` produces `The`

`Backspace` reverts the tracked key to the previous key:

> `a b c [Rep]` produces `a b c c` (`Rep` returns `c`)
>
> `a b c [BSPC] [Rep]` produces `a b b` (`Rep` returns previous tracked key `b`)

However, `Ctrl`+`Backspace` will reset key tracking history.

> `a b c [Ctrl+BSPC] [Rep]` produces `the` (`Rep` returns the default behaviour `b`)

Punctuation following a dynamic output that ends with a space will replace the space within the timeout duration:

> `a [Magic] ,` produces `and,⎵` rather than `and⎵,`

This feature only tracks three keys into the past.

> [!NOTE]
> This is not a technical limitation; the history queue can easily be expanded to track more keys if desired, but three keys has been more than sufficient in practice.

After a short duration (default 1000ms) of no keyboard input, both dynamic keys will reset to the `Non-alpha` state.

---



### Contextual Keys

The two keys beneath the vowel cluster, where punctuation keys would typically be located, are special *contextual keys* that emit different outputs depending on both the previous *and* following keys:

| Key    | Previous   | Next       | Output          |
| ------ | ---------- | ---------- | --------------- |
| Either | `N`        | `T`        | `[n]'t⎵`        |
| Either | `N`        | `B`        | `[n].b.⎵`       |
| Left   | `I`        | `E`        | `[i].e.⎵`       |
| Left   | `I`        | `T`        | `[i].e.⎵`       |
| Left   | `A`        | `M`        | `[a].m.`        |
| Either | `P`        | `M`        | `[p].m.`        |
| Either | `⎵`        | `⎵`        | `[⎵]-⎵`         |
| Right  | `E`        | `G`        | `[e].g.⎵`       |
| Right  | `E`        | `T`        | `[e]tc. `       |
| Either | Any Key    | `Enter`    | `[-];`+`Enter`  |
| Left   | `I`        | `S`        | `[i]t's⎵`       |
| Right  | `Y`        | `R`        | `[y]ou're⎵`     |
| Right  | `Y`        | `D`        | `[y]ou'd⎵`      |
| Right  | `Y`        | `V`        | `[y]ou've⎵`     |
| Right  | `Y`        | `L`        | `[y]ou'll⎵`     |
| Right  | `W`        | `S`        | `[w]ho's⎵`      |
| Right  | `W`        | `D`        | `[w]ho'd⎵`      |
| Right  | `W`        | `V`        | `[w]ho've⎵`     |
| Right  | `W`        | `L`        | `[w]ho'll⎵`     |
| Right  | `H`        | `S`        | `[h]e's⎵`       |
| Right  | `H`        | `D`        | `[h]e'd⎵`       |
| Right  | `H`        | `L`        | `[h]e'll⎵`      |
| Left   | `S`        | `⎵`        | `[s]'⎵`         |
| Either | Any Letter | `D`        | `[-]'d⎵`        |
| Either | Any Letter | `L`        | `[-]'ll⎵`       |
| Either | Any Letter | `V`        | `[-]'ve⎵`       |
| Either | Any Letter | `M`        | `[-]'m⎵`        |
| Either | Any Letter | `S`        | `[-]'s⎵`        |
| Either | Any Letter | `R`        | `[-]'re⎵`       |
| Right  | Left       | Immediate  | `--`            |
| Left   | Right      | Immediate  | `-`             |
| Left   | Left       | Immediate  | `''`            |
| Right  | Right      | Immediate  | `,⎵`            |

Immediate rules eagerly trigger on context-key-down if matched; other rules trigger on next-key-down.

The rules have been set up such that pressing whichever punctuation key is more comfortable while typing (i.e. sequences that aren't SFBs) will generally produce contextually sensible outputs.

Some rules have also been added to eliminate repeated punctuation, e.g. most of the latin abbreviations (`e.g.`, `i.e.`, etc.), and remove skipgrams or add briefs, e.g. the strings `you've` and `who've` would usually require jumping from the top row (`U` or `O`) to bottom row (ordinary apostrophe key), while the context keys let you skip the middle letters and only type the first and following letters.


  

The rules table can easily be extended for other use-cases, such as diacritics and dead keys.

> [!NOTE]
> New rules can be added to the `keymatch_rule_t match_rules[]` table. The rules are matched greedily top down, so more general rules should go lower in the table and specific rules higher up.
>
> For example, `S`+`Left`+`Spc` will return `s'⎵` rather than `s,⎵`, because the specific rule `Either`+`S`+`⎵` is above the general rule `Either`+`Any`+`⎵`. If the rules were reversed, the latter would never be matched as a subset of the former.

> [!WARNING]
> Immediate rules should always return true in the `track_t` attribute despite not having a following key to consume, or else other tracking systems will not function.

The following key must be pressed within 250ms for the dynamic output to activate; otherwise, the keys will default to emitting `'` (`Left Ctx`) or `,` (`Right Ctx`) after the timer expires.

> [!NOTE]
> The fallback timeout duration can be adjusted via the `CONTEXT_RESOLVE_DELAY` define.

If a following key is pressed, but no rules are matched, the timer will immediately resolve, and `'` or `,` will be placed immediately before the next key's output.

> [!NOTE]
> In these fallthrough cases, the `Magic` and `Repeat` keys will track these punctuation keys as `'` and `,`, e.g. pressing `Right Ctx`+`Repeat` will emit `,⎵but⎵`.

When shifted, the left context key always outputs `@`, and the right context key always outputs `~`. While `Alt` is held, no pattern matching is done, and the keys instantly output `'` and `,`, or `@` and `~` if also shifted (for responsive keybindings).



## Rollbacks

For longer dynamic key outputs (e.g. `W -> WITH`), there is a short window (default 500ms) in which `Backspace` will delete ("rollback") the entire magic output (i.e. `WITH -> W` rather than `WITH -> WIT`).

Pressing any other key will instantly close this window.

This feature is also reused to rollback various macro outputs in a single keypress.

> [!NOTE]
> You can hook into this feature with the `process_key_tracking` and `rollback_last_key` functions.



## Case Lock
Tapping the `Case Lock` key will prime the feature, capturing the next key pressed to be used as a separator. Then, the `Space` key will emit the captured separator instead of a space.

By default, the only keys that can be captured are:
- `_` (snake_case),
- `-` (kebab-case),
- `.` (dot.case),
- `/` (unix/file/path),
- `\` (win\file\path) [activated by `Magic`],
- `LSFT` (camelCase),
- `RSFT` (Title Case),
- `Case Lock` (enables `Caps Lock`).

Pressing any other key activates snake_case by default.

> [!NOTE]
> This can be customised in the `process_case_lock` and `process_case_capture` functions.

The capture will time out after a short duration of no input (default 1000ms), cancelling the capture. Case Lock will also time out after a short duration of no input (default 2000ms).

Tapping the `Space` key again after a separator will delete the separator, disable Case Lock, and output a space.

While Case Lock is active, `Ctrl`+`BSPC` will instead delete to the previous separator rather than deleting the entire word.

To indicate that the feature is active, the per-key LEDs will glow green while the feature is primed, and red while active.

If any mods are held, `Case Lock` will instead function as an `Enter` key.


## Combos
![Combos](images/combos.png?raw=true)

(Press `Esc`, `;`, and `#` to access Touhou layer and to see funky Cirno fumo on right OLED.)

---

Common punctuation is accessible from combos on or near home row. Mouse emulation layer is accessible on pinky key combos to allow mouse control without moving from home row. Uncommon locking layers (numpad/steno) are also accessible from large combos.

- `New` combo emits `Dot`, `Space`, then sets a one shot shift;
- `⇄` thumb combo transposes the previous two characters.
- `«` thumb combo emits `Ctrl`+`Bspc`;

The `Caps Word` feature combo shifts letter keys (including `Magic` and `Repeat` outputs) and is automatically disabled at the end of the word. The shift modifier will also be retained between separators while the [Case Lock](#case-lock) feature is active.

Pressing `LCTL`+`Case Lock` will disable the [Control overlay](#control-overlay).

There are also more left-hand combos with the `Space` key, not shown on the image to reduce clutter. Pressing `Space` with:
- a top row key will output the function keys `F1` to `F5`;
- home or bottom row will output numbers `1` to `5` on home row, and `6` to `0` on the lower row.

On the other hand, there are more combos with the `Backspace` key:
- pressing any of the number keys (in the same layout as in the `Data Overlay` layer) with `Backspace` will tap backspace that many times;
- except `0`, which will instead send `Ctrl`+`Backspace`.



## 128x64 OLEDs

<img src="./images/left.gif" width="110"> <img src="./images/right.jpg" width="113"> <img src="./images/base display.png" width="110"> <img src="./images/edit display.png" width="110"> <img src="./images/waves.png" width="180"> <img src="./images/pro_micro.png" width="180">

See also [here](https://github.com/DesyncTheThird/OLED-art) for more OLED art.

### Left:
- Cycles between text and logo with cyberpunk glitch aesthetic animation (based on [this code](https://gist.github.com/aleksbrgt/48a8eb932dc1b6aa8f4b36ecd7c380d0));
- Logo displays WPM and current session time.

### Right:
- Default layer and layer stack display;
- `Menu` key on [`Utility` layer](#utility) swaps layer stack to layout display;
- Clock: time is synced from host computer while raw HID is connected -- otherwise time can be set manually using keys on the `Utility` layer when a host signal is not detected;
- Custom locking key, modifier, and mute state indicators.
- `OLED Static` key on `Utility` layer swaps both OLEDs to static images.

> [!NOTE]
> You can change the static images by updating `static_left` and `static_right` in `menu.c`.



## Auto-Mouse Layer
![Auto-Mouse Layer](images/auto-mouse.png?raw=true)
This feature enables a mouse keys layer when trackball or other pointing-device activity is detected.

The auto-mouse layer lingers for a short duration after the last detected movement, minimum 75ms, increasing cubically over 500ms of movement to a maximum of 250ms.

> [!NOTE]
> These values can be adjusted by changing the defined constants above the `compute_linger_time` function.

Pressing any mouse-key will extend the linger duration by the minimum duration, and pressing any non-mouse key will immediately dismiss the auto-mouse layer.

A drag scroll and volume control state can also be communicated from the keyboard to the trackball with the `Scroll` and `TB_TVOL` macros. The outermost thumb keys (the `Utility` layer keys) activate volume control while held.

This feature is implemented with raw HID communication, and needs [a python script](/nano-2/host.py) on the host computer to relay messages to and from the trackball (see [below](#host-side-setup) for setup details). The matching keymap for the Ploopy Nano 2 trackball may be found in the [nano-2](/nano-2/) directory in this repository, and modifying the keymap for your own pointing device should be simple.

There is also a [portable version](#portable-auto-mouse-layer) of this feature that uses lock keys to communicate between the keyboard and trackball, which does not require any host-side software, but is less reliable and has some limitations in exchange.

If you don't have a separate compatible pointing device, this feature doesn't do anything with the keyboard alone, apart from adding two tap-hold keys on the base layer which can be disabled with a key on the [`Utility` layer](#utility).

### Host-side setup

<details>
<summary>Windows</summary>
<br/>

1. Install the `hid` package:
   ```sh
   pip install hid
   ```

2. The `hid` package requires the HIDAPI library (`.dll`), which is not bundled with the pip package on Windows.
   Download the latest release archive from the [hidapi releases page](https://github.com/libusb/hidapi/releases) and extract `hidapi.dll` from the appropriate architecture folder (`x64` for 64-bit Windows).
   Place the DLL in your Python installation directory (e.g. `%LOCALAPPDATA%\Programs\Python\Python[version]`), or in the same folder as `host.py`.

3. Run the script with:
   ```sh
   pythonw host.py
   ```
   to open in the system tray, or
   ```sh
   python host.py
   ```
   to run in the terminal.

</details>



<details>
<summary>Linux (Debian)</summary>
<br/>

The following has been tested on Debian. Other distributions should be similar.

1. Install dependencies. Ensure `python3-venv` is installed, then create a virtual environment and install the `hid` package:

   ```sh
   sudo apt install python3-venv
   python3 -m venv ~/venvs/hostbridge
   source ~/venvs/hostbridge/bin/activate
   pip install hid
   ```

2. Configure udev rules. By default, HID devices are only accessible as root. To allow access as a normal user, create a udev rules file:
   ```sh
   sudo vi /etc/udev/rules.d/99-custom-hid.rules
   ```
   (replace `vi` with your preferred editor.)

   Add the following lines, substituting your keyboard and trackball vendor/product IDs if different:
   ```sh
   SUBSYSTEM=="hidraw", ATTRS{idVendor}=="4653", ATTRS{idProduct}=="0001", MODE="0660", GROUP="plugdev"
   SUBSYSTEM=="hidraw", ATTRS{idVendor}=="5043", ATTRS{idProduct}=="4ce5", MODE="0660", GROUP="plugdev"
   ```
   Add your user to the `plugdev` group, then reload the rules:
   ```sh
   sudo usermod -aG plugdev $USER
   sudo udevadm control --reload-rules
   sudo udevadm trigger
   ```
   Log out and back in for the group change to take effect, then replug both devices.

3. Enter the virtual environment and run the script:
   ```sh
   source ~/venvs/hostbridge/bin/activate
   python3 host.py
   ```

4. You can use any terminal multiplexer (`tmux`, `screen`, `byobu`, etc.) to run the script headless, or set up a [`systemd` service](/nano-2/hostbridge.service) to start the script automatically.

</details>

> [!WARNING]
> Make sure to install the `hid` python package, not the `hidapi` package.

When running in the system tray, a red square in the icon means that the script is paused and is not forwarding any data transactions between the keyboard and trackball.

> [!TIP]
> While running in a terminal, the script will log connection events and errors.
> Enabling the `--verbose` flag will log all data transactions, which may be useful for debugging.
> The `--silent` flag will suppress the tray interface and run directly in the foreground without a controlling terminal.



# ⚠️ Experimental Features
Various additional experimental features that have not yet been incorporated into the main keymap may be found on various branches. Current features in development:

<details>
<summary><a href="https://github.com/DesyncTheThird/corne-keymap/tree/portable-auto-mouse-layer">Portable Auto-Mouse Layer</a></summary>
<br/>

This feature enables the auto-mouse layer functionality in a more portable way that does not require any host-side software.

By tracking the `Scroll Lock` and `Caps Lock` states, we can communicate information between the keyboard and a trackball without host-side software: when the trackball is moving, it will enable `Caps Lock`, which the keyboard will detect to enable a mouse key layer; and conversely, we can have a drag scrolling key keyboard by setting `Scroll Lock` on the keyboard and detecting it on the trackball.

The `Scroll Lock` and `Num Lock` keys don't set the locking states while control is held since these combinations are interpreted as `Pause` and `Break`. This is bypassable when sending signals from the keyboard to the trackball, since we can just soft-remove mods before sending the signal, but if the trackball were to send signals back to the keyboard while control is held, the keyboard would not be able to detect the locking state changes, since the trackball would just be emitting `Pause`/`Break`. The workaround doesn't apply in this direction, since we cannot remove the control modifier from the trackball's side because the control modifier is being emitted by a different device.

This is problematic since, for instance, if we hold control before moving the trackball, the auto-mouse layer would never activate. Because of this, we can't use the `Num Lock` or `Scroll Lock` to send signals from the trackball to the keyboard. This is why, in this implementation, we use `Caps Lock` to signal mouse movement from the trackball to the keyboard, since `Ctrl`+`Caps Lock` does not have any special meaning.

If you actually want to use `Caps Lock` for typing, you can toggle this feature on/off by pressing the `TB_TOGG` key on the `Utility` layer. However, the way the firmware is currently set up, the caps lock state is forcibly set by the trackball while this feature is enabled, so you will also need to unplug the trackball (or update the keymap to be able to disable control).

See also [here](https://github.com/DesyncTheThird/auto-mouse-layer) for a standalone version you can more easily add to your own keymap. (The implementation there uses `Num Lock` in place of `Caps Lock`; see the caveats section there, as well as the paragraphs above.)

</details>



<details>
<summary><a href="https://github.com/DesyncTheThird/corne-keymap/tree/steno-lite">Steno-lite</a></summary>
<br/>

This feature adds a selection of combos that output common words or word fragments.

These combos can be triggered by pressing `Magic` or `Repeat`, along with the specified combo keys listed below. Most of these combos agree with magic/repeat outputs.

Magic:
|     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Combo  | `B`        | `T`      | `TH`    | `TI`    | `S`     | `M`     | `W`     | `WH`    |
| Output | `because⎵` | `tment⎵` | `that⎵` | `this⎵` | `some⎵` | `ment⎵` | `with⎵` | `what⎵` |

|     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Combo  | `WI`     | `J`     | `F`     | `Y`       | `H`     | `E`      |`I`     | `A`     |
| Output | `which⎵` | `ject⎵` | `from⎵` | `you've⎵` | `here⎵` | `every⎵` | `ion⎵` |`about⎵` |

Repeat:
|     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Combo  | `B`    | `T`   | `TH`   | `TI`   | `S`    | `M`    | `W`    | `WH`   |
| Output | `but⎵` | `the` | `that` | `this` | `some` | `ment` | `with` | `what` |

|     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Combo  | `WI`    | `J`    | `F`    | `Y`       | `H`    | `E`     |`I`     | `A`  |
| Output | `which` | `just` | `from` | `you're⎵` | `have` | `every` | `ing⎵` |`and` |

</details>



<details>
<summary><a href="https://github.com/DesyncTheThird/corne-keymap/tree/edit-mode-toggle">Arrow Layout Toggle</a></summary>
<br/>

This feature allows you to swap the arrow keys on the `Edit` layer between an inverted-T and line (vim-like) layout.

<img src="./images/line arrow layout.png" width="49%"> <img src="./images/inverted-T arrow layout.png" width="49%">

Pressing the pinky key (line left) while in inverted-T swaps to line mode, and pressing the upper middle key (inverted-T up) while in line mode swaps to inverted-T.

</details>



<details>
<summary><a href="https://github.com/DesyncTheThird/corne-keymap/tree/quad-mousekeys">Quadrant-based mouse keys</a></summary>
<br/>

Based on qmk/qmk_firmware#24760, this feature uses the digitiser support to move the mouse pointer to absolute positions rather than relative ones as per the built-in mouse keys feature as follows: the screen is divided up into a quadrants; pressing one of the directional keys snaps the pointer to the centre of that quadrant, and then the grid is rescaled to the quadrant; then, movement can be repeated within the quadrant.

The original thread uses 8 directional keys and shrinks the grid uniformly in every direction, but I found the diagonal keys difficult to use. This version instead only allows four directional keys, and tracks the vertical and horizontal scales separately; pressing up will snap the pointer upwards and reduce the vertical scale, but leave the horizontal scale unchanged, and vice versa; moving along the same axis twice will reduce the scale in both directions. I find this version more intuitive to use as it more closely matches the standard inverted-T key layout, where you press (or alternate between) multiple direction keys to move diagonally.

Due to the digitiser feature mapping outputs to the whole virtual desktop, it does not interact well with multiple monitors, as the minimum step size becomes much too large; furthermore, the digitiser feature can also attempt to place the cursor offscreen if the virtual desktop is not a rectangle, which is especially prominent if the monitors have different orientations or unusual positionings. However, on single monitors, this feature has the potential to be much faster than using standard mouse keys.

</details>



<details>
<summary><a href="https://github.com/DesyncTheThird/corne-keymap/tree/numcase">Number Case</a></summary>
<br/>

This feature adds a toggle on the `Data` layer(s) that replaces the number keys with Roman numerals when active. Useful for some LaTeX editing. Could easily be extended to multiple cases by adding more cases to the switch statement in `process_number_case`, e.g. binary/octal/hexadecimal, Base64, ordinals (`1st`, `2nd`, `3rd`), parenthesised (`(1)`, `(2)`, `(3)`), prefixed/suffixed (`1.`, `2.`, `3.` / `1)`, `2)`, `3)`), words (`one`, `two`, `three`), etc.

</details>



# Layers
### Base
![Base](images/base.png?raw=true)
Base layer alphas is a modified graphite layout, with home row mods, [magic/repeat keys](#dynamic-keys) on home thumb keys, and [contextual keys](#contextual-keys) under the right hand vowel cluster.

Many punctuation marks common in prose are accessible through [combos](#combos) near or on the home row. (These combos are accessible on almost every layer.) `Hash` is also included on base layer as I use it as a LaTeX [snippet trigger]((https://gist.github.com/DesyncTheThird/0c7a18dc6bedaf27e2627c07f0c53e17))/(reverse) leader key.

A copy of `Tab` is placed on the right hand to reduce left hand contortions. The two `Tab` keys also function as `LShift` and `RShift` when held. The shift modifiers are applied eagerly on keydown to improve interaction with pointing devices; these eager shift modifiers do not overwrite home row mods, so you can still shift-tab with one hand.

The `LCTL` key also sets a weak one shot `Ctrl` modifier for the `Backspace` key only to allow for faster usage while typing. The one shot modifier lingers for 500ms and is removed on any other keypress (without being applied).

The `Basic` key on the `Utility` layer disables home row mods and combos on this base layer.



## Data
![Data](images/data.png?raw=true)
Number grid with `1`, `2`, and `3` on right hand home row, along with common numerical separators (`:`, `.`, `,`) on left hand home row. Arithmetic operators are placed around the home row (`+` and `-` above, `*` and `/` below, `^` on pinky key), with a [cycling bracket macro](#macros) under the index finger. Other numerical-adjacent symbols (currency, percent, tilde for relative git references) are placed in the corners. The `Left Shift` key on this layer additionally sets a one shot shift modifier.

Activating both `Data` and `Terminal` layers will also activate the `Edit` layer on top to allow for quick navigation during numerical input. This is implemented via the tri-layer feature, so the layer keys may be released in any order without issue.
  
The inner column on the right hand has *cycling macros* which cycle between different outputs on repeated presses:

- `xyz`: `x` -> `y` -> `z` -> `x` -> ...
- `ijk`: `i` -> `j` -> `k` -> `i` -> ...
- `Comp`: `>` -> `<` -> `=` -> `>` -> ...

The former two are for easily writing common variables with indices in LaTeX (`x_1`, `x^1`, `a_ib_j` etc.), Emacs Unicode input (`x\_1`, `x\^1`, etc.), and Cubical Agda interval variables.

The left hand bracket macro is also a cycling macro with the folowing outputs:

- `Bracket`: `()` -> `{}` -> `[]` -> `()` -> ...
  
  This macro additionally places the point between the two brackets with each press.

These macros all interoperate with the rollback feature.



## Edit
![Edit](images/edit.png?raw=true)
Navigation/editing keys are placed on the left, with paired delimiters and common symbol combinations on the right. The right hand is also duplicated on the `Symbol` and `Terminal` layers. I prefer the navigation cluster on the left hand to allow usage with the mouse in the right hand.

Most common strings are inward rolls on right hand, e.g. `[]`, `()`, `{}`, `^{}`, `_{}`, `!()`, `?()`, with some regex patterns also available as outward rolls.

The `Mark` key toggles a persistent shift modifier on navigation keys (arrows, `Home`, `End`, `PgUp`, and `PgDn`), similar to the `set-mark-command` function in Emacs. Pressing any other shift modifier or leaving the `Edit` layer will deactivate the mark. The key also sends `f13` on press which can be caught in Emacs to sync with the real mark.

The `Ctrl Lock` key has the same functionality as the `Mark` key but with the `Ctrl` modifier in place of `Shift`, and only affecting horizontal navigation keys.

The `Lock` key activates the [Layer Lock](https://docs.qmk.fm/features/layer_lock) feature, allowing extended navigation without holding the thumb key.

The `Select` macro selects the current word; pressing it again within 200ms will cut (`Ctrl`+`X`) the selection.
- If `Ctrl` is held, this key outputs `Ctrl`+`X`.

The `>_` macro comments the current line (`Ctrl`+`/`).

The `++` macro outputs `1` on first press and increments on subsequent presses, rolling over to `0` after `9`, and resetting to `1` when the `Edit` layer is released.
- Holding `Shift` will cause the output to decrement instead. 

- This macro is also available on the `Terminal` and `Symbol` layers; the internal state is retained between all three instances and is reset only when the `Edit` layer is activated and released.

The right thumb keys also have additional layering actions:
- Activating both `Edit` and `Terminal` layers will activate the [`Edit Overlay`](#edit-overlay), which contains macros useful for editing, and also hold the `LCTL` or `LSFT` modifier for various keys on the left hand.
- Activating both `Edit` and `Symbol` layers will replace the right hand with a copy of the `Data` layer (with `_` replaced by `0`, since the thumb keys are not accessible in this configuration). The `OSL Data` key also enables this layer until a non-number non-arrow key is pressed.

These are both implemented via the tri-layer feature, so the layer keys may be released in any order without issue.

### Arrows

If an arrow key is held on the `Edit` layer while the `Edit Overlay` is activated, the arrow key will be retriggered with a persistent `Ctrl` modifier, allowing quick horizontal navigation/vertical scrolling without having to manually re-press the arrow key after holding a modifier. If the modifier has been lost, retriggering on layer-off is disabled, avoiding pauses in motion.

The modifier will be disabled if no arrow key is pressed for 1000ms; if an arrow key is double-tapped within 150ms; or if any other key is pressed.

The `Ctrl` key will also become sticky for arrow keys while the overlay is active, reactivating the persistent modifier. `Shift` and `Ctrl` home row mods will also automatically retrigger arrow keys.

> [!NOTE]
> You can modify these features in the `process_arrow_retrigger` function.



## Symbol
![Symbol](images/symbol.png?raw=true)
Symbol layout optimised for (La)TeX editing with many common strings as inward rolls on left hand, e.g.; `<-`, `<=`, `->`, `>=`, `|->`, `<-`, `|>`, `:=`, `:-`, `&=`, etc. (Intended to be used with [snippet extensions](https://gist.github.com/DesyncTheThird/0c7a18dc6bedaf27e2627c07f0c53e17).) Right hand as above. The `Left Shift` key on this layer additionally sets a one shot shift modifier.



## Terminal
![Terminal](images/terminal.png?raw=true)
`Terminal` layer optimised for terminal usage and shell commands.

Home row includes path and globbing syntax symbols (`~/.`, `./*`, `.*`, etc.) with history shortcuts accessible above (`!!`, `$!`, `!*`. `!^` etc.).

Holding `Shift` while pressing `&` or `|` will send the respective symbol twice, i.e. as logical operators, and holding `Ctrl` will additionally add spaces.

Right hand as above. The `Left Shift` key on this layer additionally sets a one shot shift modifier.




## Utility
![Utility](images/utility.png?raw=true)
`Utility` layer containing media control, RGB matrix controls, OLED controls, function keys, and debug functions. This layer can be accessed by holding either outer thumb key (not both simultaneously), or the two inner thumb keys simultaneously.

The `Volume Up/Down` macros rapidly and repeatedly send the volume control keycodes for smooth volume control; holding `Shift` sends the keycodes only once for finer control.

When holding `Ctrl`, the volume keys will instead set the OLED clock: `Mute` and the `Next/Previous Media` keys will change the current clock setting, and the `Volume Up/Down` keys will change the current setting up and down.

The `Basic` key disables home row mods, combos, and `Space` layer-tap (the right hand of the `Data` layer is still accessible by simultaneously activating `Edit` and `Symbol` layers). The `Base` additionally changes the base layout to QWERTY.

`OLED Toggle` toggles the OLEDs on and off. `OLED Static` disables animations and changes OLEDs to static images. `OLED Menu` toggles between layer stack view and layout display on right OLED.

The `Alt Tab` key holds `LAlt` and taps `Tab` on first press; taps `Tab` on subsequent presses; `LAlt` is released when layer key is released.

The `Nav Tabs` key moves focus between tabs, to the right by default:
- Holding `Shift` will cycle tabs to the left; holding `Ctrl` will drag the current tab.

Tap the `Reboot` key to reboot keyboard; hold for one second to enter bootloader.



## Mouse
![Mouse](images/mouse.png?raw=true)
Mouse emulation accessible on pinky key combo to allow mouse movement without moving from home row. A mirrored left hand combo is also available, mostly intended to be used with the layer lock.

Cursor/scroll speed may be overridden with right thumb keys for higher speed or finer control.



# Overlay Layers

## Control Overlay
![Control](images/control.png?raw=true)
Control key overrides with QWERTY-esque layout for easier left-hand only use. (I usually don't remember which *letter* does what command, only which key *position*, particularly for graphical and editing software.)

Overrides activate only from left hand control key on a base layer; home row mods are unaffected, so intentional letter controls can be used in two-hand usage.

Holding `LCTL` on any layer (including non-base layers) covers the left hand bottom row with: `Redo`, `Undo`, `Cut`, `Copy`, and `Paste` shortcuts (i.e. overlays only the bottom row of this layer).

Pressing `LCTL`+`Case Lock` will toggle this feature.



## Edit Overlay
![Edit Overlay](images/edit_overlay.png?raw=true)
Activating the `Terminal` and `Edit` layers simultaneously will activate the `Edit Overlay` layer on top (of the `Edit` layer). This is implemented via the tri-layer feature, so the layer keys may be released in any order without issue.

The right hand is replaced with macros useful for editing:
- The directional `Delete` macros delete in the indicated directions from the current point position to the beginning/end of the current line.
- `Delete Word` macro deletes the word the point is currently in.
- The `Line` macros add new lines above/below the current line; deletes left/right instead if `Shift` or `Ctrl` is active.
- `Join` joins current line to following line with space between; omits the space if `Shift` or `Ctrl` is active.
- `Select Line` selects the current line, leaving the point at the end of the line.
- The three bracket macros enclose the current word with the listed brackets. These macros also interoperate0 with the rollback feature.



# Alt Base Layer
## QWERTY
![QWERTY](images/qwerty.png?raw=true)

Accessible with `Base` key on `Utility` layer. This layer does not have home row mods, combos, or `Space` layer-tap enabled (for games).

> [!WARNING]
> Modifying the `_BASIC` layer will also require changing mod-tap and combo code.



# Some notes on implementation

### Base Layout
Some modifications to the graphite layout have been made to suit my personal preferences as follows.

I find it difficult to press upper row keys with my pinkies and have to use my ring fingers for these keys, which introduces some SFBs (`BL`, `BR`) with the default graphite layout. So instead, I have the uncommon letter `Z` on the left side, and the punctuation `;` on the right side (which I prefer using a combo to input anyway). Following this swap, the `C` and `W` keys have also been swapped to place `C` next to `B` to make the common `B_C` string not a skipgram. Also, I don't like `E` on the ring finger, so `HEIA` is used over `HAEI`.

These are all minor changes and do not significantly affect any layout stats in either direction, and can be easily changed as per your own preferences.

### CS_XXXX Keycodes
There is a long standing bug in QMK with modifiers persisting through multiple keys when rolled quickly, and especially when combined with layer changes. For instance, `&=` is a very common inward roll (in LaTeX) that is typed immediately after swapping to the `Symbol` layer. When typed quickly, the shift from the ampersand will often persist through to the equals symbol, outputting `&+` instead. (And similar problems with many other rolls, e.g. `~/` to `~?` on the `Terminal` layer.)

The `CS_XXXX` keycodes explicitly reset shift modifiers before sending the intended keycode, fixing this issue. They also rename the keycodes to their ISO counterparts. These keycodes also can't be shifted manually: this is intended -- every symbol should be accessible on some layer without needing the shift key at all -- shift should only be needed for normal letters.

As far as I can tell, this still hasn't been fixed, but there's little reason to swap back to ordinary keycodes anyway even when it does get fixed, as; the keycode renaming is convenient for maintenance; the shift-disabling behaviour is desired; and it works as-is.

I also don't use key overrides for this purpose, because they override all matching instances of inputs when active, and sometimes I do want to manually send strange combinations of modifiers and keycodes.

By the way, `CS` originally stood for `Custom Symbol`, but I've ended up using the prefix for any custom key I implement, mostly because it's easy to search/grep for.

### Layers
You may notice that this keymap has a lot of layers defined. In practice however, you'll only really be using 6 or so layers: the `Base` layer, `Edit`, `Data`, `Symbol`, `Terminal`, and `Utility`. The other 10 are either persistent locking layers (different base layers/numpad/steno, etc.), or are there to make the internal layer switching implementation simpler (including "overlay" layers).

Because layers are arranged in a stack that is scanned top-down, there isn't an easy way to move from a higher layer to a lower layer momentarily. I've done some implementations of this before, but they are often error-prone to work with, difficult to maintain and troubleshoot, and often don't interact well with other features. Alternatively, I could make every key on every layer that needs this behaviour a custom key that performs different actions depending on the currently held keys, but this is even worse for maintenance, even if it is slightly more memory efficient. To save myself the trouble, I just stack extra layers on top wherever I need them.

### Repeat Key
I am aware that there is a built-in QMK implementation of the repeat/magic key. However, my original implementation predates the repeat key being merged into the main branch. Furthermore, I've customised my dynamic keys so much at this point that it's easier to keep using my own implementation as I keep all of the functions exposed and can hook into it anywhere. In particular, the rollback feature and various dynamic macros do this extensively.

### Other
If there's anything else in the keymap that looks inefficient or badly implemented, that's probably because it's very old and I didn't want to look into it too deeply when refactoring, and/or I didn't put much thought into it when I was first making it.

If you find a way to clean up some of my code or fix some bugs, that's lovely, and a PR would be appreciated. However, this is my personal keymap, so I will not be accepting any PRs that change functionality meaningfully; please make a fork if you would like to experiment on your own copy.



# Building

Precompiled binaries for RP2040 controllers can be found [here](/compiled/). Otherwise:

1. Set up a [local installation of QMK](https://docs.qmk.fm/newbs).

2. Clone this repository into `qmk_firmware/keyboards/crkbd/keymaps`.

   ```sh
   git clone https://github.com/DesyncTheThird/corne-keymap qmk_firmware/keyboards/crkbd/keymaps/desync
   ```

3. Build the keymap from the [QMK CLI](https://docs.qmk.fm/cli#qmk-cli) with:

   ```sh
   qmk compile -c -kb crkbd -km desync
   ```

   Note, however:

> [!CAUTION]
> Unmodified, this keymap will not fit on most AVR MCUs (and in fact may fail to compile in some cases due to overflowing 8-bit integers).

For reference, my compiled uf2 file is 232KB (accurate as of commit [`0325ccf`](https://github.com/DesyncTheThird/corne-keymap/tree/0325ccf699979b327352a96842c8ab4cce4c9cc1)), though you should be able to save a significant amount of space by removing various OLED animations, deleting unused layers (along with the associated OLED layout `PROGMEM`), and disabling additional RGB animations (the `CS_RGBN` key will need to be updated in this case).

See [here](https://docs.qmk.fm/squeezing_avr) for more ways to save space. (Most space-saving `rules.mk` and `config.h` options have already been enabled; only modify those files if you have disabled additional features in `keymap.c`.)

> [!TIP]
> I recommend using an RP2040 or another ARM MCU with more space. (Plus, they're generally cheaper and faster than AVR pro-micros.)

4. To use a drop-in replacement controller, additionally use a [converter](https://docs.qmk.fm/feature_converters#supported-converters) flag: `-e CONVERT_TO=<converter>`.

   For instance, I use a (non-Sparkfun) RP2040 controller, so my full build command is:
   ```sh
   qmk compile -c -kb crkbd -km desync -e CONVERT_TO=rp2040_ce
   ```

5. By default, the keymap is set up to use `EE_HANDS`. To enable this on RP2040 controllers, you need to flash each side using different commands as follows:
   ```sh
   qmk flash -c -kb crkbd -km desync -e CONVERT_TO=rp2040_ce -bl uf2-split-right
   ```
   and
   ```sh
   qmk flash -c -kb crkbd -km desync -e CONVERT_TO=rp2040_ce -bl uf2-split-left
   ```

> [!WARNING]
> The `-bl` flag does not work with the `qmk compile` command, only `qmk flash`.

6. OS Setup:
   - Regional layout: English (United Kingdom)

### Trackball

7. Copy the trackball keymap into the nano-2 directory:
   ```sh
   cp -r keyboards/crkbd/keymaps/desync/nano-2/ keyboards/ploopyco/nano-2/keymaps/desync/
   ```

8. Build and flash the keymap:
   ```sh
   qmk flash -c -kb ploopyco/nano-2 -km desync
   ```

> [!WARNING]
> If you are using a sparse-checkout of the qmk_firmware repository, make sure to include the `ploopyco/ploopyco.c`, `ploopyco/ploopyco.h`, and `ploopyco/post_rules.mk` files, and the `ploopyco/common` directory in your sparse set, or the trackball keymap will fail to compile.

9. Set up the [host-side script](#host-side-setup) to relay messages between the keyboard and trackball.
