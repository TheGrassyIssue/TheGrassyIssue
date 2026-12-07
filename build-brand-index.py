#!/usr/bin/env python3
"""/brands — the field-guide Brand Index (approved from mockups/brand-index.html,
2026-09-14). Rewrites brands/index.html IN PLACE, keeping the site's own head,
weather banner, nav, footer, mobile-menu / search / analytics scripts, and
replacing only the page body. Idempotent.

RUN ORDER: this must be the LAST step after build-brands.py + its header
chain (apply-header → type scripts → fix-mobile-menu → add-nav-search-box →
install-search brands/* → fix-mobile-nav → sync-brand-sitemap), because
build-brands.py regenerates brands/index.html in the OLD design every run.
    python3 build-brand-index.py --apply

Data: site/data/brands.json is the source of truth; card images are the ones
build-brands.py resolved into the page it just wrote (first slide of each
.bi-card), so the two designs never disagree on a brand's photo.

Editorial choices (change here, not in brands.json):
  MATERIAL   — DRAFT "material-forward" list; not a brands.json tag yet.
  PICKS      — the TGI PICKS list. Asserts every slug exists. Eleven, on
               purpose; see the note above the list before "fixing" the count.
  VIBES      — the six tiles + their images. TGI PICKS is one of them as of
               2026-09-21, in the slot MATERIAL FORWARD used to hold.
  INTERRUPT  — where the editorial cuts fall (card index) and their images.
  Start Here was removed at Lenny's request (2026-09-14).

Copy rules: no "worth" (headline is "N brands to know."); no verdicts on
brands; counts are computed, never typed.

CSS is scoped under #bx and the three class names that collide with the site
sheet (.hero, .hero-img, .on) are renamed (.bx-hero, .bx-hero-img, .is-on).
"""
import json, re, os, html, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "brands", "index.html")
brands = json.load(open(os.path.join(ROOT, "data", "brands.json"), encoding="utf-8"))
page = open(SRC, encoding="utf-8").read()

# ---- images: from the old-design cards if present, else the previous bx build ----
cards = {}
for m in re.finditer(r'<div class="bi-card"[^>]*>(.*?)<a class="bi-covlink"', page, re.S):
    body = m.group(1)
    slug = re.search(r'href="/brands/([^"]+)"', body).group(1)
    img = re.search(r'<img src="([^"]+)"', body)
    cards[slug] = img.group(1) if img else None
if not cards:  # re-run on an already-converted page
    for m in re.finditer(r'<a class="bc" href="/brands/([^"]+)"[^>]*>.*?<img src="([^"]+)"', page, re.S):
        cards[m.group(1)] = m.group(2)
assert len(cards) >= len(brands) - 5, f"only {len(cards)} card images found"

CATL = {"apparel":"Apparel","equipment":"Clubs","bags":"Bags","headcovers":"Headcovers",
        "headwear":"Headwear","accessories":"Accessories","grips":"Grips","art":"Art","community":"Community"}
REGL = {"usa":"USA","texas":"Texas","australia":"Australia","japan":"Japan","europe":"Europe","world":"Elsewhere"}
TAGL = {"quiet-luxury":"Quiet","material-forward":"Material forward","made-by-hand":"Made by hand",
        "muni-energy":"Muni energy","gorpcore":"Gorpcore","design-nerd":"Design nerd",
        "loud-on-purpose":"Loud on purpose","post-round-friendly":"Post-round friendly",
        "collab-machine":"Collab machine","independent":"Independent","range-rat":"Range rat",
        "course-merch":"Course merch","member-guest":"Member-guest","dad-golf":"Dad golf",
        "collector":"Collector","loud":"Loud"}
MATERIAL = ["sentinel-golf","inside-story","manors","evnroll","piretti","p53","lamb-crafted","takomo-golf","sun-mountain"]
# LAST UPDATED (Lenny, 22 Oct 2026: "filter the brands in order of being updated
# or included in a post"). A brand's date is the newest of: the day it joined the
# Index ("added") and the dateModified/datePublished of every post on its coverage
# page (data/brand-mentions.json). The full list defaults to newest first; A–Z is
# one click away and the letter bar switches to it before jumping.
_MENT = json.load(open(os.path.join(ROOT, "data", "brand-mentions.json"), encoding="utf-8"))
_pdate = {}
def _post_date(url):
    if url in _pdate: return _pdate[url]
    f = os.path.join(ROOT, url.split("#")[0].lstrip("/") + ".html"); d = ""
    if os.path.exists(f):
        h = open(f, encoding="utf-8", errors="ignore").read()
        m = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})', h) or re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})', h) \
            or re.search(r'article:(?:modified|published)_time" content="(\d{4}-\d{2}-\d{2})', h)
        d = m.group(1) if m else ""
    _pdate[url] = d; return d
def last_updated(b):
    ds = [b.get("added") or ""] + [_post_date(m["url"]) for m in _MENT.get(b["slug"], [])]
    return max(ds) if any(ds) else ""
recent = sorted(brands, key=lambda b: b["added"], reverse=True)[:12]
NEW = {b["slug"] for b in recent}

data = []
for b in sorted(brands, key=lambda x: x["name"].lower().lstrip("&")):
    img = b.get("img") or cards.get(b["slug"])
    assert img, f"no image for {b['slug']}"
    assert os.path.exists(ROOT + img), f"missing file {img}"
    tags = list(b["tags"]) + (["material-forward"] if b["slug"] in MATERIAL else [])
    data.append({"slug": b["slug"], "name": b["name"], "loc": b["loc"],
                 "cat": CATL.get(b["cats"][0], b["cats"][0]) if b["cats"] else "",
                 "cats": b["cats"], "regions": b["regions"], "tags": tags, "line": b["line"],
                 "img": img, "url": f"/brands/{b['slug']}", "new": b["slug"] in NEW, "upd": last_updated(b)})
data.sort(key=lambda d: d["upd"], reverse=True)  # stable: ties stay alphabetical
N = len(data)
by = {d["slug"]: d for d in data}
def count(pred): return sum(1 for d in data if pred(d))

# TGI PICKS — the editorial selection. Revised 21 September 2026 with Lenny:
# out went Criquet, Edel, Clint Orms and Forden; in came Gumtree, Mogshade and
# Metalwood. Forden was the clearest cut — one post of coverage on the whole
# site, which is not enough to stand behind "we'd spend our money on it". The
# three additions close the headcover gap: it was the site's deepest category
# and had no representation here at all.
#
# ELEVEN, NOT TWELVE, AND THAT IS DELIBERATE. Lenny's call — a twelfth was
# offered and declined. Nothing on the page types the number, and the count in
# the tile is computed, so this list is free to grow or shrink. Do not "round it
# up" to a dozen; an extra name nobody argued for is how a picks list stops
# meaning anything.
PICKS = ["sentinel-golf", "mackenzie", "sugarloaf-social-club", "kingfisher-golf",
         "quiet-golf", "manors", "birds-of-condor", "cloud-and-wind-golf",
         "gumtree-golf", "mogshade", "metalwood-studio"]
