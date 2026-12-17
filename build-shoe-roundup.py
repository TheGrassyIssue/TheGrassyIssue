#!/usr/bin/env python3
"""build-shoe-roundup.py — The Golf Shoe Roundup, 17 December 2026. Cloned from build-all-black-2.py.
Lenny: "Let's do a round up of shoes, from dedicated for golf, trail running, bad weather and classic sneakers" -> options sheet
(55) -> swapped the ACG Phassad for the ACG Pegasus Trail -> "let's build it". Built with my picks from the sheet (36), after a
Dec 17 re-check dropped the On Cloudsurfer Trail 2 (one pair left), Salomon XA Pro 3D (only to size 9) and XT-4 OG GTX (3 sizes).
FACTS: research/shoe-roundup/picks.json + content.py. PHOTOS: research/shoe-roundup/frame.py (store images, on stone).
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "research/shoe-roundup"))
from content import P, LEVELS  # noqa: E402
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "The Golf Shoe Roundup: 36 Pairs for Every Kind of Round"
DESC = ("36 men's golf shoes in four sections: golf shoes, trail runners, waterproof pairs for bad weather and classic sneakers, "
        "from TRUE, Malbon, Salomon and HOKA.")
H1 = "The Golf Shoe Roundup"
BC = "The Golf Shoe Roundup"
SLUG = "the-golf-shoe-roundup"
IMG = "/images/shoe-roundup"
DATE = "2026-12-17"
FRN = json.loads((ROOT / "research/shoe-roundup/frames.json").read_text())
N = sum(len(l[7]) for l in LEVELS)
_NORM = {"Nike ACG": "Nike", "adidas Golf": "adidas", "St Andrews Links": "", "66°North": "66°North"}
BRANDS = len({_NORM.get(b.strip(), b.strip()) for L in LEVELS for k in L[7] for b in H.unescape(P[k][0]).split("×")} - {""})
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>The golf shoe has split into four kinds. There are shoes built only for golf. There are trail runners, which grip a wet fairway as well as most golf shoes and look better with shorts. There are waterproof shoes for the rounds you play anyway. And there are the classics, Gazelles and Club Cs and Air Maxes, rebuilt with a golf sole underneath.</p>
    <p><strong>How this works.</strong> Four sections, @@N@@ pairs. Each card says what the sole is (spiked, spikeless, or a trail outsole like Vibram or Contagrip), and flags the shoes that are down to a few sizes. Nothing repeats from our earlier shoe posts, except two newer versions we call out: Nike&rsquo;s Pegasus 1 G in GORE-TEX and Eastside&rsquo;s Air Max 90 G.</p>
    <p><strong>On trail shoes.</strong> We have worn trail runners on the course for a while, and they hold up on dry and damp grass. They are not golf shoes, though. Check your course&rsquo;s rules, and keep a real golf shoe for the wet mornings.</p>
    <p><strong>What is in here.</strong> @@N@@ pairs from @@B@@ brands, men&rsquo;s or unisex, checked on December 17, 2026. Prices run from $85 for the ACG Pegasus Trail on sale to $295 for norda&rsquo;s 001.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">The Details</div>
      <div class="sidebar-detail"><span class="l">Pairs</span><span>@@N@@</span></div>
      <div class="sidebar-detail"><span class="l">Brands</span><span>@@B@@</span></div>
      <div class="sidebar-detail"><span class="l">Sections</span><span>4</span></div>
      <div class="sidebar-detail"><span class="l">Range</span><span>$85&ndash;$295</span></div>
      <div class="sidebar-detail"><span class="l">Checked</span><span>Dec 17, 2026</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>HOKA &times; 66&deg;North Tor Ultra Lo, $235</span></div>
      <div class="hashtags">
        <span class="hashtag">#GolfShoes</span>
        <span class="hashtag">#GolfStyle</span>
        <span class="hashtag">#IndieGolf</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""
CLOSE = """
<section class="products" style="margin-top:0;padding-top:56px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="which-shoe">Which Kind of Golf Shoe Do You Need?</h2>
    <p><strong>If you play one course, most weeks:</strong> a spikeless golf shoe. TRUE&rsquo;s OG3 Pro or Malbon&rsquo;s Course will do everything, and you can drive home in them.</p>
    <figure class="lw-fig"><img src="@@IMG@@/lw-lineup.jpg" alt="Four shoes side by side on stone: TRUE linkswear OG3 Pro in grey, Bodega x Salomon XT-4, HOKA x 66°North Tor Ultra Lo in brown and Manors x Reebok Club C in cream and green" loading="lazy" /><figcaption>One from each section: TRUE OG3 Pro, Bodega &times; Salomon XT-4, HOKA &times; 66&deg;North Tor Ultra Lo, Manors &times; Reebok Club C.</figcaption></figure>
    <p><strong>If you walk and the ground is firm:</strong> a trail runner. The Speedgoat 7 and the XT-6 grip better than you&rsquo;d expect and they&rsquo;re easier on the feet over 18 holes.</p>
    <p><strong>If you play through winter:</strong> something with a waterproof membrane and a warranty. TRUE backs the OG3 High for two years and the Ascent for one.</p>
    <p><strong>If the shoe is the outfit:</strong> the classics. A Gazelle or a Club C with a golf sole underneath.</p>
    <div class="lw-two">
      <figure><img src="@@IMG@@/lw-campus.jpg" alt="A pair of Malbon x adidas Campus golf shoes in dark green suede, mid-air over a golf course" loading="lazy" /><figcaption>Malbon &times; adidas Campus Golf. Photo: Malbon.</figcaption></figure>
      <figure><img src="@@IMG@@/lw-gallery.jpg" alt="The TravisMathew x St Andrews Links NuAge Mega Tartan golf shoe displayed on a white plinth in a gallery" loading="lazy" /><figcaption>TravisMathew &times; St Andrews NuAge Mega Tartan. Photo: TravisMathew.</figcaption></figure>
    </div>
    <p><strong>Our pick</strong> is the HOKA &times; 66&deg;North Tor Ultra Lo at $235: a GORE-TEX bootie, a Vibram Megagrip outsole and brown nubuck that looks right in December. For more, see <a href="/drops/the-golf-shoe-edit">the Golf Shoe Edit</a>, <a href="/drops/the-best-non-golfing-golf-shoe-5-trail-runners-that-belong-o">our trail runner picks</a> and <a href="/drops/the-all-black-edit-vol-2">the All-Black Edit Vol. 2</a>.</p>
  </div>
