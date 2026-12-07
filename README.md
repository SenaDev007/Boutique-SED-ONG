# Boutique SED ONG

Site e-commerce statique (HTML/CSS/JavaScript autonome, un seul fichier) pour la **SED ONG** — Parakou, Bénin. Reproduit l'expérience d'une boutique en ligne professionnelle (type WooCommerce) sans backend : catalogues multi-catégories (~75 produits), panier, caisse, suivi de commande, espace client, espace professionnel, blog et pages institutionnelles.

## Contenu du dépôt

| Chemin | Description |
|---|---|
| `download/boutique-sed-ong.html` | **Le site complet** — fichier unique autonome (données, styles et logique inclus), ouvrable directement dans un navigateur |
| `download/cartographie-et-fonctionnalites.md` | Annexe de cartographie : mapping des fonctionnalités par rapport au site de référence, décisions et points à confirmer |
| `download/apercus/` | Captures d'écran (accueil, boutique, produit, contact, mobile) |
| `scripts/` | Scripts de génération et de tests (Playwright) : `smoke_test.py`, `verify_site.py`, parties du site dans `site_parts/` |
| `scrape/` | Données collectées sur le site de référence |

## Navigation (SPA par ancrage)

`#/` accueil · `#/boutique` catalogue filtrable · `#/produit/<id>` fiche produit · `#/panier` panier et caisse · `#/suivi` suivi de commande · `#/contact` · `#/a-propos` · `#/espace-pro` · `#/compte` espace client (favoris, commandes) — avec mode sombre et responsive mobile.

## Coordonnées (placeholder à remplacer)

Numéros `+229 01 97 12 34 56` / `+229 01 96 87 65 43`, email `boutique@sed-ong.bj` et quartier « Albarika » à Parakou sont des **exemples au format béninois** : remplacer par les coordonnées réelles dans le bloc `CONFIG` en tête du script (tout est centralisé à un seul endroit).

## Tests

```bash
python scripts/verify_site.py   # vérification statique du JS
python scripts/smoke_test.py    # parcours complet (Playwright) : navigation, panier, caisse, suivi
```

> Livraison : Parakou 1–3 h · Cotonou et grandes villes 24–48 h · Paiement MTN MoMo, Moov Money, Celtiis Cash, carte ou à la livraison · Prix en CFA (XOF).
