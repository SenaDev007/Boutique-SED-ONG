#!/usr/bin/env python3
"""Trouve le sous-arbre responsable de l'overflow en masquant des blocs un par un."""
from playwright.sync_api import sync_playwright

URL = "file:///home/z/my-project/download/boutique-sed-ong.html"
HIDE = [
    "widgets (grid 3col inline)", ".grid-products[style*='repeat(3']",
    "carrousels", ".carousel",
    "newsletter", ".newsletter",
    "affine", ".affine",
    "toolbar", ".toolbar",
    "grille principale", ".shop-layout > div > .grid-products",
    "pagination", ".pagination",
    "pagetop", ".pagetop",
    "sidebar", ".sidebar",
    "side-box dans sidebar", ".side-box",
    "side-banner", ".side-banner",
]
PAIRS = [(HIDE[i], HIDE[i + 1]) for i in range(0, len(HIDE), 2)]
with sync_playwright() as pw:
    b = pw.chromium.launch()
    m = b.new_page(viewport={"width": 375, "height": 720})
    m.goto(URL + "#/boutique"); m.wait_for_timeout(400)
    base = m.evaluate("document.scrollingElement.scrollWidth - document.documentElement.clientWidth")
    print(f"overflow initial: {base}px")
    for label, sel in PAIRS:
        ov = m.evaluate("""(sel) => {
            const els = [...document.querySelectorAll(sel)];
            const prev = els.map(e => e.style.display);
            els.forEach(e => e.style.display = 'none');
            const ov = document.scrollingElement.scrollWidth - document.documentElement.clientWidth;
            els.forEach((e,i) => e.style.display = prev[i]);
            return ov;
        }""", sel)
        mark = " ← COUPABLE" if ov == 0 and base > 0 else ""
        print(f"  sans [{label}]: {ov}px{mark}")
    b.close()
