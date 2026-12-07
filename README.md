# Boutique SED ONG

Site e-commerce statique (HTML/CSS/JavaScript autonome, un seul fichier) pour la **SED ONG** — Parakou, Bénin. Reproduit l'expérience d'une boutique en ligne professionnelle (type WooCommerce) sans backend : catalogues multi-catégories (~75 produits), panier, caisse, suivi de commande, espace client, espace professionnel, blog et pages institutionnelles.

## Contenu du dépôt

| Chemin | Description |
|---|---|
| `public/index.html` | **Site prêt à déployer** — copie de `download/boutique-sed-ong.html`, servie par Vercel (`outputDirectory: public`) |
| `download/boutique-sed-ong.html` | Site complet (même fichier) — source de livraison autonome, ouvrable directement dans un navigateur |
| `download/cartographie-et-fonctionnalites.md` | Annexe de cartographie : mapping des fonctionnalités par rapport au site de référence, décisions et points à confirmer |
| `download/apercus/` | Captures d'écran (accueil, boutique, produit, contact, mobile) |
| `scripts/` | Scripts de génération et de tests (Playwright) : `smoke_test.py`, `verify_site.py`, parties du site dans `site_parts/` |
| `scrape/` | Données collectées sur le site de référence |
| `vercel.json` | Configuration Vercel : dossier servi `public/`, URL propres, en-têtes de sécurité |
| `.vercelignore` | Exclut scripts, données et annexes de l'upload Vercel (seul `public/` est utile) |

> Le site est généré depuis `scripts/site_parts/` : réassembler avec `cat scripts/site_parts/part*.html > download/boutique-sed-ong.html` puis copier vers `public/index.html`.

## Navigation (SPA par ancrage)

`#/` accueil · `#/boutique` catalogue filtrable · `#/produit/<id>` fiche produit · `#/panier` panier et caisse · `#/suivi` suivi de commande · `#/contact` · `#/a-propos` · `#/espace-pro` · `#/compte` espace client (favoris, commandes) — avec mode sombre et responsive mobile.

## Coordonnées (placeholder à remplacer)

Numéros `+229 01 97 12 34 56` / `+229 01 96 87 65 43`, email `boutique@sed-ong.bj` et quartier « Albarika » à Parakou sont des **exemples au format béninois** : remplacer par les coordonnées réelles dans le bloc `CONFIG` en tête du script (tout est centralisé à un seul endroit).

## Tests

```bash
python scripts/verify_site.py   # vérification statique du JS
python scripts/smoke_test.py    # parcours complet (Playwright) : navigation, panier, caisse, suivi
```

## Déploiement Vercel

Le site est 100 % statique et utilise un **routage par hash** (`#/boutique`, `#/panier`…) : aucune réécriture d'URL ni fonction serveur n'est nécessaire, tous les liens profonds fonctionnent directement.

**Option 1 — via GitHub (recommandée) :**
1. Sur [vercel.com](https://vercel.com) : *Add New → Project* → importer le dépôt `SenaDev007/Boutique-SED-ONG`.
2. Laisser tous les réglages par défaut : `vercel.json` définit déjà le dossier servi (`public/`). Aucun build.
3. *Deploy* — le site est en ligne sur `*.vercel.app`, et chaque `git push` sur `main` redéploie automatiquement.

**Option 2 — via CLI :**

```bash
npm i -g vercel
vercel --prod    # depuis la racine du dépôt
```

> Domaine personnalisé : ajouter ensuite un domaine (ex. `boutique.sed-ong.bj`) dans *Settings → Domains*.

## Structure technique

- Un seul fichier HTML : données (~75 produits), styles et logique inline — aucune dépendance, aucun build.
- **Images** : photographies professionnelles réelles (recherche web, hébergées OSS `z-cdn.chatglm.cn`) sur tous les niveaux — hero avec effet Ken Burns, tuiles catégories, vignettes produits, galerie produit, couvertures blog, pages Services/Formations — avec repli automatique sur l'art dégradé + icône en cas d'échec de chargement.
- **Icônes** : bibliothèque SVG inline maison (~80 icônes style Lucide + logos officiels Facebook, X, WhatsApp, LinkedIn, Instagram) — aucun emoji, hydratation automatique via `hydrateIcons()`.
- **Motion design** : reveal au scroll (IntersectionObserver + stagger), marquee de marques en défilement continu, animations d'entrée du hero, pop du compteur panier, toasts/modales animées, transitions de thème — le tout désactivé si `prefers-reduced-motion`.
- **Pages** : boutique, catégories & sous-catégories (mega-menu), fiches produit, panier, caisse, confirmation, suivi, compte (auth + dashboard), favoris, espace pro/devis, contact, à propos, blog + articles, pages CGV/Confidentialité/Livraison/FAQ, et **Services & Ingénieries** (6 prestations avec réservation) et **Formations** (5 parcours, planning, inscription) accessibles via les menus déroulants.
- Persistance locale : `localStorage` (panier, favoris, commandes, compte démo).
- `vercel.json` ajoute des en-têtes de sécurité (`X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, `Permissions-Policy`) et `cleanUrls`.

> Livraison : Parakou 1–3 h · Cotonou et grandes villes 24–48 h · Paiement MTN MoMo, Moov Money, Celtiis Cash, carte ou à la livraison · Prix en CFA (XOF).
