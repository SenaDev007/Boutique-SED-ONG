#!/usr/bin/env python3
"""part1 (CSS motion + svg sizing + radius), part2 (statique), part4 (cœur JS)."""
import re
BASE = "/home/z/my-project/scripts/site_parts/"

def apply(path, pairs):
    txt = open(path, encoding="utf-8").read()
    txt = txt.replace("\ufe0f", "")  # normalise les emojis composés
    pairs = [(o.replace("\ufe0f", ""), n.replace("\ufe0f", "")) for o, n in pairs]
    for old, new in pairs:
        n = txt.count(old)
        assert n > 0, f"INTROUVABLE dans {path.split('/')[-1]}: {old[:70]!r}"
        txt = txt.replace(old, new)
        print(f"  {n}× {old[:64]!r}")
    open(path, "w", encoding="utf-8").write(txt)

# ---------------- part1 : CSS ----------------
MOTION = """
/* ============ MOTION DESIGN & ICÔNES ============ */
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
@keyframes pop{0%{transform:scale(1)}40%{transform:scale(1.4)}100%{transform:scale(1)}}
@keyframes marquee{to{transform:translateX(calc(-50% - 6px))}}
@keyframes zoomIn{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:none}}
@keyframes toastIn{from{opacity:0;transform:translateX(26px)}to{opacity:1;transform:none}}
@keyframes growX{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.rv.rv{opacity:0;transform:translateY(18px);transition:opacity .55s ease,transform .55s cubic-bezier(.16,1,.3,1)}
.rv.in{opacity:1;transform:none}
.section-title:not(.center).rv.in::after{animation:growX .8s .15s cubic-bezier(.16,1,.3,1) both}
.slide.on .s-txt>*{opacity:0;animation:rise .65s cubic-bezier(.16,1,.3,1) forwards}
.slide.on .s-txt>*:nth-child(1){animation-delay:.08s}
.slide.on .s-txt>*:nth-child(2){animation-delay:.2s}
.slide.on .s-txt>*:nth-child(3){animation-delay:.32s}
.pop{animation:pop .45s cubic-bezier(.16,1,.3,1)}
.st{width:12px;height:12px;display:inline-block;color:var(--border)}
.stars-in{display:inline-flex;gap:1px;vertical-align:middle}
.wl-btn.on svg{fill:var(--primary);stroke:var(--primary)}
svg.wlon{fill:var(--primary);stroke:var(--primary)}
.btn.wl-on svg{fill:var(--primary);stroke:var(--primary)}
.btn:active{transform:translateY(1px) scale(.98)}
.btn-primary{box-shadow:0 3px 14px rgba(224,43,31,.22)}
.btn-primary:hover{box-shadow:0 6px 20px rgba(224,43,31,.34)}
.header,.footer,.side-box,.panel,.totals,.pcard,.cat-tile,.bcard,.svc,.toolbar,.acc-menu,.drawer,.suggest,.modal,.map-ph{transition:background-color .3s ease,border-color .3s ease,color .3s ease,transform .25s cubic-bezier(.22,.61,.36,1),box-shadow .25s ease}
@media (prefers-reduced-motion: reduce){
  .rv,.slide.on .s-txt>*{opacity:1!important;transform:none!important;animation:none!important}
  .marquee-track{animation:none!important}
}
</style>"""

apply(BASE + "part1_head.html", [
    ("--radius:10px; --radius-sm:7px;", "--radius:14px; --radius-sm:10px;"),
    ("img,svg{max-width:100%}", "img,svg{max-width:100%}\nsvg{width:1em;height:1em;vertical-align:-.14em;flex-shrink:0}"),
    ("animation:fadein .25s;", "animation:toastIn .32s cubic-bezier(.16,1,.3,1);"),
    ("max-height:88vh;overflow:auto}", "max-height:88vh;overflow:auto;animation:zoomIn .28s cubic-bezier(.16,1,.3,1)}"),
    (".marquee-brands{display:flex;gap:12px;overflow-x:auto;padding:6px 2px;scrollbar-width:none}\n.marquee-brands::-webkit-scrollbar{display:none}",
     ".marquee-brands{display:flex;overflow:hidden;padding:6px 0}\n.marquee-track{display:flex;gap:12px;width:max-content;animation:marquee 32s linear infinite}\n.marquee-brands:hover .marquee-track{animation-play-state:paused}"),
    ("</style>", MOTION),
])

