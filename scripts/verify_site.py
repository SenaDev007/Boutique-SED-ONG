#!/usr/bin/env python3
"""Vérification du site Boutique SED ONG : extraction JS + node --check + placeholders."""
import re, subprocess, sys, os

SRC = "/home/z/my-project/download/boutique-sed-ong.html"
html = open(SRC, encoding="utf-8").read()

# 1. Extract script blocks (skip JSON-LD none present; all are plain JS)
blocks = re.findall(r"<script>(.*?)</script>", html, re.S)
print(f"Blocks <script> found: {len(blocks)}")
ok = True
os.makedirs("/tmp/jscheck", exist_ok=True)
for i, b in enumerate(blocks):
    p = f"/tmp/jscheck/block{i}.js"
    open(p, "w", encoding="utf-8").write(b)
    r = subprocess.run(["node", "--check", p], capture_output=True, text=True)
    if r.returncode != 0:
        ok = False
        print(f"  ❌ block {i}: syntax error\n{r.stderr[:1500]}")
    else:
        print(f"  ✅ block {i}: {len(b)} chars OK")

# 2. Placeholder scan
bad_patterns = ["TODO", "XXX", "【", "】", "undefined", "NaN", "__", "**", "|---|"]
joined = html
issues = []
for pat in bad_patterns:
    for m in re.finditer(re.escape(pat), joined):
        ctx = joined[max(0, m.start()-60):m.end()+60].replace("\n", " ")
        issues.append((pat, ctx))
if issues:
    print("\n⚠️ Motifs suspects:")
    for pat, ctx in issues[:12]:
        print(f"  [{pat}] ...{ctx}...")
else:
    print("✅ Aucun placeholder / motif suspect dans le HTML")

# 3. Stats
n_prod = html.count('{id:"p')
n_cat = html.count('{slug:"')
print(f"\nStats: {len(html)/1024:.0f} Ko · ~{n_prod} produits · {n_cat} blocs catégorie(slug)")
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
