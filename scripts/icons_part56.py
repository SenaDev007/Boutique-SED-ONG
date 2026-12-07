#!/usr/bin/env python3
"""part5 (boutique/accueil/produit) et part6 (panier/caisse/compte/pro/contact/blog/pages)."""
BASE = "/home/z/my-project/scripts/site_parts/"

def apply(path, pairs, charmap):
    txt = open(path, encoding="utf-8").read()
    txt = txt.replace("\ufe0f", "")  # normalise les emojis composés
    pairs = [(o.replace("\ufe0f", ""), n.replace("\ufe0f", "")) for o, n in pairs]
    for old, new in pairs:
        n = txt.count(old)
        assert n > 0, f"INTROUVABLE dans {path.split('/')[-1]}: {old[:70]!r}"
        txt = txt.replace(old, new)
        print(f"  {n}× {old[:64]!r}")
    for ch, name in charmap.items():
        n = txt.count(ch)
        if n:
            txt = txt.replace(ch, f"<i data-icon={name}></i>")
            print(f"  {n}× {ch} → {name}")
    open(path, "w", encoding="utf-8").write(txt)

# ================= part5 =================
CHAR5 = {"🔥": "flame", "✨": "sparkles", "🛒": "cart", "🚚": "truck", "🛡": "shield",
         "💳": "card", "☎": "headset", "💼": "briefcase", "🎁": "gift", "🔍": "search",
         "📦": "package", "✈": "send", "📞": "phone", "✔": "check", "⏳": "hourglass",
         "⏱": "timer", "♻": "refresh", "❤": "heart", "🤍": "heart", "🟢": "whatsapp",
         "✅": "checkcircle", "←": "arrowleft", "→": "arrowright", "▦": "grid",
         "▤": "columns", "☰": "list", "⚡": "zap", "🏷": "tag"}
apply(BASE + "part5_pages_a.html", [
    # en-têtes de colonnes (wcol) : icônes via ICONS
    ('discounted, "🏷") + wcol("Les plus vendus ce mois", best, "🏆") + wcol("Deals de la semaine", deals, "⚡")',
     'discounted, ICONS.tag) + wcol("Les plus vendus ce mois", best, ICONS.trophy) + wcol("Deals de la semaine", deals, ICONS.zap)'),
    # carte blog : icône SVG au lieu de l'emoji
    ("+ b.emoji + \"", "+ ICONS[b.icon] + \""),
    # sidebar catégories : chevrons
    ('(on ? "▾ " : "▸ ")', '(on ? ICONS.chevdown + " " : ICONS.chevright + " ")'),
    # bouton favori de la fiche produit
    ('(wl ? "❤ Favori" : "🤍 Favoris")',
     "(wl ? '<i data-icon=heart class=wlon></i> Favori' : '<i data-icon=heart></i> Favoris')"),
    # options du formulaire d'avis sans étoiles texte
    ('<option value="5">★★★★★ Excellent</option><option value="4">★★★★ Très bien</option><option value="3">★★★ Correct</option><option value="2">★★ Passable</option><option value="1">★ Insuffisant</option>',
     '<option value="5">Excellent</option><option value="4">Très bien</option><option value="3">Correct</option><option value="2">Passable</option><option value="1">Insuffisant</option>'),
    # marquee des marques : piste dupliquée pour défilement continu
    ('<div class="marquee-brands">\' + BRANDS.map(b => \'<span class="brand-chip">\' + esc(b) + "</span>").join("") + "</div></div>"',
     '<div class="marquee-brands"><div class="marquee-track">\' + (function(){ var c = BRANDS.map(b => \'<span class="brand-chip">\' + esc(b) + "</span>").join(""); return c + c; })() + "</div></div></div>"'),
], CHAR5)

# ================= part6 =================
CHAR6 = {"📱": "smartphone", "💳": "card", "💵": "banknote", "🏦": "landmark", "📨": "send",
         "📦": "package", "🚚": "truck", "←": "arrowleft", "→": "arrowright", "💼": "briefcase",
         "📞": "phone", "🟢": "whatsapp", "📩": "send", "📍": "pin", "✉": "mail", "🕗": "clock",
         "🗺": "map", "🏫": "formation", "🏥": "pulse", "🌾": "sprout", "🏪": "store",
         "🤝": "users", "🛡": "shield", "🎓": "formation", "🛒": "cart", "🤍": "heart",
         "👋": "sparkles", "🔄": "refresh", "❌": "xcircle", "🔐": "lock", "🆕": "userplus",
         "⚙": "gear", "🚪": "logout", "📊": "chart", "🏠": "home", "💾": "save", "📄": "file",
         "📉": "chartdown", "🔧": "wrench", "✅": "checkcircle", "✈": "send"}
apply(BASE + "part6_pages_b.html", [
    # timeline & totaux : texte propre (les points de timeline indiquent déjà l'état)
    ('"Validé ✅"', '"Validé"'),
    ('"Livrée ✅"', '"Livrée"'),
    ('"Offerte ✅"', '"Offerte"'),
    # drapeau emoji du sélecteur pays
    ('Bénin 🇧🇯', 'Bénin'),
    # carte blog détaillée + bandes de page : icônes
    ('+ b.emoji + "</div>"', '+ ICONS[b.icon] + "</div>"'),
    ('+ pg.emoji + " " + esc(pg.title)', '+ ICONS[pg.icon] + " " + esc(pg.title)'),
    # route : hydration des icônes + reveal après chaque rendu
    ('else { render404(); }\n  updateCartUI();',
     'else { render404(); }\n  hydrateIcons(document.getElementById("app"));\n  initReveal();\n  updateCartUI();'),
    # amorçage : hydratation du chrome statique (topbar, drawer, footer, flottants)
    ('route();\nwindow.addEventListener("hashchange", route);',
     'route();\nhydrateIcons(document);\nwindow.addEventListener("hashchange", route);'),
], CHAR6)
print("part5 + part6 OK")