missing = [p for p in PICKS if p not in by]
assert not missing, f"PICKS not in brands.json: {missing}"
assert len(set(PICKS)) == len(PICKS), "duplicate slug in PICKS"

# THE PICKS TILE REPLACED "MATERIAL FORWARD" (Lenny, 21 September 2026). Two
# reasons it was the one to go: its list was nine slugs hand-typed into MATERIAL
# below and never promoted to a real tag, and its button was the only one of the
# six pointing at "#directory" instead of a page — every other tile is a
# crawlable route. The material-forward TAG is untouched; it still chips on the
# cards and still appears in the filter drawer, so nothing was actually removed
# from the page, only from this row.
#
# TGI PICKS also used to run as an editorial band after the 66th card, which is
# far enough down that essentially nobody reached it. That band is gone — this
# tile is where it lives now. Its "#picks" deep link is handled in the hash
# block at the bottom of the JS; if you remove that, this tile becomes a link to
# nowhere for anyone arriving from outside.
# THE 25 BEST INDEPENDENT GOLF BRANDS — a vibe tile (Lenny, 24 Sep 2026: "put it
# into the index"). Its page is built by build-best-independent.py; this ranks
# the same way (mention count, verified independents only) so the tile's count
# and image cannot disagree with the page. It spans the whole row, which also
# keeps the grid even with seven tiles.
_ind = {k: v for k, v in json.load(open(os.path.join(ROOT, "data", "independence.json"), encoding="utf-8")).items()
        if isinstance(v, dict) and v.get("status") in ("independent", "editor-pick") and not v.get("monthly_only")}
_men = json.load(open(os.path.join(ROOT, "data", "brand-mentions.json"), encoding="utf-8"))
# Indie 25 (Dec 2026): the tile now follows the live monthly edition's order, so the
# tile's set, count and image always match /brands/best-independent-golf-brands.
import glob as _glob, datetime as _dt
_eds = sorted((json.load(open(f, encoding="utf-8")) for f in _glob.glob(os.path.join(ROOT, "data", "indie25", "editions", "*.json"))),
              key=lambda e: e["published"])
_live = [e for e in _eds if e["published"] <= _dt.date.today().isoformat()]
_bys = {d["slug"]: d for d in data}
if _live:
    _ED = _live[-1]
    _best = [_bys[s] for s in _ED["order"] if s in _bys][:25]
    _ind.update({s: json.load(open(os.path.join(ROOT, "data", "independence.json"), encoding="utf-8"))[s] for s in _ED["order"] if s not in _ind})
else:
    _ED = None
    _best = sorted((d for d in data if d["slug"] in _ind),
                   key=lambda d: (-len(_men.get(d["slug"], [])), re.sub(r"&[a-z]+;", "", d["name"]).lower()))[:25]
assert len(_best) == 25, "fewer than 25 verified independents"
BEST25 = {d["slug"] for d in _best}
BEST_IMG = _ind[_best[0]["slug"]].get("img") or _best[0]["img"]

VIBES = [
  ("best25",   "THE INDIE 25", "The best independent golf brands right now. Our ranking, updated every month.", ("SEE THE " + _ED["label"].split()[0].upper() + " LIST →") if _ED else "SEE THE 2026 LIST →", BEST_IMG, "/brands/best-independent-golf-brands", lambda d: d["slug"] in BEST25),
  ("quiet",    "QUIET",            "Understated. Considered. No giant logos.",                "QUIET LUXURY →",      "/images/quiet-golf/cardroom-corduroy-jacket-a2.jpg", "/brands/tag/quiet-luxury", lambda d: "quiet-luxury" in d["tags"]),
  ("picks",    "TGI PICKS",        "The brands we&rsquo;d actually spend our money on.",       "SEE THE PICKS →",     "/images/ny-trip/bethpage-bag.jpg", "/brands#picks", lambda d: d["slug"] in PICKS),
  ("made",     "MADE",             "Small shops. Real hands. Limited quantities.",             "MADE BY HAND →",      "/images/texas-brands/artisan-3.jpg", "/brands/tag/made-by-hand", lambda d: "made-by-hand" in d["tags"]),
  ("muni",     "MUNI",             "More parking-lot beer than member-guest.",                "MUNI ENERGY →",       "/images/lions/hole16.jpg", "/brands/tag/muni-energy", lambda d: "muni-energy" in d["tags"]),
  ("outdoors", "OUTDOORS",         "Golf meets climbing, camping and trail culture.",         "GORPCORE →",          "/images/sentinel-golf/basecamp-walker-black-dyneema-0.jpg", "/brands/tag/gorpcore", lambda d: "gorpcore" in d["tags"]),
  ("new",      "NEW",              "Recently added to the Index.",                             "NEW TO THE INDEX →",  by[recent[0]["slug"]]["img"], "/brands/attr/new-to-index", lambda d: d["new"]),
]
INTERRUPT = [
  (12, "FROM TEXAS", "Golf stuff being made in our backyard.", "EXPLORE TEXAS →", "/images/texas-brands/hero-texas-brands.jpg", "region:texas"),
  (36, "FROM JAPAN", "Golf culture looks different over here.", "EXPLORE JAPAN →", "/images/japan-golf/itobori-copper-wedge.jpg", "region:japan"),
]
assert not any(k == "TGI PICKS" for _, k, _, _, _, _ in INTERRUPT), \
    "TGI PICKS is a vibe tile now — having it as an editorial band too shows it twice"
