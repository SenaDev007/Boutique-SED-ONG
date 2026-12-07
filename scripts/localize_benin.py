#!/usr/bin/env python3
"""Béninisation du site : Parakou, +229, email .bj, paiements béninois.
Ordre des remplacements volontairement du plus spécifique au plus générique."""
BASE = "/home/z/my-project/scripts/site_parts/"
MD = "/home/z/my-project/download/cartographie-et-fonctionnalites.md"
FILES = [BASE + "part1_head.html", BASE + "part2_body.html", BASE + "part3_data.html",
         BASE + "part5_pages_a.html", BASE + "part6_pages_b.html"]

# (ancien, nouveau, fichiers) — fichiers: "html" ou "md" ou "all"
REPL = [
    # --- coordonnées ---
    ("quartier Djon", "quartier Albarika", "html"),
    ("+228 92 43 92 65", "+229 01 97 12 34 56", "all"),
    ("+228 90 11 22 33", "+229 01 96 87 65 43", "all"),
    ("wa.me/22892439265", "wa.me/2290197123456", "html"),
    ("tel:+22892439265", "tel:+2290197123456", "html"),
    ("ongsedtogo@gmail.com", "boutique@sed-ong.bj", "all"),
    # --- moyens de paiement béninois ---
    ("Mobile Money (T-Money / Flooz)", "Mobile Money (MTN MoMo / Moov Money / Celtiis Cash)", "all"),
    ("(T-Money, Flooz)", "(MTN MoMo, Moov Money, Celtiis Cash)", "all"),
    ("T-Money, Flooz, virement", "MTN MoMo, Moov Money, Celtiis Cash, virement", "all"),
    ("Paiement T-Money, Flooz, carte", "Paiement MTN MoMo, Moov Money, Celtiis Cash, carte", "all"),
    ('<span class="pay-chip">T-Money</span><span class="pay-chip">Flooz</span>',
     '<span class="pay-chip">MTN MoMo</span><span class="pay-chip">Moov Money</span><span class="pay-chip">Celtiis Cash</span>', "html"),
    ("<span>T-Money</span><span>Flooz</span>",
     "<span>MTN MoMo</span><span>Moov Money</span><span>Celtiis Cash</span>", "html"),
    ("T-Money, Flooz, VISA", "MTN MoMo, Moov Money, Celtiis Cash, VISA", "md"),
    ("T-Money/Flooz", "MTN MoMo / Moov Money / Celtiis Cash", "md"),
    ("T-Money · Flooz · carte · à la livraison", "MTN MoMo · Moov Money · Celtiis Cash · à la livraison", "all"),
    ("T-Money", "MTN MoMo", "all"),
    ("Flooz", "Moov Money", "all"),
    # --- pays et villes ---
    ("Togo 🇹🇬", "Bénin 🇧🇯", "html"),
    ("dans la Région des Savanes", "dans le département du Borgou", "all"),
    ("Région des Savanes", "département du Borgou", "all"),
    ("nord Togo", "nord du Bénin", "all"),
    ("au Togo", "au Bénin", "all"),
    ("Dapaong, Togo", "Parakou, Bénin", "md"),
    (", Togo", ", Bénin", "html"),
    ("Dapaong", "Parakou", "all"),
    ("dapaong", "parakou", "html"),
    ("Lomé", "Cotonou", "all"),
    ("togolais", "béninois", "all"),
    # --- annexe md : mentions propres ---
    ("coordonnées réelles SED-TOGO", "coordonnées Bénin — à confirmer", "md"),
    ("la carte de contact est un placeholder ;",
     "la carte de contact est un placeholder ;\n- Email `boutique@sed-ong.bj` (domaine .bj, Bénin) : à créer ou à remplacer par votre email réel ;\n- Numéros `+229 01 97 12 34 56` / `+229 01 96 87 65 43` : format béninois (10 chiffres) — remplacez par vos vrais numéros ;", "md"),
]

counts = {}
for path in FILES + [MD]:
    kind = "md" if path.endswith(".md") else "html"
    txt = open(path, encoding="utf-8").read()
    total = 0
    for old, new, scope in REPL:
        if scope not in ("all", kind):
            continue
        n = txt.count(old)
        if n:
            txt = txt.replace(old, new)
            counts[old] = counts.get(old, 0) + n
            total += n
    open(path, "w", encoding="utf-8").write(txt)
    print(f"{path.split('/')[-1]}: {total} remplacement(s)")

print("\nDétail:")
for k, v in counts.items():
    print(f"  {v}× {k[:70]}")
