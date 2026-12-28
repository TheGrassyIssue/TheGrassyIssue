#!/usr/bin/env python3
"""build-uniform-upgrade-2027.py — Less Is More: one upgrade per golf-uniform category. 27 December 2026.
Lenny: "a less is more post - a nicer upgrade to your golf uniform. 5 nicer options in Bag, Pants, Outer layer, Polo and shoes...
if you're gonna add one item to the closet to start the year let's be intentional" -> options sheet (40) -> "build it" (Claude's 25).
FACTS: prices and stock from each store's search/suggest.json and product .js on Dec 27, 2026 (research/uniform-upgrade/picks.py);
product details from each brand's own product description. GBP with rough USD (1.27). No founder quotes.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "research/uniform-upgrade"))
from picks import P as PICKS
FRAMES = json.loads((ROOT / "research/uniform-upgrade/frames.json").read_text())
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"
TITLE = "One In, One Out: The Only Golf Upgrade You Need This Year"
DESC = ("Buy one better piece instead of five okay ones. Our picks for the bag, pants, outer layer, polo and shoes that upgrade a golf uniform "
        "for 2027, from Shoal, Students, Kingfisher and more.")
H1 = "One In, One Out: The Only Golf Upgrade You Need This Year"
BC = "Less Is More"
SLUG = "less-is-more-golf-uniform-upgrade-2027"
IMG = "/images/uniform-upgrade"
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
ORDER = ['bag', 'pants', 'outer', 'polo', 'shoes']
for c in ORDER: PICKS[c].sort(key=lambda x: not x.get('lead'))
N = sum(len(PICKS[c]) for c in ORDER)
CAT = {
 'bag': ("The Bag", "You carry it every round, so it is the piece people notice first."),
 'pants': ("Pants", "Pick a pair that works on the course and at dinner, and you will wear it three times as often."),
 'outer': ("The Outer Layer", "Keep one good jacket or vest in the trunk instead of three okay ones."),
 'polo': ("The Polo", "A knit polo is the quickest way to look dressed without trying."),
 'shoes': ("Shoes", "Most of these are leather, waterproof and marked down right now."),
}
WHY = {
 'shoal-standard': "Sixteen-ounce waxed canvas with leather trim, a four-way top and both single and double straps, at 6.4 pounds. Shoal built it to pick up character over years of rounds, and that is the whole argument for buying once.",
 'shoal-sunday': "Carries a half set at 2.65 pounds and folds flat for the trunk. Made for nine holes after work.",
 'vessel-lux': "Vessel&rsquo;s lightest stand, with leather accents, a velour-lined four-way top and two straps in the box.",
 'jones-trouper': "The 2026 Trouper in evergreen with Kodiak trim, on a redesigned, reinforced stand with new ergonomic zippers. The classic Jones shape, refined.",
 'briefing-carry': "A Cordura half-set carry from the Japanese bag maker, built for the range and the short course. The splurge for someone who already owns the full bag.",
 'students-heritage': "Students calls it the gateway to its on-course style: a relaxed, vintage-cut pleated slack in a performance fabric that passes for a dress pant, with a silicone grip strip inside the waist that keeps a shirt tucked.",
 'students-calculus': "The newest Students pant takes the oversized fit of its Calculus short to full length, carabiner included.",
 'students-antigravity': "The brand&rsquo;s most traditional straight leg, cut from a fabric light enough for July rounds.",
 'metalwood-western': "A track pant with a sewn-in crease: brown poly-cotton with stretch, a drawstring and elastic waist, and a permanent pleat down each leg. Metalwood says they tested them on a plane.",
 'quiet-sanmarino': "The most tailored pair here. Cotton with nylon and stretch, a snap front backed by a button, cut long to allow for shrinkage. Navy or bone.",
 'fo-range': "Double-knit waffle in bone white, warm enough for cold mornings and relaxed in the leg. The pant for winter rounds when you&rsquo;d rather not wear rain gear.",
 'students-marvel': "Non-stretch 400D nylon in a baggy utility cut, with angled cargo flaps and a snap fly.",
 'students-science': "An adjustable Velcro waist shifts the pleats and the shape as you cinch it. Two sizes cover waists from 30 to 40.",
 'forresters-wp': "A full-zip waterproof shell in loden green, light enough to layer and clean enough to wear off the course. It handles a wet morning and still looks right at lunch.",
 'students-turner': "Heavyweight sherpa with a big exposed zipper, kangaroo pockets and roomy armholes for the swing.",
 'radmor-chappie': "A &rsquo;90s-style field jacket in Pima cotton and recycled polyester with a striped rib collar, marked down to $110.",
 'students-enfield': "A wool work jacket with a YKK metal zip, snap-flap pockets and a cotton jersey lining, marked down from $170.",
 'quiet-bristol': "A 100% cotton polo sweater with ribbed cuffs. It goes from the first tee to the grill room without a change.",
 'kf-orion': "A navy performance polo with an intricate scallop pattern and a knit collar and cuffs. At $65 it looks more expensive than most of the polos it sits next to.",
 'radmor-whitman': "Organic cotton, organic silk and recycled nylon in a fine-gauge knit with contrast tipping and a patch pocket. It wears like knitwear and swings like a golf shirt.",
 'metalwood-lsknit': "Cotton with 5% cashmere in powder blue. A long-sleeve polo for cold mornings that also works at dinner.",
 'radmor-ethan': "A Johnny-collar sweater polo in sky, knit from the same cotton and silk blend as the Whitman.",
 'quiet-jagger': "A striped active-pique polo with trocas shell buttons, in wine or pine.",
 'payntr-classic': "Full-grain leather on a waterproof build, with an OrthoLite footbed, a nitrogen-infused midsole, a propulsion plate and Fast Twist traction inserts. It looks like a classic court shoe and plays like a modern one.",
 'duca-flyer': "Italian Nappa leather, waterproof, with a cork and memory-foam insole, for $90 instead of $239.",
 'ra-richmond': "A driving-shoe shape in white Italian leather with mocha accents, at home on the course and in town.",
 'ra-pontiac': "Italian leather uppers and foam insoles on Royal Albartross&rsquo;s Nova 01 sole, marked down from $235.",
 'duca-kingscup': "Waterproof microfibre with a memory-foam and cork insole, at $60 instead of $189. The budget pick that still looks sharp.",
}


def gal(x):
    fr = FRAMES[x["k"]]; label = H.escape(H.unescape(x["brand"] + " " + x["name"])).replace('"', '')
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{label} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
    return (f'<div class="product-gallery"><div class="pg-track">{imgs}</div>'
            f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
            f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div></div>')


def card(x):
    return (f'<article class="uu-card" id="{x["k"]}"><div class="uu-img">{gal(x)}</div>'
            f'<div class="uu-brand">{x["brand"]}</div><h3 class="uu-name">{x["name"]}</h3><div class="uu-price">{x["price"]}</div>'
            f'<p class="uu-why">{WHY[x["k"]]}</p><a class="product-link" href="{x["url"]}" target="_blank" rel="noopener">Shop &#8599;</a></article>')


def lead(x):
    return (f'<article class="uu-lead uu-card" id="{x["k"]}"><div class="uu-img">{gal(x)}</div>'
            f'<div class="uu-lead-txt"><div class="uu-first">Buy this first</div><div class="uu-brand">{x["brand"]}</div><h3 class="uu-name">{x["name"]}</h3>'
            f'<div class="uu-price">{x["price"]}</div><p class="uu-why">{WHY[x["k"]]}</p>'
            f'<a class="uu-shop" href="{x["url"]}" target="_blank" rel="noopener">Shop {x["brand"]} &#8599;</a></div></article>')


def section(i, cat):
    h2, kick = CAT[cat]; ps = PICKS[cat]
    nums = [int(re.search(r'\$(\d[\d,]*)', x['price']).group(1).replace(',', '')) for x in ps]
    word = {'bag': 'bags', 'pants': 'pairs', 'outer': 'layers', 'polo': 'polos', 'shoes': 'pairs'}[cat]
    meta = f'{["","One","Two","Three","Four","Five","Six"][len(ps)]} {word} &middot; ${min(nums)}&ndash;${max(nums)}'
    return (f'\n<section class="products" id="{cat}" style="margin-top:8px;">\n  <div class="drop-tag grass">{len(ps)} picks</div>\n'
            f'  <h2 class="products-hdr">{h2}</h2>\n  <p class="cat-kicker"><strong>{meta}</strong>{kick}</p>\n'
            f'  {lead(ps[0])}\n  <div class="uu-also">{["","One","Two","Three","Four"][len(ps)-1]} more, by taste and budget</div>\n  <div class="uu-grid uu-n{len(ps)-1}">{"".join(card(x) for x in ps[1:])}</div>\n</section>\n')


def band():
    figs = "".join(f'<figure><img src="{IMG}/{f}.jpg" alt="{a}" loading="lazy" /><figcaption class="ig-cap">{c}</figcaption></figure>'
                   for f, a, c in [("band-1", "A man carrying a green Vessel Lux stand bag across a sunlit hall", "Vessel"),
                                   ("band-2", "A Shoal Simple Sunday bag in olive waxed canvas lying on a fairway", "Shoal Golf"),
                                   ("band-3", "Three Vessel Lux stand bags in grey, navy and green in front of tall dry grass", "Vessel"),
                                   ("band-4", "A golfer walking a links fairway with a green Jones Trouper on his back", "Jones Sports Co.")])
    return f'\n<section class="products uu-band"><p class="uu-kick">A good bag earns its place in the photo.</p><div class="uu-band-grid">{figs}</div></section>\n'


TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>Buy one good thing this January, not five okay ones. Most golfers already own plenty of golf clothes and still reach for the same three pieces, so the smart money goes to replacing the weakest link with something you will wear for years.</p>
    <p>Start with the category where your kit lets you down most: the bag that sags, the pants that only work on the course, the jacket that wets through by the 7th, the polo that pills, the shoes you hide under the cart. Then buy the best version you can justify. Each section has one pick to buy first and a few more for different budgets and tastes.</p>
    <p>Prices were checked on December 27, and several of the shoes and jackets are marked down, so sizes will move.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">Details</div>
      <div class="sidebar-detail"><span class="l">Categories</span><span>Bag, pants, outer layer, polo, shoes</span></div>
      <div class="sidebar-detail"><span class="l">Picks</span><span>__N__</span></div>
      <div class="sidebar-detail"><span class="l">Range</span><span>$60 to $915</span></div>
      <div class="sidebar-detail"><span class="l">Checked</span><span>December 27, 2026</span></div>
      <div class="hashtags"><span class="hashtag">#LessIsMore</span><span class="hashtag">#GolfStyle</span><span class="hashtag">#TheGrassyIssue</span></div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">disclosure</a></div>
  </aside>
</section>
""".replace("__N__", str(N))
CLOSE = """
<section class="products" style="margin-top:8px;padding-top:48px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="last-word">Make It Count</h2>
    <p>When the new piece arrives, take the one it replaces out of the closet and hand it to a friend who is just getting into the game. The closet stays the same size and gets better every year.</p>
    <p>Want the story behind the makers? Start with our Brand to Know pages on <a href="/drops/brand-to-know-shoal-golf">Shoal Golf</a>, <a href="/drops/brand-to-know-radmor">Radmor</a>, <a href="/drops/students-golf-our-15-favorites">Students</a> and <a href="/drops/brand-to-know-quiet-golf">Quiet Golf</a>.</p>
  </div>
</section>
"""
CSS = ('<style>/*TGI-UU27*/'
 '.uu-kick{font-family:var(--sans);font-size:18px;line-height:1.55;font-style:normal;color:var(--ink);opacity:.75;text-align:left;margin:0 0 32px;padding:0;border:0;max-width:62ch}'
 '.uu-band{margin:8px auto 24px}.uu-band-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.uu-band-grid figure{margin:0}.uu-band-grid img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}@media(max-width:820px){.uu-band-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}'
 '.uu-lead{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:56px;align-items:center;padding:8px 0 40px;margin:0 0 36px;border-bottom:1px solid rgba(20,20,20,.15)}'

 'section#bag .cat-kicker,section#pants .cat-kicker,section#outer .cat-kicker,section#polo .cat-kicker,section#shoes .cat-kicker{font-size:clamp(22px,2.4vw,28px)!important;line-height:1.45!important;max-width:44ch!important;text-wrap:balance;margin-left:auto!important;margin-right:auto!important}section#bag .cat-kicker strong,section#pants .cat-kicker strong,section#outer .cat-kicker strong,section#polo .cat-kicker strong,section#shoes .cat-kicker strong{font-size:12px!important;margin-bottom:14px!important}'
 '.uu-card .product-link{font-size:13px!important;letter-spacing:.14em!important}'
 '.uu-first{font-family:var(--mono);font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--grass);margin:0 0 18px;display:flex;align-items:center;gap:10px}.uu-first:before{content:"";width:28px;height:2px;background:var(--grass)}'
 '.uu-lead .uu-name{font-size:clamp(32px,3.8vw,50px);line-height:1.05;margin:0 0 12px}.uu-lead .uu-why{font-size:20px;line-height:1.6;max-width:44ch;margin:0 0 22px}'
 '.uu-shop{display:inline-block;font-family:var(--mono);font-size:13px;letter-spacing:.14em;text-transform:uppercase;padding:13px 20px;border:1.5px solid var(--ink)!important;text-decoration:none}.uu-shop:hover{background:var(--ink);color:#F4F1EA}'
 '.uu-also{font-family:var(--mono);font-size:13px;letter-spacing:.14em;text-transform:uppercase;opacity:.75;margin:0 0 16px}'
 '.uu-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:26px}.uu-grid.uu-n3{grid-template-columns:repeat(3,minmax(0,1fr))}'
 '.uu-grid .uu-img{margin:0 0 14px}.uu-img .product-gallery{background:#e8e2d6}'
 '.uu-brand{font-family:var(--mono);font-size:13px;letter-spacing:.14em;text-transform:uppercase;opacity:.8;margin:0 0 6px}'
 '.uu-name{font-family:var(--serif);font-weight:400;font-size:25px;line-height:1.15;margin:0 0 8px}'
 '.uu-price{font-family:var(--mono);font-size:16px;margin:0 0 10px}.uu-lead .uu-price{font-size:20px;margin:0 0 18px}.uu-price .was{opacity:.5;text-decoration:line-through;margin-left:6px}'
 '.uu-why{font-size:17.5px;line-height:1.55;margin:0 0 12px}'
 '@media(max-width:900px){.uu-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.uu-lead{grid-template-columns:1fr;gap:24px}}'
 '</style>\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for cat in ORDER:
        for x in PICKS[cat]:
            items.append({"@type": "ListItem", "position": pos, "url": x["url"], "name": H.unescape(f'{x["brand"]} {x["name"]}')})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-12-27", "dateModified": "2026-12-27",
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




def main(apply_):
    for cat in ORDER:
        for x in PICKS[cat]:
            assert all((ROOT / f.lstrip('/')).is_file() for f in FRAMES[x['k']]) and len(FRAMES[x['k']]) > 1, x['k']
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
    <span>The Edit</span><span class="dot"></span>
    <span>5 categories &middot; {N} picks &middot; prices checked December 27, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="A golfer in a plaid Forrester&rsquo;s Windblocker, white cap and tan trousers walking a fairway" fetchpriority="high" /></div></div>
"""
    body += TAKE
    for i, cat in enumerate(ORDER):
        body += section(i, cat)
        if cat == 'bag': body += band()
    body += CLOSE
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    print(f"  {N} picks")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem",):
        if leak in above: bad.append("leak " + leak)
    if len(re.findall(r'class="(?:uu-lead )?uu-card"', fin)) != N: bad.append("card count")
    txt = re.sub(r"<[^>]+>", " ", above)
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("banned word " + w)
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