for _, _, _, _, img, _, _ in VIBES: assert os.path.exists(ROOT + img), img
for _, _, _, _, img, _ in INTERRUPT: assert os.path.exists(ROOT + img), img
HERO_IMG = "/images/lions/dusk.jpg"; assert os.path.exists(ROOT + HERO_IMG)
# THE SIGNUP ENDPOINT IS A CONSTANT NOW, NOT SCRAPED.
#
# This used to read the Apps Script URL out of index.html with a regex and
# .group(1) it straight into a variable. That worked only for as long as the
# homepage happened to contain a newsletter form. On 21 September 2026 the
# homepage pop-up was removed (remove-newsletter-popup.py) because it was not
# getting traction, the last occurrence of the URL on that page went with it,
# and this line started raising AttributeError on None — which took /brands
# down with it. The build could not run at all, so Late Nine could not appear
# on the index, which is how the breakage surfaced: not as an error anyone saw,
# but as a brand quietly missing from a page.
#
# The /brands signup (#bx-nl-email) is its own form and was never part of the
# pop-up, so it still needs this URL. Scraping one page's markup for another
# page's configuration was the actual defect; a page is not a config file.
# The value below is the one live on the deployed /brands page and the one
# preserved in remove-newsletter-popup.py's docstring — the two were compared
# and are identical.
ENDPOINT = ("https://script.google.com/macros/s/"
            "AKfycbwY5Q8KyPZssb0m1PHiDdBzEZhWERESK1W8XFduRsWvNFSRhwwxDtjxzo8tElys9H8d"
            "/exec")

def esc(s): return html.escape(s, quote=True)

_SOC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data/brand-socials.json")))

def card(d):
    tags = [t for t in d["tags"] if t in ("quiet-luxury","material-forward","made-by-hand","muni-energy","gorpcore","design-nerd")][:2] \
           or [t for t in d["tags"] if t in TAGL][:1]
    tg = "".join(f'<span class="tag">{TAGL[t].upper()}</span>' for t in tags)
    meta = " · ".join(x for x in (esc(d["loc"].upper().strip("— -")), esc(d["cat"].upper())) if x)
    text = (d["name"]+" "+d["loc"]+" "+d["line"]+" "+" ".join(TAGL.get(t,t) for t in d["tags"])+" "+" ".join(CATL.get(c,c) for c in d["cats"])).lower()
    # 27 Oct: Lenny couldn't find We Hit Fairways — brands style themselves as one word (WEHITFAIRWAYS.COM, GrindCity),
    # so also index the name with no spaces/punctuation and the brand's own domain.
    text += " " + re.sub(r"[^a-z0-9]", "", d["name"].lower()) + " " + _SOC.get(d["slug"], {}).get("website", "").lower().replace("https://", "").replace("http://", "").replace("www.", "").strip("/")
    pl = re.sub(r"\s+", " ", re.sub(r"&[a-z]+;|&#\d+;", "", d["name"])).strip()
    return (f'<a class="bc" href="{d["url"]}" data-slug="{d["slug"]}" data-letter="{d["name"].lstrip("&").strip()[0].upper()}" data-upd="{d["upd"]}" data-az="{esc(d["name"].lstrip("&").strip().lower())}" '
            f'data-cats="{" ".join(d["cats"])}" data-regions="{" ".join(d["regions"])}" '
            f'data-tags="{" ".join(d["tags"])}{" __new" if d["new"] else ""}" data-text="{esc(text)}">'
            f'<div class="bc-img"><img src="{esc(d["img"])}" alt="{esc(pl)}" loading="lazy"><span class="bc-view">VIEW BRAND →</span></div>'
            f'<div class="bc-body"><div class="bc-name">{esc(d["name"])}</div><div class="bc-meta">{meta}</div>'
            f'<p class="bc-line">{esc(d["line"])}</p><div class="bc-tags">{tg}</div></div></a>')

def interruption(kicker, title, cta, img, key):
    return (f'<section class="cut" data-key="{key}"><div class="cut-img"><img src="{img}" alt="" loading="lazy"></div>'
            f'<div class="cut-body"><div class="eyebrow">EDITORIAL</div><h2 class="cut-h">{kicker}</h2>'
            f'<p class="cut-p">{title}</p><a class="cta" href="#directory" data-jump="{key}">{cta}</a></div></section>')

ipos = {p: (k, t, c, i, key) for p, k, t, c, i, key in INTERRUPT}
grid = []
for i, d in enumerate(data):
    if i in ipos: grid.append('</div>' + interruption(*ipos[i]) + '<div class="grid">')
    grid.append(card(d))
GRID = '<div class="grid">' + "".join(grid) + '</div>'
letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
have = {d["name"].lstrip("&").strip()[0].upper() for d in data}
AZ = "".join(f'<button class="az{"" if L in have else " off"}" data-letter="{L}"{"" if L in have else " disabled"}>{L}</button>' for L in letters)
# "SIX WAYS IN" was typed into the section header, which is exactly the kind of
# number the copy rules say to compute. It happened to stay true through this
# change only because a tile was swapped rather than added; the next person to
# add one would have shipped a header that lied. Derived now.
WORDS = {3: "THREE", 4: "FOUR", 5: "FIVE", 6: "SIX", 7: "SEVEN", 8: "EIGHT", 9: "NINE"}
WAYS_IN = WORDS.get(len(VIBES), str(len(VIBES)))
VIBE_HTML = "".join(
    f'<a class="vibe" href="{href}" data-vibe="{k}"><div class="vibe-img"><img src="{img}" alt="" loading="lazy"></div>'
    f'<div class="vibe-body"><div class="vibe-name">{name}</div><p class="vibe-p">{desc}</p>'
    f'<div class="vibe-foot"><span class="cta">{cta}</span><span class="mono dim">{count(pred)} BRANDS</span></div></div></a>'
    for k, name, desc, cta, img, href, pred in VIBES)
def fgroup(title, items, kind):
    return (f'<div class="fg"><div class="fg-h">{title}</div>' +
            "".join(f'<label class="fo"><input type="checkbox" data-kind="{kind}" value="{v}"><span>{l}</span>'
                    f'<em>{count(lambda d, v=v, kind=kind: v in d[kind])}</em></label>' for v, l in items) + '</div>')
FILTERS = (fgroup("PRODUCT", list(CATL.items()), "cats")
         + fgroup("VIBE", [(k, TAGL[k]) for k in ["quiet-luxury","material-forward","made-by-hand","muni-energy","gorpcore","design-nerd","loud-on-purpose","post-round-friendly"]], "tags")
         + fgroup("LOCATION", list(REGL.items()), "regions"))

