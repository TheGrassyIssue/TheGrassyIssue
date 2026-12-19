#!/usr/bin/env python3
"""Generate /brands/index.html from data/brands.json — the master Brand Index.

Single source of truth: data/brands.json. Add a brand there, rerun this script.
Fields: slug, name, loc, regions[], cats[], line, url, img (optional; auto-resolved).

Design: TGI native — paper background, existing tokens, mono kickers, Fraunces
headings, product-card visual language. Filters are client-side pills; region
hubs get their own static pages (built separately) so discovery is crawl-safe.

House rules honored: H1 avoids the banned word ("Worth Knowing" from the brief
is replaced with the existing franchise name "Brands to Know"). All images local.

!! THIS SCRIPT DOES NOT PRODUCE THE PAGE THAT SHIPS. !!
------------------------------------------------------
The /brands design Lenny approved on 2026-09-14 is built by build-brand-index.py,
which scopes everything under id="bx" and reads its card images out of the .bi-card
page THIS script writes. So this script is a necessary intermediate step, not the
final one — every run of it reverts /brands to the old design until
build-brand-index.py runs again.

That is exactly what went wrong on 17 September 2026. Adding Hidden Links Society
to data/brands.json meant rerunning this script, nobody reran build-brand-index.py,
and the old design went live. Nothing errored. Nothing looked broken in the build
log. Lenny found it by looking at the site.

A printed warning would have been missed the same way, so this no longer relies on
anyone reading one: the tail of this file detects whether it just clobbered the
approved design and, if so, runs build-brand-index.py itself and fails loudly if
that does not work. See RESTORE THE APPROVED DESIGN at the bottom.
"""
def _clip(t, n):
    t = ' '.join(str(t).split())
    if len(t) <= n: return t
    cut = t[:n].rsplit(' ', 1)[0].rstrip(' ,;:—–-')
    return cut + '…'

import json, os, re, html as H, subprocess, sys, glob

ROOT = os.path.dirname(os.path.abspath(__file__))

GA = ('<!-- Google Analytics 4 (gtag.js) -->\n'
      '<script async src="https://www.googletagmanager.com/gtag/js?id=G-G89M4116SB"></script>\n'
      '<script>\n  window.dataLayer = window.dataLayer || [];\n  function gtag(){dataLayer.push(arguments);}\n'
      "  gtag('js', new Date());\n  gtag('config', 'G-G89M4116SB');\n</script>")
GC = ('<!-- GoatCounter analytics -->\n<script data-goatcounter="https://thegrassyissue.goatcounter.com/count" '
      'async src="//gc.zgo.at/count.js"></script>')
BRANDS = json.load(open(os.path.join(ROOT, "data", "brands.json")))
MENTIONS = json.load(open(os.path.join(ROOT, "data", "brand-mentions.json")))
# Written "About" intros + FAQ for brand pages Google already shows (7 Oct 2026).
_AB = os.path.join(ROOT, "data", "brand-about.json")
ABOUT = {k: v for k, v in json.load(open(_AB)).items() if not k.startswith("_")} if os.path.exists(_AB) else {}


