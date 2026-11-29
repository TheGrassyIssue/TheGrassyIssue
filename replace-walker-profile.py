#!/usr/bin/env python3
"""replace-walker-profile.py — retire the August Walker profile, 28 Nov 2026.
Lenny: "remove the orginal walker golf brand to know page and replace it with this one and also update the brand page".
- drops/walker-golf-the-par-tec-drop.html -> ../held-walker-profile/ (kept, not deleted); 301 in vercel.json to the revisit
- every live link to the old URL (pages, feed, data, builders) now points at /drops/brand-revisited-walker-golf-things
- removed from sitemap, post-thumbs, more-pins/more-pool, meta-overrides, link-fixes page lists
- brand page: the revisit becomes the Walker profile (brands.json url, brand-mentions profile flag); build-brands.py rebuilds it
Idempotent. Dry run by default.
"""
import json, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent
OLD, NEW = "/drops/walker-golf-the-par-tec-drop", "/drops/brand-revisited-walker-golf-things"
HELD = ROOT.parent / "held-walker-profile"

def main(apply_):
    changes = []
    src = ROOT / "drops/walker-golf-the-par-tec-drop.html"
    if src.exists():
        changes.append("move old profile to held-walker-profile/")
        if apply_:
            HELD.mkdir(exist_ok=True); shutil.move(str(src), HELD / src.name)
    v = json.loads((ROOT / "vercel.json").read_text())
    if not any(r["source"] == OLD for r in v["redirects"]):
        v["redirects"].append({"source": OLD, "destination": NEW, "permanent": True}); changes.append("redirect")
        if apply_: (ROOT / "vercel.json").write_text(json.dumps(v, indent=2, ensure_ascii=False) + "\n")
    # live pages + builders (skip research/, drafts/, held, iCloud ' 2' copies)
    pat = re.compile(re.escape(OLD) + r'(?![\w-])')
    for f in list(ROOT.glob("*.py")) + list(ROOT.glob("drops/*.html")) + list(ROOT.glob("brands/*.html")) + \
             list(ROOT.glob("feed/*.html")) + [ROOT / "index.html", ROOT / "ig.html"]:
        if re.search(r" \d+\.\w+$", f.name) or f.name == "replace-walker-profile.py" or not f.exists():
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        if pat.search(t):
            changes.append(f"links: {f.relative_to(ROOT)}")
            if apply_: f.write_text(pat.sub(NEW, t), encoding="utf-8")
    # sitemap
    sm = (ROOT / "sitemap.xml").read_text()
    sm2 = re.sub(r"<url>\s*<loc>https://thegrassyissue\.com" + re.escape(OLD) + r"</loc>.*?</url>\n?", "", sm, flags=re.S)
    if sm2 != sm:
        changes.append("sitemap")
        if apply_: (ROOT / "sitemap.xml").write_text(sm2)
    # data files
    def edit(name, fn):
        p = ROOT / "data" / name; d = json.loads(p.read_text()); d2 = fn(json.loads(p.read_text()))
        if d2 != d:
            changes.append(f"data/{name}")
            if apply_: p.write_text(json.dumps(d2, indent=1, ensure_ascii=False))
    edit("post-thumbs.json", lambda d: {k: v for k, v in d.items() if k != OLD})
    def pins(d):
        d.pop(OLD, None)
        for k, v in d.items():
            if isinstance(v, list): d[k] = [NEW if x == OLD else x for x in v if not (x == OLD and (NEW in v or k == NEW))]
        return d
    edit("more-pins.json", pins)
    def pool(d):
        if isinstance(d, list): return [x for x in d if (x.get("u", x.get("url")) if isinstance(x, dict) else x) != OLD]
        return {k: v for k, v in d.items() if k != OLD}
    edit("more-pool.json", pool)
    edit("meta-overrides.json", lambda d: {k: v for k, v in d.items() if k != "drops/walker-golf-the-par-tec-drop.html"})
    def lf(d):
        if isinstance(d, dict):
            for k, v in list(d.items()):
                if k == "pages" and isinstance(v, list):
                    d[k] = [x for x in v if x != "walker-golf-the-par-tec-drop"]
                else:
                    lf(v)
        elif isinstance(d, list):
            for x in d: lf(x)
        return d
    edit("link-fixes.json", lf)
    def mentions(d):
        L = [x for x in d.get("walker-golf-things", []) if x["url"] != OLD]
        for x in L: x["profile"] = (x["url"] == NEW)
        d["walker-golf-things"] = sorted(L, key=lambda x: x["url"] != NEW)
        return d
    edit("brand-mentions.json", mentions)
    def brands(d):
        for b in (d if isinstance(d, list) else d["brands"]):
            if b["slug"] == "walker-golf-things": b["url"] = NEW
        return d
    edit("brands.json", brands)
    print("\n".join("  " + c for c in changes) or "  nothing to do")
    if not apply_: print("  dry run — pass --apply")

if __name__ == "__main__":
    main("--apply" in sys.argv)