CSS = r"""
<style id="bx-css">
#bx{--bx-paper:#F4F1EA;--bx-paper2:#ECE8DF;--bx-ink:#141414;--bx-ink60:rgba(20,20,20,.62);--bx-ink30:rgba(20,20,20,.3);--bx-rule:rgba(20,20,20,.16);--bx-grass:#2D4A2B;--bx-serif:'Editors Note Text',Georgia,serif;--bx-mono:'JetBrains Mono',ui-monospace,Menlo,monospace;--bx-gutter:clamp(20px,3.2vw,44px);--bx-max:1440px;
  background:var(--bx-paper);color:var(--bx-ink);font-family:var(--bx-serif);font-size:16px;line-height:1.5}
#bx *{box-sizing:border-box}#bx h1,#bx h2,#bx h3,#bx p{margin:0}#bx a{color:inherit;text-decoration:none;border-bottom:0}
#bx img{display:block;width:100%;height:100%;object-fit:cover}
#bx .wrap{max-width:var(--bx-max);margin:0 auto;padding:0 var(--bx-gutter)}
#bx .mono{font-family:var(--bx-mono);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase}
#bx .dim{color:var(--bx-ink60)}#bx .eyebrow{font-family:var(--bx-mono);font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--bx-grass)}
#bx .cta{font-family:var(--bx-mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;border-bottom:1px solid var(--bx-ink);padding-bottom:3px;display:inline-block;width:max-content}
#bx h1,#bx h2,#bx h3{font-weight:700;letter-spacing:-.01em;line-height:1;font-family:var(--bx-serif)}
#bx .bx-hero{padding:clamp(48px,7vh,100px) 0 clamp(44px,6vh,80px)}
#bx .bx-hero .wrap{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(32px,5vw,80px);align-items:center}
#bx .bx-hero h1{font-size:clamp(52px,7.4vw,112px);letter-spacing:-.025em;line-height:.92;margin:24px 0 24px}
#bx .bx-hero h1 em{font-style:italic;font-weight:400}
#bx .bx-hero p{font-size:clamp(17px,1.35vw,20px);line-height:1.45;max-width:38ch;color:var(--bx-ink60)}
#bx .search{margin:2px 0 26px;border-bottom:1.5px solid var(--bx-ink);display:flex;align-items:center;gap:14px;padding-bottom:12px;max-width:560px}
#bx .search input{flex:1;background:transparent;border:0;outline:0;font-family:var(--bx-serif);font-size:22px;color:var(--bx-ink);border-radius:0;-webkit-appearance:none;padding:0}
#bx .search input::placeholder{color:var(--bx-ink30)}
#bx .search .k{font-family:var(--bx-mono);font-size:10px;letter-spacing:.12em;color:var(--bx-ink60);border:.5px solid var(--bx-rule);padding:4px 7px}
#bx .modes{margin-top:22px;display:flex;gap:28px}#bx .modes button{background:none;border:0;cursor:pointer;font-family:var(--bx-mono);font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--bx-ink);padding:0 0 4px;border-bottom:1px solid transparent}
#bx .modes button:hover{border-bottom-color:var(--bx-ink)}
#bx .bx-hero-img{aspect-ratio:4/5;background:var(--bx-paper2);position:relative}
#bx .bx-hero-img .cap{position:absolute;left:14px;bottom:12px;color:rgba(244,241,234,.8);font-family:var(--bx-mono);font-size:9.5px;letter-spacing:.16em;text-transform:uppercase}
#bx .bx-hero-img img{filter:saturate(.9) contrast(1.02)}
#bx .sec{padding:clamp(52px,7vh,90px) 0 0}
#bx .sh{display:flex;align-items:baseline;justify-content:space-between;border-top:1px solid var(--bx-ink);padding-top:18px;margin-bottom:34px;gap:20px}
#bx .sh h2{font-size:clamp(28px,3vw,42px)}#bx .sh .sub{font-family:var(--bx-mono);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--bx-ink60)}
#bx .vibes{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(18px,2vw,32px)}
#bx .vibe{display:flex;flex-direction:column;gap:14px}#bx .vibe-img{aspect-ratio:4/3;overflow:hidden;background:var(--bx-paper2)}
#bx .vibe-img img{transition:transform 1.4s cubic-bezier(.2,.7,.2,1);filter:saturate(.92)}#bx .vibe:hover .vibe-img img{transform:scale(1.03)}
#bx .vibe-name{font-family:var(--bx-mono);font-size:13px;letter-spacing:.22em;font-weight:500}
#bx .vibe-p{font-size:16px;color:var(--bx-ink60);margin:4px 0 8px}#bx .vibe-foot{display:flex;justify-content:space-between;align-items:baseline}
#bx .dir-tools{display:flex;flex-direction:column;gap:18px;margin-bottom:30px}
#bx .azbar{display:flex;flex-wrap:wrap;gap:2px}
#bx .az{background:none;border:0;cursor:pointer;font-family:var(--bx-mono);font-size:12px;letter-spacing:.1em;width:34px;height:34px;color:var(--bx-ink);border-bottom:1px solid transparent}
#bx .az:hover{border-bottom-color:var(--bx-ink)}#bx .az.off{color:var(--bx-ink30);cursor:default}
#bx .dir-state{display:flex;justify-content:space-between;align-items:center;gap:20px;font-family:var(--bx-mono);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--bx-ink60);min-height:20px}
#bx .dir-state b{color:var(--bx-ink);font-weight:500}#bx .bx-sort button{border-bottom-color:transparent!important;color:var(--bx-ink60)!important}#bx .bx-sort button.on,#bx .bx-sort button:hover{border-bottom-color:var(--bx-ink)!important;color:var(--bx-ink)!important}#bx .bx-sort [data-open-filter]{color:var(--bx-ink)!important;border-bottom-color:var(--bx-ink)!important}#bx .dir-state button{background:none;border:0;cursor:pointer;font:inherit;color:var(--bx-ink);border-bottom:1px solid var(--bx-ink);padding:0 0 2px;letter-spacing:inherit;text-transform:inherit}
#bx .grid{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(22px,2.4vw,36px) clamp(16px,1.6vw,26px);padding-bottom:40px}
#bx .bc{display:flex;flex-direction:column;gap:12px}#bx .bc.hide{display:none}
/* .bc-body and .vibe-body are the text halves of their cards. They looked like
   they needed no rule — every child is styled and the parent flex gap does the
   spacing — so they shipped without one, which verify-post correctly flagged
   (house rule: every class used has a CSS rule). min-width:0 is the right rule
   rather than a placeholder: a flex child defaults to min-width:auto, so a long
   unbroken brand name would push the card wider than its column instead of
   wrapping. Costs nothing on the other 131. */
#bx .bc-body{min-width:0}
#bx .vibe-body{min-width:0}
#bx .vibe[data-vibe="best25"]{grid-column:1/-1;display:grid;grid-template-columns:1.35fr 1fr;gap:clamp(20px,3vw,48px);align-items:center;padding-bottom:clamp(8px,1.5vw,18px);border-bottom:1px solid var(--bx-rule)}
#bx .vibe[data-vibe="best25"] .vibe-img{aspect-ratio:16/9}
#bx .vibe[data-vibe="best25"] .vibe-name{font-size:15px}
#bx .vibe[data-vibe="best25"] .vibe-p{font-size:clamp(18px,1.6vw,22px);max-width:30ch}
@media(max-width:640px){#bx .vibe[data-vibe="best25"]{grid-template-columns:1fr}}
#bx .bc-img{aspect-ratio:4/5;overflow:hidden;background:var(--bx-paper2);position:relative}
#bx .bc-img img{transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}#bx .bc:hover .bc-img img{transform:scale(1.035)}
#bx .bc-view{position:absolute;left:12px;bottom:10px;background:var(--bx-paper);padding:6px 9px;font-family:var(--bx-mono);font-size:9.5px;letter-spacing:.16em;opacity:0;transform:translateY(4px);transition:all .35s}
#bx .bc:hover .bc-view{opacity:1;transform:none}
#bx .bc-name{font-size:19px;font-weight:700;letter-spacing:-.01em;line-height:1.1}
#bx .bc-meta{font-family:var(--bx-mono);font-size:9.5px;letter-spacing:.14em;color:var(--bx-ink60);margin-top:4px}
#bx .bc-line{font-size:14.5px;line-height:1.45;color:var(--bx-ink);opacity:.82;margin-top:8px}
#bx .bc-tags{margin-top:10px;display:flex;gap:6px;flex-wrap:wrap}
#bx .tag{font-family:var(--bx-mono);font-size:9px;letter-spacing:.14em;border:.5px solid var(--bx-grass);color:var(--bx-grass);padding:3px 7px}
#bx .cut{display:grid;grid-template-columns:1.2fr 1fr;gap:clamp(24px,3vw,56px);align-items:center;margin:36px 0 70px;border-top:1px solid var(--bx-ink);border-bottom:1px solid var(--bx-ink);padding:36px 0}
#bx .cut-img{aspect-ratio:3/2;overflow:hidden;background:var(--bx-paper2)}#bx .cut-img img{filter:saturate(.9)}
#bx .cut-body{display:flex;flex-direction:column;gap:16px}#bx .cut-h{font-size:clamp(40px,5vw,72px);letter-spacing:-.02em}
#bx .cut-p{font-size:clamp(18px,1.5vw,22px);color:var(--bx-ink60);max-width:32ch}#bx .cut.hide{display:none}
#bx .zero{display:none;font-family:var(--bx-serif);font-style:italic;font-size:18px;color:var(--bx-ink60);padding:10px 0 60px}#bx .zero.show{display:block}
#bx .submit{border-top:1px solid var(--bx-ink);margin-top:20px;padding:56px 0 64px;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:end}
#bx .submit h2{font-size:clamp(30px,3.4vw,48px);margin-top:14px}#bx .submit p{color:var(--bx-ink60);font-size:17px;max-width:40ch;margin-top:12px}
#bx .nl{background:var(--bx-grass);color:var(--bx-paper);padding:clamp(64px,9vh,120px) 0}
#bx .nl .wrap{display:grid;grid-template-columns:1.2fr 1fr;gap:48px;align-items:end}
#bx .nl h2{font-size:clamp(40px,5.4vw,84px);letter-spacing:-.02em;line-height:.95;margin-top:18px}#bx .nl p{opacity:.8;font-size:17px;max-width:36ch;margin-top:18px}
#bx .nl form{display:flex;border-bottom:1.5px solid rgba(244,241,234,.6);padding-bottom:12px}
#bx .nl input{flex:1;background:transparent;border:0;outline:0;color:var(--bx-paper);font-family:var(--bx-serif);font-size:20px;min-width:0;border-radius:0;-webkit-appearance:none;padding:0}#bx .nl input::placeholder{color:rgba(244,241,234,.5)}
#bx .nl button{background:none;border:0;color:var(--bx-paper);font-family:var(--bx-mono);font-size:11px;letter-spacing:.16em;cursor:pointer}
#bx .nl .thanks{display:none;font-style:italic;font-size:20px}
#bx .drawer{position:fixed;inset:0;z-index:80;display:none}#bx .drawer.open{display:block}
#bx .scrim{position:absolute;inset:0;background:rgba(20,20,20,.28)}
#bx .panel{position:absolute;top:0;right:0;bottom:0;width:min(440px,92vw);background:var(--bx-paper);border-left:.5px solid var(--bx-ink);padding:26px 30px;display:flex;flex-direction:column;overflow:auto}
#bx .panel-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:26px}#bx .panel-h b{font-family:var(--bx-mono);font-size:11px;letter-spacing:.2em;font-weight:500}
#bx .panel-h button{background:none;border:0;cursor:pointer;font-family:var(--bx-mono);font-size:10.5px;letter-spacing:.14em;color:var(--bx-ink60)}
#bx .fg{border-top:1px solid var(--bx-rule);padding:18px 0}#bx .fg-h{font-family:var(--bx-mono);font-size:10px;letter-spacing:.22em;color:var(--bx-grass);margin-bottom:12px}
#bx .fo{display:flex;align-items:center;gap:12px;padding:6px 0;cursor:pointer;font-size:16px}#bx .fo input{width:14px;height:14px;accent-color:var(--bx-ink);margin:0}#bx .fo em{margin-left:auto;font-style:normal;font-family:var(--bx-mono);font-size:10px;color:var(--bx-ink30)}
#bx .panel-f{margin-top:auto;padding-top:20px;border-top:1px solid var(--bx-ink);display:flex;justify-content:space-between;align-items:center}
#bx .panel-f .apply{background:var(--bx-ink);color:var(--bx-paper);border:0;padding:14px 18px;font-family:var(--bx-mono);font-size:11px;letter-spacing:.16em;cursor:pointer}
#bx .panel-f .clear{background:none;border:0;cursor:pointer;font-family:var(--bx-mono);font-size:10.5px;letter-spacing:.14em;color:var(--bx-ink60)}
@media(max-width:1000px){#bx .bx-hero .wrap{grid-template-columns:1fr}#bx .bx-hero-img{aspect-ratio:3/2}#bx .vibes{grid-template-columns:1fr 1fr}#bx .grid{grid-template-columns:repeat(3,1fr)}#bx .cut{grid-template-columns:1fr}#bx .submit,#bx .nl .wrap{grid-template-columns:1fr}}
@media(max-width:640px){#bx .grid{grid-template-columns:1fr 1fr}#bx .vibes{grid-template-columns:1fr}#bx .bx-hero{padding-top:36px}}
</style>
"""

