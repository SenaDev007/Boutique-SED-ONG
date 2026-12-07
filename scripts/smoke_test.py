#!/usr/bin/env python3
"""Smoke test du site Boutique SED ONG : routes, erreurs console, overflow mobile, captures."""
import os, sys, json
from playwright.sync_api import sync_playwright

SRC = "/home/z/my-project/download/boutique-sed-ong.html"
OUT = "/tmp/render"
os.makedirs(OUT, exist_ok=True)
URL = "file://" + SRC

routes = [
    ("#/boutique", "boutique"),
    ("#/categorie/imprimantes?sous=ecotank", "cat-ecotank"),
    ("#/produit/p1", "produit"),
    ("#/panier", "panier"),
    ("#/commande", "commande"),
    ("#/suivi", "suivi"),
    ("#/compte", "compte"),
    ("#/espace-pro", "pro"),
    ("#/contact", "contact"),
    ("#/a-propos", "apropos"),
    ("#/blog", "blog"),
    ("#/blog/b1", "article"),
    ("#/page/faq", "faq"),
    ("#/favoris", "favoris"),
    ("#/inexistant", "404"),
]

errors = {}
def check(page, sel, label, r):
    n = page.locator(sel).count()
    status = "OK" if n > 0 else "!!"
    print(f"  [{status}] {r}: {label} → {n}")
    return n > 0

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    pg = browser.new_page(viewport={"width": 1280, "height": 900})
    console_err = []
    pg.on("console", lambda m: console_err.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: console_err.append(str(e)))

    pg.goto(URL)
    pg.wait_for_timeout(600)
    ok = True
    ok &= check(pg, ".slide.on", "hero slide actif", "#/")
    ok &= check(pg, ".pcard", "cartes produits accueil", "#/")
    ok &= check(pg, ".cat-tile", "tuiles catégories", "#/")
    ok &= check(pg, "#navIn .nav-item", "mega menu items", "#/")
    ok &= check(pg, ".f-grid", "footer", "#/")
    pg.screenshot(path=f"{OUT}/home-desktop.png", full_page=False)

    for r, name in routes:
        console_err.clear()
        pg.goto(URL + r)
        pg.wait_for_timeout(350)
        if console_err:
            ok = False
            errors[r] = console_err[:3]
            print(f"  ❌ {r}: console errors: {console_err[:3]}")
        else:
            print(f"  ✅ {r}: aucune erreur console")

    # interactions clés
    pg.goto(URL + "#/")
    pg.wait_for_timeout(300)
    pg.evaluate("addToCart('p1', 2); addToCart('p26', 1)")
    cnt = pg.locator("#cartCount").inner_text()
    tot = pg.locator("#cartTotal").inner_text()
    print(f"  panier après ajout: count={cnt} total={tot}")
    ok &= (cnt == "3")
    pg.goto(URL + "#/panier"); pg.wait_for_timeout(300)
    ok &= check(pg, ".cart-table", "tableau panier", "#/panier")
    pg.fill("#couponIn", "SED10"); pg.click("text=Appliquer"); pg.wait_for_timeout(250)
    ok &= check(pg, ".totals", "totaux avec coupon", "#/panier coupon")
    pg.goto(URL + "#/commande"); pg.wait_for_timeout(300)
    ok &= check(pg, "#coForm", "formulaire caisse", "#/commande")
    # checkout complet → confirmation
    pg.fill("#coFirst", "Komlan"); pg.fill("#coLast", "ADJOVI"); pg.fill("#coPhone", "+228 90 11 22 33")
    pg.fill("#coEmail", "komlan@test.bj"); pg.fill("#coCity", "Parakou"); pg.fill("#coAddr", "Quartier Albarika, près du marché")
    pg.check("#coCgv"); pg.click("text=Valider la commande"); pg.wait_for_timeout(400)
    ok &= "commande-recue" in pg.url or "commande-recue" in pg.evaluate("location.hash")
    print(f"  après validation: {pg.evaluate('location.hash')}")
    ok &= check(pg, ".status-chip", "statut commande", "confirmation")
    pg.goto(URL + "#/suivi?num=SED-2026-0001&email=komlan@test.bj"); pg.wait_for_timeout(350)
    ok &= check(pg, ".timeline", "timeline suivi", "#/suivi")
    pg.goto(URL + "#/compte"); pg.wait_for_timeout(300)
    pg.fill("#rgFirst", "Komlan"); pg.fill("#rgLast", "ADJOVI"); pg.fill("#rgEmail", "komlan@test.bj"); pg.fill("#rgPass", "demo1")
    pg.click("#regForm button"); pg.wait_for_timeout(300)
    ok &= check(pg, ".acc-menu", "menu compte connecté", "#/compte")
    pg.goto(URL + "#/compte?tab=commandes"); pg.wait_for_timeout(300)
    ok &= check(pg, ".cart-table", "table commandes client", "#/compte commandes")
    pg.evaluate("toggleWish('p3')"); pg.evaluate("toggleWish('p62')")
    pg.goto(URL + "#/favoris"); pg.wait_for_timeout(300)
    ok &= check(pg, ".pcard", "cartes favoris", "#/favoris")
    pg.goto(URL + "#/produit/p1"); pg.wait_for_timeout(300)
    pg.evaluate("qtyStep(1)"); pg.evaluate("addToCart('p1', +document.getElementById('qtyIn').value||1)")
    pg.click(".tab-head button:nth-child(2)"); pg.wait_for_timeout(150)
    ok &= check(pg, "#t-avis", "onglet avis", "produit tabs")
    # recherche
    pg.goto(URL + "#/"); pg.wait_for_timeout(250)
    pg.fill("#searchInput", "ecotank"); pg.wait_for_timeout(250)
    ok &= check(pg, "#suggestBox a", "suggestions recherche", "search")

    # ===== MOBILE 375px =====
    m = browser.new_page(viewport={"width": 375, "height": 720})
    m.on("pageerror", lambda e: console_err.append(str(e)))
    m.goto(URL); m.wait_for_timeout(500)
    overflow = m.evaluate("document.scrollingElement.scrollWidth - document.documentElement.clientWidth")
    print(f"  overflow horizontal mobile accueil: {overflow}px")
    ok &= overflow <= 2
    for r in ["#/boutique", "#/produit/p1", "#/panier", "#/compte", "#/contact"]:
        m.goto(URL + r); m.wait_for_timeout(300)
        ov = m.evaluate("document.scrollingElement.scrollWidth - document.documentElement.clientWidth")
        print(f"  overflow mobile {r}: {ov}px")
        ok &= ov <= 2
    m.goto(URL); m.wait_for_timeout(300)
    m.click("#burgerBtn"); m.wait_for_timeout(250)
    ok &= check(m, "#drawer.open", "drawer mobile ouvert", "mobile menu")
    m.screenshot(path=f"{OUT}/home-mobile.png")
    m.screenshot(path=f"{OUT}/home-mobile-full.png", full_page=True)
    m.goto(URL + "#/boutique"); m.wait_for_timeout(300)
    m.screenshot(path=f"{OUT}/boutique-mobile.png")
    pg.goto(URL + "#/boutique"); pg.wait_for_timeout(300)
    pg.screenshot(path=f"{OUT}/boutique-desktop.png")
    pg.goto(URL + "#/produit/p1"); pg.wait_for_timeout(300)
    pg.screenshot(path=f"{OUT}/produit-desktop.png")
    browser.close()

print("\nConsole errors totales:", console_err[-5:] if console_err else "aucune")
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
