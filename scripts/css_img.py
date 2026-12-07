#!/usr/bin/env python3
"""part1 : CSS des images et des pages Services/Formations."""
p = "/home/z/my-project/scripts/site_parts/part1_head.html"
txt = open(p, encoding="utf-8").read()

CSS = """
/* ============ IMAGES & NOUVELLES PAGES ============ */
.slide{position:relative;overflow:hidden}
.slide .s-txt{position:relative;z-index:2}
.sbg{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;transition:opacity .9s ease;z-index:0}
.slide.on .sbg{opacity:1;animation:kenburns 18s ease-out forwards}
@keyframes kenburns{from{transform:scale(1.07)}to{transform:scale(1)}}
.thumb,.thumb-mini,.gmain{position:relative;overflow:hidden}
.thumb svg,.thumb-mini svg,.gmain svg{position:relative;z-index:0}
.timg,.gimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1}
.gallery .gmain .gimg{transition:transform .45s ease}
.gallery .gmain:hover .gimg{transform:scale(1.6)}
.gallery .gmain .zoom-hint{z-index:2}
.cat-tile .cimg{display:block;position:relative;height:104px;border-radius:12px;overflow:hidden;margin-bottom:10px;background:var(--primary-soft)}
.cat-tile .cimg svg{position:absolute;inset:0;margin:auto;width:32px;height:32px;color:var(--primary);z-index:0}
.cat-tile .cimg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1;transition:transform .35s ease}
.cat-tile:hover .cimg img{transform:scale(1.07)}
.bimg{position:relative;overflow:hidden}
.bimg .bimg-in{position:absolute;inset:0;background-size:cover;background-position:center;z-index:1}
.imgband{position:relative;border-radius:var(--radius);overflow:hidden;color:#fff;padding:clamp(26px,4vw,44px);background-size:cover;background-position:center;margin:14px 0 26px}
.imgband h2{font-size:clamp(20px,3vw,28px);margin:12px 0 8px}
.imgband .chip{margin-bottom:2px}
.chip{background:var(--primary-soft);color:var(--primary);font-size:12px;font-weight:800;padding:4px 12px;border-radius:999px;display:inline-block}
.chip.g{background:rgba(31,157,111,.16);color:var(--green)}
.svc-grid,.fm-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.svcard,.fmcard{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);display:flex;flex-direction:column;transition:transform .25s cubic-bezier(.22,.61,.36,1),box-shadow .25s ease,border-color .25s ease}
.svcard:hover,.fmcard:hover{transform:translateY(-3px);box-shadow:var(--shadow-lg);border-color:var(--primary)}
.svimg,.fmimg{height:150px;background-size:cover;background-position:center;position:relative}
.svimg::after,.fmimg::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,rgba(8,14,28,.4))}
.svb{padding:16px 18px 18px;display:flex;flex-direction:column;gap:10px;flex:1}
.svtitle{display:flex;align-items:center;gap:9px;font-size:15.5px}
.svtitle svg{color:var(--primary);flex-shrink:0}
.svpts{display:flex;flex-direction:column;gap:6px;font-size:13px;color:var(--muted)}
.svpts svg{color:var(--green);width:14px;height:14px;flex-shrink:0;margin-top:1px}
.svpts>span{display:flex? }
.svpts span{display:inline-flex;align-items:flex-start;gap:7px}
.svchips{display:flex;gap:8px;flex-wrap:wrap}
.svbtns{display:flex;gap:8px;margin-top:auto;align-items:center;flex-wrap:wrap}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.step{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:18px 14px;text-align:center;box-shadow:var(--shadow)}
.step .n{width:30px;height:30px;border-radius:50%;background:var(--primary);color:#fff;font-weight:800;display:grid;place-items:center;margin:0 auto 10px;font-size:14px}
.step svg{width:26px;height:26px;color:var(--primary);margin-bottom:8px}
.step b{display:block;margin-bottom:4px;font-size:14px}
.home-svc{display:grid;grid-template-columns:1.15fr .85fr;gap:18px;align-items:stretch}
.hsvc{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1px solid var(--border);border-radius:12px;background:var(--card);margin-top:10px;transition:transform .2s ease,border-color .2s ease,box-shadow .2s ease}
.hsvc:hover{border-color:var(--primary);transform:translateX(4px);box-shadow:var(--shadow)}
.hsvc .hsvc-ic{width:38px;height:38px;border-radius:10px;background:var(--primary-soft);color:var(--primary);display:grid;place-items:center;flex-shrink:0}
.hsvc>svg:last-child{margin-left:auto;color:var(--primary);width:16px;height:16px;flex-shrink:0}
.fm-teaser{position:relative;border-radius:var(--radius);padding:26px;color:#fff;display:flex;flex-direction:column;gap:10px;background-size:cover;background-position:center;overflow:hidden;justify-content:flex-end;min-height:320px;transition:transform .25s ease,box-shadow .25s ease}
.fm-teaser:hover{transform:translateY(-3px);box-shadow:var(--shadow-lg)}
.fm-teaser h3{font-size:clamp(19px,2.4vw,24px)}
.fm-teaser p{opacity:.94;font-size:14px;max-width:420px}
.fm-teaser .btn{align-self:flex-start;margin-top:6px}
.fchip{position:absolute;top:14px;left:14px;background:rgba(255,255,255,.94);color:var(--primary);font-size:12px;font-weight:800;padding:5px 13px;border-radius:999px}
.cart-table.fm-tbl td{vertical-align:middle}
@media (max-width:980px){ .svc-grid,.fm-grid{grid-template-columns:repeat(2,1fr)} .home-svc{grid-template-columns:1fr} .fm-teaser{min-height:240px} }
@media (max-width:640px){ .svc-grid,.fm-grid{grid-template-columns:1fr} .steps{grid-template-columns:repeat(2,1fr)} }
</style>"""

old = "</style>"
assert txt.count(old) == 1
txt = txt.replace(old, CSS)
open(p, "w", encoding="utf-8").write(txt)
print("CSS images + pages ajouté")
