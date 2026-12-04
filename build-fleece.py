#!/usr/bin/env python3
"""build-fleece.py — The Fleece Edit: 26 fleece pieces (cut from 129) and quarter-zips. Cloned from build-pullovers.py. 4 December 2026.
Lenny: "Let's do a Fleece round up, include quarter zips. okay to pull outside brands like patagonia"; then "skip the puma camo one,
skip 41. Build the post with the best photos". Dropped #31 PUMA Realtree vest, #41 Bunker Mentality Axis, #32 Rookline (hooded),
#131 TNF Yumiori Vest (gallery showed the wrong garment). Lenny, 4 Dec: "remove the puma golf across the post" -> #29, #30, #89 out; "replace The North face options with 3 from arcteryx" -> #130, #132 out, Covert Cardigan, Delta Jacket, Kyanite Lightweight Jacket in (201-203). No hoods (his Pullover Edit rule).
FACTS: each store's live product page/JSON, read 4 Dec 2026 (research/fleece/sweep-*.json, options.json); copy in research/fleece/card_copy.py.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "The Fleece Edit: 26 Golf Fleeces and Quarter-Zips, From Malbon to Patagonia"
DESC = ("The best golf fleece and quarter-zips for winter: polar fleece, sherpa, Polartec and merino from independent golf brands, "
        "plus Patagonia, Arc'teryx, KAVU and more. 26 pieces, all in stock with prices checked December 4, 2026.")
H1 = "The Fleece Edit: Fleece and Quarter-Zips for Winter Golf"
BC = "The Fleece Edit"
SLUG = "golf-fleece-quarter-zips-winter"
IMG = "/images/fleece-edit"
SHOP = ""
sys.path.insert(0, str(ROOT / "research/fleece"))
from card_copy import D as _D
# Lenny, 4 Dec: "too many options" -> cut to about 25, one per brand, mostly fleece, best photos.
KEEP = [1, 7, 10, 12, 14, 15, 17, 18, 19, 22, 24, 25, 28, 33, 39, 59, 65, 80, 94, 107, 111, 120, 128, 135, 201, 204]  # 204 Fella Golf reversible vest: Lenny, 4 Dec, "add a fella golf option"
D = {n: _D[n] for n in KEEP}
OPT = {x["n"]: x for x in json.loads((ROOT / "research/fleece/options.json").read_text())}
FRN = {f"f{k}": v for k, v in json.loads((ROOT / "research/fleece/frames.json").read_text()).items()}
def _price(x):
    p, c = x.get("price_usd"), x.get("compare_at_usd")
    f = lambda v: f"${v:,.0f}"
    t = ("about " if x.get("approx") else "") + f(p)
    if c and c > p: t += f" (was {('about ' if x.get('approx') else '')}{f(c)})"
    return t
def _name(x):
    n = x["name"].replace("&", "&amp;").replace("–", "&ndash;").replace("|", "&middot;")
    for pre in ("Men's ", "M's "): n = n.replace(pre, "")
    return n.replace(" Men's", "")
P = {f"f{n}": (H.escape(OPT[n]["brand"]).replace("&amp;amp;", "&amp;"), _name(OPT[n]), _price(OPT[n]), OPT[n]["url"], D[n]) for n in D}
GOLF = [n for n in sorted(D) if n < 109 or n == 204]  # 204 = Fella Golf (a golf brand, added late)
OUT_ = sorted([n for n in D if n >= 109 and n != 204], key=lambda n: (OPT[n]["brand"].lower(), n))  # keep each brand together (Arc'teryx 201-203 added later)
def _t(n): return OPT[n].get("type", "")
S1 = [f"f{n}" for n in GOLF if _t(n) in ("fleece-qzip", "fleece-pullover")]
S2 = [f"f{n}" for n in GOLF if _t(n) in ("fleece-jacket", "fleece-vest")]
S3 = [f"f{n}" for n in GOLF if _t(n) in ("knit-qzip", "sweatshirt-qzip", "tech-qzip")]
S4 = []
S5 = []
S6 = [f"f{n}" for n in OUT_]
def _rng(ids):
    ps = [OPT[int(k[1:])]["price_usd"] for k in ids]
    if not ps: return ""
    return f"${min(ps):,.0f}&ndash;${max(ps):,.0f}"
SECTIONS = [
 ("Fleece Pullovers &amp; Quarter-Zips", "fleece-pullovers", S1,
  f"<strong>{len(S1)} picks &middot; {_rng(S1)}</strong>Polar, sherpa, boa, grid and Polartec you pull over your head. The warmest thing you can still swing in."),
 ("Fleece Jackets &amp; Vests", "fleece-jackets-vests", S2,
  f"<strong>{len(S2)} picks &middot; {_rng(S2)}</strong>Full zips and vests for the first tee and the walk to the car. A vest keeps your arms free; a jacket comes off at the turn."),
 ("Quarter-Zips", "knit-quarter-zips", S3,
  f"<strong>{len(S3)} picks &middot; {_rng(S3)}</strong>Merino, a flecked knit, cotton stretch and a couple of tech layers. Not fleece, but the quarter-zips we&rsquo;d reach for the rest of the winter."),
 ("Sweatshirt &amp; Terry Quarter-Zips", "sweatshirt-quarter-zips", S4,
  f"<strong>{len(S4)} picks &middot; {_rng(S4)}</strong>Cotton fleece and French terry with a short zip. The casual end, and the one you&rsquo;ll wear off the course too."),
 ("Performance Quarter-Zips &amp; Windshirts", "performance-quarter-zips", S5,
  f"<strong>{len(S5)} picks &middot; {_rng(S5)}</strong>Stretch tech fabrics, insulating mid layers and a few wind shells. Light enough to swing in, warm enough for a December morning."),
 ("From Outside Golf", "outside-golf", S6,
  f"<strong>{len(S6)} picks &middot; {_rng(S6)}</strong>Patagonia, Arc&rsquo;teryx, KAVU and the outdoor and heritage makers who have been doing fleece longer than anyone in golf."),
]
SECTIONS = [s for s in SECTIONS if s[2]]
N = len(D)
PQ = {
 "fleece-pullovers": ("You can encounter wind, fog, warmth, cold, wet, and dry conditions, sometimes within the same 18 holes.", "Dan Fibiger &amp; Teague Moriarty, SLOAT"),
 "fleece-jackets-vests": ("Golf doesn&rsquo;t stop when conditions change, particularly here in the Pacific Northwest.", "Matt Lemman, Forrester&rsquo;s principal owner"),
 "knit-quarter-zips": ("Golf clothing shouldn&rsquo;t announce itself from across the room; it should feel just as right leaning over a putt as it does settling in at the clubhouse.", "Macade, on its Knit Capsule launch page"),
 "sweatshirt-quarter-zips": ("We would wear chinos, nice polos, and great jumpers, and we didn&rsquo;t need technical sportswear.", "Cathal McAteer, Sounder co-founder, to Menswear Style, July 2022"),
 "performance-quarter-zips": ("If golf is a good walk ruined, consider our days ruined because there&rsquo;s nowhere else we want to be.", "Walker Golf Things"),
 "outside-golf": ("Every piece we make serves a purpose and solves a problem for mountain athletes, delivering functionality, simplicity, and durability in a timeless design.", "Arc&rsquo;teryx"),
}
BANDS = {
 "fleece-pullovers": ("The Lookbook", "Fleece in the woods, in the pines and by the clubhouse.", [
   ("look-a1", "A man in a teal Criquet polar fleece hiking through a forest with a pack", "Criquet"),
   ("look-a2", "A golfer in a red Manors PrimaLoft quarter-zip on a course lined with pines", "Manors"),
   ("look-a3", "A man in a navy Sugarloaf quilted half-zip tipping his cap indoors", "Sugarloaf Social Club")]),
 "fleece-jackets-vests": ("The Lookbook", "Dusk, a road trip and a links in the wind.", [
   ("look-b1", "A golfer silhouetted against a dusk sky with the moon above, from the Manors lookbook", "Manors"),
   ("look-b2", "A man in a Juniper &amp; James quarter-zip leaning out of a vintage truck window", "Juniper &amp; James"),
   ("look-b3", "A man in a white Radmor quarter-zip with a striped collar on a links course", "Radmor")]),
 "knit-quarter-zips": ("The Lookbook", "Quarter-zips mid-swing.", [
   ("look-c1", "A golfer in a white Radmor quarter-zip at the top of his backswing", "Radmor"),
   ("look-c2", "A golfer in a navy Bord&eacute; half-zip at address against a blue sky", "Bord&eacute;"),
   ("look-c3", "A coastal golf course above the sea at golden hour, from the Manors lookbook", "Manors")]),
 "sweatshirt-quarter-zips": ("The Lookbook", "Terry, fleece and a few tee holders.", [
   ("look-d1", "A golfer in a grey Masterpiece Sports Club quarter-zip on the course", "Masterpiece Sports Club"),
   ("look-d2", "A golfer in a green Dicey quarter-zip against a dark green wall", "Dicey"),
   ("look-d3", "A man in a navy Sugarloaf quilted half-zip standing by a bench", "Sugarloaf Social Club")]),
 "performance-quarter-zips": ("The Lookbook", "Full swings and a long view.", [
   ("look-e1", "A golfer in a navy Bord&eacute; half-zip at the finish of his swing", "Bord&eacute;"),
   ("look-e2", "A golfer in a white Radmor quarter-zip holding an iron by a pond", "Radmor"),
   ("look-e3", "A green on a cliff above the sea at sunset, from the Manors lookbook", "Manors")]),
 "outside-golf": ("The Lookbook", "Off the course, where fleece came from.", [
   ("look-f1", "A man in a white Radmor quarter-zip seen from behind on a links", "Radmor"),
   ("look-f2", "A man in a teal Criquet fleece with a pack on his back in a forest", "Criquet"),
   ("look-e1", "A golfer in a navy Bord&eacute; half-zip at the finish of his swing", "Bord&eacute;")]),
}
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>December golf in Austin starts in the 40s and ends in the 60s, and that first hour is the whole problem. Fleece solves it better than anything else: it&rsquo;s warm for its weight, it breathes when you start walking, it doesn&rsquo;t rustle at address, and it comes off in one pull when the sun gets over the trees. A quarter-zip does the same job a little lighter, and vents with one hand.</p>
    <p>We pulled more than 130 fleeces and quarter-zips from golf brands and from the outdoor makers who invented most of these fabrics, then cut it to the {N} we&rsquo;d actually buy, one per brand. No hoods anywhere, on purpose, and nothing we already put in the Pullover Edit.</p>
    <h2 class="products-hdr btk-story-hdr">Know Your Fleece</h2>
    <p><strong>Polar fleece</strong> is the classic: brushed polyester, light, warm and quick to dry. <strong>Sherpa, pile and boa</strong> are the high-loft versions, the warmest and the most texture, best on a vest or a jacket you take off at the turn. <strong>Grid fleece</strong> has a waffle pattern on the inside that traps heat and lets it out when you move. <strong>Polartec</strong> is a brand of fleece, not a type, and is what Manors uses for its crewneck here. <strong>Cotton fleece</strong> is sweatshirt fabric: heavier, softer and slower to dry.</p>
    <h2 class="products-hdr btk-story-hdr">Fleece or Quarter-Zip?</h2>
    <p>A fleece pullover is for the cold mornings, when you need real warmth over a polo. A quarter-zip in merino, cotton knit or a stretch tech fabric is the everyday layer for the rest of the winter. Plenty of the best pieces here are both: a fleece quarter-zip, like SLOAT&rsquo;s organic cotton one or J.Lindeberg&rsquo;s pile fleece mid layer, is the one to buy if you only buy one.</p>
    <h2 class="products-hdr btk-story-hdr">Why Outside Brands</h2>
    <p>Patagonia, Arc&rsquo;teryx and KAVU have been making fleece for decades, and a couple of the shapes golf brands are riffing on now, like the snap-T and the retro pile vest, started at Patagonia. They often cost less, too.</p>
    <h2 class="products-hdr btk-story-hdr">How We Picked</h2>
    <p>Every piece was in stock in at least one men&rsquo;s or unisex size on the brand&rsquo;s own store when we checked on December 4, 2026. Prices are in US dollars; where a brand only sells in another currency we&rsquo;ve given an approximate dollar price. Sale prices move fast this time of year, so check before you buy.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">Details</div>
      <div class="sidebar-detail"><span class="l">Pieces</span><span>{N}</span></div>
      <div class="sidebar-detail"><span class="l">Brands</span><span>{NB}</span></div>
      <div class="sidebar-detail"><span class="l">Range here</span><span>{RNG}</span></div>
      <div class="sidebar-detail"><span class="l">Our picks</span><span>SLOAT Organic Cotton Fleece Quarter Zip, Criquet Vintage Polar Fleece, Patagonia Synchilla Snap-T</span></div>
      <div class="sidebar-detail"><span class="l">Checked</span><span>4 December 2026</span></div>
      <div class="hashtags">
        <span class="hashtag">#GolfFleece</span>
        <span class="hashtag">#QuarterZip</span>
        <span class="hashtag">#WinterGolf</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">disclosure</a></div>
  </aside>
</section>
"""
_ps = [OPT[int(k[1:])]["price_usd"] for k in P]
TAKE = TAKE.replace("{N}", str(N)).replace("{NB}", str(len(set(OPT[int(k[1:])]["brand"] for k in P)))).replace("{RNG}", f"${min(_ps):,.0f}&ndash;${max(_ps):,.0f}")
TAKE = TAKE.replace("in the Pullover Edit", 'in <a href="/drops/golf-pullovers-fall-layer">the Pullover Edit</a>')
CLOSE = """
<section class="products" style="margin-top:8px;padding-bottom:56px">
  <div class="writeup-body" style="max-width:760px;margin:0 auto">
    <div class="drop-tag grass">One Last Thing</div>
    <p>You don&rsquo;t need five of these. Buy one good fleece and wear it until the cuffs soften, the color fades at the shoulders and it smells a little like the first tee. The best layer in any golf closet is the one that&rsquo;s been out on every cold morning for years. Pick one from this list, and start breaking it in.</p>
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
         "url": URL, "image": og, "datePublished": "2026-12-04", "dateModified": "2026-12-04",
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
    <span>Prices checked December 4, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Three photos side by side: a man in a teal Criquet polar fleece looking through binoculars in a forest, a golfer in a Manors fleece putting at golden hour, and a golfer in a white Radmor quarter-zip on a course" fetchpriority="high" /></div></div>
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
    for leak in ("Mackem", "Kalamunda", "LBB", "GolfPass", "Pullover Edit: 25"):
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
