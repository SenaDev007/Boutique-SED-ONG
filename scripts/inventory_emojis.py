#!/usr/bin/env python3
"""Inventaire des emojis par fichier : caractère, occurrence, contexte."""
import glob, re, unicodedata

# blocs "emoji/symboles" — en excluant la typographie française (accents, «», —, ’, …, •)
RANGES = [(0x1F000, 0x1FFFF), (0x2600, 0x27BF), (0x2B00, 0x2BFF),
          (0x2190, 0x21FF), (0x2460, 0x24FF), (0xFE00, 0xFE0F),
          (0x1F1E6, 0x1F1FF), (0x25A0, 0x25FF), (0x2100, 0x214F)]

def is_target(ch):
    o = ord(ch)
    return any(a <= o <= b for a, b in RANGES)

files = sorted(glob.glob("/home/z/my-project/scripts/site_parts/*.html"))
for path in files:
    txt = open(path, encoding="utf-8").read()
    found = {}
    for i, ch in enumerate(txt):
        if is_target(ch):
            found.setdefault(ch, []).append(i)
    if not found:
        print(f"\n== {path.split('/')[-1]} : AUCUN emoji ==")
        continue
    print(f"\n== {path.split('/')[-1]} : {len(found)} emoji différents ==")
    for ch, idxs in sorted(found.items(), key=lambda kv: -len(kv[1])):
        try:
            name = unicodedata.name(ch)
        except ValueError:
            name = "?"
        ctx = txt[max(0, idxs[0]-32):idxs[0]+18].replace("\n", " ")
        print(f"  U+{ord(ch):05X} {ch} ×{len(idxs):<3} {name[:34]:34} | …{ctx}…")
