#!/usr/bin/env python3
"""Identifie précisément le side-box débordant et son contenu interne."""
from playwright.sync_api import sync_playwright

URL = "file:///home/z/my-project/download/boutique-sed-ong.html"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    m = b.new_page(viewport={"width": 375, "height": 720})
    m.goto(URL + "#/boutique"); m.wait_for_timeout(400)
    # 1) cacher chaque side-box individuellement
    n = m.evaluate("document.querySelectorAll('.sidebar .side-box').length")
    print("side-box dans sidebar:", n)
    for i in range(n):
        ov = m.evaluate("""(i) => {
            const el = document.querySelectorAll('.sidebar .side-box')[i];
            const prev = el.style.display;
            el.style.display = 'none';
            const ov = document.scrollingElement.scrollWidth - document.documentElement.clientWidth;
            el.style.display = prev;
            return ov;
        }""", i)
        print(f"  sans side-box #{i}: {ov}px{' ← COUPABLE' if ov == 0 else ''}")
    # 2) largeur min-content de chaque descendant des side-box
    info = m.evaluate("""() => {
        const res = [];
        document.querySelectorAll('.sidebar .side-box').forEach((box, bi) => {
            box.querySelectorAll('*').forEach(el => {
                if (el.scrollWidth > el.clientWidth + 2) {
                    res.push({box: bi, tag: el.tagName, cls: (el.className||'').toString().slice(0,40),
                              sw: el.scrollWidth, cw: el.clientWidth, txt: (el.textContent||'').trim().slice(0,40)});
                }
            });
        });
        return res.slice(0, 20);
    }""")
    for o in info: print(o)
    b.close()
