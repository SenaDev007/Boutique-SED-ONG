#!/usr/bin/env python3
"""part3 : insère IMG (généré des JSON image-search), SERVICES et FORMATIONS."""
import json, glob

BASE = "/home/z/my-project/scripts/"
site = BASE + "site_parts/part3_data.html"

def pool(name):
    d = json.load(open(f"{BASE}img/{name}.json"))
    return d["urls"]

hero_sr, hero_ws, hero_net = pool("hero-showroom"), pool("hero-workshop"), pool("hero-network")
laptop, desktop, monitor, printer = pool("cat-laptop"), pool("cat-desktop"), pool("cat-monitor"), pool("cat-printer")
toner, scanner, network, ups = pool("cat-toner"), pool("cat-scanner"), pool("cat-network"), pool("cat-ups")
proj, storage, accessory, cctv = pool("cat-projector"), pool("cat-storage"), pool("cat-accessory"), pool("svc-cctv")
training, team, office = pool("svc-training"), pool("about-team"), pool("pro-office")

IMG_JS = """/* ---- images professionnelles (recherche web, hébergées OSS) ---- */
const IMG = {
  hero: { s1: "%S1", s2: "%S2", s3: "%S3" },
  cat: {
    "ordinateurs-portables": %LAPTOP,
    "ordinateurs-bureau": %DESKTOP,
    "ecrans-moniteurs": %MONITOR,
    "imprimantes": %PRINTER,
    "scanners": %SCANNER,
    "consommables": %TONER,
    "equipements-reseau": %NETWORK,
    "onduleurs": %UPS,
    "video-projecteurs": %PROJ,
    "stockage": %STORAGE,
    "logiciels-accessoires": %ACCESSORY
  },
  svc: ["%WS1", "%WS2", "%NET1", "%CCTV1", "%UPS1", "%STO1"],
  formations: %TRAINING,
  about: ["%TEAM1", "%TEAM2", "%SR2"],
  pro: "%OFF1",
  blog: { b1: "%PR2", b2: "%LAP1", b3: "%TR7", b4: "%UPS2", b5: "%WS3", b6: "%OFF2" }
};
"""

def jl(lst, n=None):
    items = (lst if n is None else lst[:n])
    return "[\n    " + ",\n    ".join('"' + u + '"' for u in items) + " ]"

IMG_JS = (IMG_JS
    .replace("%S1", hero_sr[0]).replace("%S2", printer[0]).replace("%S3", training[0])
    .replace("%LAPTOP", jl(laptop)).replace("%DESKTOP", jl(desktop))
    .replace("%MONITOR", jl(monitor)).replace("%PRINTER", jl(printer))
    .replace("%SCANNER", jl(scanner)).replace("%TONER", jl(toner))
    .replace("%NETWORK", jl(network)).replace("%UPS", jl(ups))
    .replace("%PROJ", jl(proj)).replace("%STORAGE", jl(storage))
    .replace("%ACCESSORY", jl(accessory))
    .replace("%WS1", hero_ws[1 % len(hero_ws)]).replace("%WS2", hero_ws[2 % len(hero_ws)])
    .replace("%WS3", hero_ws[3 % len(hero_ws)])
    .replace("%NET1", hero_net[1 % len(hero_net)]).replace("%CCTV1", cctv[0])
    .replace("%UPS1", ups[0]).replace("%UPS2", ups[1 % len(ups)])
    .replace("%STO1", storage[0])
    .replace("%TRAINING", jl(training[1:6]))
    .replace("%TEAM1", team[0]).replace("%TEAM2", team[1 % len(team)])
    .replace("%SR2", hero_sr[1 % len(hero_sr)])
    .replace("%OFF1", office[0]).replace("%OFF2", office[1 % len(office)])
    .replace("%PR2", printer[2 % len(printer)]).replace("%LAP1", laptop[1 % len(laptop)])
    .replace("%TR7", training[7 % len(training)]))