</section>
"""
FAQ = [
 ("Can you wear trail running shoes to play golf?", "At most public courses, yes. Trail runners like the Salomon XT-6 and HOKA Speedgoat have lugged rubber outsoles that grip grass well, and they don't damage greens. Some private clubs require golf shoes, so check first. On a wet morning, a golf shoe with a waterproof membrane is still the safer pick."),
 ("What is the difference between spiked and spikeless golf shoes?", "Spiked shoes have replaceable cleats screwed into the sole for the most grip, especially on wet or hilly courses. Spikeless shoes use molded rubber or TPU traction, so you can walk off the course in them. In this roundup, SQAIRZ, TRUE's Lux2 Player, PAYNTR, New Balance's 1982 and the TravisMathew NuAge are spiked; most of the rest are spikeless."),
 ("What is the best waterproof golf shoe here?", "For a golf shoe, TRUE's OG3 High has a waterproof bootie with a two-year warranty, and the PAYNTR Reserve Classic RS has a sealed waterproof membrane. For a trail-style option, the HOKA x 66°North Tor Ultra Lo has a GORE-TEX bootie and a Vibram Megagrip outsole."),
 ("What is the cheapest shoe in the roundup?", "The Nike ACG Pegasus Trail at $85.25, marked down from $155 at Sneaker Politics, then the Allbirds Golf Dashers at $105 (were $150) and the Saucony Peregrine 16 at $119.99. Prices were checked on December 17, 2026."),
]
HERO_ALT = "Four golfers carrying stand bags walk over the crest of a links fairway at dusk, photographed from behind by TRUE linkswear at Pacific Dunes"

OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
CSS = """<style>/*TGI-BM-SCALE*/
.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}
@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}
.scale-row{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;margin-top:6px}
.scale-row a{display:block}.scale-row img{width:100%;aspect-ratio:4/5;object-fit:cover;border:.5px solid var(--ink);transition:transform .2s}.scale-row a:hover img{transform:translateY(-3px)}
.scale-row .sn{display:block;font-family:var(--serif);font-size:30px;line-height:1;margin-top:12px}.scale-row .st{display:block;font-family:var(--serif);font-style:italic;font-size:16px;margin-top:4px}.scale-row .sp{display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin-top:4px}
.lvl{background:var(--bg);color:var(--fg);padding:64px 0 48px;margin-top:40px;border-top:.5px solid rgba(20,20,20,.18)}
.lvl+.lvl{margin-top:0}
.lvl .products{border-top:none;padding-top:0}
.lvl-head{max-width:1100px;margin:0 auto 36px;padding:0 32px;display:grid;grid-template-columns:1fr;max-width:784px;align-items:start}
.lvl-num{font-family:var(--serif);font-size:128px;line-height:.82;letter-spacing:-.04em}
.lvl-k{font-family:var(--mono);font-size:10px;letter-spacing:.18em;text-transform:uppercase;opacity:.65;margin-bottom:10px}
.lvl h2{font-family:var(--serif);font-weight:600;font-size:clamp(28px,3vw,40px);line-height:1.1;margin:0 0 6px}
.lvl-maker{font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--ac);margin-bottom:18px}
.meter{display:flex;gap:5px;margin:0 0 18px;max-width:420px}.meter i{flex:1;height:9px;border:1px solid currentColor;opacity:.3}.meter i.on{background:var(--ac);border-color:var(--ac);opacity:1}
.meter-l{font-family:var(--mono);font-size:9px;letter-spacing:.16em;text-transform:uppercase;opacity:.6;margin-bottom:6px}
.adds{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 20px}.adds span{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;padding:5px 9px;border:.5px solid currentColor;opacity:.42}
.adds span.new{opacity:1;background:var(--ac);border-color:var(--ac);color:var(--bg)}.adds span.new:before{content:"+ "}
.lvl-body p{font-size:16px;line-height:1.7;max-width:720px}
.lvl-q{font-family:var(--serif);font-style:italic;font-size:21px;line-height:1.4;margin:22px 0 0;padding-left:18px;border-left:2px solid var(--ac);max-width:680px}
.lvl-q small{display:block;font-family:var(--mono);font-style:normal;font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.6;margin-top:8px}
.lvl-spec{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;max-width:720px;margin-top:24px;border:.5px solid currentColor}
.lvl-spec div{padding:12px 14px}.lvl-spec div+div{border-left:.5px solid currentColor}.lvl-spec b{display:block;font-family:var(--mono);font-weight:400;font-size:9px;letter-spacing:.16em;text-transform:uppercase;opacity:.6;margin-bottom:4px}
.lvl.dark .product-card{background:#F1ECE1;color:#141414;border-color:rgba(0,0,0,.25)}
.lvl.dark .product-card:hover{box-shadow:0 6px 0 -2px var(--ac)}
.shade{display:inline-flex;align-items:center;gap:5px}.shade i{display:inline-block;width:9px;height:9px;border-radius:50%;border:.5px solid rgba(255,255,255,.35);box-shadow:0 0 0 .5px rgba(0,0,0,.4)}
.lvl .product-spec{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.55;margin:-2px 0 8px}
.lvl .product-card.so .product-gallery{filter:grayscale(.35)}.so-tag{display:inline-block;font-family:var(--mono);font-size:9px;letter-spacing:.14em;text-transform:uppercase;background:#141414;color:#F4F1EA;padding:3px 7px;margin-bottom:6px}
.lw-fig{margin:26px 0 30px}.lw-fig img,.lw-two img{width:100%;display:block;border:.5px solid var(--ink)}.lw-fig figcaption,.lw-two figcaption{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin-top:8px;line-height:1.5}
.lw-two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:26px 0 30px}.lw-two figure{margin:0}.lw-two img{aspect-ratio:4/5;object-fit:cover}
@media(max-width:560px){.lw-two{grid-template-columns:1fr}}
.scale-tbl{width:100%;max-width:1000px;margin:0 auto;border-collapse:collapse;font-size:14px}
.scale-tbl th,.scale-tbl td{text-align:left;padding:11px 10px;border-bottom:.5px solid rgba(20,20,20,.25);vertical-align:top}
.scale-tbl th{font-family:var(--mono);font-weight:400;font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.6}
.scale-tbl td:first-child{font-family:var(--serif);font-size:18px}
.lvl-pill{position:fixed;left:18px;bottom:18px;z-index:12;display:flex;align-items:center;gap:10px;padding:9px 12px;background:#141414;color:#F4F1EA;font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;opacity:0;transform:translateY(8px);transition:opacity .25s,transform .25s;pointer-events:none}
.lvl-pill.on{opacity:1;transform:none}.lvl-pill .pm{display:flex;gap:3px}.lvl-pill .pm i{width:12px;height:6px;border:1px solid #F4F1EA;opacity:.45}.lvl-pill .pm i.on{background:#C9A44C;border-color:#C9A44C;opacity:1}
@media(max-width:820px){.lvl-head{grid-template-columns:1fr;gap:6px;padding:0 20px}.lvl-num{font-size:84px}.lvl{padding:52px 0 44px}
.scale-row{grid-template-columns:repeat(3,1fr);gap:12px 10px}
.lvl-spec{grid-template-columns:1fr}.lvl-spec div+div{border-left:none;border-top:.5px solid currentColor}.scale-tbl{font-size:13px}.scale-tbl .hide-m{display:none}}
</style>
"""
JS = """<script>/*TGI-BM-PILL*/(function(){var p=document.getElementById('lvlPill');if(!p||!('IntersectionObserver' in window))return;
var t=p.querySelector('.pt'),m=p.querySelectorAll('.pm i'),cur=null;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){cur=e.target;var n=+cur.dataset.level;
t.textContent=cur.dataset.name;for(var i=0;i<m.length;i++)m[i].className=i<n?'on':'';p.classList.add('on');}
else if(cur===e.target){p.classList.remove('on');cur=null;}});},{rootMargin:'-45% 0px -45% 0px'});
document.querySelectorAll('.lvl[data-level]').forEach(function(s){io.observe(s);});})();</script>
"""


def card(k, idx):
    brand, item, price_, url, copy, spec = P[k]
    fr = FRN[k]
    so = "sold out" in price_
    label = H.unescape(f"{brand} {item}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    nav = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
        nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
               f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    tag = '<div class="so-tag">Sold out</div>' if so else ""
    link = "See it &#8599;" if so else "Shop &#8599;"
    return (f'<div class="product-card{" so" if so else ""}" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body">{tag}<div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price_}</div>'
            f'<div class="product-spec">{spec}</div>'
            f'<div class="product-desc">{copy}</div>'
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">{link}</a></div></div>')


SHORT, EMPTY = ", when you can get one", ""


SCALE_ALT = [
 "Golfers walking a fairway with Sunday Golf Loma XL carry bags",
 "A golfer carrying a Sunday Golf El Camino stand bag across the grass",
 "A Hudson Sutler Looper bag in hunter green on a cliff above the ocean",
 "A golfer walking a fairway with a Seamus Harris Tweed Sunday bag under his arm",
 "The Fyfe x MacKenzie 23rd Edition bag standing in a wooden locker",
 "A golfer on the course beside a Sun Mountain Legacy leather stand bag",
]


def scale_row():
    tiles = []
    for (n, slug, name, maker, _c, adds, price, *_), alt in zip(LEVELS, SCALE_ALT):
        mk = H.unescape(maker).split(" · ")[0]
        tiles.append(f'  <a href="#{slug}"><img src="{IMG}/scale-{n}.jpg" alt="{H.escape(alt)}" loading="lazy" />'
                     f'<span class="sn">{n:02d}</span><span class="st">{name}</span>'
                     f'<span class="sp">{H.escape(mk)} &middot; {price.replace(SHORT, EMPTY)}</span></a>')
    return ('\n<section class="products" style="padding-top:40px">\n  <div class="drop-tag grass">The Scale</div>\n'
            '  <h2 class="products-hdr" id="the-scale">Six Levels, Cheapest to Most Expensive</h2>\n'
            '  <p class="cat-kicker"><strong>One from each level, out on the course</strong>Tap a photo to jump to its level.</p>\n'
            '  <div class="scale-row">\n' + "\n".join(tiles) + '\n  </div>\n</section>\n')


def level(L, n0, seen):
    n, slug, name, maker, price, kicker, quote, ids, fab = L
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    made = f"{len({H.unescape(P[k][0]) for k in ids})} brands"
    return (f'\n<div class="lvl" id="{slug}" data-level="{n}" data-name="{name}" style="--bg:transparent;--fg:inherit;--ac:#2D4A2B">\n'
            f'  <div class="lvl-head"><div class="lvl-body">\n'
            f'    <div class="lvl-k">{len(ids)} pairs</div>\n'
            f'    <h2>{name}</h2><div class="lvl-maker">{maker}</div>\n'
            f'    <p>{kicker}</p>\n'
            f'    <div class="lvl-spec"><div><b>Price</b>{price}</div><div><b>Built with</b>{fab}</div><div><b>Makers</b>{made}</div></div>\n'
            f'  </div></div>\n'
            f'  <div class="pull-quote" style="margin:8px auto 32px"><div class="pull-quote-inner">&ldquo;{quote[0]}&rdquo;'
            f'<span class="pull-quote-attr">&mdash; {quote[1]}</span></div></div>\n'
            f'  <section class="products">\n    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n  </section>\n</div>\n'), n0 + len(ids)


def table():
    rows = []
    for n, slug, name, maker, price, kicker, quote, ids, fab in LEVELS:
        rows.append(f'<tr><td><a href="#{slug}" style="border-bottom:1px solid currentColor">{name}</a></td><td>{len(ids)}</td>'
                    f'<td>{price}</td><td class="hide-m">{fab}</td></tr>')
    return ('\n<section class="products" style="padding-top:56px">\n  <h2 class="products-hdr" id="at-a-glance">The Roundup at a Glance</h2>\n'
            '  <table class="scale-tbl"><thead><tr><th>Section</th><th>Pairs</th><th>Price</th><th class="hide-m">Built with</th></tr></thead><tbody>\n'
            + "\n".join(rows) + '\n  </tbody></table>\n</section>\n')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>' for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for L in LEVELS:
        for h in L[7]:
            items.append({"@type": "ListItem", "position": pos, "url": P[h][3], "name": H.unescape(f"{P[h][0]} {P[h][1]}")}); pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": DATE, "dateModified": DATE,
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington",
                    "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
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
    ids = [k for L in LEVELS for k in L[7]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(P), (len(ids), set(P) ^ set(ids))
    for k in ids:
        assert FRN.get(k) and all((ROOT / f.lstrip("/")).is_file() for f in FRN[k]), k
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
    <span>The Kit &middot; Four kinds of golf shoe</span><span class="dot"></span>
    <span>{N} pairs &middot; prices checked December 17, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{H.escape(HERO_ALT)}" fetchpriority="high" /></div></div>
"""
    body += TAKE.replace("@@N@@", str(N)).replace("@@B@@", str(BRANDS))
    n, seen = 1, []
    for L in LEVELS:
        o, n = level(L, n, seen); body += o
    body += table() + CLOSE.replace("@@IMG@@", IMG) + faq_html()
    body += '<div class="lvl-pill" id="lvlPill" aria-hidden="true"><span class="pm"><i></i><i></i><i></i><i></i></span><span class="pt"></span></div>\n'
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail.replace("</body>", JS + "</body>", 1)
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem", "Kalamunda", "Killhope"):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="product-card') != N: bad.append("card count")
    txt = re.sub(r"<[^>]+>", " ", above)
    txt = txt
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("banned " + w)
    srcs = re.findall(rf'src="({IMG}/[^"]+)"', above)
    if len(srcs) != len(set(srcs)): bad.append("repeated image")
    for f in set(srcs):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