# ---------------- part2 : markup statique ----------------
apply(BASE + "part2_body.html", [
    (">🛒 Sur commande</a>", "><i data-icon=cart></i> Sur commande</a>"),
    (">📦 Suivre Ma Commande</a>", "><i data-icon=package></i> Suivre Ma Commande</a>"),
    (">🏪 Boutique</a>", "><i data-icon=store></i> Boutique</a>"),
    ('id="topPhone">📞 ', 'id="topPhone"><i data-icon=phone></i> '),
    (">✉️ boutique@sed-ong.bj</a>", "><i data-icon=mail></i> boutique@sed-ong.bj</a>"),
    (">📍 Parakou, Bénin</a>", "><i data-icon=pin></i> Parakou, Bénin</a>"),
    ('aria-label="Menu">☰</button>', 'aria-label="Menu"><i data-icon=menu></i></button>'),
    ('<button type="submit">🔍 <span class="lbl">OK</span></button>', '<button type="submit"><i data-icon=search></i> <span class="lbl">OK</span></button>'),
    ('<span class="ico">👤</span>', '<span class="ico"><i data-icon=user></i></span>'),
    ('<span class="ico">❤️</span>', '<span class="ico"><i data-icon=heart></i></span>'),
    ('<span class="ico">🛒</span>', '<span class="ico"><i data-icon=cart></i></span>'),
    ('aria-label="Fermer">✕</button>', 'aria-label="Fermer"><i data-icon=x></i></button>'),
    ('style="display:none">⬆</button>', 'style="display:none"><i data-icon=arrowup></i></button>'),
    ('title="Mode sombre / clair">🌙</button>', 'title="Mode sombre / clair"><i data-icon=moon></i></button>'),
    ('title="Mon compte">👤</a>', 'title="Mon compte"><i data-icon=user></i></a>'),
    ('title="Commander via WhatsApp">🟢</a>', 'title="Commander via WhatsApp"><i data-icon=whatsapp></i></a>'),
])

# ---------------- part4 : cœur JS ----------------
REVEAL_JS = """function closeModal(){ document.getElementById("modalBg").classList.remove("show"); }

/* ---------- hydration icônes & reveal au scroll ---------- */
function hydrateIcons(root){
  (root || document).querySelectorAll("i[data-icon]").forEach(n => {
    const svg = ICONS[n.dataset.icon];
    if(!svg) return;
    n.outerHTML = n.className ? svg.replace("<svg", '<svg class="' + n.className + '"') : svg;
  });
}
let _revIO = null;
function initReveal(){
  const sels = ".section-title,.pcard,.cat-tile,.bcard,.svc,.side-banner,.panel,.bpromo,.stat,.pay-opt,.newsletter,.brand-chip,.tl-step,.val-grid>*";
  const els = document.querySelectorAll(sels);
  if(!("IntersectionObserver" in window)){ els.forEach(el => el.classList.add("rv", "in")); return; }
  if(_revIO) _revIO.disconnect();
  _revIO = new IntersectionObserver(entries => {
    entries.forEach(en => {
      if(!en.isIntersecting) return;
      const el = en.target;
      el.classList.add("in");
      _revIO.unobserve(el);
      setTimeout(() => { el.classList.remove("rv", "in"); el.style.transitionDelay = ""; }, 700);
    });
  }, {threshold:.05, rootMargin:"0px 0px -4% 0px"});
  els.forEach(el => {
    if(el.classList.contains("rv")){ if(!el.classList.contains("in")) _revIO.observe(el); return; }
    el.classList.add("rv");
    const sibs = el.parentNode ? Array.prototype.indexOf.call(el.parentNode.children, el) : 0;
    el.style.transitionDelay = Math.min(sibs * 45, 400) + "ms";
    _revIO.observe(el);
  });
}"""

