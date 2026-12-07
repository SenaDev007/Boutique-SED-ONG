#!/usr/bin/env python3
"""Pages services/formations + dropdowns + intégration images (part4, part5, part6)."""
BASE = "/home/z/my-project/scripts/site_parts/"

def apply(path, pairs):
    txt = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = txt.count(old)
        assert n > 0, f"INTROUVABLE dans {path.split('/')[-1]}: {old[:80]!r}"
        txt = txt.replace(old, new)
        print(f"  {n}× {old[:60]!r}")
    open(path, "w", encoding="utf-8").write(txt)

# ================= part4 : vignettes images + dropdowns + liens =================
NEWJS = """
/* ================= SERVICES & INGÉNIERIES ================= */
function bookingModal(kind, titre, extra){
  openModal('<h3 style="margin:0 0 4px;font-size:18px">' + esc(titre) + '</h3><p class="small muted">Réponse garantie sous 24 h ouvrées — Parakou et Borgou.</p>'
    + '<form id="bkForm" style="display:flex;flex-direction:column;gap:10px;margin-top:12px">'
    + '<label class="small"><b>Nom complet</b><input id="bkNom" required style="width:100%;margin-top:4px;padding:10px;border:1px solid var(--border);border-radius:10px;font:inherit;background:var(--bg)"></label>'
    + '<label class="small"><b>Téléphone / WhatsApp</b><input id="bkTel" type="tel" required placeholder="+229 01 ..." style="width:100%;margin-top:4px;padding:10px;border:1px solid var(--border);border-radius:10px;font:inherit;background:var(--bg)"></label>'
    + (extra || "")
    + '<label class="small"><b>Décrire le besoin</b><textarea id="bkTxt" rows="3" required style="width:100%;margin-top:4px;padding:10px;border:1px solid var(--border);border-radius:10px;font:inherit;background:var(--bg);resize:vertical"></textarea></label>'
    + '<button class="btn btn-primary" type="submit">Envoyer la demande</button></form>');
  document.getElementById("bkForm").addEventListener("submit", e => {
    e.preventDefault(); closeModal();
    toast('<i data-icon=checkcircle></i> Demande enregistrée ! ' + (kind === "svc" ? "Un technicien" : "L'équipe formations") + ' SED vous rappelle sous 24 h.');
  });
}
function svcBook(id){
  const s = SERVICES.find(x => x.id === id); if(!s) return;
  bookingModal("svc", s.titre, '<label class="small"><b>Quartier / localisation</b><input id="bkLieu" required placeholder="Ex : Banikanni, derrière le marché" style="width:100%;margin-top:4px;padding:10px;border:1px solid var(--border);border-radius:10px;font:inherit;background:var(--bg)"></label>');
}
function fmBook(id){
  const f = FORMATIONS.find(x => x.id === id); if(!f) return;
  const ses = FORMATIONS.map(x => '<option value="' + x.id + '"' + (x.id === id ? " selected" : "") + ">" + esc(x.titre) + " — " + esc(x.next) + "</option>").join("");
  bookingModal("fm", "Inscription : " + f.titre, '<label class="small"><b>Session souhaitée</b><select id="bkSes" style="width:100%;margin-top:4px;padding:10px;border:1px solid var(--border);border-radius:10px;font:inherit;background:var(--bg)">' + ses + "</select></label>");
}
function renderServices(){
  clearInterval(flashTimer); clearInterval(slideTimer);
  const band = '<div class="imgband" style="background-image:linear-gradient(100deg,rgba(10,22,44,.88) 30%,rgba(10,22,44,.5)),url(' + IMG.svc[2] + ')">'
    + '<span class="chip g">Techniciens certifiés — Parakou</span><h2>Vos équipements installés, maintenus et sécurisés</h2>'
    + '<p style="max-width:560px;opacity:.92">De la prise en main à l\\'infrastructure complète : nos équipes interviennent sur site pour les écoles, ONG, PME et administrations du Borgou.</p>'
    + '<div style="display:flex;gap:10px;margin-top:16px;flex-wrap:wrap"><a class="btn btn-primary" href="#/espace-pro">Demander un devis ' + ICONS.arrowright + '</a>'
    + '<a class="btn btn-ghost" href="tel:' + CONFIG.phone.replace(/\\s/g, "") + '">' + ICONS.phone + " " + esc(CONFIG.phone) + '</a></div></div>';
  const cards = SERVICES.map((s, i) => '<div class="svcard"><div class="svimg" style="background-image:url(' + IMG.svc[i % IMG.svc.length] + ')"></div>'
    + '<div class="svb"><div class="svtitle">' + ICONS[s.ic] + "<b>" + esc(s.titre) + "</b></div>"
    + '<p class="small muted">' + esc(s.d) + "</p>"
    + '<div class="svpts">' + s.pts.map(pt => ICONS.check + "<span>" + esc(pt) + "</span>").join("") + "</div>"
    + '<div class="svchips"><span class="chip">' + esc(s.prix) + '</span><span class="chip g">' + esc(s.delai) + "</span></div>"
    + '<div class="svbtns"><button class="btn btn-sm btn-primary" onclick="svcBook(\\'' + s.id + '\\')">Réserver</button>'
    + '<a class="btn btn-sm btn-ghost" href="#/espace-pro">Devis</a></div></div></div>').join("");
  const steps = [["phone", "Vous appelez ou écrivez", "Diagnostic initial sans frais"], ["file", "Devis clair et fixe", "Vous validez avant toute intervention"], ["wrench", "Intervention sur site", "Nos techniciens viennent avec le matériel requis"], ["checkcircle", "Garantie & suivi", "Chaque intervention est garantie et documentée"]]
    .map((st, i) => '<div class="step"><span class="n">' + (i + 1) + "</span>" + ICONS[st[0]] + "<b>" + st[1] + '</b><span class="small muted">' + st[2] + "</span></div>").join("");
  const h = pageband("Services & Ingénieries", crumbHtml([{t: "Accueil", href: "#/"}, {t: "Services", href: ""}]))
    + '<div class="container">' + band
    + '<h2 class="section-title">Nos interventions</h2><div class="svc-grid">' + cards + "</div>"
    + '<h2 class="section-title" style="margin-top:34px">Comment ça se passe</h2><div class="steps">' + steps + "</div>"
    + '<div class="panel" style="margin-top:30px;display:flex;gap:16px;align-items:center;flex-wrap:wrap"><div style="flex:1;min-width:220px"><h3 style="margin:0 0 6px">Un besoin spécifique ? Parlons-en.</h3><p class="small muted">Audit gratuit pour les écoles, ONG et PME du Borgou — engagement sans surprise, paiement après service.</p></div>'
    + '<a class="btn btn-primary" href="#/contact">Nous contacter</a><a class="btn btn-green" href="https://wa.me/' + CONFIG.whatsapp + '" target="_blank" rel="noopener">' + ICONS.whatsapp + " WhatsApp</a></div></div>";
  document.getElementById("app").innerHTML = h;
}
function renderFormations(){
  clearInterval(flashTimer); clearInterval(slideTimer);
  const band = '<div class="imgband" style="background-image:linear-gradient(100deg,rgba(8,24,20,.9) 30%,rgba(8,24,20,.5)),url(' + IMG.formations[0] + ')">'
    + '<span class="chip g">Effectifs réduits — attestation délivrée</span><h2>Formez-vous avec les techniciens SED</h2>'
    + '<p style="max-width:560px;opacity:.92">Bureautique, gestion, maintenance, réseaux ou infographie : des parcours courts et pratiques, pensés pour les étudiants, professionnels et jeunes du Borgou.</p>'
    + '<div style="display:flex;gap:10px;margin-top:16px;flex-wrap:wrap"><button class="btn btn-primary" onclick="document.getElementById(\\'fm-planning\\').scrollIntoView({behavior:\\'smooth\\'})">Voir le planning</button>'
    + '<a class="btn btn-ghost" href="#/contact">Nous écrire</a></div></div>';
  const cards = FORMATIONS.map((f, i) => '<div class="fmcard"><div class="fmimg" style="background-image:url(' + IMG.formations[i % IMG.formations.length] + ')"></div>'
    + '<div class="svb"><div class="svtitle">' + ICONS.formation + "<b>" + esc(f.titre) + "</b></div>"
    + '<div class="svchips"><span class="chip">' + esc(f.niveau) + '</span><span class="chip">' + esc(f.duree) + '</span><span class="chip g">' + esc(f.tarif) + "</span></div>"
    + '<p class="small muted">' + esc(f.d) + "</p>"
    + '<div class="svpts">' + f.prog.map(pt => ICONS.check + "<span>" + esc(pt) + "</span>").join("") + "</div>"
    + '<div class="svbtns"><button class="btn btn-sm btn-primary" onclick="fmBook(\\'' + f.id + '\\')">S\\'inscrire</button><span class="small muted" style="align-self:center">Session : ' + esc(f.next) + "</span></div></div></div>").join("");
  const rows = FORMATIONS.map(f => "<tr><td><b>" + esc(f.titre) + "</b><br><span class='small muted'>" + esc(f.niveau) + "</span></td><td>" + esc(f.next) + "</td><td>Centre SED ONG, Parakou</td><td><span class='chip g'>12 places</span></td></tr>").join("");
  const h = pageband("Formations SED ONG", crumbHtml([{t: "Accueil", href: "#/"}, {t: "Formations", href: ""}]))
    + '<div class="container">' + band
    + '<h2 class="section-title">Nos parcours de formation</h2><div class="fm-grid">' + cards + "</div>"
    + '<h2 class="section-title" id="fm-planning" style="margin-top:34px">Prochaines sessions</h2><div class="table-wrap"><table class="cart-table"><thead><tr><th>Formation</th><th>Début</th><th>Lieu</th><th>Places</th></tr></thead><tbody>' + rows + "</tbody></table></div>"
    + '<div class="panel" style="margin-top:30px;display:flex;gap:16px;align-items:center;flex-wrap:wrap"><div style="flex:1;min-width:220px"><h3 style="margin:0 0 6px">Formations pour écoles, ONG et entreprises</h3><p class="small muted">Sessions dédiées sur mesure, sur votre site ou dans notre centre de Parakou : programme, effectif et horaires adaptés à votre équipe.</p></div>'
    + '<a class="btn btn-primary" href="#/espace-pro">Demander une session dédiée</a></div></div>';
  document.getElementById("app").innerHTML = h;
}
function homeServicesBand(){
  const pick = [SERVICES[0], SERVICES[2], SERVICES[3]];
  return '<div class="container" style="margin-top:36px"><div class="home-svc">'
    + '<div><h2 class="section-title">Services & ingénieries</h2>'
    + '<p class="muted" style="max-width:520px">Installation, maintenance, réseaux et sécurité : nos techniciens interviennent à Parakou et dans tout le Borgou, avec devis clair et garantie.</p>'
    + pick.map(s => '<a class="hsvc" href="#/services"><span class="hsvc-ic">' + ICONS[s.ic] + '</span><span style="flex:1;min-width:0"><b>' + esc(s.titre) + '</b><br><span class="small muted">' + esc(s.prix) + '</span></span>' + ICONS.arrowright + '</a>').join("")
    + '<a class="btn btn-ghost" style="margin-top:14px" href="#/services">Tous les services ' + ICONS.arrowright + '</a></div>'
    + '<a class="fm-teaser" href="#/formations" style="background-image:linear-gradient(160deg,rgba(8,20,38,.82),rgba(8,20,38,.38)),url(' + IMG.formations[0] + ')">'
    + '<span class="fchip">Prochaine session : ' + esc(FORMATIONS[0].next) + '</span>'
    + '<h3>Formations SED ONG</h3><p>Bureautique, Excel, maintenance, réseaux, infographie — effectifs réduits, attestation délivrée.</p>'
    + '<span class="btn btn-primary">Voir le programme ' + ICONS.arrowright + '</span></a></div></div>';
}"""

