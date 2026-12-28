#!/usr/bin/env python3
"""build-predictions-2027.py — 9 golf trends for 2027, Pinterest-Predicts layout with TGI design. 28 December 2026.
Lenny: "a post of trend predictions for 2027 in golf" -> 8 trends + workwear (his framing) -> options sheet -> "start building the post".
FACTS: prices and stock from each store's suggest.json, .js, .oembed or product page on Dec 28, 2026 (research/predictions-2027/picks.py);
course and event facts from TGI's own posts. Odd Ritual pop-up photos supplied by Lenny. EUR with rough USD.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "research/predictions-2027"))
from picks import P as PICKS
from content import TRENDS, WHY, PLACES
FRAMES = json.loads((ROOT / "research/predictions-2027/frames.json").read_text())
MOS = json.loads((ROOT / "research/predictions-2027/mosaics.json").read_text())
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"
TITLE = "The Grassy Issue Predicts: 9 Golf Trends for 2027"
DESC = ("Corner-shop collabs, heritage construction, far-flung courses, looser gorp, living-room golf, fishing weekends, brand field trips, "
        "walking golf and workwear: nine trends we expect in 2027, with pieces to buy now.")
H1 = TITLE
BC = "2027 Predictions"
SLUG = "golf-trend-predictions-2027"
IMG = "/images/predictions-2027"
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
ALLP = [x for t in TRENDS for x in PICKS.get(t['key'], [])]
N = len(ALLP)


def gal(x):
    fr = FRAMES[x["k"]]; label = H.escape(H.unescape(x["brand"] + " " + x["name"])).replace('"', '')
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{label} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    if len(fr) == 1:
        return f'<div class="product-gallery pg-single"><div class="pg-track">{imgs}</div></div>'
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
    return (f'<div class="product-gallery"><div class="pg-track">{imgs}</div>'
            f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
            f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div></div>')


def card(x):
    return (f'<article class="uu-card" id="{x["k"]}"><div class="uu-img">{gal(x)}</div>'
            f'<div class="uu-brand">{x["brand"]}</div><h3 class="uu-name">{x["name"]}</h3><div class="uu-price">{x["price"]}</div>'
            f'<p class="uu-why">{WHY[x["k"]]}</p><a class="product-link" href="{x["url"]}" target="_blank" rel="noopener">Shop &#8599;</a></article>')


def place(p):
    name, where, line, href, im, cr = p
    pic = (f'<span class="pp-pl-img"><img src="{IMG}/{im}.jpg" alt="{H.escape(H.unescape(name))}, {H.escape(H.unescape(where))}" loading="lazy" />'
           + (f'<span class="pp-pl-cr">{cr}</span>' if cr else '') + '</span>') if im else ''
    return (f'<a class="pp-place{" has-img" if im else ""}" href="{href}">{pic}<span class="pp-pl-body"><span class="pp-pl-where">{where}</span><span class="pp-pl-name">{name}</span>'
            f'<span class="pp-pl-line">{line}</span><span class="pp-pl-go">Read more &rarr;</span></span></a>')


ALT = {
 1: ['A hand holding the Metalwood, The Divot and ANTi COUNTRY CLUB TOKYO camo cap under a flash', 'The Metalwood and The Divot real tree camo cap', 'Three men speaking to a crowd in a courtyard at the Odd Ritual pop-up', 'The collab zip hoodie with the Sendagaya shop address on the back', 'Du Bois wine boxes and golf balls on a table by a green truck at the Odd Ritual pop-up', 'The collab layered long sleeve tee in real tree camo', 'A DJ at a rug-draped table at the Odd Ritual pop-up', 'A tattooed bust marked ORGC beside bowls of golf balls', 'A man chipping a ball past a plaster bust in the courtyard'],
 2: ['Hands working leather at a bench', 'Canvas headcovers hanging on a green hut', 'A waxed canvas MacKenzie carry bag with leather trim', 'MacKenzie bags outside a green club hut', 'A golfer in an Ashworth sweater swinging in the dunes', 'Two golfers in Penfold knitwear walking a fairway'],
 3: ['A cattle skull in the grass at Rodeo Dunes', 'Rodeo Dunes from above the dunes', 'A wide view across Rodeo Dunes', 'A fairway through the pines at Pine Dunes in East Texas', 'A green in the pines at Tempest in East Texas'],
 4: ['A climber in a patterned vest in the mountains', 'A hiker in an olive puffer in the forest', 'A golfer in a cream color-blocked pullover', 'The same golfer walking with his bag', 'A golfer in a fleece vest carrying a bag across a parking lot', 'A man in a color-blocked fleece in a workshop'],
 5: ['A framed green 12 print above a dining table', 'Two golfers in a wood cabin by the fire with their bags', 'An Augusta print in a wooden frame', 'A cowhide golf bag on a walnut stand beside a stone plinth', 'A shadow box full of golf balls under a lamp', 'A living room with plants and a golf bag'],
 6: ['A golfer with a trout-print bag by a river', 'An angler poling a skiff across a flat', 'A book of bird illustrations', 'A hand on a wooden bird call'],
 7: ['Golden light over a links course and green hills', 'Two golfers holding carry bags at a tournament', 'A golfer carrying a canvas bag through the Highlands', 'A headland under low cloud at dusk', 'A wooden sailboat on a Scottish sea loch'],
 8: ['A golfer walking a fairway with a carry bag', 'A golfer carrying a bag up a Scottish hillside', 'A golfer walking past a green club hut', 'A MacKenzie bag standing in dune grass', 'A MacKenzie bag on the sand', 'A carry bag by a bunker at Aiken'],
 9: ['A model in the Students Claude chore jacket', 'The Claude chore jacket from behind', 'Metalwood Pro Work Pant in pewter', 'Malbon Station Pant in carafe herringbone twill'],
}
CREDIT = {1: 'Images: The Divot (Metalwood &times; ANTi COUNTRY CLUB TOKYO &times; the Divot), Odd Ritual.', 2: 'Images: MacKenzie, Ashworth, Penfold.', 3: 'Images: Rodeo Dunes and The Grassy Issue in East Texas.',
          4: 'Images from the brands.', 5: 'Images from the brands, Fyfe &times; MacKenzie.', 6: 'Images: Fins &amp; Pins, Gumtree Golf &amp; Nature Club and the brands.', 7: 'Images: Random Golf Club, MacKenzie, Fyfe &times; MacKenzie.',
          8: 'Images: Jones Sports Co., Fyfe &times; MacKenzie.', 9: 'Images: Students, Metalwood Studio, Malbon.'}


def mosaic(i):
    tiles = MOS[str(i)]; alts = ALT[i]
    figs = "".join(f'<figure><img src="{t}" alt="{alts[j] if j < len(alts) else ""}" loading="lazy" /></figure>' for j, t in enumerate(tiles))
    return f'<div class="pp-mos n{len(tiles)}">{figs}</div><p class="pp-credit">{CREDIT[i]}</p>'


def trend(t):
    i = int(t['n']); ps = PICKS.get(t['key'], [])
    chips = "".join(f'<span class="pp-chip">{c}</span>' for c in t['chips'])
    more = f'<p class="pp-more"><a href="{t["link"][0]}">{t["link"][1]} &rarr;</a></p>' if t.get('link') else ''
    if ps:
        shop = (f'<div class="pp-shop-h">Get ahead of it &middot; {len(ps)} {"pick" if len(ps) == 1 else "picks"}</div>'
                f'<div class="uu-grid uu-n{max(3, len(ps))}">{"".join(card(x) for x in ps)}</div>')
    else:
        shop = f'<div class="pp-shop-h">{"Where to go" if t["key"] == "nowhere" else "Who&rsquo;s doing it"}</div><div class="pp-places">{"".join(place(p) for p in PLACES[t["key"]])}</div>'
    return (f'\n<section class="products pp-trend" id="t{t["n"]}" style="--c:{t["bg"]};--f:{t["fg"]}">\n'
            f'  <div class="pp-band"><span class="pp-num">{t["n"]}</span><h2 class="pp-name">{t["name"]}</h2></div>\n'
            f'  <div class="pp-row"><div class="pp-left">{mosaic(i)}</div>'
            f'<div class="pp-txt"><p class="pp-st">{t["st"]}</p><p class="pp-body">{t["body"]}</p>'
            f'<div class="pp-lab">The signals</div><div class="pp-chips">{chips}</div>{more}</div></div>\n'
            f'  {shop}\n</section>\n')


SUBFORM = '<form action="https://thegrassyissue.substack.com/api/v1/free?nojs=true" method="post" target="_blank" rel="noopener"><input type="email" name="email" placeholder="Your email" required aria-label="Email address" /><button type="submit">Subscribe &rarr;</button></form>'
SUB_TOP = ('<section class="products pp-sub" id="report-card"><div class="pp-sub-in"><div class="pp-sub-k">The June report card</div>'
           '<p class="pp-sub-h">We&rsquo;ll grade every one of these in June 2027.</p>'
           '<p class="pp-sub-p">Subscribe and the report card lands in your inbox first: what we got right, what we missed and what we&rsquo;d change.</p>' + SUBFORM + '</div></section>')
SUB_MID = ('<section class="products pp-sub pp-sub-mini"><div class="pp-sub-in"><p class="pp-sub-h">Think we&rsquo;re wrong? Find out in June.</p>' + SUBFORM + '</div></section>')
TOC = '<nav class="pp-toc">' + "".join(f'<a href="#t{t["n"]}" style="--c:{t["bg"]};--f:{t["fg"]}"><b>{t["n"]}</b>{t["name"]}</a>' for t in TRENDS) + '</nav>'
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>Golf in 2027 will feel smaller, slower and more personal. The money and the attention keep moving toward small brands, small shops, far-off courses and weekends built around more than one round.</p>
    <p>The signs were everywhere this year: collabs that came out of shared rooms, heritage labels that came back, trips to courses in the middle of nowhere and events brands threw for their own people. Each trend below has a short list of pieces you can buy now, or places and events to follow.</p>
    <p>Prices were checked on December 28. Some pieces are limited, so sizes and stock will move. Come June 2027, we grade every prediction.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">Details</div>
      <div class="sidebar-detail"><span class="l">Trends</span><span>9</span></div>
      <div class="sidebar-detail"><span class="l">Picks</span><span>__N__</span></div>
      <div class="sidebar-detail"><span class="l">Checked</span><span>December 28, 2026</span></div>
      <div class="hashtags"><span class="hashtag">#GolfTrends2027</span><span class="hashtag">#IndieGolf</span><span class="hashtag">#TheGrassyIssue</span></div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">disclosure</a></div>
  </aside>
</section>
""".replace("__N__", str(N))
CLOSE = """
<section class="products" style="margin-top:8px;padding-top:48px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="last-word">See You Out There</h2>
    <p>In June 2027 we grade every prediction here, right or wrong. Subscribe and you&rsquo;ll get that report card first. If you see one of these happening near you before then, a pop-up, a field trip or a collab out of a back room, send it our way.</p>
    <p>For more of the brands behind these trends, start with <a href="/drops/brand-to-know-odd-ritual">Odd Ritual</a>, <a href="/drops/brand-to-know-sentinel-golf">Sentinel</a>, <a href="/drops/brand-to-know-forresters-outerwear">Forrester&rsquo;s</a> and <a href="/drops/brand-to-know-metalwood-studio">Metalwood</a>.</p>
  </div>
</section>
"""
CSS = ('<style>/*TGI-PRED27*/'
 '.pp-toc{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;max-width:1100px;margin:8px auto 8px;padding:0 20px}.pp-toc a{background:var(--c);color:var(--f)!important;border:0!important;border-radius:999px;padding:9px 16px;font-family:var(--mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase;text-decoration:none}.pp-toc a b{margin-right:8px;font-weight:500;opacity:.75}'
 '.pp-trend{margin-top:28px!important}'
 '.pp-band{background:var(--c);color:var(--f);border-radius:18px;padding:22px 30px;display:flex;align-items:baseline;gap:18px;margin:0 0 22px}'
 '.pp-num{font-family:var(--mono);font-size:15px;letter-spacing:.14em;opacity:.8}'
 'section.products.pp-trend .pp-band h2.pp-name{font-family:var(--serif);font-weight:400;font-size:clamp(34px,4.6vw,60px);line-height:1;margin:0!important;color:var(--f);text-align:left!important;letter-spacing:-.01em;flex:1}'
 '.pp-row{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:40px;align-items:start}'
 '.pp-mos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.pp-mos.n4{grid-template-columns:repeat(2,minmax(0,1fr))}.pp-mos.n5 figure:first-child{grid-row:span 2}.pp-mos.n5 figure:first-child img{height:100%;aspect-ratio:auto}'
 '.pp-mos figure{margin:0}.pp-mos img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:12px;display:block}'
 '.pp-credit{font-family:var(--mono);font-size:11px;letter-spacing:.06em;opacity:.6;margin:8px 0 0}'
 '.pp-st{font-family:var(--serif);font-size:clamp(24px,2.5vw,32px);line-height:1.25;margin:0 0 18px;text-wrap:balance}'
 '.pp-body{font-size:18px;line-height:1.6;margin:0 0 22px;max-width:48ch}'
 '.pp-lab{font-family:var(--mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;opacity:.75;margin:0 0 10px}'
 '.pp-chips{display:flex;flex-wrap:wrap;gap:8px}.pp-chip{background:var(--c);color:var(--f);border-radius:12px;padding:9px 14px;font-size:15px;line-height:1.3}'
 '.pp-more{margin:20px 0 0;font-family:var(--mono);font-size:13px;letter-spacing:.1em;text-transform:uppercase}'
 '.pp-shop-h{font-family:var(--mono);font-size:13px;letter-spacing:.14em;text-transform:uppercase;margin:40px 0 16px;padding-top:22px;border-top:2px solid var(--c);color:var(--ink)}'
 '.pp-places{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.pp-places:has(a:nth-child(3):last-child){grid-template-columns:repeat(3,minmax(0,1fr))}'
 '.pp-place{display:flex;flex-direction:column;gap:8px;background:var(--c);color:var(--f)!important;border:0!important;border-radius:16px;padding:22px;text-decoration:none}'
 '.pp-pl-where{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;opacity:.8}.pp-pl-name{font-family:var(--serif);font-size:28px;line-height:1.05}.pp-pl-line{font-size:16px;line-height:1.5}.pp-pl-go{font-family:var(--mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;margin-top:auto;opacity:.85}'
 '.uu-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px}.uu-grid.uu-n4{grid-template-columns:repeat(4,minmax(0,1fr))}.uu-grid.uu-n5{grid-template-columns:repeat(5,minmax(0,1fr));gap:20px}.uu-n5 .uu-name{font-size:21px}' '.pp-place.has-img{padding:0;overflow:hidden}.pp-pl-img{display:block;position:relative}.pp-pl-img img{width:100%;aspect-ratio:3/2;object-fit:cover;display:block}.pp-pl-cr{position:absolute;right:8px;bottom:6px;font-family:var(--mono);font-size:9px;letter-spacing:.06em;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.6)}.pp-place.has-img .pp-pl-body{display:flex;flex-direction:column;gap:8px;padding:18px 20px 20px;flex:1}.pp-place .pp-pl-body{display:flex;flex-direction:column;gap:8px;flex:1}' '.pp-places:has(a:nth-child(5):last-child){grid-template-columns:repeat(6,minmax(0,1fr))}.pp-places:has(a:nth-child(5):last-child) a{grid-column:span 2}.pp-places:has(a:nth-child(5):last-child) a:nth-child(4){grid-column:2/span 2}' '.pp-sub{margin:32px auto!important;max-width:1100px}.pp-sub-in{background:#2D4A2B;color:#F1EADB;border-radius:18px;padding:36px 40px;text-align:center}.pp-sub-k{font-family:var(--mono);font-size:12px;letter-spacing:.16em;text-transform:uppercase;opacity:.8;margin:0 0 10px}.pp-sub-h{font-family:var(--serif);font-size:clamp(26px,3vw,40px);line-height:1.15;margin:0 0 12px}.pp-sub-p{font-size:18px;line-height:1.55;max-width:52ch;margin:0 auto 20px;opacity:.9}.pp-sub form{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}.pp-sub input{font-size:16px;padding:13px 16px;border:0;border-radius:999px;min-width:260px}.pp-sub button{font-family:var(--mono);font-size:13px;letter-spacing:.12em;text-transform:uppercase;padding:13px 22px;border:0;border-radius:999px;background:#F1EADB;color:#2D4A2B;cursor:pointer}.pp-sub-mini .pp-sub-in{padding:24px 30px;display:flex;align-items:center;justify-content:center;gap:24px;flex-wrap:wrap}.pp-sub-mini .pp-sub-h{margin:0;font-size:clamp(22px,2.4vw,30px)}'
 '.uu-grid .uu-img{margin:0 0 14px}.uu-img .product-gallery{background:#e8e2d6}.pg-single .pg-frame{width:100%}'
 '.uu-card .product-link{font-size:13px!important;letter-spacing:.14em!important}'
 '.uu-brand{font-family:var(--mono);font-size:13px;letter-spacing:.14em;text-transform:uppercase;opacity:.8;margin:0 0 6px}'
 '.uu-name{font-family:var(--serif);font-weight:400;font-size:25px;line-height:1.15;margin:0 0 8px}'
 '.uu-price{font-family:var(--mono);font-size:16px;margin:0 0 10px}'
 '.uu-why{font-size:17.5px;line-height:1.55;margin:0 0 12px}'
 '@media(max-width:900px){.pp-row{grid-template-columns:1fr;gap:22px}.uu-grid,.uu-grid.uu-n4,.uu-grid.uu-n5{grid-template-columns:repeat(2,minmax(0,1fr))}.pp-places a{grid-column:auto!important}.pp-places{grid-template-columns:repeat(2,minmax(0,1fr))!important}.pp-band{padding:18px 20px}}'
 '@media(max-width:560px){.uu-grid{grid-template-columns:1fr}.pp-places{grid-template-columns:1fr!important}}'
 '</style>\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for x in ALLP:
            items.append({"@type": "ListItem", "position": pos, "url": x["url"], "name": H.unescape(f'{x["brand"]} {x["name"]}')})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-12-28", "dateModified": "2026-12-28",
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
    for x in ALLP:
        assert all((ROOT / f.lstrip('/')).is_file() for f in FRAMES[x['k']]), x['k']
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
    <span>The Guide</span><span class="dot"></span>
    <span>9 trends &middot; {N} picks &middot; prices checked December 28, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Golfers and a dog walking toward a stone hut in the Scottish Highlands" fetchpriority="high" /></div></div>
"""
    body += TAKE + SUB_TOP + TOC
    for t in TRENDS:
        body += trend(t)
        if t['n'] == '05': body += SUB_MID
    body += CLOSE + SUB_TOP.replace('id="report-card"', 'id="report-card-end"')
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
    if len(re.findall(r'class="uu-card"', fin)) != N: bad.append("card count")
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