BODY = f"""<!--BX-BRAND-INDEX-->
<div id="bx">
<section class="bx-hero"><div class="wrap">
  <div>
    <div class="eyebrow">{N} GOLF BRANDS &amp; INDEPENDENT MAKERS &middot; AUSTIN</div>
    <h1>{N} brands<br>to <em>know.</em></h1>
    <p>A running list of golf brands, independent makers and oddities from Texas to Tokyo &mdash; heritage names, indie labels, small-batch workshops and under-the-radar finds, every one with its own page. Researched and selected by The Grassy Issue. Want only the founder-owned ones? See the <a href="/brands/tag/independent" style="color:inherit;border-bottom:1px solid currentColor">independent golf brands</a>, or our <a href="/brands/best-independent-golf-brands" style="color:inherit;border-bottom:1px solid currentColor">25 best independent golf brands</a>.</p>
    <div class="modes"><button type="button" id="bx-m-discover">DISCOVER</button><button type="button" id="bx-m-az">BROWSE A&ndash;Z</button><button type="button" data-open-filter>FILTER</button></div>
  </div>
  <div class="bx-hero-img"><img src="{HERO_IMG}" alt="Lions Municipal Golf Course at dusk, Austin"><div class="cap">LIONS MUNICIPAL &middot; AUSTIN, TX</div></div>
</div></section>

<section class="sec" id="vibes"><div class="wrap">
  <div class="sh"><h2>Browse by vibe</h2><span class="sub">{WAYS_IN} WAYS IN</span></div>
  <div class="vibes">{VIBE_HTML}</div>
</div></section>

<section class="sec" id="directory"><div class="wrap">
  <div class="sh"><h2>The full list</h2><span class="sub" id="bx-count">{N} BRANDS</span></div>
  <div class="search"><input id="bx-q" type="search" placeholder="Search brands, gear, or a vibe&hellip;" autocomplete="off" aria-label="Search the Brand Index"><span class="k">/</span></div>
  <div class="dir-tools"><div class="azbar" role="navigation" aria-label="Jump to letter">{AZ}</div>
    <div class="dir-state"><span id="bx-label">RECENTLY UPDATED</span><span class="bx-sort">SORT: <button type="button" id="bx-s-recent" class="on">RECENT</button> <button type="button" id="bx-s-az">A&ndash;Z</button> &middot; <button type="button" data-open-filter>FILTER &rarr;</button></span></div></div>
  {GRID}
  <p class="zero" id="bx-zero">Nothing in that combination yet &mdash; the Index grows every week.</p>
  <div class="submit"><div><div class="eyebrow">KNOW SOMETHING WE DON&rsquo;T?</div><h2>The Index should never feel finished.</h2><p>Found a brand that belongs here? Send it our way.</p></div><a class="cta" href="mailto:Lenny@thegrassyissue.com?subject=A%20brand%20for%20the%20Index">SUBMIT A BRAND &rarr;</a></div>
</div></section>

<section class="nl" id="join"><div class="wrap">
  <div><div class="eyebrow" style="color:rgba(244,241,234,.7)">THE NEWSLETTER</div><h2>Good golf stuff.<br>Once a week.</h2><p>Independent brands, courses, gear and stories to know.</p></div>
  <div><form id="bx-nl-form" onsubmit="return bxSubmitNL(event)"><input id="bx-nl-email" type="email" required placeholder="Your email" aria-label="Email"><button type="submit">SUBSCRIBE &rarr;</button></form>
  <div class="thanks" id="bx-nl-thanks">You&rsquo;re in. First drop incoming.</div><iframe name="bx-nl-frame" style="display:none" title="hidden"></iframe></div>
</div></section>

<div class="drawer" id="bx-drawer"><div class="scrim"></div><aside class="panel" aria-label="Filter the Index">
  <div class="panel-h"><b>FILTER</b><button type="button" id="bx-d-close">CLOSE &#10005;</button></div>
  {FILTERS}
  <div class="panel-f"><button type="button" class="clear" id="bx-d-clear">CLEAR ALL</button><button type="button" class="apply" id="bx-d-apply"><span id="bx-apply-count">SHOW {N} BRANDS &rarr;</span></button></div>
</aside></div>
</div>
<!--/BX-BRAND-INDEX-->
"""

