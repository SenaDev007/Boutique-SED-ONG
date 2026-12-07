#!/usr/bin/env python3
"""Répare le bloc IMG de part3 : régénération avec jetons uniques (pas de préfixe ambigu)."""
import json

BASE = "/home/z/my-project/scripts/"
site = BASE + "site_parts/part3_data.html"

def pool(name):
    return json.load(open(f"{BASE}img/{name}.json"))["urls"]

hero_sr, hero_ws, hero_net = pool("hero-showroom"), pool("hero-workshop"), pool("hero-network")
laptop, desktop, monitor, printer = pool("cat-laptop"), pool("cat-desktop"), pool("cat-monitor"), pool("cat-printer")
toner, scanner, network, ups = pool("cat-toner"), pool("cat-scanner"), pool("cat-network"), pool("cat-ups")
proj, storage, accessory, cctv = pool("cat-projector"), pool("cat-storage"), pool("cat-accessory"), pool("svc-cctv")
training, team, office = pool("svc-training"), pool("about-team"), pool("pro-office")

def arr(lst):
    return "[\n    " + ",\n    ".join('"' + u + '"' for u in lst) + " ]"

IMG = """/* ---- images professionnelles (recherche web, hébergées OSS) ---- */
const IMG = {
  hero: { s1: "@S1@", s2: "@S2@", s3: "@S3@" },
  cat: {
    "ordinateurs-portables": @LAPTOP@,
    "ordinateurs-bureau": @DESKTOP@,
    "ecrans-moniteurs": @MONITOR@,
    "imprimantes": @PRINTER@,
    "scanners": @SCANNER@,
    "consommables": @TONER@,
    "equipements-reseau": @NETWORK@,
    "onduleurs": @UPS@,
    "video-projecteurs": @PROJ@,
    "stockage": @STORAGE@,
    "logiciels-accessoires": @ACCESSORY@
  },
  svc: ["@WS1@", "@WS2@", "@NET1@", "@CCTV1@", "@UPS1@", "@STO1@"],
  formations: @TRAINING@,
  about: ["@TEAM1@", "@TEAM2@", "@SR2@"],
  pro: "@OFF1@",
  blog: { b1: "@PR2@", b2: "@LAP1@", b3: "@TR7@", b4: "@UPS2@", b5: "@WS3@", b6: "@OFF2@" }
};
"""

REPL = [
    ("@S1@", hero_sr[0]), ("@S2@", printer[0]), ("@S3@", training[0]),
    ("@LAPTOP@", arr(laptop)), ("@DESKTOP@", arr(desktop)), ("@MONITOR@", arr(monitor)),
    ("@PRINTER@", arr(printer)), ("@SCANNER@", arr(scanner)), ("@TONER@", arr(toner)),
    ("@NETWORK@", arr(network)), ("@UPS@", arr(ups)), ("@PROJ@", arr(proj)),
    ("@STORAGE@", arr(storage)), ("@ACCESSORY@", arr(accessory)),
    ("@WS1@", hero_ws[1 % len(hero_ws)]), ("@WS2@", hero_ws[2 % len(hero_ws)]), ("@WS3@", hero_ws[3 % len(hero_ws)]),
    ("@NET1@", hero_net[1 % len(hero_net)]), ("@CCTV1@", cctv[0]),
    ("@UPS1@", ups[0]), ("@UPS2@", ups[1 % len(ups)]), ("@STO1@", storage[0]),
    ("@TRAINING@", arr(training[1:6])),
    ("@TEAM1@", team[0]), ("@TEAM2@", team[1 % len(team)]), ("@SR2@", hero_sr[1 % len(hero_sr)]),
    ("@OFF1@", office[0]), ("@OFF2@", office[1 % len(office)]),
    ("@PR2@", printer[2 % len(printer)]), ("@LAP1@", laptop[1 % len(laptop)]), ("@TR7@", training[7 % len(training)]),
]
for tok, val in REPL:
    assert tok in IMG, tok
    IMG = IMG.replace(tok, val)
assert "@" not in IMG, "jeton restant"

txt = open(site, encoding="utf-8").read()
start = txt.index("/* ---- images professionnelles")
end = txt.index("/* ---- services & ingénieries SED ---- */")
txt = txt[:start] + IMG + "\n" + txt[end:]
open(site, "w", encoding="utf-8").write(txt)
print("IMG régénéré proprement")
