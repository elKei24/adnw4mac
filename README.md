# adnw4mac

[AdNW](http://adnw.de) („Aus der Neo-Welt“) keyboard layout for macOS. It is the
official [Neo 2 layout for macOS](https://neo-layout.org/Einrichtung/macOS/) with
the letters rearranged to AdNW, so everything that works with Neo 2 on a Mac
works here the same way.

```
k u ü . ä   v g c l j f
h i e a o   d t r n s ß
x y ö , q   b p w m z
```

| Layer | Content | How to reach it |
|---|---|---|
| 1 | AdNW letters | – |
| 2 | Capitals, typographic punctuation | ⇧ Shift |
| 3 | Programming symbols (Neo positions) | Mod3: Left ⌥ Option; also Caps Lock and `#` with Karabiner |
| 4 | Cursor keys, keypad, Pos1/End (Neo positions) | Mod4: right ⌘ or `<`, **Karabiner only** |
| 5 | Greek letters (Neo positions) | ⇧ Shift + Mod3 |
| 6 | Mathematical symbols (Neo positions) | Mod3 + Mod4, **Karabiner only** |

Layers 3–6 are taken over from Neo 2 unchanged, as on the other AdNW drivers.
Dead keys (`^`, `` ` ``, `´` and the ones on layers 2–6) and compose
(Mod3 + Tab) work on the AdNW letter positions. ⌘ shortcuts use the AdNW
letters: ⌘C is on the AdNW `c` key.

## Installation

1. Download `adnw.keylayout` and copy it to `~/Library/Keyboard Layouts/`
   (create the folder if it does not exist; use `/Library/Keyboard Layouts/`
   to install it for all users). In Finder, `~/Library` is reached with
   *Go → Go to Folder…* and `~/Library/Keyboard Layouts`.
2. Log out and in again. Without this step macOS tends to switch back to the
   previous layout at random.
3. Open *System Settings → Keyboard → Text Input → Input Sources → Edit…*,
   click `+`, pick *German* and add „Deutsch (ADNW)“.
4. Enable *Show Input menu in menu bar* to switch layouts from the menu bar.

Updating: copy the new file over the old one and log out and in again.

## Do I need Karabiner-Elements?

Only for layers 4 and 6 and for the Neo-style Mod3 keys.

**Without Karabiner** you get layers 1, 2, 3 and 5 and all dead keys. Layer 3
is on the left ⌥ Option key, layer 5 on ⇧ Shift + ⌥ Option. Caps Lock stays
Caps Lock and `#` stays `#`. That is enough for typing text and code.

**With Karabiner** you additionally get:

- layer 4 (arrows, Pos1/End, Page up/down, Backspace/Delete, Return and the
  number pad on the right hand) on the right ⌘ key or the `<` key;
- layer 6 on Mod3 + Mod4;
- Caps Lock and `#` as Mod3, as on Neo under Linux and Windows;
- Caps Lock (shift lock) by pressing both Shift keys together.

A macOS keylayout file cannot emit cursor keys or modifier changes, which is
why Neo needs Karabiner for this and AdNW inherits the limitation.

### Karabiner setup

The layout is byte-identical to Neo 2 on layers 3–6 and Karabiner works on
physical keys, so the unmodified Neo 2 rules apply. Steps:

1. Install [Karabiner-Elements](https://karabiner-elements.pqrs.org/) and
   grant the permissions it asks for.
2. Import the Neo 2 rules from <https://ke-complex-modifications.pqrs.org/#neo2>
   (click *Import*).
3. In Karabiner-Elements, open *Complex Modifications → Add rule* and under
   *Neo2* enable:
   - **Neo2 mod 3 and 4 keys** — pick the variant for your keyboard (Apple,
     third-party Mac, or Windows keyboard);
   - **Neo2 layer 4**;
   - **Neo2 layer 6**;
   - **Toggle caps_lock by pressing left_shift + right_shift at the same time**.
4. Optional: **Prevent all layer 3 keys from being treated as option key
   shortcut** if an application runs an ⌥ shortcut instead of typing a layer-3
   symbol. This uses the „Bugfixes“ dead key that the layout carries for this
   purpose.

The complete Neo macOS documentation, including known problems with
individual applications, is at <https://neo-layout.org/Einrichtung/macOS/>.

## Known limitations

- Layer 4 and 6 need Karabiner-Elements (see above).
- Pos1/End on layer 4 are mapped to ⌘← / ⌘→, like in the Neo rules. Neo
  offers an extra Karabiner rule for terminals and remote desktops.
- Control shortcuts (⌃) follow QWERTZ positions, as in the upstream Neo 2
  file.

## Regenerating the layout from upstream

`adnw.keylayout` is not edited by hand. `generate.py` produces it from the
upstream Neo 2 keylayout, so upstream fixes can be picked up by re-running
the script (Python 3, no dependencies):

```sh
git clone --depth 1 https://git.neo-layout.org/neo/neo-layout.git
./generate.py "neo-layout/mac_osx/neo-layouts.bundle/Contents/Resources/Deutsch (Neo 2).keylayout" > adnw.keylayout
```

The script moves every letter key of Neo 2, together with its dead-key and
compose data, to its AdNW position, while data tied to the physical key (the
layer-4/6 dead-key workaround and the „Bugfixes“ layer-3 fallback) stays put.
It aborts if the upstream file changes in a way it cannot handle. To build a
different AdNW variant, edit the `ADNW` rows at the top of the script.

The current `adnw.keylayout` is generated from neo-layout commit `cf36e07c`
(2026-03-13).
