#!/usr/bin/env python3
"""build-wind-pull-vest.py — Windshirts, Pullovers and Vests: 36 golf layers (12 each) from 36 independent brands. 7 December 2026.
Cloned from build-fleece.py. Lenny: "Let's do a windshirt, Pullover and vest post" -> ~12 per category, "best available" brands -> options sheet (244)
-> "build it" (picks made by us: research/wpv/picks.json). ANTi Country Club Tokyo rugby knit swapped for Ghost Golf Rebel 1/4 Zip (model
presentation unclear). No hoods. Nothing already in the Pullover Edit, Vest Edit or Fleece Edit.
FACTS: each store's live product page/JSON, read 7 Dec 2026 (research/wpv/verified.json); copy in research/wpv/content.py.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "Windshirts, Pullovers and Vests: 36 Golf Layers for Winter"
DESC = ("The best golf windshirts, pullovers and vests for winter: 36 layers from 36 independent brands, Forrester's to Malbon. "
        "Prices checked December 7, 2026.")
H1 = "The Layer Edit: Windshirts, Pullovers and Vests"
BC = "The Layer Edit"
SLUG = "golf-windshirts-pullovers-vests-winter"
IMG = "/images/wpv"
SHOP = ""
sys.path.insert(0, str(ROOT / "research/wpv"))
import content as C
PK = {x["n"]: x for x in json.loads((ROOT / "research/wpv/picks.json").read_text())}
FRN = {f"f{k}": v for k, v in json.loads((ROOT / "research/wpv/frames.json").read_text()).items()}
BRAND = {n: H.escape(PK[n]["brand"].replace("'", "\u2019"), quote=False).replace("&amp;amp;", "&amp;").replace("\u2019", "&rsquo;").replace("’", "&rsquo;") for n in PK}
P = {f"f{n}": (BRAND[n], C.D[n][0], C.D[n][1], PK[n]["url"], C.D[n][2]) for n in C.D}
OPT = {n: {"brand": PK[n]["brand"], "price_usd": C.USD[n]} for n in C.D}
def _rng(ids):
    ps = [C.USD[int(k[1:])] for k in ids]
    return f"${min(ps):,.0f}&ndash;${max(ps):,.0f}"
S1 = [f"f{n}" for n in C.W]; S2 = [f"f{n}" for n in C.P]; S3 = [f"f{n}" for n in C.V]
SECTIONS = [
 ("Windshirts", "windshirts", S1,
  f"<strong>{len(S1)} picks &middot; {_rng(S1)}</strong>The thin shell that goes over a polo on a cold, windy morning and folds into the bag by the turn. Nylon, cotton, silk and a little Ventile."),
 ("Pullovers", "pullovers", S2,
  f"<strong>{len(S2)} picks &middot; {_rng(S2)}</strong>Knits, quarter-zips and one galaxy fleece. The warm layer, for the days that start in the 40s and never get far past 60."),
 ("Vests", "vests", S3,
  f"<strong>{len(S3)} picks &middot; {_rng(S3)}</strong>Warm core, free arms. Quilted, sherpa, knit and wind vests, for the golfer who wants to layer up without feeling it in the swing."),
]
N = len(P)
PQ = {
 "windshirts": ("If you look back in the &rsquo;70s and &rsquo;80s, golfers had flair.", "Max Ledom, Mulligan&rsquo;s Country Club"),
 "pullovers": ("We would wear chinos, nice polos, and great jumpers, and we didn&rsquo;t need technical sportswear.", "Cathal McAteer, Sounder co-founder, to Menswear Style, July 2022"),
 "vests": ("The ones who show up in a proper cardigan on a drizzly Tuesday morning and mean it.", "Casualist, on who it makes clothes for"),
}
BANDS = {
 "windshirts": ("The Lookbook", "Windshirts out in the weather.", [
   ("look-w1", "A golfer in a slate-grey Whim windbreaker putting while his partner in apple green tends the flag", "Whim"),
   ("look-w2", "A golfer in a Sugarloaf wind crew walking past a Tudor-style clubhouse", "Sugarloaf Social Club"),
   ("look-w3", "A golfer in a sand Gray + Haast windbreaker crouched to read a putt by the flag", "Gray + Haast")]),
 "pullovers": ("The Lookbook", "Knits and quarter-zips on the course.", [
   ("look-p1", "A golfer in a green Juniper &amp; James quarter-zip crouching to read a putt", "Juniper &amp; James"),
   ("look-p2", "A golfer in a black Rowena merino quarter-zip with his bag, the Los Angeles skyline behind him", "Rowena Golf Club"),
   ("look-p3", "A golfer in a navy Sounder knit on a links course", "Sounder")]),
 "vests": ("The Lookbook", "Vests in the sand, the dunes and the evening light.", [
   ("look-v1", "A golfer in a black Manors argyle gilet blasting out of a bunker", "Manors"),
   ("look-v2", "A golfer in a sage Left of Field gilet walking through dune grass", "Left of Field"),
   ("look-v3", "A golfer in a Manors argyle gilet on a coastal course at dusk", "Manors")]),
}
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>A December round in Austin is three different days. It&rsquo;s cold on the first tee, it&rsquo;s windy somewhere on the back nine, and by the time you&rsquo;re putting out on 18 you&rsquo;re in a polo again. You don&rsquo;t need a jacket for that. You need a layer you can take off in one pull and stuff in the bag, and these three are the ones that do it.</p>
    <p>We pulled 244 windshirts, pullovers and vests from more than 100 golf brands, then cut it to {N}: twelve of each, one brand per pick, no hoods, and nothing we already put in <a href="/drops/golf-pullovers-fall-layer">the Pullover Edit</a>, <a href="/drops/the-vest-edit-2026">the Vest Edit</a> or <a href="/drops/golf-fleece-quarter-zips-winter">the Fleece Edit</a>.</p>
    <h2 class="products-hdr btk-story-hdr">Windshirt, Pullover or Vest?</h2>
    <p>A <strong>windshirt</strong> is a thin shell, usually nylon, that stops the wind and weighs almost nothing. It goes over a polo or a light knit, and it&rsquo;s the one to grab when the morning is cool and the forecast says gusts. A <strong>pullover</strong> is the warm layer: a merino or cashmere knit, a quarter-zip, a fleece. It&rsquo;s for the colder days, and it&rsquo;s the one you&rsquo;ll also wear to dinner. A <strong>vest</strong> keeps your core warm and leaves your arms alone, which is why plenty of good players won&rsquo;t wear anything else in winter.</p>
    <h2 class="products-hdr btk-story-hdr">How to Wear Them Together</h2>
    <p>The best combination is a knit and a windshirt: the knit for warmth, the shell to stop the wind getting through it. A vest over a quarter-zip does the same job without the rustle. If you only buy one, buy the windshirt. A polo and a windshirt will get you through most of a winter round here.</p>
    <h2 class="products-hdr btk-story-hdr">How We Picked</h2>
    <p>Every piece was in stock in at least one men&rsquo;s or unisex size on the brand&rsquo;s own store when we checked on December 7, 2026. Prices are in US dollars; where a brand sells in another currency we&rsquo;ve given the local price and an approximate dollar figure. A few were on sale, and holiday prices move fast, so check before you buy.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">Details</div>
      <div class="sidebar-detail"><span class="l">Pieces</span><span>{N}</span></div>
      <div class="sidebar-detail"><span class="l">Brands</span><span>{NB}</span></div>
      <div class="sidebar-detail"><span class="l">Range here</span><span>{RNG}</span></div>
      <div class="sidebar-detail"><span class="l">Our picks</span><span>Forrester&rsquo;s Windblocker, Olydoe Merino Ponte Quarter-Zip, Malbon Apres Sweater Vest</span></div>
      <div class="sidebar-detail"><span class="l">Checked</span><span>7 December 2026</span></div>
      <div class="hashtags">
        <span class="hashtag">#GolfWindshirt</span>
        <span class="hashtag">#GolfVest</span>
        <span class="hashtag">#WinterGolf</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">disclosure</a></div>
  </aside>
</section>
"""
_ps = list(C.USD.values())
TAKE = TAKE.replace("{N}", str(N)).replace("{NB}", str(len(set(x["brand"] for x in PK.values())))).replace("{RNG}", f"${min(_ps):,.0f}&ndash;${max(_ps):,.0f}")
CLOSE = """
<section class="products" style="margin-top:8px;padding-bottom:56px">
  <div class="writeup-body" style="max-width:760px;margin:0 auto">
    <div class="drop-tag grass">One Last Thing</div>
    <p>The layer you&rsquo;ll love is the one that&rsquo;s still in the bag in March, a little faded and a little stretched at the cuffs, because you never took it out. Pick one, leave it in there and see how many rounds it rescues.</p>
  </div>
</section>
"""
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
GRID_CSS = ('<style>/*TGI-R3-GRID*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}</style>\n')
def card(k, idx):
    brand, item, price, handle, copy = P[k]
    url = SHOP + handle
    fr = FRN[k]
    label = H.unescape(f"{brand} {item}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>'
                   for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>'
                   for j in range(len(fr)))
    return (f'<div class="product-card" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>'
            f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
            f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
            f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div></div>'
            f'<div class="product-body"><div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price}</div>'
            f'<div class="product-desc">{copy}</div>'
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>'
                     for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')




def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for sec in SECTIONS:
        for h in sec[2]:
            items.append({"@type": "ListItem", "position": pos, "url": SHOP + P[h][3], "name": H.unescape(f"{P[h][0]} {P[h][1]}")})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-12-07", "dateModified": "2026-12-07",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington",
                    "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": TITLE, "itemListElement": items},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Drops & Brands", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": BC, "item": URL}]},
    ]
    t, d = H.escape(TITLE, quote=True), H.escape(DESC, quote=True)
    ld = "".join(f'<script type="application/ld+json">\n{json.dumps(b, indent=1, ensure_ascii=False)}\n</script>\n' for b in blocks)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{t} | The Grassy Issue</title>
