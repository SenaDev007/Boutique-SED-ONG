#!/usr/bin/env python3
"""Suite : part5 (bg slides, markup slide, gmain, cat-tile, blog, bande accueil) + part6 (route, blog détail)."""
BASE = "/home/z/my-project/scripts/site_parts/"

def apply(path, pairs):
    txt = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = txt.count(old)
        assert n > 0, f"INTROUVABLE dans {path.split('/')[-1]}: {old[:80]!r}"
        txt = txt.replace(old, new)
        print(f"  {n}× {old[:60]!r}")
    open(path, "w", encoding="utf-8").write(txt)

apply(BASE + "part5_pages_a.html", [
    ('{cls:"s1", t:', '{cls:"s1", bg:IMG.hero.s1, t:'),
    ('{cls:"s2", t:', '{cls:"s2", bg:IMG.hero.s2, t:'),
    ('{cls:"s3", t:', '{cls:"s3", bg:IMG.hero.s3, t:'),
    # markup slide : couche image animée
    ('''+ slides.map((s, i) => '<div class="slide ' + s.cls + (i === 0 ? " on" : "") + '"><div class="s-txt"><h2>' ''',
     '''+ slides.map((s, i) => '<div class="slide ' + s.cls + (i === 0 ? " on" : "") + '">' + (s.bg ? '<span class="sbg" style="background-image:url(' + s.bg + ')"></span>' : "") + '<div class="s-txt"><h2>' '''),
    # galerie produit : photo principale
    ('''+ '<div class="gallery"><div class="gmain" id="gmain" style="' + grads[0] + ';color:#fff">' + ICONS[p.icon] + '<span class="zoom-hint">''',
     '''+ '<div class="gallery"><div class="gmain" id="gmain" style="' + grads[0] + ';color:#fff">' + (imgFor(p) ? '<img class="gimg" src="' + imgFor(p) + '" alt="' + esc(p.name) + '" loading="lazy" onerror="this.remove()">' : "") + ICONS[p.icon] + '<span class="zoom-hint">'''),
    # tuiles catégories : photo + icône de secours
    ('''<span class="ci">' + (ICONS[c.icon] || ICONS.accessory) + "</span><b>"''',
     '''<span class="cimg">' + (ICONS[c.icon] || ICONS.accessory) + '<img src="' + ((IMG.cat[c.slug] || [])[0] || "") + '" alt="" loading="lazy" onerror="this.remove()">' + "</span><b>"'''),
    # couverture blog (carte)
    ('''+ ICONS[b.icon] + "</div><div class=\\"bin\\">"''',
     '''+ ICONS[b.icon] + '<span class="bimg-in" style="background-image:url(' + (IMG.blog[b.id] || "") + ')"></span>' + "</div><div class=\\"bin\\">"'''),
    # accueil : bande services + teaser formations
    ('''+ promoCar + widgetsRow() + newsletterBand();''',
     '''+ promoCar + widgetsRow() + homeServicesBand() + newsletterBand();'''),
])

apply(BASE + "part6_pages_b.html", [
    ('''  else if(parts[0] === "blog" && parts[1]){ renderArticle(parts[1]); }''',
     '''  else if(parts[0] === "services"){ renderServices(); }
  else if(parts[0] === "formations"){ renderFormations(); }
  else if(parts[0] === "blog" && parts[1]){ renderArticle(parts[1]); }'''),
    ('''+ ICONS[b.icon] + "</div>"''',
     '''+ ICONS[b.icon] + '<span class="bimg-in" style="background-image:url(' + (IMG.blog[b.id] || "") + ')"></span>' + "</div>"'''),
])
print("part5 + part6 OK")