apply(BASE + "part4_core.html", [
    # étoiles SVG
    ('const starsHtml = n => { let h = ""; for(let i = 1; i <= 5; i++) h += i <= n ? "★" : "☆"; return h; };',
     'const STAR_P = "m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.5 6.1 20.5l1.2-6.5L2.5 9.4l6.6-.9z";\n'
     'const starsHtml = n => { let h = \'<span class="stars-in">\'; for(let i = 1; i <= 5; i++) h += \'<svg viewBox="0 0 24 24" class="st\' + (i <= n ? " on" : "") + \'" fill="currentColor"><path d="\' + STAR_P + \'"/></svg>\'; return h + "</span>"; };'),
    # toasts avec icônes
    ('saveCart(); toast("🛒 " + p.name.slice(0, 40) + "... ajouté au panier");',
     "saveCart(); toast('<i data-icon=cart></i> ' + p.name.slice(0, 40) + \"... ajouté au panier\");"),
    ('toast(i >= 0 ? "Retiré des favoris" : "❤️ Ajouté aux favoris");',
     "toast(i >= 0 ? '<i data-icon=heart></i> Retiré des favoris' : '<i data-icon=heart class=wlon></i> Ajouté aux favoris');"),
    # compteur panier : pop
    ('function updateCartUI(){\n  const c = document.getElementById("cartCount"), t = document.getElementById("cartTotal"), w = document.getElementById("wishCount");\n  if(c) c.textContent = cartCount();',
     'let _lastCartQty = null;\nfunction updateCartUI(){\n  const c = document.getElementById("cartCount"), t = document.getElementById("cartTotal"), w = document.getElementById("wishCount");\n  if(c){ const n = cartCount(); if(_lastCartQty !== null && n !== _lastCartQty){ const ci = document.getElementById("cartIcon"); ci.classList.remove("pop"); void ci.offsetWidth; ci.classList.add("pop"); } _lastCartQty = n; c.textContent = n; }'),
    # toast : hydration
    ("  d.innerHTML = msg;\n  z.appendChild(d);",
     "  d.innerHTML = msg;\n  hydrateIcons(d);\n  z.appendChild(d);"),
    # modal : fermer + hydration
    ('function openModal(html){ document.getElementById("modalBox").innerHTML = \'<button class="x" onclick="closeModal()" aria-label="Fermer">✕</button>\' + html; document.getElementById("modalBg").classList.add("show"); }',
     'function openModal(html){ document.getElementById("modalBox").innerHTML = \'<button class="x" onclick="closeModal()" aria-label="Fermer">\' + ICONS.x + "</button>" + html; hydrateIcons(document.getElementById("modalBox")); document.getElementById("modalBg").classList.add("show"); }'),
    # moteur reveal
    ('function closeModal(){ document.getElementById("modalBg").classList.remove("show"); }\ndocument.getElementById("modalBg").addEventListener',
     REVEAL_JS + '\ndocument.getElementById("modalBg").addEventListener'),
    # mega-promo (instruction complète)
    ("h += '<div class=\"mega-promo\">💡 <b>Besoin d’un conseil ?</b> Nos techniciens répondent au ' + esc(CONFIG.phone) + \" ou via WhatsApp.</div></div>\";",
     "h += '<div class=\"mega-promo\">' + ICONS.bulb + \" <b>Besoin d’un conseil ?</b> Nos techniciens répondent au \" + esc(CONFIG.phone) + \" ou via WhatsApp.</div></div>\";"),
    # nav
    ("h += '<a class=\"nav-link\" href=\"#/boutique\">🏠 Accueil Boutique</a>';",
     "h += '<a class=\"nav-link\" href=\"#/boutique\">' + ICONS.home + \" Accueil Boutique</a>\";"),
    ("' + (icons[c.slug] || \"▪\") + \" \" + esc(c.name) + (c.subs.length ? \" ▾\" : \"\") + \"</a>\";",
     "' + (ICONS[c.icon] || ICONS.accessory) + \" \" + esc(c.name) + (c.subs.length ? ICONS.chevdown : \"\") + \"</a>\";"),
    ("style=\"color:#ffb3ad\">🔥 En promo</a></div>';",
     "style=\"color:#ffb3ad\">' + ICONS.flame + \" En promo</a></div>\";"),
    ("href=\"#/espace-pro\">💼 Espace Pro</a></div>';",
     "href=\"#/espace-pro\">' + ICONS.briefcase + \" Espace Pro</a></div>\";"),
    ("href=\"#/blog\">📰 Blog</a></div>';",
     "href=\"#/blog\">' + ICONS.news + \" Blog</a></div>\";"),
    # drawer
    ("h += '<a class=\"dlink\" href=\"#/boutique\">🏠 Boutique</a>';",
     "h += '<a class=\"dlink\" href=\"#/boutique\">' + ICONS.home + \" Boutique</a>\";"),
    ("href=\"#/boutique?filtre=promo\">🔥 En promo</a>';",
     "href=\"#/boutique?filtre=promo\">' + ICONS.flame + \" En promo</a>\";"),
    ("href=\"#/suivi\">📦 Suivre ma commande</a>';",
     "href=\"#/suivi\">' + ICONS.package + \" Suivre ma commande</a>\";"),
    ("href=\"#/compte\">👤 Mon compte</a>';",
     "href=\"#/compte\">' + ICONS.user + \" Mon compte</a>\";"),
    ("href=\"#/a-propos\">ℹ️ À propos de SED ONG</a>';",
     "href=\"#/a-propos\">' + ICONS.info + \" À propos de SED ONG</a>\";"),
    ("href=\"#/contact\">📞 Contact</a>';",
     "href=\"#/contact\">' + ICONS.phone + \" Contact</a>\";"),
    # footer : réseaux sociaux officiels
    ('\'<div class="socials"><a href="#" title="Facebook" aria-label="Facebook">f</a><a href="#" title="X" aria-label="X">𝕏</a><a href="https://wa.me/\' + CONFIG.whatsapp + \'" title="WhatsApp" aria-label="WhatsApp">🟢</a><a href="#" title="LinkedIn" aria-label="LinkedIn">in</a><a href="#/blog" title="Blog" aria-label="Blog">📰</a></div></div>\'',
     '\'<div class="socials"><a href="#" title="Facebook" aria-label="Facebook">\' + ICONS.facebook + \'</a><a href="#" title="X" aria-label="X">\' + ICONS.xsocial + \'</a><a href="https://wa.me/\' + CONFIG.whatsapp + \'" title="WhatsApp" aria-label="WhatsApp">\' + ICONS.whatsapp + \'</a><a href="#" title="LinkedIn" aria-label="LinkedIn">\' + ICONS.linkedin + \'</a><a href="#" title="Instagram" aria-label="Instagram">\' + ICONS.instagram + \'</a><a href="#/blog" title="Blog" aria-label="Blog">\' + ICONS.news + "</a></div></div>"'),
    # footer : coordonnées
    ('<li><span class="ic">📞</span><span>24/7', '<li><span class="ic">\' + ICONS.phone + \'</span><span>24/7'),
    ('<li><span class="ic">📍</span><span>\' + esc(CONFIG.address)', '<li><span class="ic">\' + ICONS.pin + \'</span><span>\' + esc(CONFIG.address)'),
    ('<li><span class="ic">✉️</span><span>\' + esc(CONFIG.email)', '<li><span class="ic">\' + ICONS.mail + \'</span><span>\' + esc(CONFIG.email)'),
    ('<li><span class="ic">🕗</span><span>\' + esc(CONFIG.hours)', '<li><span class="ic">\' + ICONS.clock + \'</span><span>\' + esc(CONFIG.hours)'),
    ('<li><span class="ic">⏱️</span><span>Livraison :', '<li><span class="ic">\' + ICONS.truck + \'</span><span>Livraison :'),
    # newsletter toast
    ('toast("📩 Merci ! Vous êtes abonné(e) aux nouveautés SED.");',
     "toast('<i data-icon=send></i> Merci ! Vous êtes abonné(e) aux nouveautés SED.');"),
    # thème : icônes sun/moon
    ('document.getElementById("themeBtn").textContent = theme === "dark" ? "☀️" : "🌙";',
     'document.getElementById("themeBtn").innerHTML = theme === "dark" ? ICONS.sun : ICONS.moon;'),
    # profil toast
    ('toast(profile === "pro" ? "💼 Mode Professionnel : tarifs et devis dédiés" : "🏠 Mode Grand Public");',
     "toast(profile === \"pro\" ? '<i data-icon=briefcase></i> Mode Professionnel : tarifs et devis dédiés' : '<i data-icon=home></i> Mode Grand Public');"),
    # cartes produit : bouton panier (liste) — garder l'équilibrage des guillemets
    ("title=\"Ajouter au panier\">🛒</button>'\n      + '<a class=\"btn btn-sm btn-ghost\"",
     "title=\"Ajouter au panier\">' + ICONS.cart + \"</button>\"\n      + '<a class=\"btn btn-sm btn-ghost\""),
    # cartes produit : bouton panier (grille)
    ("title=\"Ajouter au panier\">🛒</button></div></div>';",
     "title=\"Ajouter au panier\">' + ICONS.cart + \"</button></div></div>\";"),
    # carte produit : favori
    ("' + (wl ? \"❤️\" : \"🤍\") + \"</button>\"", "' + ICONS.heart + \"</button>\""),
])

# suppression de l'objet icons local (remplacement dédié car il contient des emojis composés)
p4 = BASE + "part4_core.html"
txt = open(p4, encoding="utf-8").read()
txt2, n = re.subn(r"  const icons = \{[^\n]*\};\n", "", txt)
print(f"  objet icons local supprimé : {n}")
assert n == 1
open(p4, "w", encoding="utf-8").write(txt2)
print("part1 + part2 + part4 OK")
