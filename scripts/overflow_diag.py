#!/usr/bin/env python3
"""Diagnostic : trouver les éléments qui débordent à 375px."""
from playwright.sync_api import sync_playwright

URL = "file:///home/z/my-project/download/boutique-sed-ong.html"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    m = b.new_page(viewport={"width": 375, "height": 720})
    for route in ["#/boutique", "#/produit/p1"]:
        m.goto(URL + route); m.wait_for_timeout(350)
        offenders = m.evaluate("""() => {
            const vw = document.documentElement.clientWidth;
            const out = [];
            document.querySelectorAll('*').forEach(el => {
                if (el.closest('.car-track')) return; // ignorer le contenu défilant des carrousels
                const r = el.getBoundingClientRect();
                if (r.right > vw + 1) {
                    out.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,60), right: Math.round(r.right), w: Math.round(r.width), text: (el.textContent||'').trim().slice(0,30)});
                }
            });
            const seen = new Set(); const res = [];
            out.sort((a,b) => b.right - a.right);
            for (const o of out) { const k = o.tag + '|' + o.cls; if(!seen.has(k)) { seen.add(k); res.push(o); } }
            return res.slice(0, 14);
        }""")
        print("=== " + route + " ===")
        for o in offenders: print(o)
    b.close()