JS = r"""
<script id="bx-js">
(function(){
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const cards=$$('#bx .bc'),cuts=$$('#bx .cut'),state={q:'',cats:new Set(),tags:new Set(),regions:new Set(),vibe:null,picks:false};
const PICKS=new Set(__PICKS__);
// TGI PICKS is deliberately absent from this map. Every other tile filters on a
// TAG the cards carry in data-tags; picks is a hand-picked slug list with no tag
// behind it, so it sets state.picks instead and is branched on below. Adding
// picks:'…' here would silently filter on a tag no card has and show nothing.
const VIBE={quiet:'quiet-luxury',made:'made-by-hand',muni:'muni-energy',outdoors:'gorpcore',new:'__new'};
function apply(){
  let q=state.q.trim().toLowerCase(),n=0;
  cards.forEach(c=>{
    let ok=true;
    if(q) ok=c.dataset.text.includes(q);
    if(ok&&state.cats.size) ok=[...state.cats].some(v=>c.dataset.cats.split(' ').includes(v));
    if(ok&&state.tags.size) ok=[...state.tags].some(v=>c.dataset.tags.split(' ').includes(v));
    if(ok&&state.regions.size) ok=[...state.regions].some(v=>c.dataset.regions.split(' ').includes(v));
    if(ok&&state.vibe) ok=c.dataset.tags.split(' ').includes(state.vibe);
    if(ok&&state.picks) ok=PICKS.has(c.dataset.slug);
    c.classList.toggle('hide',!ok); if(ok)n++;
  });
  const filtering=!!(q||state.cats.size||state.tags.size||state.regions.size||state.vibe||state.picks);
  cuts.forEach(x=>x.classList.toggle('hide',filtering));
  $('#bx-zero').classList.toggle('show',n===0);
  $('#bx-count').textContent=(filtering?n+' OF ':'')+cards.length+' BRANDS';
  $('#bx-label').innerHTML=filtering?('SHOWING <b>'+describe()+'</b> &middot; <button type="button" id="bx-clr">CLEAR</button>'):(sortMode==='az'?'ALPHABETICAL':'RECENTLY UPDATED');
  const b=$('#bx-clr'); if(b)b.onclick=clearAll;
  $('#bx-apply-count').textContent='SHOW '+n+' BRANDS →';
}
function labelOf(v){const el=document.querySelector('#bx .fo input[value="'+v+'"]');return el?el.nextElementSibling.textContent.toUpperCase():(v==='__new'?'NEW':v.toUpperCase());}
function describe(){const p=[];if(state.q.trim())p.push('“'+state.q.trim()+'”');if(state.vibe)p.push(labelOf(state.vibe));if(state.picks)p.push('TGI PICKS');[...state.cats,...state.tags,...state.regions].forEach(v=>p.push(labelOf(v)));return p.join(' · ');}
function clearAll(){state.q='';$('#bx-q').value='';state.cats.clear();state.tags.clear();state.regions.clear();state.vibe=null;state.picks=false;$$('#bx .fo input').forEach(i=>i.checked=false);apply();}
function goDir(){$('#directory').scrollIntoView({behavior:'smooth',block:'start'});}
$('#bx-q').addEventListener('input',e=>{state.q=e.target.value;state.vibe=null;state.picks=false;apply();});
document.addEventListener('keydown',e=>{const t=document.activeElement.tagName;if(e.key==='/'&&t!=='INPUT'&&t!=='TEXTAREA'){e.preventDefault();goDir();$('#bx-q').focus({preventScroll:true});}});
$$('#bx .vibe').forEach(v=>v.addEventListener('click',e=>{if(v.dataset.vibe==='best25')return;e.preventDefault();clearAll();if(v.dataset.vibe==='picks'){state.picks=true;}else{state.vibe=VIBE[v.dataset.vibe];}apply();goDir();}));
$$('#bx [data-jump]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();clearAll();const j=a.dataset.jump;if(j.startsWith('region:'))state.regions.add(j.split(':')[1]);if(j==='picks')state.picks=true;apply();goDir();}));
let sortMode='recent';
const grids=$$('#bx #directory .grid'),slots=grids.map(g=>g.querySelectorAll('.bc').length);
function setSort(m){if(m===sortMode)return;sortMode=m;
  const list=[...cards].sort(m==='az'?((a,b)=>a.dataset.az.localeCompare(b.dataset.az)):((a,b)=>b.dataset.upd.localeCompare(a.dataset.upd)||a.dataset.az.localeCompare(b.dataset.az)));
  let i=0;grids.forEach((g,gi)=>{for(let k=0;k<slots[gi];k++)g.appendChild(list[i++]);});
  $('#bx-s-recent').classList.toggle('on',m==='recent');$('#bx-s-az').classList.toggle('on',m==='az');apply();}
$('#bx-s-recent').onclick=()=>setSort('recent');$('#bx-s-az').onclick=()=>setSort('az');
$$('#bx .az').forEach(b=>b.addEventListener('click',()=>{setSort('az');const t=$$('#bx .bc').find(c=>!c.classList.contains('hide')&&c.dataset.letter===b.dataset.letter);if(t){window.scrollTo({top:t.getBoundingClientRect().top+window.scrollY-90,behavior:'instant'});}}));
const drawer=$('#bx-drawer');function openD(){drawer.classList.add('open');document.body.style.overflow='hidden'}function closeD(){drawer.classList.remove('open');document.body.style.overflow=''}
$$('#bx [data-open-filter]').forEach(b=>b.onclick=openD);$('#bx-d-close').onclick=closeD;$('#bx .scrim').onclick=closeD;
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&drawer.classList.contains('open'))closeD();});
$$('#bx .fo input').forEach(i=>i.addEventListener('change',()=>{const s=state[i.dataset.kind];i.checked?s.add(i.value):s.delete(i.value);state.vibe=null;state.picks=false;apply();}));
$('#bx-d-apply').onclick=()=>{closeD();goDir();};$('#bx-d-clear').onclick=clearAll;
$('#bx-m-discover').onclick=()=>$('#vibes').scrollIntoView({behavior:'smooth'});$('#bx-m-az').onclick=goDir;
window.bxSubmitNL=function(e){e.preventDefault();const email=$('#bx-nl-email').value;const f=document.createElement('form');f.method='POST';f.action='__ENDPOINT__';f.target='bx-nl-frame';
  const inp=document.createElement('input');inp.type='hidden';inp.name='email';inp.value=email;f.appendChild(inp);document.body.appendChild(f);f.submit();document.body.removeChild(f);
  $('#bx-nl-form').style.display='none';$('#bx-nl-thanks').style.display='block';return false;};
// deep links: /brands/#tag=made-by-hand, #region=japan, #q=dyneema
const h=new URLSearchParams(location.hash.replace(/^#/,''));
if(h.get('tag')){state.tags.add(h.get('tag'));const i=document.querySelector('#bx .fo input[value="'+h.get('tag')+'"]');if(i)i.checked=true;}
if(h.get('region')){state.regions.add(h.get('region'));const i=document.querySelector('#bx .fo input[value="'+h.get('region')+'"]');if(i)i.checked=true;}
if(h.get('q')){state.q=h.get('q');$('#bx-q').value=h.get('q');}
// #picks is a BARE fragment, not key=value — /brands#picks. URLSearchParams
// parses that as the key 'picks' with an empty value, so .get() returns '' and
// is falsy; .has() is the one that works. This is what makes the TGI PICKS tile
// a real link: shareable, and something a crawler can follow.
if(h.has('picks')){state.picks=true;$('#directory').scrollIntoView({block:'start'});}
apply();
window.addEventListener('hashchange',()=>location.reload());
})();
</script>
"""