apply(BASE + "part4_core.html", [
    # vignettes produits avec photo (art dégradé + icône en secours)
    ("const thumbHtml = (p, cls) => '<div class=\"' + (cls || \"thumb\") + '\" style=\"' + gradOf(p.cat) + ';color:#fff\">' + (ICONS[p.icon] || ICONS.accessory) + \"</div>\";",
     "const imgFor = p => { const pool = (IMG.cat && IMG.cat[p.cat]) || []; return pool.length ? pool[(p.id.charCodeAt(p.id.length - 1) + p.id.length * 7) % pool.length] : \"\"; };\n"
     "const thumbHtml = (p, cls) => '<div class=\"' + (cls || \"thumb\") + '\" style=\"' + gradOf(p.cat) + ';color:#fff\">' + (imgFor(p) ? '<img class=\"timg\" src=\"' + imgFor(p) + '\" alt=\"' + esc(p.name) + '\" loading=\"lazy\" onerror=\"this.remove()\">' : \"\") + (ICONS[p.icon] || ICONS.accessory) + \"</div>\";"),
    ("const thumbMini = (p, size) => '<span class=\"thumb-mini\" style=\"' + gradOf(p.cat) + ';color:#fff;width:' + (size||52) + 'px;height:' + (size||52) + 'px;display:inline-grid;place-items:center\">' + (ICONS[p.icon] || ICONS.accessory) + \"</span>\";",
     "const thumbMini = (p, size) => '<span class=\"thumb-mini\" style=\"position:relative;overflow:hidden;' + gradOf(p.cat) + ';color:#fff;width:' + (size||52) + 'px;height:' + (size||52) + 'px;display:inline-grid;place-items:center\">' + (imgFor(p) ? '<img class=\"timg\" src=\"' + imgFor(p) + '\" alt=\"\" loading=\"lazy\" onerror=\"this.remove()\">' : \"\") + (ICONS[p.icon] || ICONS.accessory) + \"</span>\";"),
    # dropdown Services + Informations dans la barre de catégories
    ("ICONS.news + \" Blog</a></div>\";",
     'ICONS.news + " Blog</a></div>";\n'
     '  h += \'<div class="nav-item"><a class="nav-link" href="#/services">\' + ICONS.wrench + " Services" + ICONS.chevdown + \'</a>\';\n'
     '  h += \'<div class="mega"><div class="mhead">Services & accompagnement</div>\';\n'
     '  h += \'<a href="#/services">Atelier & services</a><a href="#/formations">Formations</a><a href="#/espace-pro">Devis entreprise</a><a href="#/suivi">Suivi de commande</a>\';\n'
     '  h += \'<div class="mega-promo">\' + ICONS.bulb + " <b>Intervention à Parakou</b> Devis gratuit au " + esc(CONFIG.phone) + ".</div></div></div>\";\n'
     '  h += \'<div class="nav-item"><a class="nav-link" href="#/page/faq">\' + ICONS.info + " Informations" + ICONS.chevdown + \'</a>\';\n'
     '  h += \'<div class="mega"><div class="mhead">Aide & informations</div>\';\n'
     '  h += \'<a href="#/page/faq">FAQ</a><a href="#/page/livraison">Livraison & retours</a><a href="#/page/cgv">CGV</a><a href="#/page/confidentialite">Confidentialité</a><a href="#/contact">Contact & localisation</a></div></div>\';'),
    # footer : colonne Plus d'accès enrichie
    ("'<li><a href=\"#/espace-pro\">Espace Professionnel</a></li><li><a href=\"#/blog\">Blog / Actualités</a></li>'",
     "'<li><a href=\"#/espace-pro\">Espace Professionnel</a></li><li><a href=\"#/services\">Services & Atelier</a></li><li><a href=\"#/formations\">Formations</a></li><li><a href=\"#/blog\">Blog / Actualités</a></li><li><a href=\"#/a-propos\">À propos de SED ONG</a></li>'"),
    # drawer : entrées services & formations
    ("h += '<a class=\"dlink\" href=\"#/espace-pro\">' + ICONS.briefcase + \" Espace Pro</a>\";",
     "h += '<a class=\"dlink\" href=\"#/espace-pro\">' + ICONS.briefcase + \" Espace Pro</a>\";\n"
     "  h += '<a class=\"dlink\" href=\"#/services\">' + ICONS.wrench + \" Services & Atelier</a>\";\n"
     "  h += '<a class=\"dlink\" href=\"#/formations\">' + ICONS.formation + \" Formations</a>\";"),
    # bloc JS des pages (inséré avant la fermeture du script du noyau)
    ("const linkProd = p => '<a href=\"#/produit/' + p.slug + '\">' + esc(p.name) + \"</a>\";",
     "const linkProd = p => '<a href=\"#/produit/' + p.slug + '\">' + esc(p.name) + \"</a>\";" + NEWJS),
])