def about_block(b):
    a = ABOUT.get(b["slug"])
    if not a:
        return ""
    paras = "\n".join(f"  <p>{H.escape(t, quote=False)}</p>" for t in a.get("paras", []))
    faq = a.get("faq", [])
    qs = "\n".join(f'  <details class="bp-q"><summary>{H.escape(q, quote=False)}</summary><p>{H.escape(x, quote=False)}</p></details>'
                   for q, x in faq)
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                     "mainEntity": [{"@type": "Question", "name": q,
                                     "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in faq]},
                    ensure_ascii=False)
    faq_html = (f'\n  <h3 class="bp-faqh">{H.escape(b["name"])}: quick answers</h3>\n{qs}\n'
                f'  <script type="application/ld+json">{ld}</script>') if faq else ""
    return (f'\n<section class="bp-about"><style>.bp-about{{max-width:1200px;margin:0 auto;padding:6px 24px 18px;box-sizing:border-box}}.bp-about .bp-gridhdr{{padding-left:0;padding-right:0}}.bp-about p{{max-width:68ch;font-size:16.5px;line-height:1.65;margin:0 0 14px}}.bp-about .bp-faqh{{font-family:var(--serif,Georgia,serif);font-size:19px;font-weight:600;margin:26px 0 8px}}.bp-about .bp-q{{max-width:68ch;border-top:1px solid rgba(20,20,20,.15);padding:11px 0}}.bp-about .bp-q:last-of-type{{border-bottom:1px solid rgba(20,20,20,.15)}}.bp-about .bp-q summary{{cursor:pointer;font-weight:600;font-size:15.5px;list-style:none}}.bp-about .bp-q summary::-webkit-details-marker{{display:none}}.bp-about .bp-q summary::after{{content:"+";float:right;opacity:.5}}.bp-about .bp-q[open] summary::after{{content:"\\2212"}}.bp-about .bp-q p{{margin:8px 0 0;font-size:15.5px}}</style>\n  <h2 class="bp-gridhdr">About {H.escape(b["name"])}</h2>\n'
            f'{paras}{faq_html}\n</section>\n')

# ---------------------------------------------------------------- card images
#
# Lenny, 2026-08-30: "the brands page is showing the same image multiple times."
#
# THE BUG. The old anchor branch searched a HARDCODED list of image directories
# ["texas-brands", "aussie", "left-of-field", …]. Any post whose images live
# somewhere else — /images/grips/, /images/whitetee26/ — missed every candidate
# and fell through to the page-hero fallback. Eleven brands across three posts
# therefore shared three images:
#
#     5x /images/whitetee26/hero.jpg   3 Putt Round, ANTi Country Club Tokyo,
#                                      Badlands, Pluto Golf, Rebolf
#     4x /images/grips/hero.jpg        Garsen, RipIt, Rosemark, Stick
#     2x /images/realtree-puma/hero.jpg  PUMA Golf, Realtree
#
# The failure was silent because a page hero is a real, existing file — nothing
# 404s, the cards just all look the same. `missing_img` only ever caught brands
# that resolved to NOTHING, never brands that resolved to the SAME thing.
#
# THE FIX. Read the post instead of guessing at directory names, in four steps,
# most-specific first, and assert afterwards that no two brands collide.


def _norm(x):
    """Collapse to comparable letters+digits: 'ANTi Country Club Tokyo' -> anticountryclubtokyo."""
    return re.sub(r"[^a-z0-9]", "", (x or "").lower())


def _page_of(url):
    p = ROOT + url.split("#")[0] + ".html"
    return p if os.path.exists(p) else None


def _span(h, i, tag):
    """End offset of the element opening at i, by TAG DEPTH.

    A first cut ended each card at "the next product-card, else i+9000 chars".
    The LAST card in a post has no next card, so its block ran 9000 characters
    past the closing </div> and swallowed the More-from-Feed thumbnails — which
    is how 3 Putt Round ended up showing a Sun Mountain photo. Never bound HTML
    by a character count."""
    d = 0
    for m in re.finditer(rf"<{tag}\b|</{tag}>", h[i:]):
        d += -1 if m.group(0).startswith("</") else 1
        if d == 0:
            return i + m.end()
    return len(h)


def _cards(h):
    """[(brand text, name text, [frame paths])] for every product card on a page.

    Handles both card shapes in the wild: <div class="product-card"> (gallery
    posts) and <a class="product-card"> (older flat-image posts)."""
    out = []
    for m in re.finditer(r'<(div|a) class="product-card[^"]*"[^>]*>', h):
        blk = h[m.start():_span(h, m.start(), m.group(1))]
        bm = re.search(r'<div class="product-brand">(.*?)</div>', blk, re.S)
        nm = re.search(r'<div class="product-name">(.*?)</div>', blk, re.S)
        frames = re.findall(r'src="(/images/[^"]+)"', blk)
        txt = lambda mm: H.unescape(re.sub(r"<[^>]+>", " ", mm.group(1))) if mm else ""
        out.append((txt(bm), txt(nm), frames))
    return out


def resolve_frames(b):
    """Every frame we can honestly attribute to THIS brand, best first."""
    if b.get("img") and os.path.exists(ROOT + b["img"]):
        return [b["img"]]
    url, name = b["url"], b["name"]
    page = _page_of(url)
    h = open(page, encoding="utf-8").read() if page else ""
    # NOTE the ["] in the character class. Without it, a root-level image such as
    # src="/images/gumtree-puma-1.jpg" (no subdirectory) makes the greedy [^/]+ run
    # past the closing quote and swallow HTML until the next "/" anywhere in the
    # document, producing a bogus dir like 'images/gumtree-puma-1.jpg" alt="..."'
    # and crashing os.listdir below with FileNotFoundError.
    dirs = list(dict.fromkeys(re.findall(r'src="(/images/[^/"]+)/', h)))

    # 1. anchor -> <dir>/<frag>-N.jpg, across the dirs the page ACTUALLY uses
    if "#" in url:
        frag = url.split("#")[1]
        alias = {"lof": "xelements-polo-0", "midiron": "detour-stripe-polo",
                 "walker": "blooming-grounds-knit-polo-1"}.get(frag, frag)
        for d in dirs:
            hits = [f"{d}/{alias}-{n}.jpg" for n in range(6)
                    if os.path.exists(ROOT + f"{d}/{alias}-{n}.jpg")]
            if hits:
                return hits

    # 2. the product card whose .product-brand names this brand
    for bt, nt, frames in _cards(h):
        lead = _norm(bt.split("·")[0])
        if lead and frames and (lead == _norm(name) or _norm(name).startswith(lead) and len(lead) > 4):
            return frames

    # 3. filename stem that matches the brand — catches posts (the grip report)
    #    where .product-brand holds a LOCATION rather than the brand name.
    n = _norm(name)
    for d in dirs:
        stems = sorted({re.sub(r"-\d+$", "", os.path.splitext(f)[0])
                        for f in (os.listdir(ROOT + d) if os.path.isdir(ROOT + d) else []) if f.endswith(".jpg")})
        for s in stems:
            ns = _norm(s)
            if len(ns) > 3 and (ns == n or n.startswith(ns)):
                hits = [f"{d}/{s}-{k}.jpg" for k in range(6)
                        if os.path.exists(ROOT + f"{d}/{s}-{k}.jpg")]
                if hits:
                    return hits
                if os.path.exists(ROOT + f"{d}/{s}.jpg"):
                    return [f"{d}/{s}.jpg"]

    # 4. page hero — LAST resort, and now reported rather than shipped silently
    m = re.search(r'<div class="drop-hero-img">\s*<img src="([^"]+)"', h)
    if m and os.path.exists(ROOT + m.group(1)):
        return [m.group(1)]
    return []


def resolve_img(b):
    f = resolve_frames(b)
    return f[0] if f else None

CATS = [("apparel","Apparel"),("equipment","Clubs"),("bags","Bags"),
        ("headcovers","Headcovers"),("headwear","Headwear"),("accessories","Accessories"),
        ("grips","Grips"),("art","Art"),("community","Community")]
REGIONS = [("usa","USA"),("texas","Texas"),("australia","Australia"),
           ("japan","Japan"),("europe","Europe"),("world","Elsewhere")]
CATL = dict(CATS); REGL = dict(REGIONS)

# Lifestyle-first gallery frames, chosen by the ranker in tools (see reference memory).
# Falls back to the single resolved thumbnail when a brand has no scored frames.
GAL = json.load(open(os.path.join(ROOT, "data", "brand-gallery.json"), encoding="utf-8")) \
      if os.path.exists(os.path.join(ROOT, "data", "brand-gallery.json")) else {}

TAGS = [("muni-energy","Muni energy"),("design-nerd","Design nerd"),
        ("quiet-luxury","Quiet luxury"),("loud-on-purpose","Loud on purpose"),
        ("dad-golf","Dad golf"),("gorpcore","Gorpcore"),
        ("post-round-friendly","Post-round friendly"),("made-by-hand","Made by hand")]
TAGS += [("collab-machine","Collab machine"),("course-merch","Course merch"),
         ("member-guest","Member-guest"),("range-rat","Range rat")]
TAGL = dict(TAGS)

# Attributes are facts, not judgements — separate row, separate pill group.
ATTRS = [("women-founded","Women-founded"),("tour-proven","Tour-proven"),
         ("heritage","Heritage"),("drops-and-vanishes","Drops and vanishes"),
         ("new-to-index","New to the index")]
ATTRL = dict(ATTRS)
import datetime as _dt
UPD = _dt.date.today().strftime("%-d %b %Y")  # auto-stamp, was hardcoded to 25 Aug 2026

cards = []
missing_img = []
# Resolve every brand up front so collisions can be detected BEFORE the page is
# written. A shared image is the failure mode Lenny actually sees on /brands/;
# it never trips `missing_img`, because the shared file exists and loads fine.
RESOLVED = {b["slug"]: resolve_frames(b) for b in BRANDS}


def gallery_frames(b):
    """The card's slides, in precedence order — with brand-gallery.json policed.

    brand-gallery.json is written by the image ranker (see the taste-tags memo).
    Two defects in it were shipping duplicate-looking cards:

      * rosemark-grips was assigned THREE frames belonging to other brands —
        /images/cloud-and-wind/classic-collection.jpg, the texas-brands hero and
        the custom-wedges hero — with its own grip photo demoted to slide 4. The
        ranker falls back to "any high-scoring lifestyle frame on the site" when
        a brand has too few of its own, which quietly borrows someone else's.
      * puma-golf and realtree got byte-identical six-frame lists, because they
        share one collab post and the ranker scores per POST, not per brand.

    So: an explicit "img" in brands.json is now the highest authority (it is a
    human decision), and ranked frames are kept only when they live in a
    directory this brand actually resolves into.
    """
    slug, own = b["slug"], RESOLVED.get(b["slug"]) or []
    ranked = (GAL.get(slug, {}) or {}).get("frames") or []
    # keep only ranked frames from a directory this brand actually resolves into
    ok_dirs = {os.path.dirname(f) for f in own} | (
        {os.path.dirname(b["img"])} if b.get("img") else set())
    ranked = [f for f in ranked if os.path.dirname("/" + f.lstrip("/")) in ok_dirs]
    # An explicit "img" pins the LEAD only. An earlier cut returned [img] + own and
    # dropped `ranked` entirely, which silently collapsed the swipeable gallery to
    # one slide on every brand we pinned — the cure being worse than the disease.
    lead = [b["img"]] if (b.get("img") and os.path.exists(ROOT + b["img"])) else []
    seen, out = set(), []
    for f in lead + ranked + own:
        f = "/" + f.lstrip("/")
        if f not in seen:
            seen.add(f); out.append(f)
    return out[:6]


GALLERIES = {b["slug"]: gallery_frames(b) for b in BRANDS}
_lead = {}
for _s, _f in GALLERIES.items():
    if _f:
        _lead.setdefault(_f[0], []).append(_s)
DUPES = {k: v for k, v in _lead.items() if len(v) > 1}

for b in sorted(BRANDS, key=lambda x: x["name"].lower()):
    img = resolve_img(b)
    if not img: missing_img.append(b["slug"])
    tags = " ".join(b["regions"] + b["cats"] + b.get("tags", []) + b.get("attrs", []))
    chip = REGL.get(b["regions"][-1] if "texas" in b["regions"] else b["regions"][0], "")
    loc = H.escape(b["loc"]) if b["loc"] != "—" else ""
    cats_txt = " &middot; ".join(CATL[c] for c in b["cats"])
    frames = GALLERIES[b["slug"]]
    if frames:
        slides = "".join(
            f'<div class="bi-slide"><img src="{f}" loading="lazy" '
            f'alt="{H.escape(b["name"])} &mdash; {i+1} of {len(frames)}"></div>'
            for i, f in enumerate(frames))
        imgtag = f'<div class="bi-gal" tabindex="0">{slides}</div>'
    else:
        imgtag = '<div class="bi-noimg"></div>'
    men = MENTIONS.get(b["slug"], [])
    bp = f'/brands/{b["slug"]}'
    cov = (f'<a class="bi-covlink" href="{bp}">All coverage &middot; {len(men)} post{"s" if len(men)!=1 else ""} &rarr;</a>'
           if men else "")
    chips = "".join(f'<a class="bi-tag" href="/brands/tag/{t}">{TAGL[t]}</a>'
                    for t in b.get("tags", []) if t in TAGL)
    chips = f'<div class="bi-tags">{chips}</div>' if chips else ""
    ats = "".join(f'<a class="bi-attr" href="/brands/attr/{a}">{ATTRL[a]}</a>'
                  for a in b.get("attrs", []) if a in ATTRL)
    chips += f'<div class="bi-attrs">{ats}</div>' if ats else ""
    cards.append(f'''  <div class="bi-card" data-tags="{tags}">
    <div class="bi-img">{imgtag}</div>
    <div class="bi-body">
      <a class="bi-namelink" href="{bp if men else b["url"]}"><span class="bi-name">{H.escape(b["name"])}</span></a>
      <div class="bi-meta">{loc}{" &middot; " if loc else ""}{cats_txt}</div>
      {chips}
      <p class="bi-line">{b["line"]}</p>
      <a class="bi-more" href="{b["url"]}">Read the profile &rarr;</a>
      {cov}
    </div>
  </div>''')

pills = ['<button class="bi-pill on" data-f="all">All</button>']
pills += [f'<button class="bi-pill bi-pill-taste" data-f="{k}">{v}</button>' for k, v in TAGS]
pills += [f'<button class="bi-pill bi-pill-attr" data-f="{k}">{v}</button>' for k, v in ATTRS]
pills += [f'<button class="bi-pill" data-f="{k}">{v}</button>' for k, v in CATS if k != "community"]
pills += [f'<button class="bi-pill" data-f="{k}">{v}</button>' for k, v in REGIONS if k != "world"]

# VOCABULARY, 17 September 2026.
#
# First attempt at this put "directory" in the title, because that was the word
# Lenny used when he tested the query. Lenny pushed back — "I don't think people
# are actually googling directory" — and he was right. Checking the pages that
# actually rank for this category:
#
#   "to know" / "you should know" / "you need to know"   5 of 8
#   title leads with a NUMBER                            6 of 8
#   "indie"                                              2 of 8
#   "under-the-radar"                                    2 of 8
#   "directory"                                          0 of 8
#
# So the original title was already carrying the phrase that wins — "Brands to
# Know" is the house franchise name and it happens to be the exact idiom the
# category searches in. What it lacked was the LEADING NUMBER, and 132 is the
# one number nobody else here can print: every competing page is at 30 or fewer.
#
# "indie" and "under-the-radar" are real query variants this page used zero
# times despite TGI using "indie" on 32 other pages, so they go in the body copy
# where they read naturally — not stuffed into the title.
itemlist = json.dumps({"@context":"https://schema.org","@type":"CollectionPage",
  "name":f"{len(BRANDS)} Golf Brands & Independent Makers — The Grassy Issue",
  "alternateName":"The Brand Index",
  "description":f"A running list of {len(BRANDS)} golf brands and independent makers — apparel, clubs, bags, headcovers and accessories — researched and selected by The Grassy Issue in Austin, Texas.",
  "url":"https://thegrassyissue.com/brands",
  "mainEntity":{"@type":"ItemList","numberOfItems":len(BRANDS),
    "itemListElement":[{"@type":"ListItem","position":i+1,"name":b["name"],
      "url":"https://thegrassyissue.com"+b["url"]}
      for i,b in enumerate(sorted(BRANDS,key=lambda x:x["name"].lower()))]}}, ensure_ascii=False)

# lift the shared nav/head bits from index.html so fonts + search match the site
site = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
fonts = "\n".join(re.findall(r'<link[^>]*(?:fonts|preconnect)[^>]*>', site))
margins = re.search(r'@font-face\s*\{[^}]*In The Margins[^}]*\}', site)
margins_css = margins.group(0) if margins else ""

N = len(BRANDS)
# The year in the title is DERIVED, not typed. Every competing page hardcodes it
# ("...Brands Worth Knowing (2026)"), which is fine until January, when the page
# starts advertising that it is a year old. This is a living list — it gets a new
# brand most weeks — so the current year is the honest label and it rolls itself.
YEAR = __import__("datetime").date.today().year
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{N} Golf Brands &amp; Independent Makers ({YEAR}) | The Grassy Issue</title>
<meta name="description" content="A running list of {N} golf brands and independent makers — apparel, bags, headcovers and under-the-radar labels from Texas to Tokyo, searchable by product, vibe and location.">
<link rel="canonical" href="https://thegrassyissue.com/brands">
<meta property="og:title" content="{N} Golf Brands &amp; Independent Makers ({YEAR})">
<meta property="og:description" content="A running list of {N} golf brands and independent makers, searchable by product, vibe and location.">
<meta property="og:url" content="https://thegrassyissue.com/brands">
<meta property="og:type" content="website">
{fonts}
<script type="application/ld+json">{itemlist}</script>
<style>
{margins_css}
@font-face{{font-family:'Editors Note Text';src:url('/assets/fonts/editors-note-text-regular.woff2') format('woff2'),url('/assets/fonts/editors-note-text-regular.woff') format('woff');font-weight:400;font-style:normal;font-display:swap}}@font-face{{font-family:'Editors Note Text';src:url('/assets/fonts/editors-note-text-italic.woff2') format('woff2'),url('/assets/fonts/editors-note-text-italic.woff') format('woff');font-weight:400;font-style:italic;font-display:swap}}@font-face{{font-family:'Editors Note Text';src:url('/assets/fonts/editors-note-text-bold.woff2') format('woff2'),url('/assets/fonts/editors-note-text-bold.woff') format('woff');font-weight:700;font-style:normal;font-display:swap}}@font-face{{font-family:'Editors Note Text';src:url('/assets/fonts/editors-note-text-bolditalic.woff2') format('woff2'),url('/assets/fonts/editors-note-text-bolditalic.woff') format('woff');font-weight:700;font-style:italic;font-display:swap}}:root{{--ink:#141414;--paper:#F4F1EA;--grass:#2D4A2B;--rough:#A8A878;--flag:#C7362C;
--serif:'Editors Note Text',Georgia,serif;--display:'In The Margins','Editors Note Text',Georgia,serif;
--sans:'Inter',-apple-system,sans-serif;--mono:'JetBrains Mono',monospace;}}
*{{margin:0;padding:0;box-sizing:border-box;}}
body{{background:var(--paper);color:var(--ink);font-family:var(--sans);}}
.nav{{position:sticky;top:0;background:var(--paper);border-bottom:.5px solid var(--ink);z-index:50}}
.nav-inner{{max-width:1400px;margin:0 auto;padding:18px 32px;display:flex;align-items:center;justify-content:space-between;gap:32px}}
.nav-wordmark{{font-family:var(--display);font-size:22px;color:var(--ink);text-decoration:none;letter-spacing:.01em;}}
.nav-links{{display:flex;gap:24px;}}
.nav-links a{{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink);text-decoration:none;padding:6px 0;border-bottom:1px solid transparent;transition:border-color .15s}}.nav-links a:hover{{border-bottom-color:var(--ink)}}
.nav-links a.active{{border-bottom:1px solid var(--ink)}}
.nav-cta{{margin-left:auto;font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink);text-decoration:none;border:1px solid var(--ink);padding:7px 12px;border-radius:2px;}}
.bi-hero{{position:relative;height:30vh;min-height:240px;max-height:340px;overflow:hidden;background:var(--ink);}}
.bi-hero img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 70%;}}
.bi-hero img.mobile{{display:none;}}
.bi-hero::after{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,20,.15) 0%,rgba(20,20,20,0) 30%,rgba(20,20,20,0) 55%,rgba(20,20,20,.55) 100%);pointer-events:none;}}
.bi-hero-content{{position:absolute;inset:0;z-index:2;max-width:1200px;margin:0 auto;padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;}}
.bi-hero-stamp{{color:var(--paper);font-family:var(--mono);font-size:10px;letter-spacing:.18em;text-transform:uppercase;display:flex;align-items:center;gap:10px;}}
.bi-hero-stamp .pulse{{width:8px;height:8px;border-radius:50%;background:var(--flag);animation:bipulse 1.8s ease-in-out infinite;}}
@keyframes bipulse{{0%,100%{{opacity:1;transform:scale(1);}}50%{{opacity:.4;transform:scale(.85);}}}}
.bi-hero-title{{color:var(--paper);font-family:var(--serif);font-weight:400;font-style:italic;font-size:clamp(28px,3.6vw,46px);line-height:.95;letter-spacing:-.02em;}}
.bi-hero-sub{{color:var(--paper);margin-top:10px;max-width:540px;font-size:13px;line-height:1.5;opacity:.92;}}
@media(max-width:640px){{.bi-hero img.desktop{{display:none;}}.bi-hero img.mobile{{display:block;object-position:center 65%;}}.bi-hero{{height:26vh;min-height:210px;}}}}
.bi-head{{max-width:1200px;margin:0 auto;padding:44px 24px 8px;}}
.bi-kicker{{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--grass);}}
h1{{font-family:var(--serif);font-weight:600;font-size:clamp(34px,5vw,54px);line-height:1.05;letter-spacing:-.01em;margin:14px 0 18px;max-width:20ch;}}
.bi-intro{{font-size:17px;line-height:1.65;color:#42463f;max-width:64ch;}}
.bi-intro em{{font-style:italic;}}
.bi-count{{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#6e736c;margin-top:14px;}}
.bi-filters{{max-width:1200px;margin:26px auto 6px;padding:0 24px;display:flex;flex-wrap:wrap;gap:8px;}}
.bi-pill{{font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;
background:transparent;border:1px solid rgba(20,20,20,.35);border-radius:100px;padding:7px 14px;cursor:pointer;color:var(--ink);}}
.bi-pill.on{{background:var(--ink);color:var(--paper);border-color:var(--ink);}}
.bi-grid{{max-width:1200px;margin:22px auto 80px;padding:0 24px;display:grid;grid-template-columns:repeat(auto-fill,minmax(268px,1fr));gap:22px;}}
.bi-card{{background:#fff;border:1px solid rgba(20,20,20,.12);border-radius:8px;overflow:hidden;color:var(--ink);display:flex;flex-direction:column;transition:transform .15s ease, box-shadow .15s ease;}}
.bi-imglink,.bi-namelink{{color:inherit;text-decoration:none;}}
.bi-card:hover{{transform:translateY(-3px);box-shadow:0 10px 28px rgba(20,20,20,.10);}}
.bi-img{{aspect-ratio:4/3;overflow:hidden;background:#eceae2;position:relative;}}
.bi-img img{{width:100%;height:100%;object-fit:cover;display:block;}}
.bi-gal{{display:flex;height:100%;overflow-x:auto;scroll-snap-type:x mandatory;
  scrollbar-width:none;-ms-overflow-style:none;}}
.bi-gal::-webkit-scrollbar{{display:none;}}
.bi-slide{{flex:0 0 100%;scroll-snap-align:start;height:100%;}}
.bi-slide img{{width:100%;height:100%;object-fit:cover;display:block;}}
.bi-gal:focus-visible{{outline:2px solid var(--grass);outline-offset:-2px;}}
.bi-tags{{display:flex;flex-wrap:wrap;gap:5px;margin:0 0 8px;}}
.bi-tag{{font-family:var(--mono);font-size:9.5px;letter-spacing:.07em;text-transform:uppercase;
  border:1px solid rgba(61,107,53,.35);color:#3d6b35;background:rgba(61,107,53,.06);
  padding:3px 7px;border-radius:3px;text-decoration:none;white-space:nowrap;}}
.bi-tag:hover{{background:#3d6b35;color:#fff;border-color:#3d6b35;}}
.bi-attrs{{display:flex;flex-wrap:wrap;gap:5px;margin:0 0 8px;}}
.bi-attr{{font-family:var(--mono);font-size:9.5px;letter-spacing:.07em;text-transform:uppercase;
  border:1px solid rgba(20,20,20,.22);color:#4a4a44;background:transparent;
  padding:3px 7px;border-radius:3px;text-decoration:none;white-space:nowrap;}}
.bi-attr:hover{{background:var(--ink);color:var(--paper);border-color:var(--ink);}}
.bi-pill-attr{{border-style:dashed;}}
.bi-pill-attr.on{{background:var(--ink);color:var(--paper);border-style:solid;}}
.bi-pill-taste{{border-color:rgba(61,107,53,.45);color:#3d6b35;}}
.bi-pill-taste.on{{background:#3d6b35;border-color:#3d6b35;color:#fff;}}
.bi-noimg{{width:100%;height:100%;background:repeating-linear-gradient(45deg,#eceae2,#eceae2 10px,#e4e1d7 10px,#e4e1d7 20px);}}
.bi-body{{padding:16px 16px 18px;display:flex;flex-direction:column;gap:7px;flex:1;}}
.bi-name{{font-family:var(--serif);font-weight:600;font-size:19px;letter-spacing:-.01em;}}
.bi-meta{{font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:var(--grass);}}
.bi-line{{font-size:13.5px;line-height:1.55;color:#4a4f48;flex:1;}}
.bi-more{{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;border-bottom:1px solid var(--ink);align-self:flex-start;padding-bottom:2px;color:inherit;text-decoration:none;}}
.bi-covlink{{margin-top:10px;border-top:1px solid rgba(20,20,20,.1);padding-top:9px;font-family:var(--mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--grass);text-decoration:none;}}
.bi-covlink:hover{{color:var(--ink);}}
.bi-zero{{display:none;max-width:1200px;margin:30px auto;padding:0 24px;font-family:var(--mono);font-size:12px;color:#6e736c;}}
.bp-about{{max-width:1200px;margin:0 auto;padding:0 24px 10px;}}
.bp-about p{{max-width:68ch;font-size:16.5px;line-height:1.65;margin:0 0 14px;}}
.bp-faqh{{font-family:var(--serif);font-size:19px;font-weight:600;margin:26px 0 8px;}}
.bp-q{{max-width:68ch;border-top:1px solid rgba(20,20,20,.15);padding:11px 0;}}
.bp-q summary{{cursor:pointer;font-weight:600;font-size:15.5px;}}
.bp-q p{{margin:8px 0 0;font-size:15.5px;}}
footer{{border-top:1px solid rgba(20,20,20,.15);padding:26px 24px 60px;max-width:1200px;margin:0 auto;font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#6e736c;}}
@media(max-width:640px){{.nav-links{{gap:12px;}}.nav-links a{{font-size:9.5px;}}.nav-cta{{display:none;}}}}
</style>
{GA}
{GC}
</head>
<body>
<nav class="nav" role="navigation" aria-label="Main navigation">
  <div class="nav-inner">
    <a href="/" class="nav-wordmark">The Grassy Issue</a>
    <div class="nav-links">
      <a href="/#feed">The Feed</a>
      <a href="/field-guide">Field Guides</a>
      <a href="/brands" class="active">Brands</a>
      <a href="/about">About</a>
    </div>
  </div>
</nav>

<div class="bi-hero">
  <img src="/images/hero-wide.jpg" alt="Live oaks reflected in a pond at sunset at Jimmy Clay Golf Course, Austin" class="desktop" loading="eager" />
  <img src="/images/hero.jpg" alt="Live oaks reflected in a pond at sunset at Jimmy Clay Golf Course, Austin" class="mobile" loading="eager" />
  <div class="bi-hero-content">
    <div class="bi-hero-stamp"><span class="pulse"></span><span>The Brand Index &middot; Live from Austin</span></div>
    <div>
      <div class="bi-hero-title">THE GRASSY ISSUE</div>
      <p class="bi-hero-sub">A running index of modern golf culture. Independent brands, gear, courses, people and things worth knowing. Curated from Austin.</p>
    </div>
  </div>
</div>

<header class="bi-head">
  <span class="bi-kicker">[ The Brand Index ]</span>
  <h1>Golf Brands &amp; Independent Makers</h1>
  <p class="bi-intro">A running index of independent golf brands &mdash; apparel, clubs, bags,
  headcovers and the occasional oddity &mdash; from Texas to Tasmania to Tokyo. Every brand here
  has been researched, photographed and written up by The Grassy Issue, curated from Austin.
  Each card links to our full coverage. <em>The index grows every week.</em></p>
  <div class="bi-count"><span id="bi-showing">{N}</span> of {N} brands &middot; Updated {UPD}</div>
</header>

<div class="bi-filters" role="tablist" aria-label="Filter brands">
{chr(10).join("  "+p for p in pills)}
</div>

<h2 class="bp-gridhdr">All {N} Brands in the Index</h2>
<div class="bi-grid" id="bi-grid">
{chr(10).join(cards)}
</div>
<p class="bi-zero" id="bi-zero">Nothing in that combination yet &mdash; the index grows every week.</p>

<footer>The Grassy Issue &middot; Golf culture, in a running feed &middot; Austin, TX</footer>

<script>
(function(){{
  var pills=document.querySelectorAll('.bi-pill'),cards=document.querySelectorAll('.bi-card');
  var showing=document.getElementById('bi-showing'),zero=document.getElementById('bi-zero');
  pills.forEach(function(p){{p.addEventListener('click',function(){{
    pills.forEach(function(x){{x.classList.remove('on');}});p.classList.add('on');
    var f=p.dataset.f,n=0;
    cards.forEach(function(c){{
      var show=f==='all'||(' '+c.dataset.tags+' ').indexOf(' '+f+' ')>=0;
      c.style.display=show?'':'none';if(show)n++;}});
    showing.textContent=n;zero.style.display=n?'none':'block';
  }});}});
}})();
</script>
</body>
</html>'''

os.makedirs(os.path.join(ROOT, "brands"), exist_ok=True)

# Read the page we are about to replace FIRST. id="bx" is the root element of the
# approved field-guide design; if it is there, the file on disk is the one that
# ships and we are about to revert it. Recorded here, acted on at the bottom.
_IDX = os.path.join(ROOT, "brands", "index.html")
_CLOBBERED_APPROVED = (os.path.exists(_IDX)
                       and 'id="bx"' in open(_IDX, encoding="utf-8").read())

open(_IDX, "w", encoding="utf-8").write(page)
print(f"wrote brands/index.html — {N} brands, {len(page)} bytes")
if missing_img: print("no image resolved for:", missing_img)
if DUPES:
    print("\n!! DUPLICATE card images — these brands share a lead frame:")
    for k, v in DUPES.items():
        print(f"   {k}\n       " + ", ".join(v))
    print("   Fix by adding an anchor to the brand's url in data/brands.json, or an\n"
          "   explicit \"img\", so resolve_frames() can tell them apart.\n")

# ------------------------------------------------- per-brand coverage pages
THUMBS = json.load(open(os.path.join(ROOT, "data", "post-thumbs.json")))

# ---- data the reworked brand-page header needs ----------------------------
# REAL_PROFILES: the 49 brands that actually have a dedicated profile post.
# Everything else was being given a "Read the full profile →" link pointing at
# whichever roundup happened to mention it — 86 of 135 pages made a promise the
# destination did not keep. Vuori's went to "10 Technical Fabric Tops for
# Summer"; Daphne's went to an anchor inside a women-founded-brands roundup. The
# CTA is now only emitted where a real profile exists.
try:
    REAL_PROFILES = set(json.load(open(os.path.join(ROOT, "research", "profile-truth.json"),
                                       encoding="utf-8"))["real"])
except (OSError, KeyError):
    REAL_PROFILES = set()

# STORES: brand -> its own shop. Derived only where a domain stem matched the
# brand name or slug EXACTLY. Fuzzy substring matching was tried and thrown
# away: it sent five brands with "golf" in the name to golf.com, a magazine.
# A brand missing here gets no button rather than a guessed one.
try:
    STORES = json.load(open(os.path.join(ROOT, "data", "brand-stores.json"),
                            encoding="utf-8"))["stores"]
except (OSError, KeyError):
    STORES = {}

TAGL = {"design-nerd": "Design Nerd", "made-by-hand": "Made by Hand",
        "independent": "Independent", "loud-on-purpose": "Loud on Purpose",
        "muni-energy": "Muni Energy", "post-round-friendly": "Post-Round Friendly",
        "collab-machine": "Collab Machine", "quiet-luxury": "Quiet Luxury",
        "gorpcore": "Gorpcore", "range-rat": "Range Rat", "course-merch": "Course Merch",
        "member-guest": "Member-Guest", "dad-golf": "Dad Golf", "collector": "Collector",
        "loud": "Loud"}


# ---- brand page redesign, 15 Oct 2026 ---------------------------------------
# Lenny: "I want these pages to look better, we need a large hero, links to socials
# and website and then the stories we've featured under that." He picked mockup
# Option A (full-width hero, "Find them" box, compact Brand to Know strip, then a
# 3-up story grid). Website + Instagram come from data/brand-socials.json, which
# was read off each brand's own site; a brand with nothing found gets no button.
try:
    SOCIALS = {k: v for k, v in json.load(open(os.path.join(ROOT, "data", "brand-socials.json"),
                                              encoding="utf-8")).items() if not k.startswith("_")}
except (OSError, ValueError):
    SOCIALS = {}
try:
    HEROES = {k: v for k, v in json.load(open(os.path.join(ROOT, "data", "brand-heroes.json"),
                                             encoding="utf-8")).items() if not k.startswith("_")}
except (OSError, ValueError):
    HEROES = {}
try:
    from PIL import Image as _PIL
except ImportError:
    _PIL = None


def _imgw(path):
    try:
        return _PIL.open(ROOT + path).size[0] if _PIL else 0
    except Exception:
        return 0


_DATES = {}


def _post_date(url):
    u = url.split("#")[0]
    if u not in _DATES:
        d = ""
        pth = _page_of(u)
        if pth:
            m = re.search(r'"datePublished":\s*"(\d{4}-\d\d-\d\d)', open(pth, encoding="utf-8").read())
            d = m.group(1) if m else ""
        _DATES[u] = d
    return _DATES[u]


def _fmt_date(d):
    try:
        return _dt.date.fromisoformat(d).strftime("%b %-d, %Y")
    except Exception:
        return ""


def profile_entry(b, men):
    """The one dedicated profile post (a Brand to Know / Revisited), if there is one."""
    for e in men:
        u = e["url"]
        if e.get("profile") and "#" not in u and (b["slug"] in REAL_PROFILES or "brand-to-know" in u or "revisited" in u):
            return e
    return None


def hero_for(b, prof):
    """('wide', [img]) when the profile post has a real wide hero, else ('tri', up to 3 frames)."""
    # Curated single heroes win (data/brand-heroes.json, Lenny 15 Oct 2026: "find more
    # single hero shots for more brands especially if they have multiple posts").
    cur = HEROES.get(b["slug"])
    if cur and os.path.exists(ROOT + cur):
        return "wide", [cur]
    if prof:
        pth = _page_of(prof["url"])
        if pth:
            m = re.search(r'<div class="drop-hero-img">\s*<img src="([^"]+)"', open(pth, encoding="utf-8").read())
            if m and os.path.exists(ROOT + m.group(1)) and _imgw(m.group(1)) >= 1600:
                return "wide", [m.group(1)]
    # Lead with the curated gallery, then the first frame of each card this brand
    # has in ANY post (the gallery alone is often a single frame).
    fr = [f for f in GALLERIES.get(b["slug"], []) if os.path.exists(ROOT + f)][:1]
    n = _norm(b["name"])
    for e in sorted(MENTIONS.get(b["slug"], []), key=lambda e: _post_date(e["url"]), reverse=True):
        pth = _page_of(e["url"])
        if not pth or len(fr) >= 3:
            continue
        for bt, nt, frames in _cards(open(pth, encoding="utf-8").read()):
            lead = _norm(bt.split("\u00b7")[0])
            if frames and lead and (lead == n or (n.startswith(lead) and len(lead) >= 4) or (lead.startswith(n) and len(n) >= 4)):
                f = frames[0]
                if f not in fr and os.path.exists(ROOT + f):
                    fr.append(f)
                    break
    for f in GALLERIES.get(b["slug"], []):
        if len(fr) >= 3:
            break
        if f not in fr and os.path.exists(ROOT + f):
            fr.append(f)
    return "tri", fr[:3]

IG_SVG = ('<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.8" '
          'aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/>'
          '<circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>')

BP2_CSS = """
/* --- brand page v2 (Option A), 15 Oct 2026 --------------------------------- */
.bp-head{max-width:none;margin:0;padding:0;text-align:left;display:block}
.bp2-hero{position:relative;height:clamp(380px,52vw,620px);background:#1d1d1b;overflow:hidden}
.bp2-hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 18%;display:block}
.bp2-tri{position:absolute;inset:0;display:grid;gap:4px}
.bp2-hero>img.bp2-blur{inset:-30px;width:calc(100% + 60px);height:calc(100% + 60px);filter:blur(30px) brightness(.62) saturate(1.1)}
.bp2-hero>img.bp2-solo{inset:auto;right:7%;top:9%;height:82%;width:auto;aspect-ratio:4/5;box-shadow:0 18px 50px rgba(0,0,0,.35)}
@media(max-width:760px){.bp2-hero>img.bp2-solo{right:50%;transform:translateX(50%);top:6%;height:58%}}
.bp2-tri img{width:100%;height:100%;object-fit:cover;display:block}
.bp2-shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(0,0,0,.74))}
.bp2-cap{position:absolute;left:0;right:0;bottom:0;max-width:1200px;margin:0 auto;padding:0 24px 40px;color:#fff}
.bp2-cap .bp-crumb a{color:#fff;opacity:.85}.bp2-cap .bp-crumb{color:#fff;opacity:.9}
.bp2-cap h1{font-family:var(--serif);font-weight:700;font-size:clamp(40px,7vw,88px);line-height:1;letter-spacing:-.02em;margin:12px 0 14px;color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.25)}
.bp2-cap .bp-meta{color:#fff;opacity:.92;margin:0}
.bp2-find{max-width:1200px;margin:0 auto;padding:36px 24px 34px;display:grid;grid-template-columns:1.45fr 1fr;gap:44px;border-bottom:1px solid rgba(20,20,20,.15)}
.bp2-find .bp-line{font-family:var(--serif);font-size:20px;line-height:1.55;color:var(--ink);max-width:none;margin:0 0 16px}
.bp2-box{border-left:1px solid rgba(20,20,20,.2);padding-left:32px}
.bp2-lab{font-family:var(--mono);font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--grass);margin-bottom:12px}
.bp2-box .bp-actions{flex-direction:column;align-items:flex-start;gap:10px;margin:0}
.bp-store,.bp-ig{display:inline-flex;align-items:center;gap:8px;font-family:var(--mono);font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;padding:11px 16px;border:1px solid var(--ink);text-decoration:none}
.bp-store{background:var(--ink);color:var(--paper)}.bp-store:hover{background:var(--grass);border-color:var(--grass)}
.bp-ig{color:var(--ink);background:transparent}.bp-ig:hover{border-color:var(--grass);color:var(--grass)}
.bp2-count{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;opacity:.55;margin-top:16px}
.bp2-stories{max-width:1200px;margin:0 auto;padding:40px 24px 0}
.bp2-stories .bp-gridhdr{margin:6px 0 22px;padding:0;font-size:28px}
.bp2-kick{font-family:var(--mono);font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--grass)}
.bp2-feat{display:grid;grid-template-columns:calc((100% - 44px)/3) 1fr;background:var(--grass);color:#fff;text-decoration:none;margin:0 0 24px}
.bp2-feat img{width:100%;height:100%;min-height:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.bp2-feat .b{padding:22px 28px;display:flex;flex-direction:column;justify-content:center}
.bp2-feat .c{font-family:var(--mono);font-size:10px;letter-spacing:.18em;text-transform:uppercase;opacity:.8;margin-bottom:8px}
.bp2-feat .t{font-family:var(--serif);font-weight:700;font-size:22px;line-height:1.2;margin-bottom:8px}
.bp2-feat .d{font-family:var(--serif);font-size:14.5px;line-height:1.5;opacity:.9}
.bp2-feat .r{margin-top:12px;font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;border-bottom:1px solid rgba(255,255,255,.7);align-self:flex-start;padding-bottom:2px}
.bp2-feat:hover .t{text-decoration:underline}
.bp2-guide{grid-template-columns:1fr calc((100% - 44px)/2);background:var(--ink);color:var(--paper);border:1px solid var(--ink)}
.bp2-guide .g-img{order:2;position:relative;overflow:hidden;min-height:360px}
.bp2-guide .g-img img{position:absolute;inset:0;width:100%;height:100%;aspect-ratio:auto;object-fit:cover;transition:transform .6s ease}
.bp2-guide:hover .g-img img{transform:scale(1.03)}
.bp2-guide .g-flag{position:absolute;top:14px;left:14px;background:var(--flag,#C7362C);color:var(--paper);font-family:var(--mono);font-size:9px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;padding:6px 11px}
.bp2-guide .b{order:1;padding:34px 36px}
.bp2-guide .c{opacity:.65}
.bp2-guide .t{font-style:italic;font-weight:400;font-size:28px;line-height:1.12;letter-spacing:-.01em;margin-bottom:12px}
.bp2-guide .d{opacity:.8}
.bp2-guide .r{margin-top:18px;border:1px solid var(--paper);padding:9px 14px;font-size:10px}
.bp2-guide:hover .t{text-decoration:none}.bp2-guide:hover .r{background:var(--paper);color:var(--ink)}
.bp2-stories .bp-grid{padding:0;margin:0 0 70px;grid-template-columns:repeat(3,1fr)}
.bp2-stories .bp-card{border-radius:0}
.bp2-stories .bp-thumb{aspect-ratio:4/3}
.bp2-stories .bp-title{font-size:19px;font-weight:700;line-height:1.22}
@media(max-width:900px){.bp2-stories .bp-grid{grid-template-columns:repeat(2,1fr)}.bp2-feat{grid-template-columns:calc((100% - 22px)/2) 1fr}}
@media(max-width:760px){.bp2-find{grid-template-columns:1fr;gap:24px}.bp2-box{border-left:0;padding-left:0;border-top:1px solid rgba(20,20,20,.15);padding-top:20px}
 .bp2-feat{grid-template-columns:1fr}.bp2-guide .g-img{order:0;min-height:0;aspect-ratio:4/3}.bp2-guide .b{padding:22px 20px}.bp2-guide .t{font-size:23px}.bp2-stories .bp-grid{grid-template-columns:1fr}.bp2-hero{height:440px}}
"""


def brand_page(b):
    slug = b["slug"]; name = H.escape(b["name"])
    men = MENTIONS.get(slug, [])
    men = sorted(men, key=lambda e: not e.get("profile"))

    # --- the CTA that used to lie ------------------------------------------
    profile_cta = (f'<a class="bp-profile" href="{b["url"]}">Read the full profile &rarr;</a>'
                   if slug in REAL_PROFILES else "")
    st = STORES.get(slug)
    store_cta = (f'<a class="bp-store" href="{st["url"]}" target="_blank" '
                 f'rel="noopener">Shop {name} &#8599;</a>' if st else "")

    # --- tag chips: navigation instead of white space ----------------------
    # Only link a chip when its tag page exists (29 Sep 2026: "collector" had no
    # page, so two brand pages linked to a 404 — bad for crawlers and readers).
    chips = "".join(
        (f'<a class="bp-chip" href="/brands/tag/{t}">{TAGL.get(t, t.replace("-", " ").title())}</a>'
         if os.path.isfile(os.path.join(ROOT, "brands", "tag", f"{t}.html"))
         else f'<span class="bp-chip">{TAGL.get(t, t.replace("-", " ").title())}</span>')
        for t in b.get("tags", []))
    tag_chips = f'<div class="bp-chips">{chips}</div>' if chips else ""

    # --- honest grid heading ------------------------------------------------
    # "Every Grassy Issue Post Featuring X" over a single card read as a boast
    # about nothing. Say the number.
    n = len(men)
    grid_hdr = (f"Every Grassy Issue Post Featuring {name}" if n > 2
                else (f"Where {name} Has Appeared" if n > 1 else f"Our Coverage of {name}"))

    # --- related brands: the thin-page filler that is actually useful --------
    # A page with one post card dies below the fold. Brands sharing a taste tag
    # give the reader somewhere to go and give the index internal links it
    # otherwise lacks. Self is excluded; capped at six.
    mine = set(b.get("tags", []))
    kin = [x for x in BRANDS
           if x["slug"] != slug and mine & set(x.get("tags", []))
           and MENTIONS.get(x["slug"])]
    kin.sort(key=lambda x: (-len(mine & set(x.get("tags", []))), x["name"]))
    kin = kin[:6]
    related_block = ""
    if kin:
        shared = sorted(mine & set(kin[0].get("tags", [])))
        lab = TAGL.get(shared[0], shared[0]) if shared else "the index"
        cards = "".join(
            f'<a class="bp-kin" href="/brands/{k["slug"]}">'
            f'<span class="bp-kin-name">{H.escape(k["name"])}</span>'
            f'<span class="bp-kin-line">{H.escape(_clip(k["line"], 88))}</span></a>' for k in kin)
        related_block = (f'\n<h2 class="bp-gridhdr">More {lab}</h2>\n'
                         f'<div class="bp-kins">{cards}</div>')
    loc = H.escape(b["loc"]) if b["loc"] != "—" else ""
    cats_txt = " &middot; ".join(CATL[c] for c in b["cats"])
    img = resolve_img(b)
    tiles = []
    for e in men:
        t = THUMBS.get(e["url"], {})
        ti = t.get("img")
        cat = H.escape(t.get("cat", "Drops & Brands"))
        badge = '<span class="bp-badge">The Profile</span>' if e.get("profile") else ""
        # titles in brand-mentions.json arrive both as plain text and as entity
        # strings ("&mdash;"); unescape first or the page shows "&amp;mdash;" (2026-09-14)
        e = dict(e, title=H.unescape(e["title"]))
        thumb = (f'<div class="bp-thumb"><img src="{ti}" loading="lazy" alt="{H.escape(e["title"])}">{badge}</div>'
                 if ti else f'<div class="bp-thumb bp-nothumb">{badge}</div>')
        tiles.append(f'''  <a class="bp-card" href="{e["url"]}">
    {thumb}
    <div class="bp-body">
      <div class="bp-kicker">{cat}</div>
      <div class="bp-title">{H.escape(e["title"])}</div>
    </div>
  </a>''')
    ld = json.dumps({"@context":"https://schema.org","@type":"CollectionPage",
      "name":f"{b['name']} — All Grassy Issue Coverage",
      "url":f"https://thegrassyissue.com/brands/{slug}",
      "mainEntity":{"@type":"ItemList","numberOfItems":len(men),
        "itemListElement":[{"@type":"ListItem","position":i+1,"name":e["title"],
          "url":"https://thegrassyissue.com"+e["url"]} for i,e in enumerate(men)]}}, ensure_ascii=False)
    heroimg = f'<img src="{img}" alt="{name} — independent golf brand" loading="eager">' if img else ''

    # ---- v2: hero, Find them box, compact profile strip, story grid ----------
    prof = profile_entry(b, men)
    kind, himgs = hero_for(b, prof)
    if kind == "wide":
        hero_media = f'<img src="{himgs[0]}" alt="{name}" fetchpriority="high">'
    elif len(himgs) == 1:
        hero_media = (f'<img class="bp2-blur" src="{himgs[0]}" alt="" aria-hidden="true">'
                      f'<img class="bp2-solo" src="{himgs[0]}" alt="{name}" fetchpriority="high">')
    elif himgs:
        hero_media = (f'<div class="bp2-tri" style="grid-template-columns:repeat({len(himgs)},1fr)">'
                      + "".join('<img src="%s" alt="%s, photo %d" %s>' % (f, name, i + 1, 'fetchpriority="high"' if i == 0 else 'loading="lazy"')
                                for i, f in enumerate(himgs)) + '</div>')
    else:
        hero_media = ""
    soc = SOCIALS.get(slug, {})
    site = soc.get("website") or (st["url"] if st else None)
    ig = soc.get("instagram")
    host = re.sub(r"^www\.", "", re.sub(r"^https?://", "", site or "").split("/")[0])
    store_cta = (f'<a class="bp-store" href="{site}" target="_blank" rel="noopener">Visit {H.escape(host)} &#8599;</a>'
                 if site else "")
    ig_cta = (f'<a class="bp-ig" href="https://www.instagram.com/{ig}/" target="_blank" rel="noopener">{IG_SVG} @{H.escape(ig)}</a>'
              if ig else "")
    find_box = (f'<div class="bp2-box"><div class="bp2-lab">Find them</div><div class="bp-actions">{store_cta}{ig_cta}</div>'
                f'<div class="bp2-count">{n} TGI stor{"ies" if n != 1 else "y"}</div></div>') if (store_cta or ig_cta) else \
               (f'<div class="bp2-box"><div class="bp2-lab">On TGI</div><div class="bp-actions"></div>'
                f'<div class="bp2-count" style="margin-top:0">{n} TGI stor{"ies" if n != 1 else "y"}</div></div>')
    feat = ""
    # Featured non-profile posts (brand-mentions "feature": label), e.g. SLOAT's Guest Field Guide (Lenny 30 Nov
    # 2026: "I want SLOAT's field guide to be formatted on their brand page similar to the brand to know profile").
    feats = [e for e in men if e.get("feature") and not (prof and e["url"] == prof["url"])]
    fset = {e["url"] for e in feats}
    rest = [e for e in men if not (prof and e["url"] == prof["url"]) and e["url"] not in fset]
    rest.sort(key=lambda e: _post_date(e["url"]), reverse=True)
    if prof:
        ft = THUMBS.get(prof["url"], {}).get("img")
        if kind == "wide" and ft == himgs[0]:
            ch = os.path.dirname(himgs[0]) + "/card-hero.jpg"
            alt_f = [f for f in GALLERIES.get(slug, []) if f != himgs[0]]
            ft = ch if os.path.exists(ROOT + ch) else (alt_f[0] if alt_f else ft)
        ptitle = H.unescape(prof["title"])
        pdesc = ""
        pth = _page_of(prof["url"])
        if pth:
            dm = re.search(r'<meta name="description" content="([^"]*)"', open(pth, encoding="utf-8").read())
            pdesc = H.unescape(dm.group(1)) if dm else ""
            pdesc = re.sub(r"^Brand to Know: [^.]*\.\s*", "", pdesc)
        feat = (f'<a class="bp2-feat" href="{prof["url"]}">' + (f'<img src="{ft}" alt="{H.escape(ptitle)}" loading="lazy">' if ft else "")
                + f'<div class="b"><div class="c">The Profile &middot; {_fmt_date(_post_date(prof["url"]))}</div>'
                f'<div class="t">{H.escape(ptitle)}</div>' + (f'<div class="d">{H.escape(_clip(pdesc, 170))}</div>' if pdesc else "")
                + '<div class="r">Read the profile &rarr;</div></div></a>')
    for fe in feats:
        fimg = fe.get("feature_img") or THUMBS.get(fe["url"], {}).get("img")
        ftitle = H.unescape(fe["title"])
        fdesc = ""
        fpth = _page_of(fe["url"])
        if fpth:
            dm = re.search(r'<meta name="description" content="([^"]*)"', open(fpth, encoding="utf-8").read())
            fdesc = H.unescape(dm.group(1)) if dm else ""
            fdesc = re.sub(r"^(Brand to Know|Guest Field Guide)[^.]*\.(\s*\d+\.)?\s*", "", fdesc)
        # Guest Field Guides get their own look (Lenny, 17 Dec 2026: "I want the field guides and the brands to know
        # pages on the dedicated brands pages to look more different"): ink panel like the homepage Special Field Note
        # box, photo on the right with a red flag, italic title, boxed CTA. The Profile keeps the green band, photo left.
        gcls = " bp2-guide" if "guide" in fe["feature"].lower() else ""
        flag = f'<span class="g-flag">{H.escape(fe["feature"])}</span>' if gcls else ""
        feat += (f'<a class="bp2-feat{gcls}" href="{fe["url"]}">' + (f'<div class="g-img"><img src="{fimg}" alt="{H.escape(ftitle)}" loading="lazy"' + (f' style="object-position:{fe["feature_pos"]}"' if fe.get("feature_pos") else "") + f'>{flag}</div>' if fimg and gcls else (f'<img src="{fimg}" alt="{H.escape(ftitle)}" loading="lazy">' if fimg else ""))
                 + f'<div class="b"><div class="c">{"A Special Field Note" if gcls else H.escape(fe["feature"])} &middot; {_fmt_date(_post_date(fe["url"]))}</div>'
                 f'<div class="t">{H.escape(ftitle)}</div>' + (f'<div class="d">{H.escape(_clip(fdesc, 170))}</div>' if fdesc else "")
                 + f'<div class="r">{H.escape(fe.get("feature_cta", "Read it"))} &rarr;</div></div></a>')
    tiles = []
    for e in rest:
        t = THUMBS.get(e["url"], {})
        ti = t.get("img")
        cat = H.escape(t.get("cat", "Drops & Brands"))
        dt = _fmt_date(_post_date(e["url"]))
        e = dict(e, title=H.unescape(e["title"]))
        thumb = (f'<div class="bp-thumb"><img src="{ti}" loading="lazy" alt="{H.escape(e["title"])}"></div>'
                 if ti else '<div class="bp-thumb bp-nothumb"></div>')
        tiles.append(f'''  <a class="bp-card" href="{e["url"]}">
    {thumb}
    <div class="bp-body">
      <div class="bp-kicker">{cat}{" &middot; " + dt if dt else ""}</div>
      <div class="bp-title">{H.escape(e["title"])}</div>
    </div>
  </a>''')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{b["name"]} &mdash; All Coverage | The Grassy Issue</title>
<meta name="description" content="Every Grassy Issue post featuring {b["name"]} — {len(men)} article{"s" if len(men)!=1 else ""}, from the full profile to every edit and roundup that includes the brand.">
<link rel="canonical" href="https://thegrassyissue.com/brands/{slug}">
<meta property="og:title" content="{b["name"]} — All Grassy Issue Coverage">
<meta property="og:url" content="https://thegrassyissue.com/brands/{slug}">
<meta property="og:type" content="website">
{fonts}
<script type="application/ld+json">{ld}</script>
<style>
{margins_css}
@font-face{{font-family:'Editors Note Text';src:url('/assets/fonts/editors-note-text-regular.woff2') format('woff2'),url('/assets/fonts/editors-note-text-regular.woff') format('woff');font-weight:400;font-style:normal;font-display:swap}}@font-face{{font-family:'Editors Note Text';src:url('/assets/fonts/editors-note-text-italic.woff2') format('woff2'),url('/assets/fonts/editors-note-text-italic.woff') format('woff');font-weight:400;font-style:italic;font-display:swap}}@font-face{{font-family:'Editors Note Text';src:url('/assets/fonts/editors-note-text-bold.woff2') format('woff2'),url('/assets/fonts/editors-note-text-bold.woff') format('woff');font-weight:700;font-style:normal;font-display:swap}}@font-face{{font-family:'Editors Note Text';src:url('/assets/fonts/editors-note-text-bolditalic.woff2') format('woff2'),url('/assets/fonts/editors-note-text-bolditalic.woff') format('woff');font-weight:700;font-style:italic;font-display:swap}}:root{{--ink:#141414;--paper:#F4F1EA;--grass:#2D4A2B;--rough:#A8A878;--flag:#C7362C;
--serif:'Editors Note Text',Georgia,serif;--display:'In The Margins','Editors Note Text',Georgia,serif;
--sans:'Inter',-apple-system,sans-serif;--mono:'JetBrains Mono',monospace;}}
*{{margin:0;padding:0;box-sizing:border-box;}}
body{{background:var(--paper);color:var(--ink);font-family:var(--sans);}}
.nav{{position:sticky;top:0;background:var(--paper);border-bottom:.5px solid var(--ink);z-index:50}}
.nav-inner{{max-width:1400px;margin:0 auto;padding:18px 32px;display:flex;align-items:center;justify-content:space-between;gap:32px}}
.nav-wordmark{{font-family:var(--display);font-size:22px;color:var(--ink);text-decoration:none;letter-spacing:.01em;}}
.nav-links{{display:flex;gap:24px;}}
.nav-links a{{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink);text-decoration:none;padding:6px 0;border-bottom:1px solid transparent;transition:border-color .15s}}.nav-links a:hover{{border-bottom-color:var(--ink)}}
.nav-links a.active{{border-bottom:1px solid var(--ink)}}
/* Stacked, not flex. The flex version was written for a .bp-headtext wrapper
   that the tag and attribute pages never emit, so the kicker, the h1 and the
   intro landed side by side as three columns and the deck floated off to the
   right of the title. tag-page-extras.py restyles this too, for pages already
   on disk; this keeps a fresh build from reintroducing it. */
.bp-head{{max-width:1200px;margin:0 auto;padding:54px 24px 0;display:block;text-align:center;}}
.bp-head h1{{font-family:var(--serif);font-size:clamp(38px,5vw,60px);line-height:1.04;letter-spacing:-.02em;margin:0 0 18px;}}
.bp-head .bp-kicker{{display:block;margin:0 0 16px;opacity:.9;}}
.bp-head .bp-intro{{max-width:620px;margin:0 auto;font-family:var(--serif);font-size:19px;line-height:1.56;opacity:.82;}}
.bp-heroimg{{width:190px;aspect-ratio:1/1;overflow:hidden;border:1px solid rgba(20,20,20,.2);background:#eceae2;flex-shrink:0;}}
.bp-heroimg img{{width:100%;height:100%;object-fit:cover;display:block;}}
.bp-headtext{{flex:1;min-width:260px;}}
.bp-crumb{{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:12px;}}
.bp-crumb a{{color:var(--ink);text-decoration:none;opacity:.7;}}
.bp-crumb span{{opacity:.4;margin:0 6px;}}
.bp-kickline{{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--grass);}}
h1{{font-family:var(--serif);font-weight:600;font-size:clamp(32px,4.6vw,50px);line-height:1.05;letter-spacing:-.01em;margin:10px 0 10px;}}
.bp-meta{{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#6e736c;margin-bottom:12px;}}
.bp-line{{font-size:16px;line-height:1.65;color:#3f443e;max-width:60ch;margin-bottom:16px;}}
.bp-profile{{display:inline-block;font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;border-bottom:1px solid var(--ink);padding-bottom:2px;color:var(--ink);text-decoration:none;}}
.bp-gridhdr{{max-width:1200px;margin:34px auto 0;padding:0 24px;font-family:var(--serif);font-size:20px;font-weight:700;letter-spacing:-.01em;}}
/* --- reworked brand-page header, 21 Sept 2026 ---------------------------- */
/* Two CTAs sit side by side now: the profile link (only where a profile really
   exists) and the brand's own store. .bp-store is the filled one because for
   most of these pages it is the only thing a reader can actually act on. */
.bp-actions{{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-bottom:14px;}}
.bp-store{{display:inline-block;font-family:var(--mono);font-size:10px;letter-spacing:.12em;
  text-transform:uppercase;background:var(--ink);color:var(--paper);text-decoration:none;
  padding:9px 14px;border:1px solid var(--ink);}}
.bp-store:hover{{background:var(--grass);border-color:var(--grass);}}
.bp-chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:2px;}}
.bp-chip{{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;
  border:1px solid rgba(20,20,20,.22);border-radius:999px;padding:4px 10px;color:#4a4f49;
  text-decoration:none;}}
.bp-chip:hover{{border-color:var(--grass);color:var(--grass);}}
/* Related brands. A page with one post card used to end in white space; this
   gives it somewhere to go and the index some internal linking. */
.bp-kins{{max-width:1200px;margin:14px auto 0;padding:0 24px;display:grid;
  grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;}}
.bp-kin{{border:1px solid rgba(20,20,20,.14);padding:14px 15px;text-decoration:none;
  color:var(--ink);background:rgba(255,255,255,.35);display:block;}}
.bp-kin:hover{{border-color:var(--grass);}}
.bp-kin-name{{display:block;font-family:var(--serif);font-size:16px;font-weight:700;margin-bottom:5px;}}
.bp-kin-line{{display:block;font-size:12.5px;line-height:1.5;color:#5a5f58;}}
    .bp-grid{{max-width:1200px;margin:18px auto 80px;padding:0 24px;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:22px;}}
.bp-card{{background:#fff;border:1px solid rgba(20,20,20,.12);border-radius:8px;overflow:hidden;color:var(--ink);text-decoration:none;display:flex;flex-direction:column;transition:transform .15s ease, box-shadow .15s ease;}}
.bp-card:hover{{transform:translateY(-3px);box-shadow:0 10px 28px rgba(20,20,20,.10);}}
.bp-thumb{{aspect-ratio:16/10;overflow:hidden;background:#eceae2;position:relative;}}
.bp-thumb img{{width:100%;height:100%;object-fit:cover;display:block;transition:transform .3s ease;}}
.bp-card:hover .bp-thumb img{{transform:scale(1.04);}}
.bp-nothumb{{background:repeating-linear-gradient(45deg,#eceae2,#eceae2 10px,#e4e1d7 10px,#e4e1d7 20px);}}
.bp-badge{{position:absolute;top:10px;left:10px;background:var(--grass);color:var(--paper);font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;padding:4px 8px;border-radius:2px;}}
.bp-body{{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1;}}
.bp-kicker{{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--grass);}}
.bp-title{{font-family:var(--serif);font-weight:600;font-size:16.5px;line-height:1.3;letter-spacing:-.01em;}}
footer{{border-top:1px solid rgba(20,20,20,.15);padding:26px 24px 60px;max-width:1200px;margin:0 auto;font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#6e736c;}}
@media(max-width:640px){{.nav-links{{gap:12px;}}.nav-links a{{font-size:9.5px;}}.bp-heroimg{{width:120px;}}}}
{BP2_CSS}
</style>
</head>
<body>
<nav class="nav" role="navigation" aria-label="Main navigation">
  <div class="nav-inner">
    <a href="/" class="nav-wordmark">The Grassy Issue</a>
    <div class="nav-links">
      <a href="/#feed">The Feed</a>
      <a href="/field-guide">Field Guides</a>
      <a href="/brands" class="active">Brands</a>
      <a href="/about">About</a>
    </div>
  </div>
</nav>

<header class="bp-head">
  <div class="bp2-hero">{hero_media}<div class="bp2-shade"></div>
    <div class="bp2-cap">
      <div class="bp-crumb"><a href="/">Feed</a><span>/</span><a href="/brands">The Brand Index</a><span>/</span>{name}</div>
      <h1>{name}</h1>
      <div class="bp-meta">{loc}{" &middot; " if loc else ""}{cats_txt}</div>
    </div>
  </div>
</header>
<section class="bp2-find">
  <div><p class="bp-line">{b["line"]}</p>{tag_chips}</div>
  {find_box}
</section>

{about_block(b)}
<section class="bp2-stories">
<div class="bp2-kick">On The Grassy Issue</div>
<h2 class="bp-gridhdr">Every story featuring {name}</h2>
{feat}
<div class="bp-grid">
{chr(10).join(tiles)}
</div>
</section>
{related_block}

<footer>The Grassy Issue &middot; Golf culture, in a running feed &middot; Austin, TX</footer>
{GA}
{GC}
</body>
</html>'''

npages = 0
for b in BRANDS:
    if not MENTIONS.get(b["slug"]):
        continue
    html_out = brand_page(b)
    open(os.path.join(ROOT, "brands", b["slug"] + ".html"), "w", encoding="utf-8").write(html_out)
    npages += 1
print(f"wrote {npages} per-brand coverage pages in /brands/")

# ------------------------------------------------- taste-tag pages
# One page per tag at /brands/tag/<slug>. These, not the index, are the linkable
# assets — "the eleven brands doing Muni energy" is something people cite; a
# directory is not. Criteria are printed on the page so the tag is checkable.
TAG_COPY = {
 "muni-energy": ("Muni energy",
   "Gear made for public golf &mdash; unpretentious, priced so a weekly player can buy it, and often tied to a specific course or local cause.",
   "Core apparel under about $120, or an explicit public-course or community affiliation. No country-club signalling."),
 "design-nerd": ("Design nerd",
   "Brands where the reason to buy is a design decision rather than a logo, and which will tell you what that decision was.",
   "The brand explains construction or design rationale on its own product pages, and the work reads as considered to someone outside golf."),
 "quiet-luxury": ("Quiet luxury",
   "Expensive and undecorated. The money goes into the material, not the branding.",
   "Core piece above about $150, branding limited to a woven label or small mark, premium natural or technical materials."),
 "loud-on-purpose": ("Loud on purpose",
   "Print, colour and graphics are the product, not a finish applied to it afterwards.",
   "All-over prints, bold colourways, or graphics as the primary design element across the range rather than on one capsule."),
 "dad-golf": ("Dad golf",
   "Deliberately traditional, and not ironic about it.",
   "References pre-1990 golf clothing &mdash; four-button plackets, pleats, natural fibres, fuller cuts. No athleisure silhouettes."),
 "gorpcore": ("Gorpcore",
   "Outdoor and technical crossover, usually with a real lineage outside golf.",
   "Technical shells, ripstop, utility hardware, or a genuine hiking, climbing or workwear history."),
 "post-round-friendly": ("Post-round friendly",
   "Reads as normal clothes the moment you leave the course.",
   "No visible golf branding on the core range, and silhouettes that work in a bar without explanation."),
 "collab-machine": ("Collab machine",
   "Brands whose identity is built on who they work with rather than on their own line.",
   "Collaborations make up a substantial share of the catalogue, or the brand is better known for its partnerships than for what it makes alone."),
 "course-merch": ("Course merch",
   "Tied to a specific course or club &mdash; sometimes a real one, sometimes not.",
   "The range references a named course, club or municipal facility, or the brand exists to sell an invented club&rsquo;s merchandise."),
 "member-guest": ("Member-guest",
   "The dressed-up end of the index. What you wear when the round actually matters.",
   "The range is cut for an occasion rather than a practice session &mdash; collared, tailored, coordinated. Distinct from Quiet luxury, which is about restraint and price rather than occasion."),
 "range-rat": ("Range rat",
   "Built for practice and repetition rather than for the photograph.",
   "Hard-wearing, technical or deliberately cheap, and sold on durability or function rather than on how it looks in a lookbook."),
 "made-by-hand": ("Made by hand",
   "Small-batch or hand-finished by a named person.",
   "Hand-cut, hand-sewn, hand-knit, hand-stamped or made to order, by a maker the brand will name."),
}

EMDASH = "\u2014"


def tag_page(tag, label, blurb, criteria, key="tags", base="tag"):
    """Clone a generated brand page and swap its body — reuses the real head,
    nav, CSS and footer rather than duplicating them here."""
    tpl_brand = next(b for b in BRANDS if MENTIONS.get(b["slug"]))
    tpl = brand_page(tpl_brand)

    members = [b for b in sorted(BRANDS, key=lambda x: x["name"].lower()) if tag in b.get(key, [])]
    tiles = []
    for b in members:
        frames = (GAL.get(b["slug"], {}) or {}).get("frames") or []
        f = "/" + frames[0].lstrip("/") if frames else (resolve_img(b) or "")
        men = MENTIONS.get(b["slug"], [])
        href = f'/brands/{b["slug"]}' if men else b["url"]
        thumb = (f'<div class="bp-thumb"><img src="{f}" loading="lazy" alt="{H.escape(b["name"])}"></div>'
                 if f else '<div class="bp-thumb bp-nothumb"></div>')
        # NOTE: <span>, not <a>. The tile itself is <a class="bp-card">, and an
        # anchor nested inside an anchor is invalid HTML — the parser silently
        # splits each tile into three sibling fragments, so a 31-brand tag page
        # reported 67 cards and the chips were unreliable to click. The brand
        # index gets away with <a class="bi-tag"> because its card is a <div>.
        others = "".join(f'<span class="bi-tag">{TAGL[t]}</span>'
                         for t in b.get("tags", []) if t != tag and t in TAGL)
        locx = H.escape(b["loc"]) if b["loc"] != EMDASH else ""
        tagbar = '<div class="bi-tags">' + others + '</div>' if others else ""
        tiles.append(
            '  <a class="bp-card" href="' + href + '">\n    ' + thumb +
            '\n    <div class="bp-body">\n      <div class="bp-cat">' + locx +
            '</div>\n      <div class="bp-title">' + H.escape(b["name"]) +
            '</div>\n      <p class="bp-line">' + b["line"] + '</p>\n      ' +
            tagbar + '\n    </div>\n  </a>')

    desc = re.sub(r"&[a-z]+;", " ", blurb)
    ld = json.dumps({"@context":"https://schema.org","@type":"CollectionPage",
      "name": f"{label} \u2014 golf brands | The Grassy Issue", "description": desc,
      "url": f"https://thegrassyissue.com/brands/{base}/{tag}",
      "mainEntity":{"@type":"ItemList","numberOfItems":len(members),
        "itemListElement":[{"@type":"ListItem","position":i+1,"name":b["name"],
          "url":"https://thegrassyissue.com"+b["url"]} for i,b in enumerate(members)]}},
      ensure_ascii=False)

    out = tpl
    out = re.sub(r"<title>.*?</title>", f"<title>{label} &mdash; Golf Brands | The Grassy Issue</title>", out, 1, re.S)
    out = re.sub(r'<meta name="description" content=".*?">',
                 f'<meta name="description" content="{desc} {len(members)} independent golf brands tagged {label}.">', out, 1, re.S)
    out = re.sub(r'<link rel="canonical" href=".*?">',
                 f'<link rel="canonical" href="https://thegrassyissue.com/brands/{base}/{tag}">', out, 1, re.S)
    out = re.sub(r'<meta property="og:url" content=".*?">',
                 f'<meta property="og:url" content="https://thegrassyissue.com/brands/{base}/{tag}">', out, 1, re.S)
    out = re.sub(r'<meta property="og:title" content=".*?">',
                 f'<meta property="og:title" content="{label} &mdash; Golf Brands">', out, 1, re.S)
    out = re.sub(r'<script type="application/ld\+json">.*?</script>',
                 f'<script type="application/ld+json">{ld}</script>', out, 1, re.S)
    out = out.replace("</style>", """
.tg-crit{background:rgba(61,107,53,.06);border-left:3px solid #3d6b35;padding:14px 18px;margin:0 0 28px;}
.tg-crit b{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#3d6b35;display:block;margin-bottom:5px;}
.tg-crit p{margin:0;font-size:14.5px;line-height:1.6;}
.bi-tags{display:flex;flex-wrap:wrap;gap:5px;margin-top:8px;}
.bi-tag{font-family:var(--mono);font-size:9.5px;letter-spacing:.07em;text-transform:uppercase;
  border:1px solid rgba(61,107,53,.35);color:#3d6b35;background:rgba(61,107,53,.06);
  padding:3px 7px;border-radius:3px;text-decoration:none;white-space:nowrap;}
</style>""", 1)

    body = f'''  <div class="bp-crumb"><a href="/">Feed</a> <span>/</span> <a href="/brands">Brands</a> <span>/</span> {label}</div>
  <header class="bp-head">
    <span class="bp-kicker">[ {"Taste tag" if base == "tag" else "Attribute"} ]</span>
    <h1>{label}</h1>
    <p class="bp-intro">{blurb}</p>
  </header>
  <div class="tg-crit"><b>What earns this tag</b><p>{criteria}</p></div>
  <h2 class="bp-gridhdr">{len(members)} Brand{"s" if len(members)!=1 else ""} &mdash; {label}</h2>
  <div class="bp-grid">
{chr(10).join(tiles)}
  </div>
  <p class="bp-foot"><a href="/brands">&larr; Back to the Brand Index</a></p>
'''
    # The generated brand pages have NO <main> element, so the original
    # <main>...</main> swap silently matched nothing and every tag/attr page
    # shipped as an unmodified clone of the template brand. Swap on the real
    # boundaries instead: everything between </nav> and <footer>. At build time
    # the template is freshly generated, so the mobile drawer and search block
    # (added later in the chain) are not yet present and cannot be clobbered.
    out, n = re.subn(r"(</nav>).*?(<footer)", lambda m: m.group(1) + "\n" + body + m.group(2), out, 1, re.S)
    if n != 1:
        raise SystemExit(f"tag_page: body swap failed for {tag} — nav/footer anchors not found")
    return out

os.makedirs(os.path.join(ROOT, "brands", "tag"), exist_ok=True)
ntag = 0
for tag, (label, blurb, criteria) in TAG_COPY.items():
    if not any(tag in b.get("tags", []) for b in BRANDS):
        continue
    open(os.path.join(ROOT, "brands", "tag", tag + ".html"), "w", encoding="utf-8").write(
        tag_page(tag, label, blurb, criteria))
    ntag += 1
print(f"wrote {ntag} taste-tag pages in /brands/tag/")

ATTR_COPY = {
 "women-founded": ("Women-founded",
   "Brands founded or co-founded by a woman.",
   "A named woman is credited as founder or co-founder by the brand or by a published source."),
 "tour-proven": ("Tour-proven",
   "Gear with real use in professional competition, not just a sponsorship deal.",
   "A named player used the product in a named event, or the brand publishes a verifiable tour record. Sponsorship alone does not count."),
 "heritage": ("Heritage",
   "Brands that were making this before most of the field existed.",
   "A founding year earlier than 2000, stated by the brand."),
 "drops-and-vanishes": ("Drops and vanishes",
   "Short runs, no reliable restock. Buy it when you see it.",
   "The brand states a limited-run or periodic-release model, or its catalogue is mostly sold out at any given time."),
 "new-to-index": ("New to the index",
   "Brands added to the Brand Index in the last ninety days.",
   "Computed from the date a brand first entered the index, not editorially assigned."),
}

os.makedirs(os.path.join(ROOT, "brands", "attr"), exist_ok=True)
nattr = 0
for a, (label, blurb, criteria) in ATTR_COPY.items():
    if not any(a in b.get("attrs", []) for b in BRANDS):
        continue
    page = tag_page(a, label, blurb, criteria, key="attrs", base="attr")
    open(os.path.join(ROOT, "brands", "attr", a + ".html"), "w", encoding="utf-8").write(page)
    nattr += 1
print(f"wrote {nattr} attribute pages in /brands/attr/")

# ------------------------------------------------------- RESTORE WHAT WE BROKE
#
# Everything above writes /brands from templates that carry NONE of the sitewide
# furniture: no search box, no search JS, no mobile drawer, no work-with-us line,
# and the old index design. Those are added afterwards by separate scripts, so a
# bare run of this file leaves 133 pages looking subtly gutted — and nothing
# errors, which is why it went unnoticed for a full day on 17 September 2026.
#
# So this file now finishes its own job. The order below is the documented one
# from build-brand-index.py's docstring, with two specifics that are easy to get
# wrong and were both got wrong today:
#
#   install-search.py takes EXPLICIT PATHS. It does not glob. Called bare it
#   silently does nothing, which leaves a search box that renders, focuses,
#   accepts typing and never queries anything — worse than no box at all.
#
#   apply-header.py runs TWICE, once at each end. build-brand-index.py replaces
#   the page body including its <style>, which drops the weather-banner CSS that
#   the first pass added — leaving banner markup with no rules. The second pass
#   puts the CSS back, and does not disturb the #bx body.
#
# Every script here is idempotent, so running the chain from a pipeline that also
# runs it afterwards is harmless.
CHAIN = [
    # Re-ranks /brands/best-independent-golf-brands from brand-mentions.json.
    # FIRST, so the header/search/mobile/work-with-us furniture below is applied
    # to it like every other /brands page (running it last left the page without
    # the work-with-us line and the build refused). Card images come from the
    # brands/index.html this script has just written.
    (["build-best-independent.py", "--apply"],           "the 25 Best Independent ranking"),
    (["apply-header.py", "--apply"],                      "unify header + weather banner"),
    (["fix-mobile-menu.py", "--apply"],                   "mobile drawer"),
    (["add-nav-search-box.py", "--apply"],                "search BOX into the nav"),
    (["install-search.py"] + sorted(glob.glob(os.path.join(ROOT, "brands", "*.html")))
                           + ["--apply"],                 "search JS (explicit paths!)"),
    (["fix-mobile-nav.py", "--apply"],                    "mobile nav links"),
    (["wire-work-with-us.py", "--apply"],                 "work-with-us line"),
    (["sync-brand-sitemap.py", "--apply"],                "sitemap rows"),
    (["build-brand-index.py", "--apply"],                 "THE APPROVED /brands DESIGN"),
    # The script above writes /brands/tag and /brands/attr in the OLD bare
    # template, which clobbered the hand-written taxonomy pages (SEO titles,
    # 90-word intros) on every run — the live site was serving the bare ones
    # as of 24 Sep 2026. The taxonomy build lifts its cards from the approved
    # index, so it must run after build-brand-index.py.
    (["build-brand-taxonomy.py", "--apply"],             "the hand-written /brands/tag + /attr pages"),
    (["sync-brand-counts.py", "--apply"],                "brand count on About + Work With Us"),
    (["apply-header.py", "--apply"],                      "weather CSS back after the body swap"),
    # THE MASTHEAD. Every page written above starts from an older brand-page
    # template that still carries the In The Margins wordmark, so each rebuild
    # put the old logo back on /brands and all brand pages (Lenny, 24 Sep 2026:
    # "the old logo is showing up on the brands page"). These two restore the
    # Editor's Note caps wordmark in house green, and must run last.
    (["apply-wordmark.py", "--apply"],                    "Editor's Note caps wordmark"),
    (["apply-green-wordmark.py", "--apply"],              "wordmark in house green"),
    # Lenny, 13 Dec 2026: nav is Feed / Field Guide / Brands / About (no Events),
    # in thicker, bigger type.
    (["apply-nav-v2.py", "--apply"],                      "nav order, no Events"),
    (["apply-nav-type.py", "--apply"],                    "nav type 12px/600"),
    # Lenny, 14 Dec 2026: "improve newsletter sign ups" -> signup box on brand pages, inline subscribe
    (["apply-header-subscribe.py", "--apply"],            "header Subscribe button"),
    (["apply-substack-signup.py", "--apply"],             "newsletter box + inline subscribe"),
]

print("\nrestoring the sitewide furniture this script does not write:")
for argv, what in CHAIN:
    argv = [argv[0] if os.path.isabs(argv[0]) else os.path.join(ROOT, argv[0])] + argv[1:]
    r = subprocess.run([sys.executable] + argv, capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        sys.stderr.write((r.stderr or r.stdout or "").rstrip() + "\n")
        raise SystemExit(f"\n!! {os.path.basename(argv[0])} FAILED ({what}).\n"
                         f"   /brands is incomplete and must not be deployed.")
    print(f"   · {os.path.basename(argv[0]):<24} {what}")

# Prove it rather than trust it — these are the four things that were missing.
_idx = open(_IDX, encoding="utf-8").read()
_pages = [p for p in glob.glob(os.path.join(ROOT, "brands", "*.html")) if p != _IDX and not re.search(r" \d+\.html$", p)]
# The ranked list is a /brands page but not a brand page: no "Work at <brand>?"
# pitch belongs on it. Every other check still applies to it via the chain.
_pages = [p for p in _pages if os.path.basename(p) != "best-independent-golf-brands.html"]  # skip locked Cloud-sync conflict copies
_gaps = []
if 'id="bx"' not in _idx:
    _gaps.append("/brands is on the OLD design")
if not re.search(r"\.weather-banner\s*\{", _idx):
    _gaps.append("/brands has weather-banner markup with no CSS")
for _need, _label in [("search-index.json", "search JS"), ("tgi-sbox", "search box"),
                      ("work-with-us", "work-with-us line"), ("navDrawer", "mobile drawer")]:
    _n = sum(1 for p in _pages if _need not in open(p, encoding="utf-8").read())
    if _n:
        _gaps.append(f"{_n}/{len(_pages)} brand pages missing {_label}")
# the masthead: every /brands surface (index, brand pages, tag/attr, the ranked list)
_all = [p for p in glob.glob(os.path.join(ROOT, "brands", "**", "*.html"), recursive=True)
        if not re.search(r" \d+\.html$", p)]
_wm = sum(1 for p in _all if "/*TGI-WM-V1*/" not in open(p, encoding="utf-8").read())
if _wm:
    _gaps.append(f"{_wm}/{len(_all)} /brands pages still carry the OLD wordmark")
if _gaps:
    raise SystemExit("\n!! /brands IS STILL INCOMPLETE — DO NOT DEPLOY:\n   "
                     + "\n   ".join(_gaps))
print(f"   verified: approved design + search + drawer + work-with-us on all "
      f"{len(_pages)} brand pages")
