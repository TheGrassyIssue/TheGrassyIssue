"""Indie 25: 3:2 hero crops for every brand on any edition/draft -> images/indie25/<slug>.jpg"""
import json, glob, os
from PIL import Image
CFG = json.load(open("data/indie25/heroes.json"))
ind = json.load(open("data/independence.json")); B = {x["slug"]: x for x in json.load(open("data/brands.json"))}
slugs = []
for f in sorted(glob.glob("data/indie25/editions/*.json") + glob.glob("data/indie25/drafts/*.json")):
    for s in json.load(open(f))["order"]:
        if s not in slugs: slugs.append(s)
for s in slugs:
    c = CFG.get(s, {})
    src = c.get("src") or "." + ((ind.get(s) or {}).get("img") or B[s]["img"])
    im = Image.open(src).convert("RGB")
    if c.get("box"):
        bx = c["box"]; W0, H0 = im.size; im = im.crop((int(bx[0]*W0), int(bx[1]*H0), int(bx[2]*W0), int(bx[3]*H0)))
    iw, ih = im.size; fx, fy = c.get("fx", .5), c.get("fy", .5)
    if iw / ih > 1.5:
        nw = int(ih * 1.5); x = int((iw - nw) * fx); im = im.crop((x, 0, x + nw, ih))
    else:
        nh = int(iw / 1.5); y = int((ih - nh) * fy); im = im.crop((0, y, iw, y + nh))
    w = min(1500, im.width); im = im.resize((w, int(w / 1.5)), Image.LANCZOS)
    im.save(f"images/indie25/{s}.jpg", quality=84, optimize=True, progressive=True)
print("ok", len(slugs))