apply(BASE + "part5_pages_a.html", [
    # hero : images de fond + couche animée
    ('{cls:"s1", t:', '{cls:"s1", bg:IMG.hero.s1, t:'),
    ('{cls:"s2", t:', '{cls:"s2", bg:IMG.hero.s2, t:'),
    ('{cls:"s3", t:', '{cls:"s3", bg:IMG.hero.s3, t:'),
    ('+ \'<div class="slide \' + s.cls + (i === 0 ? " on" : "") + \'"><div class="s-txt"><h2>\'',
     '+ \'<div class="slide \' + s.cls + (i === 0 ? " on" : "") + \'">\' + (s.bg ? \'<span class="sbg" style="background-image:url(\' + s.bg + \')"></span>\' : "") + \'<div class="s-txt"><h2>\''),
    # galerie produit : photo principale
    ("'\">' + ICONS[p.icon] + '<span class=\"zoom-hint\"><i data-icon=search></i> survolez pour zoomer</span></div>'",
     "'\">' + (imgFor(p) ? '<img class=\"gimg\" src=\"' + imgFor(p) + '\" alt=\"' + esc(p.name) + '\" loading=\"lazy\" onerror=\"this.remove()\">' : \"\") + ICONS[p.icon] + '<span class=\"zoom-hint\"><i data-icon=search></i> survolez pour zoomer</span></div>'"),
    # tuiles catégories : photo au lieu de l'icône seule
    ("'<span class=\"ci\">' + (ICONS[c.icon] || ICONS.accessory) + \"</span>\"",
     "'<span class=\"cimg\">' + (ICONS[c.icon] || ICONS.accessory) + '<img src=\"' + ((IMG.cat[c.slug] || [])[0] || \"\") + '\" alt=\"\" loading=\"lazy\" onerror=\"this.remove()\">' + \"</span>\""),
    # couverture blog (carte)
    ("+ ICONS[b.icon] + \"</div><div class=\\\"bin\\\">\"",
     "+ ICONS[b.icon] + '<span class=\"bimg-in\" style=\"background-image:url(' + (IMG.blog[b.id] || \"\") + ')\"></span>' + \"</div><div class=\\\"bin\\\">\""),
    # accueil : bande services + teaser formations
    ("+ promoCar + widgetsRow() + newsletterBand();",
     "+ promoCar + widgetsRow() + homeServicesBand() + newsletterBand();"),
])

apply(BASE + "part6_pages_b.html", [
    ("  else if(parts[0] === \"blog\" && parts[1]){ renderArticle(parts[1]); }",
     "  else if(parts[0] === \"services\"){ renderServices(); }\n  else if(parts[0] === \"formations\"){ renderFormations(); }\n  else if(parts[0] === \"blog\" && parts[1]){ renderArticle(parts[1]); }"),
    ('+ ICONS[b.icon] + "</div>"',
     "+ ICONS[b.icon] + '<span class=\"bimg-in\" style=\"background-image:url(' + (IMG.blog[b.id] || \"\") + ')\"></span>' + \"</div>\""),
])
print("pages + intégration OK")
