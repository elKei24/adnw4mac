# adnw4mac

[AdNW](http://adnw.de) („Aus der Neo-Welt“) keyboard layout for macOS, derived from the
official [Neo 2 layout for macOS](https://neo-layout.org/Einrichtung/macOS/).

```
k u ü . ä   v g c l j f ´
h i e a o   d t r n s ß
x y ö , q   b p w m z
```

Layers 1 and 2 (and the ⌘ shortcut layer) follow AdNW. Layers 3–6 (symbols,
navigation/keypad, Greek, mathematics) are taken over from Neo 2 unchanged, as
on the other AdNW drivers. All dead keys and compose sequences work on the
AdNW letter positions.

## Installation

1. Copy `adnw.keylayout` to `~/Library/Keyboard Layouts/` (or
   `/Library/Keyboard Layouts/` for all users).
2. Log out and in again, then add „Deutsch (ADNW)“ under
   *System Settings → Keyboard → Input Sources*.
3. For Mod3/Mod4 (layers 3–6) install [Karabiner-Elements](https://karabiner-elements.pqrs.org/)
   and enable the Neo 2 complex modifications, exactly as described in the
   [Neo macOS instructions](https://neo-layout.org/Einrichtung/macOS/). Those
   rules work on physical key positions and need no change for AdNW.

## Regenerating the layout

`adnw.keylayout` is not edited by hand. It is produced by `generate.py` from
the upstream Neo 2 keylayout, so upstream fixes can be picked up by re-running
the script:

```sh
git clone --depth 1 https://git.neo-layout.org/neo/neo-layout.git
./generate.py "neo-layout/mac_osx/neo-layouts.bundle/Contents/Resources/Deutsch (Neo 2).keylayout" > adnw.keylayout
```

The script moves every letter key of Neo 2, together with its dead-key and
compose data, to its AdNW position, while data tied to the physical key (the
layer-4/6 dead-key workaround and the „Bugfixes“ layer-3 fallback) stays put.
It aborts if the upstream file changes in a way it cannot handle.

Current `adnw.keylayout` is generated from neo-layout commit `cf36e07c`
(2026-03-13).
