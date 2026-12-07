#!/usr/bin/env python3
"""Correctif overflow : minmax(0,1fr) partout + min-width:0 sur les enfants de grille."""
P1 = "/home/z/my-project/scripts/site_parts/part1_head.html"
P5 = "/home/z/my-project/scripts/site_parts/part5_pages_a.html"

REPL = [
    # grilles à pistes fixes numériques
    ("repeat(4,1fr)", "repeat(4,minmax(0,1fr))"),
    ("repeat(3,1fr)", "repeat(3,minmax(0,1fr))"),
    ("repeat(5,1fr)", "repeat(5,minmax(0,1fr))"),
    ("repeat(2,1fr)", "repeat(2,minmax(0,1fr))"),
    (":250px 1fr;", ":250px minmax(0,1fr);"),
    (":220px 1fr;", ":220px minmax(0,1fr);"),
    (":240px 1fr;", ":240px minmax(0,1fr);"),
    (":1fr 340px;", ":minmax(0,1fr) 340px;"),
    (":1fr 360px;", ":minmax(0,1fr) 360px;"),
    ("columns:1fr 1fr;", "columns:minmax(0,1fr) minmax(0,1fr);"),
    ("columns:1fr 1fr 1fr;", "columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1fr);"),
    ("columns:1.3fr 1fr 1fr 1.2fr;", "columns:minmax(0,1.3fr) minmax(0,1fr) minmax(0,1fr) minmax(0,1.2fr);"),
    ("columns:1fr}", "columns:minmax(0,1fr)}"),
    ("columns:1fr 1fr 1fr}", "columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1fr)}"),
]

h1 = open(P1, encoding="utf-8").read()
total = 0
for a, b in REPL:
    n = h1.count(a)
    if n:
        h1 = h1.replace(a, b)
        total += n
    print(f"  part1 {a!r}: {n} occurrence(s)")
# garde-fous min-width:0 sur les enfants de grilles de mise en page
guard = ".shop-layout>*,.prod-layout>*,.prod-main>*,.checkout-layout>*,.cart-coll>*,.acc-layout>*,.auth-grid>*{min-width:0}\n.side-box,.panel,.totals{min-width:0}\n/* ============ RESPONSIVE ============ */"
if "min-width:0}\n.side-box,.panel" not in h1:
    h1 = h1.replace("/* ============ RESPONSIVE ============ */", guard)
open(P1, "w", encoding="utf-8").write(h1)
print(f"part1: {total} remplacements + garde-fous")

h5 = open(P5, encoding="utf-8").read()
n5 = h5.count("grid-template-columns:repeat(3,1fr)")
h5 = h5.replace("grid-template-columns:repeat(3,1fr)", "grid-template-columns:repeat(3,minmax(0,1fr))")
open(P5, "w", encoding="utf-8").write(h5)
print(f"part5 (widgetsRow inline): {n5} remplacement(s)")
