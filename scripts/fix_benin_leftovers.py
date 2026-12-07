#!/usr/bin/env python3
"""Corrige les derniers restes togolais détectés par le grep."""
BASE = "/home/z/my-project/scripts/site_parts/"
FIX = [
    (BASE + "part3_data.html", [
        ('whatsapp: "22892439265"', 'whatsapp: "2290197123456"'),
        ("l’ensemble du Togo via nos partenaires transport", "l’ensemble du Bénin via nos partenaires transport"),
    ]),
    (BASE + "part6_pages_b.html", [
        ('(ex : +228 ...)', '(ex : +229 ...)'),
        ('placeholder="+228 90 00 00 00"', 'placeholder="+229 90 00 00 00"'),
        ('placeholder="+228 ..."', 'placeholder="+229 ..."'),
        ('Quartier Djon, département du Borgou', 'Quartier Albarika, département du Borgou'),
    ]),
]
for path, pairs in FIX:
    txt = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = txt.count(old)
        print(f"{path.split('/')[-1]}: {n}× {old[:50]}")
        txt = txt.replace(old, new)
    open(path, "w", encoding="utf-8").write(txt)
print("OK")
