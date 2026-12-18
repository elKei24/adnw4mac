#!/usr/bin/env python3
"""Generate adnw.keylayout from the upstream Neo 2 macOS keylayout.

ADNW ("Aus der Neo-Welt") only rearranges the letter keys of Neo 2; layers 3
to 6 (symbols, navigation, Greek, mathematics) stay exactly where Neo has
them.  This script therefore takes the official Neo 2 keylayout from
https://git.neo-layout.org/neo/neo-layout (file
mac_osx/neo-layouts.bundle/Contents/Resources/Deutsch (Neo 2).keylayout)
and moves every letter key, including all its dead-key and compose
behaviour, to its ADNW position.  Data that belongs to the physical key
rather than to the letter (the layer-4/6 dead-key workaround and the
"Bugfixes" layer-3 fallback) stays on the physical key.

Usage:
    ./generate.py "Deutsch (Neo 2).keylayout" > adnw.keylayout

The file is edited textually so that the output stays diff-friendly and
keeps Ukelele's formatting; it is not re-serialised through an XML library.
"""
import re
import sys

# Physical macOS key codes of the three letter rows (ISO layout).
ROW_CODES = [
    [12, 13, 14, 15, 17, 16, 32, 34, 31, 35, 33],  # upper letter row
    [0, 1, 2, 3, 5, 4, 38, 40, 37, 41, 39],         # home row
    [6, 7, 8, 9, 11, 45, 46, 43, 47, 44],           # lower letter row
]
NEO = [
    "x v l c w k h g f q ß",
    "u i a e o s n r t d y",
    "ü ö ä p z b m , . j",
]
ADNW = [
    "k u ü . ä v g c l j f",
    "h i e a o d t r n s ß",
    "x y ö , q b p w m z",
]

# Modifier-map indices whose content follows the letters.  Layer 3
# (indices 4, 6), layer 5/6 (index 5) and the control layer (8, 9) are
# positional in Neo for macOS and stay untouched.
LETTER_INDICES = {0, 1, 2, 3, 7}

# Dead-key states whose output belongs to the physical key, not the letter.
POSITIONAL_STATES = {"Ebene 4 und 6", "Bugfixes"}

NAME = "Deutsch (ADNW)"
LAYOUT_ID = "-26901"

KEY_RE = re.compile(r'^(\s*)<key code="(\d+)"(.*)/>\s*$')
WHEN_STATE_RE = re.compile(r'<when state="([^"]*)"')


def letter_permutation():
    """Return {adnw_code: neo_code} for every letter key whose content moves."""
    neo_code_of = {}
    for codes, row in zip(ROW_CODES, NEO):
        for code, letter in zip(codes, row.split()):
            neo_code_of[letter] = code
    perm = {}
    for codes, row in zip(ROW_CODES, ADNW):
        for code, letter in zip(codes, row.split()):
            perm[code] = neo_code_of.pop(letter)
    if neo_code_of:
        sys.exit(f"letters missing from ADNW: {sorted(neo_code_of)}")
    return {c: s for c, s in perm.items() if c != s}


def split_keymaps(text):
    """Yield (index, start, end) of every <keyMap index="..."> block."""
    for m in re.finditer(r'<keyMap index="(\d+)">\n(.*?)[ \t]*</keyMap>', text, re.S):
        yield int(m.group(1)), m.start(2), m.end(2)


def parse_keys(block):
    keys = {}
    for line in block.splitlines():
        m = KEY_RE.match(line)
        if not m:
            sys.exit(f"unexpected line inside keyMap: {line!r}")
        keys[int(m.group(2))] = line
    return keys


def action_of(line):
    m = re.search(r' action="([^"]*)"', line)
    return m.group(1) if m else None


def positional_whens(actions, action_id):
    if action_id is None or action_id not in actions:
        return []
    return [l for l in actions[action_id]
            if (m := WHEN_STATE_RE.search(l)) and m.group(1) in POSITIONAL_STATES]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    text = open(sys.argv[1], encoding="utf-8").read()
    perm = letter_permutation()

    # Index all <action> blocks: id -> list of body lines.
    actions = {}
    action_spans = {}
    for m in re.finditer(r'^(\s*)<action id="([^"]*)">\n(.*?)^\1</action>', text, re.S | re.M):
        actions[m.group(2)] = m.group(3).splitlines()
        action_spans[m.group(2)] = (m.start(3), m.end(3))

    # Rewrite the key maps and collect positional data for moved actions.
    required = {}  # action id -> list of positional <when> lines it must carry
    new_text = []
    pos = 0
    for index, start, end in split_keymaps(text):
        new_text.append(text[pos:start])
        pos = end
        block = text[start:end]
        if index not in LETTER_INDICES:
            new_text.append(block)
            continue
        keys = parse_keys(block)
        new_keys = dict(keys)
        for dst, src in perm.items():
            if src not in keys or dst not in keys:
                sys.exit(f"keyMap {index}: codes {src}/{dst} not both defined")
            line = keys[src]
            new_keys[dst] = KEY_RE.sub(lambda m: f'{m.group(1)}<key code="{dst}"{m.group(3)}/>', line)
            moved = action_of(line)
            if moved is not None:
                want = positional_whens(actions, action_of(keys[dst]))
                if moved in required and required[moved] != want:
                    sys.exit(f"action {moved!r} is shared by keys that need different positional data")
                required[moved] = want
        new_text.append("\n".join(new_keys[c] for c in sorted(new_keys)) + "\n")
    new_text.append(text[pos:])
    text = "".join(new_text)

    # Patch the moved actions: drop the positional <when>s they brought along
    # and insert the ones that belong to their new physical key.
    def state_key(line):
        m = WHEN_STATE_RE.search(line)
        return m.group(1) if m else "\uffff"

    for action_id, want in required.items():
        body = actions[action_id]
        kept = [l for l in body if state_key(l) not in POSITIONAL_STATES]
        indent = re.match(r"\s*", kept[0]).group(0) if kept else "            "
        for new in want:
            new = indent + new.strip()
            state = state_key(new)
            # Ukelele keeps <when> elements sorted by state, "none" first.
            i = len(kept)
            for j, l in enumerate(kept):
                s = state_key(l)
                if s != "none" and not l.lstrip().startswith("<!--") and s > state:
                    i = j
                    break
            kept.insert(i, new)
        old = "\n".join(body) + "\n"
        new_body = "\n".join(kept) + "\n"
        marker = f'<action id="{action_id}">\n'
        at = text.index(marker) + len(marker)
        assert text.startswith(old, at), action_id
        text = text[:at] + new_body + text[at + len(old):]

    # Header: name, id and a provenance note.
    text, n = re.subn(r'(<keyboard group="\d+" id=")-?\d+(" name=")[^"]*(")',
                      rf'\g<1>{LAYOUT_ID}\g<2>{NAME}\g<3>', text, count=1)
    assert n == 1
    text = re.sub(r'(<!--Last edited by Ukelele[^\n]*-->\n)',
                  r'\1<!--Generated by generate.py from the Neo 2 keylayout of neo-layout.org; do not edit by hand-->\n',
                  text, count=1)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