DATA_JS = """
/* ---- services & ingénieries SED ---- */
const SERVICES = [
  { id:"installation", ic:"wrench", titre:"Installation & mise en service", prix:"À partir de 25 000 CFA", delai:"Sous 48 h",
    d:"Installation de postes de travail, imprimantes et logiciels, configuration complète et mise en service sur site, à Parakou comme sur l'ensemble du Borgou.",
    pts:["Configuration matérielle et logicielle","Migration et récupération de données","Tests complets + formation express des utilisateurs"] },
  { id:"maintenance", ic:"gear", titre:"Maintenance & contrat SAV", prix:"À partir de 15 000 CFA / mois", delai:"Contrat annuel",
    d:"Contrats de maintenance préventive et curative pour écoles, ONG, PME et administrations : visites périodiques, assistance prioritaire, pièces en stock local.",
    pts:["Visites mensuelles planifiées","Hotline technique dédiée","Pièces de rechange disponibles à Parakou"] },
  { id:"reseaux", ic:"router", titre:"Réseaux & WiFi d'entreprise", prix:"Devis après visite technique", delai:"3 à 10 jours",
    d:"Câblage structuré, baies de brassage, WiFi professionnel multi-zones, partage Internet sécurisé et supervision pour bureaux, écoles et hôtels.",
    pts:["Étude technique et plan d'exécution","Câblage Cat6 certifié","Sécurisation, VLAN et supervision"] },
  { id:"securite", ic:"shield", titre:"Sécurité & vidéosurveillance", prix:"À partir de 150 000 CFA", delai:"2 à 5 jours",
    d:"Caméras de surveillance IP jour/nuit, contrôle d'accès et alarmes, avec visualisation à distance sur smartphone et enregistrement 30 jours.",
    pts:["Caméras 2 à 5 MP haute définition","Enregistreur NVR 30 jours","Accès mobile en temps réel"] },
  { id:"energie", ic:"ups", titre:"Énergie & continuité de service", prix:"À partir de 60 000 CFA", delai:"Sous 48 h",
    d:"Dimensionnement et installation d'onduleurs et de solutions de continuité électrique pour protéger vos équipements lors des coupures.",
    pts:["Audit de charge électrique","Onduleurs et batteries neufs garantis","Remplacement et maintenance des batteries"] },
  { id:"donnees", ic:"disk", titre:"Récupération & sauvegarde de données", prix:"À partir de 20 000 CFA", delai:"24 à 72 h",
    d:"Sauvegarde automatisée, clonage de disques et récupération de données après panne, suppression accidentelle ou attaque de logiciel rançongiciel.",
    pts:["Diagnostic sans frais","Confidentialité garantie par écrit","Sauvegarde locale, NAS ou cloud"] }
];

/* ---- formations SED ONG ---- */
const FORMATIONS = [
  { id:"f1", titre:"Bureautique & Internet", niveau:"Débutant", duree:"10 jours (30 h)", tarif:"25 000 CFA", next:"Lundi 14 décembre 2026",
    d:"Maîtriser l'ordinateur au quotidien : Windows, Word, Excel, PowerPoint, courriel et recherche sur Internet.",
    prog:["Prise en main de Windows et fichiers","Traitement de texte : Word complet","Tableurs : Excel (formules, tableaux)","Courriel, Internet et sécurité en ligne"] },
  { id:"f2", titre:"Excel avancé & gestion", niveau:"Intermédiaire", duree:"2 semaines (24 h)", tarif:"30 000 CFA", next:"Lundi 11 janvier 2027",
    d:"Exploiter Excel pour la gestion réelle d'une PME ou d'un projet : tableaux croisés, factures, suivi de stock et tableaux de bord.",
    prog:["Fonctions de recherche et logiques","Tableaux croisés dynamiques","Facture, stock et paie simplifiée","Tableau de bord avec graphiques"] },
  { id:"f3", titre:"Maintenance & dépannage PC", niveau:"Intermédiaire", duree:"1 mois (48 h)", tarif:"45 000 CFA", next:"Lundi 11 janvier 2027",
    d:"Apprendre un métier : diagnostic matériel, installation de systèmes, dépannage Windows, réseaux simples et détection de logiciels malveillants.",
    prog:["Architecture du PC et diagnostic","Installation Windows et pilotes","Dépannage et optimisation","Réseaux locaux et Wi-Fi de base"] },
  { id:"f4", titre:"Réseaux & sécurité informatique", niveau:"Avancé", duree:"1 mois (48 h)", tarif:"50 000 CFA", next:"Lundi 25 janvier 2027",
    d:"Concevoir et sécuriser un réseau d'entreprise : adressage, routage Wi-Fi, partage, sauvegardes et protection contre les menaces courantes.",
    prog:["Câblage et adressage IP","Routeurs, Wi-Fi pro et VLAN","Partage de fichiers et impression","Sauvegardes et bonnes pratiques de sécurité"] },
  { id:"f5", titre:"Infographie & Canva", niveau:"Débutant", duree:"3 semaines (36 h)", tarif:"35 000 CFA", next:"Lundi 14 décembre 2026",
    d:"Créer des affiches, flyers, cartes de visite et visuels pour réseaux sociaux avec Canva et les bases du design graphique.",
    prog:["Bases du design et des couleurs","Affiches et flyers professionnels","Visuels réseaux sociaux","Impression : formats, résolution, budgets"] }
];
"""

txt = open(site, encoding="utf-8").read()
anchor = "const CONFIG = {"
assert anchor in txt and "const IMG = {" not in txt
# IMG + données insérées juste avant CONFIG (début du script data)
txt = txt.replace(anchor, IMG_JS + "\n" + DATA_JS + "\n" + anchor, 1)
open(site, "w", encoding="utf-8").write(txt)
print("part3 : IMG + SERVICES + FORMATIONS insérés")