# ---- splice ----------------------------------------------------------------
nav_end = page.find("</nav>") + len("</nav>")
foot = page.find("<footer")
assert nav_end > 6 and foot > nav_end, "could not find nav/footer boundaries"
head_end = page.find("</head>")
head = page[:head_end]
# THE \n* IS LOAD-BEARING. CSS below opens with a newline and this strip only
# ate the trailing one, so every run left one more blank line above the <style>
# than the last. The page grew by a byte per build, forever, and the docstring
# above said "Idempotent" the whole time — true of the markup, false of the
# file, which is the version that matters when anyone diffs a build. Eating the
# leading newlines too makes the round-trip exact.
head = re.sub(r'\n*<style id="bx-css">.*?</style>\n?', "", head, flags=re.S)
# SEE THE VOCABULARY NOTE IN build-brands.py — it carries the evidence for why
# the title reads the way it does. This file writes the head LAST, so THESE are
# the strings that ship; the equivalents over there only matter between build
# steps. Keep the two in agreement or the next person debugging a title will
# read the wrong file. The year is derived there and imported here for the same
# reason: a hardcoded year goes stale in January without anyone noticing.
YEAR = __import__("datetime").date.today().year
head = re.sub(r'<title>[^<]*</title>', f"<title>{N} Golf Brands &amp; Independent Makers ({YEAR}) | The Grassy Issue</title>", head)
head = re.sub(r'(<meta name="description" content=")[^"]*(")',
              lambda m: m.group(1) + f"A running list of {N} golf brands and independent makers — apparel, bags, headcovers and under-the-radar labels from Texas to Tokyo, searchable by product, vibe and location." + m.group(2), head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
              lambda m: m.group(1) + f"{N} Golf Brands &amp; Independent Makers ({YEAR})" + m.group(2), head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*(")',
              lambda m: m.group(1) + f"A running list of {N} golf brands and independent makers, searchable by product, vibe and location." + m.group(2), head)
tail = page[foot:]
# drop the old page's own pill/gallery script(s) and any previous bx-js
tail = re.sub(r'<script>\s*\(function\(\)\{\s*var pills=.*?</script>\s*', "", tail, count=1, flags=re.S)
tail = re.sub(r'<script id="bx-js">.*?</script>\s*', "", tail, flags=re.S)
tail = tail.replace("<footer", JS.replace("__PICKS__", json.dumps(PICKS)).replace("__ENDPOINT__", ENDPOINT) + "<footer", 1)
out = head + CSS + page[head_end:nav_end] + "\n" + BODY + tail
hero_html = out.split('<section class="bx-hero">')[1].split("</section>")[0]
assert 'id="bx-q"' not in hero_html, (
    "the search input is back in the hero. It was moved into #directory on\n"
    "2026-09-14 because typing in it fired goDir(), which smooth-scrolled the\n"
    "page away from the box mid-keystroke. Lenny: \"move the search bar lower\n"
    "so it dosent glitch out.\"")
dir_html = out.split('id="directory"')[1]
assert 'id="bx-q"' in dir_html.split("</section>")[0], "search input is not in #directory"
assert "if(e.target.value.length>1)goDir()" not in out, "auto-scroll-on-type is back"
assert out.count("<!--BX-BRAND-INDEX-->") == 1 and out.count('id="bx-js"') == 1 and out.count('id="bx-css"') == 1
assert "bi-card" not in out.split("<!--BX-BRAND-INDEX-->")[1].split("<!--/BX-BRAND-INDEX-->")[0]
assert not re.search(r"\bworth\b", re.sub(r"fort worth", "", re.sub(r"<[^>]+>", " ", BODY), flags=re.I), re.I), "banned word in body copy"

# ---- THE TGI PICKS TILE, CHECKED IN THE FINISHED PAGE --------------------
# Every assertion below reads `out` — the string that becomes brands/index.html
# — and not the pieces that went into it. That distinction is the whole reason
# a hero from the wrong post shipped this morning: the build verified what it
# had assembled rather than what a reader would load.
body = out.split("<!--BX-BRAND-INDEX-->")[1].split("<!--/BX-BRAND-INDEX-->")[0]
vibes_html = body.split('<div class="vibes">')[1].split("</div></section>")[0]
bad = []

tiles = re.findall(r'data-vibe="([^"]+)"', vibes_html)
if len(tiles) != len(VIBES):
    bad.append(f"{len(tiles)} tiles rendered, {len(VIBES)} defined")
if "picks" not in tiles:
    bad.append("no TGI PICKS tile in the vibe row")
if "material" in tiles:
    bad.append("the MATERIAL FORWARD tile is back — it was replaced, not moved")
if f">{WAYS_IN} WAYS IN<" not in body:
    bad.append(f"the section header does not say {WAYS_IN} WAYS IN")

# the tile itself: label, destination, and a count that matches the list
tile = re.search(r'<a class="vibe" href="([^"]*)" data-vibe="picks".*?</a>', vibes_html, re.S)
if not tile:
    bad.append("could not read the picks tile back out of the page")
else:
    if tile.group(1) != "/brands#picks":
        bad.append(f"picks tile points at {tile.group(1)!r}; /brands/ 301s under "
                   "trailingSlash:false, so the slash form costs a redirect hop")
    if "TGI PICKS" not in tile.group(0):
        bad.append("the picks tile is not labelled TGI PICKS")
    m = re.search(r">(\d+) BRANDS<", tile.group(0))
    if not m:
        bad.append("the picks tile shows no brand count")
    elif int(m.group(1)) != len(PICKS):
        bad.append(f"tile says {m.group(1)} brands, PICKS holds {len(PICKS)}")

# The band it replaced must not also survive lower down — one route, not two.
#
# THE FIRST VERSION OF THIS CHECK WAS WRONG AND SAID SO LOUDLY. It looked for
# "TGI PICKS" in body.split('</div></section>')[1], assuming the first such
# close tag ended the vibe row. It ends the HERO — so the slice still contained
# the vibe row, the checker found the tile it was supposed to be ignoring, and
# the build failed on a page that was correct. Positional slicing guessed at
# structure. Match the structure instead: an editorial band is a
# <section class="cut">, so look at those and nothing else.
for cut in re.findall(r'<section class="cut".*?</section>', body, re.S):
    if "TGI PICKS" in cut:
        bad.append("TGI PICKS is still an editorial band in the grid as well as "
                   "a tile — it would appear on the page twice")

# every picked brand must actually have a card, or the filter shows fewer
for slug in PICKS:
    if f'data-slug="{slug}"' not in body:
        bad.append(f"picked brand {slug} has no card in the grid")

# dropping the tile must not have dropped the TAG: it still chips on cards and
# still has to be offered in the filter drawer.
if 'value="material-forward"' not in body:
    bad.append("material-forward vanished from the filter drawer — the tag was "
               "supposed to survive the tile being replaced")

# the JS has to branch on picks rather than look it up as a tag
if "if(v.dataset.vibe==='best25')return;" not in out:
    bad.append("the vibe-tile click handler would swallow the best25 link again — it must navigate to its own page")
if "v.dataset.vibe==='picks'" not in out:
    bad.append("the vibe handler no longer special-cases picks; it would filter "
               "on a tag no card carries and show an empty grid")
if "h.has('picks')" not in out:
    bad.append("the #picks deep link handler is gone; the tile links nowhere")

if bad:
    sys.exit("! TGI PICKS checks failed:\n    " + "\n    ".join(bad))

print(f"{N} brands · vibes " + ", ".join(f"{n}={count(p)}" for _, n, _, _, _, _, p in VIBES) + f" · {len(out)//1024} KB")
if "--apply" in sys.argv:
    open(SRC, "w", encoding="utf-8").write(out); print("wrote brands/index.html")
else:
    print("(dry run — pass --apply)")
