# Cartographie du site de référence & correspondance avec la Boutique SED ONG

**Référence analysée** : togoinformatique.com (e-commerce WooCommerce, Togo — devise CFA)
**Livrable** : `boutique-sed-ong.html` — reproduction fonctionnelle intégrale, brandée **Boutique SED ONG**.

> Méthode et limites du scraping : le serveur de togoinformatique.com était en panne (TCP muet) pendant une partie du crawl. Les pages accueil, boutique, catégories, fiches produit et l'habillage transverse (header, footer, boutons flottants) ont été cartographiées en détail (via sondes externes + captures pleine page + sitemaps Rank Math). Les pages panier / caisse / compte / suivi, injoignables, ont été reproduites selon le canevas standard WooCommerce FR (même slugs et même structure que ceux observés sur le site : `/panier/`, `/commande/`, `/mon-compte/`, `/suivi-de-commande/`). Aucun texte ni image du site d'origine n'a été copié : tout le contenu rédigé est original pour la SED ONG.

---

## 1. Structure transverse (identique sur toutes les pages)

| Élément de référence | Reproduction Boutique SED ONG |
|---|---|
| Barre rouge topbar avec bascule **Grand Public / Professionnel** | ✔ même bascule (mode Pro : topbar sombre + bandeau « Tarif pro » sur les prix) |
| Téléphone, Email, Localisation dans la topbar | ✔ +229 01 97 12 34 56 · boutique@sed-ong.bj · Parakou, Bénin (coordonnées Bénin — à confirmer) |
| Menu « Sur commande », « Suivre Ma Commande », Boutique, Mon Compte | ✔ identiques (#/boutique?filtre=sur-commande, #/suivi…) |
| Logo + recherche avec sélecteur de catégorie + suggestions | ✔ recherche live avec miniatures et prix, filtre par catégorie |
| Icônes compte / favoris / mini-panier avec badge quantité + montant | ✔ badge + total « X CFA » mis à jour en direct |
| Menu catégories avec **mega-menu** (sous-catégories + colonne promo) | ✔ 11 catégories, sous-catégories, encart conseil techniciens |
| Bascule **mode sombre / clair** (bouton flottant) | ✔ (mémorisée) |
| Bouton flottant **WhatsApp** + bouton compte | ✔ |
| Footer 4 colonnes + réseaux sociaux + newsletter | ✔ (Accès rapide / Plus d'accès / Service client / À propos + newsletter) |
| Barre copyright « Nous acceptons les paiements par… » | ✔ MTN MoMo, Moov Money, Celtiis Cash, VISA, Mastercard, À la livraison |
| Page 404 avec carrousel « Nos derniers articles en stock » | ✔ |
| Devise et format de prix | ✔ « 485 000 CFA », prix barré gris si promo, pastille verte -X % |

## 2. Pages et fonctionnalités reproduites

**Accueil (#/)**
- Slider hero 3 diapositives (flèches + points + rotation auto) ; bandeau 4 services (livraison 1-3 h Parakou, garantie 6-12 mois, paiement flexible, support 24/7)
- Tuiles de catégories avec compteur d'articles ; carrousel « En promo actuellement » ; **ventes flash avec compte à rebours** ; double bannière promo
- Carrousels « Les plus vendus » / « Deals de la semaine » ; grille « Nouveautés » ; ligne des 3 widgets boutique (Produits Discount / Les plus vendus ce mois / Deals) ; marques ; teasers blog ; bandeau newsletter

**Boutique (#/boutique)** — comme la landing `/shop/` de référence + catalogue complet
- Landing : présentation, accès directs (promo / nouveautés / sur commande / espace pro / suivi), 3 widgets
- Catalogue complet : sidebar (bannières promo, arbre des catégories avec compteurs, « Articles remisés », filtres rapides), barre « Affinez votre recherche » (chips), toolbar (4 vues d'affichage, tri 5 options, articles par page 8/16/24/32, compteur « Affichage de 1–16 sur 75 résultats »), **double pagination** (haut compact « Page 1 sur N », bas numérotée en cercles), vue liste/grille

**Catégorie (#/categorie/:slug?sous=…)** — comme `/product-category/…/`
- Fil d'Ariane, affinez (sous-catégories ou marques), mêmes toolbar/filtres/pagination, sidebar complète, carrousel promo + 3 sections + newsletter sous la grille

**Fiche produit (#/produit/:slug)**
- Fil d'Ariane 4 niveaux ; galerie avec 4 miniatures cliquables + loupe ; badge de remise
- Colonne droite : ligne catégories/marque, titre long, **box info sombre bord rouge** (état « neuf certifié », seuil livraison offerte, délais, garantie, moyens de paiement), ligne de disponibilité (vert = en stock / ambre = sur commande 7-10 j), **gros prix CFA** + ancien prix barré + -X %, sélecteur de quantité, « Ajouter au panier », **gros bouton vert « Acheter via WhatsApp »** (message pré-rempli)
- Tableau de caractéristiques (Processeur, Mémoire, Disque, Écran, Garantie…), onglets **Description / Vos Avis** (+ formulaire d'avis pour les clients connectés), encart catégories/marque/réf., carrousel « Produits similaires »

**Panier (#/panier)** — canevas WooCommerce FR
- Tableau (produit, prix, quantité +/−, sous-total, retirer), mise à jour, code promo (**SED10 = -10 %**), totaux (sous-total, coupon, livraison offerte dès 200 000 CFA / 2 000 CFA à Parakou, total), « Passer à la caisse », état panier vide

**Caisse (#/commande) → Confirmation (#/commande-recue/:num)**
- Formulaire de facturation complet (prénom, nom, téléphone, email, société, ville, adresse, notes, création de compte optionnelle)
- 4 moyens de paiement : **Mobile Money (MTN MoMo / Moov Money / Celtiis Cash), paiement à la livraison (Parakou < 500 000 CFA), virement, carte au comptoir**
- Colonne « Votre commande » (récap + totaux) ; case CGV obligatoire
- Génération d'un **numéro de commande SED-2026-XXXX** + page de confirmation avec simulation de paiement Mobile Money

**Suivi de commande (#/suivi)**
- Formulaire n° de commande + email de facturation → fiche commande + **chronologie de statut** (reçue → paiement confirmé → préparation/expédition → livraison)

**Mon compte (#/compte)**
- Non connecté : blocs Connexion (email, mot de passe, « se souvenir de moi ») / Inscription (prénom, nom, email, mot de passe)
- Connecté : menu latéral Tableau de bord (statistiques) / Commandes (tableau n°, date, total, statut, suivre) / Adresses (facturation + livraison, mémorisées) / Détails du compte (profil, mot de passe) / Déconnexion

**Espace Pro (#/espace-pro)** — comme la page espace pro de référence
- Hero vert professionnel, 3 avantages (devis 48 h, prix dégressifs, suivi & maintenance), bouton « Passer en mode Professionnel » (bascule tout le site)
- **Formulaire de devis** : société/ONG, NIF, contact, téléphone, email, ville, besoin, quantité, détails → confirmation avec référence DEV-2026-XXX ; colonne références + WhatsApp Pro

**Contact (#/contact)**
- Formulaire (nom, téléphone, email, sujet, message) + coordonnées complètes + horaires + encart carte (placeholder à remplacer par Google Maps) + WhatsApp

**À propos (#/a-propos)** — mission, chiffres clés, 3 valeurs, équipe (cartes à personnaliser), doubles CTA

**Blog (#/blog, #/blog/:id)** — 6 articles originaux (promotions, nouveautés, formations, conseils onduleur, entretien EcoTank, espace pro) avec catégories, dates, articles liés

**Pages légales (#/page/…)** — CGV, Politique de confidentialité, Livraison & retours, **FAQ en accordéons**

**Favoris (#/favoris)** — grille des articles « aimés », synchronisés avec les cœurs des cartes

## 3. Catalogue de démonstration

75 références réparties dans les 11 catégories du mega-menu de référence (portables i3→i9/Ultra 7/Macintosh, PC gameurs, bureaux i3→i7 et All-in-One, moniteurs, imprimantes laser/EcoTank/thermiques/matricielles, scanners, toners/encres/tambours/rubans, réseau, onduleurs ligne interactive et On-Line, vidéoprojecteurs + **location à la journée**, stockage, licences, accessoires et **formations SED ONG**). Prix CFA réalistes, remises, badges NEW et « Sur commande ».

**Modification du catalogue** : tout est dans les tableaux `CATS`, `PRODUCTS`, `BRANDS`, `BLOG` au début du `<script>` de données dans `boutique-sed-ong.html`, ainsi que les coordonnées dans `CONFIG` (téléphone, email, adresse, WhatsApp, seuil de livraison offerte, code promo).

## 4. Champs à remplacer par les vraies informations SED ONG

- `CONFIG.phone2` (+229 01 96 87 65 43) : numéro secondaire **fictif** ;
- Adresse « quartier Djon, Parakou » : détail à confirmer ; la carte de contact est un placeholder ;
- Email `boutique@sed-ong.bj` (domaine .bj, Bénin) : à créer ou à remplacer par votre email réel ;
- Numéros `+229 01 97 12 34 56` / `+229 01 96 87 65 43` : format béninois (10 chiffres) — remplacez par vos vrais numéros ;
- Noms de l'équipe (À propos) : initiales génériques à remplacer ;
- Prix et disponibilités : données d'exemple ;
- Les 3 bannières du slider et les articles de blog : rédigés comme exemples éditables.
