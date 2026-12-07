#!/usr/bin/env python3
"""Recherche d'images par lot parallèle. Usage: img_run.py <batch 1..5>"""
import json, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

OUT = "/home/z/my-project/scripts/img"

QUERIES = {
 1: [("hero-showroom", "modern computer store showroom interior with laptops displayed on shelves", 8),
     ("hero-workshop", "technician repairing laptop computer motherboard in IT workshop", 8),
     ("hero-network", "engineer installing network cables in server rack data center", 8)],
 2: [("cat-laptop", "laptop computer product photography white background", 10),
     ("cat-desktop", "desktop computer tower with monitor keyboard product photography", 8),
     ("cat-monitor", "computer monitor display screen product photography white background", 8),
     ("cat-printer", "office printer machine product photography white background", 10)],
 3: [("cat-toner", "printer ink toner cartridges product photography white background", 8),
     ("cat-scanner", "document scanner office equipment product photography", 6),
     ("cat-network", "wifi router and network switch equipment product photography", 8),
     ("cat-ups", "UPS uninterruptible power supply battery backup product photography", 8)],
 4: [("cat-projector", "video projector multimedia beamer product photography", 6),
     ("cat-storage", "external hard drive and SSD storage device product photography", 8),
     ("cat-accessory", "computer keyboard mouse and headset webcam accessories product photography", 10),
     ("svc-cctv", "technician installing CCTV security camera on building wall", 6)],
 5: [("svc-training", "computer training classroom with instructor and students", 8),
     ("about-team", "professional African IT team working in modern office", 6),
     ("pro-office", "modern business office with rows of desktop computers", 6)],
}

def search(name, q, count):
    for attempt in range(3):
        try:
            p = subprocess.run(["z-ai", "image-search", "-q", q, "-c", str(count),
                                "--gl", "us"],
                               capture_output=True, text=True, timeout=180)
            m = re.search(r"\{", p.stdout)
            if m:
                data = json.loads(p.stdout[p.stdout.index("{", m.start()):])
                if data.get("success") and data.get("results"):
                    BAD = ("alamy", "shutterstock", "dreamstime", "123rf", "istock",
                           "getty", "adobe stock", "depositphotos", "bigstock", "vecteezy", "stock.adobe")
                    urls = [r["original_url"] for r in data["results"]
                            if r.get("original_url") and not any(b in (r.get("source") or "").lower() for b in BAD)]
                    json.dump({"query": q, "urls": urls},
                              open(f"{OUT}/{name}.json", "w"), indent=1)
                    return name, len(urls)
        except Exception as e:
            err = str(e)
        time.sleep(15)
    return name, -1

batch = int(sys.argv[1])
with ThreadPoolExecutor(max_workers=4) as ex:
    for name, n in ex.map(lambda t: search(*t), QUERIES[batch]):
        print(f"{name}: {n} images" if n > 0 else f"{name}: ECHEC")