<meta name="description" content="{d}" />
<link rel="icon" href="/favicon.ico" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{URL}" />
<meta property="og:title" content="{t}" />
<meta property="og:description" content="{d}" />
<meta property="og:image" content="{og}" />
<meta property="og:site_name" content="The Grassy Issue" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{t}" />
<meta name="twitter:description" content="{d}" />
<link rel="canonical" href="{URL}" />
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""



def pq(k):
    q, who = PQ[k]
    return (f'\n<div class="pull-quote" style="margin:56px auto 24px">\n  <div class="pull-quote-inner">'
            f'&ldquo;{q}&rdquo;<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def band(k):
    kick, line, items = BANDS[k]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for f, alt, cap in items)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def section(sec, n0):
    h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(ids)} {"pick" if len(ids)==1 else "picks"}</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n'
            f'  <p class="cat-kicker">{kicker}</p>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n'), n0 + len(ids)


def main(apply_):
    ids = [k for s in SECTIONS for k in s[2]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(P), (len(ids), set(P) ^ set(ids))
    for k in ids:
        assert FRN[k] and all((ROOT / f.lstrip("/")).is_file() for f in FRN[k]), k
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Drops &amp; Brands</a><span>/</span>
  {BC}</div>

<header class="drop-header">
  <h1>{H1}</h1>
  <div class="drop-meta">
    <span>{N} pieces &middot; {len(set(OPT[int(k[1:])]["brand"] for k in P))} brands</span><span class="dot"></span>
    <span>Prices checked December 7, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="A golfer in a green Whim windbreaker playing out of a sandy waste area on a grey winter day" fetchpriority="high" /></div></div>
"""
    body += TAKE
    n = 1
    for s in SECTIONS:
        if s[1] in BANDS: body += band(s[1])
        if s[1] in PQ: body += pq(s[1])
        o, n = section(s, n); body += o
    body += CLOSE
    out = head_top() + head_rest.replace("</head>", GRID_CSS + "</head>", 1) + body + tail
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem", "Kalamunda", "LBB", "GolfPass"):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="product-card"') != N: bad.append("card count")
    if re.search(r"\bworth\b", re.sub(r"<[^>]+>", " ", above), re.I): bad.append("banned word")
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
