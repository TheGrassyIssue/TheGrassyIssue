#!/usr/bin/env python3
"""build-post-holiday-deals-2026.py — v2, 26 December 2026. After-Christmas sales at independent golf brands, as a ranked hit list.
Lenny on v1: "this isn't doing it for me. it has no life or energy" -> louder layout, fewer picks (12, ranked), lifestyle imagery,
punchier writing. v1 (brand blocks, 25 picks) kept at research/post-holiday-deals-2026/build-v1.py.
FACTS: prices, compare-at prices and stock from each store's products.json on Dec 26, 2026 (research/post-holiday-deals-2026/picks.json);
deal lines from each brand's sale collection description, plus Purple Mountain Observatory's Dec 23-24 emails ("up to 30% off select styles").
Checkout-only discounts (Devereux 50%, Radmor extra 30%) computed from the brand's stated rate. GBP shown with rough USD (1.27).
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"
TITLE = "After-Christmas Golf Sales 2026: The Best Post-Holiday Deals From Independent Brands"
DESC = ("The 12 best after-Christmas golf deals of 2026 from independent brands, ranked: Sounder chinos at 69% off, Puttwell at 60%, "
        "Eastside, Radmor and Devereux at half price.")
H1 = "After-Christmas Golf Sales 2026: The 12 Best Post-Holiday Deals From Independent Brands"
BC = "After-Christmas Sales 2026"
SLUG = "post-holiday-golf-deals-2026"
IMG = "/images/post-holiday-deals-2026"
PK = json.loads((ROOT / "research/post-holiday-deals-2026/picks.json").read_text())
FRN = json.loads((ROOT / "research/post-holiday-deals-2026/frames.json").read_text())
GBP = {'sounder', 'purple-mountain-observatory'}
NAME = {'sounder':'Sounder','puttwell':'Puttwell','eastside-golf':'Eastside Golf','radmor':'Radmor','purple-mountain-observatory':'Purple Mountain Observatory',
        'mantra-golf':'Mantra Golf','devereux-golf':'Devereux Golf','kingfisher-golf':'Kingfisher Golf'}
def m(slug, x):
    if slug in GBP: return f"&pound;{x:,.0f} (~${x*1.27:,.0f})"
    return f"${x:,.2f}".replace('.00', '')
# rank: (slug, pick index, display name, why, how)  how: None = compare-at markdown; ('pct',50) = at checkout; ('extra',30) = on top of markdown
RANK = [
 ('sounder', 2, 'Good Walk Chino, Tan Ripstop', "The best number on the page. Sounder&rsquo;s signature pleated chino, in GOTS organic ripstop made in Portugal, for under a third of its price. Two sizes left, so move.", None),
 ('puttwell', 0, 'Wordmark Long Sleeve Tee, Deep Green', "Mid-weight cotton jersey in the best green Puttwell makes. At $24 it is the easiest yes on the list.", None),
 ('eastside-golf', 0, 'Quarter Zip Hoodie Sweater, Charcoal', "A 7-gauge knit with a hood and a quarter zip: the whole cold-round uniform in one piece. Every size is still there.", None),
 ('radmor', 1, 'Moscrip Jacket', "The splurge that stops being one. Radmor&rsquo;s extra 30% lands it at half its original price. Final sale, three sizes left.", ('extra', 30)),
 ('purple-mountain-observatory', 0, 'Procyon Vest', "A pocket-heavy utility vest from the London outdoor label, half off in the archive. Wear it over a hoodie on frosty tee times.", None),
 ('mantra-golf', 0, 'Essential Hoodie, Mountain', "A performance hoodie built for the swing and the drive home, at half price in four of five sizes.", None),
 ('devereux-golf', 0, 'Origin Polo, Clay', "The clay print is the best color Devereux made this fall. Half off at checkout, final sale, S and XXL only.", ('pct', 50)),
 ('sounder', 1, 'Fine Cut Knitted Polo, Lava Red', "A red knit polo is the most fun thing you can wear in January. Three sizes left.", None),
 ('puttwell', 2, 'Snake Driver Cover', "Tonal snake print with Know Your Roll stitched on the back. A $20 driver cover that looks like a $50 one, because it was.", None),
 ('eastside-golf', 1, 'Core Fleece Crew', "Eastside&rsquo;s swinging golfer on heather grey fleece, half price in every size.", None),
 ('kingfisher-golf', 0, 'Mechanic Polo', "Forest green with a white placket and a script logo. A retro polo that dresses above its price, in all four sizes.", None),
 ('kingfisher-golf', 3, 'Dad Cap', "A KF dad cap for $26. That is the whole pitch.", None),
]
HIT = []
for r, (slug, j, nm, why, how) in enumerate(RANK, 1):
    x = PK[slug][j]; k = f"{slug}--{j}"; pr, was = x['price'], x['was']
    assert FRN.get(k), k
    if how is None:
        now, orig = pr, was; note = ""
    elif how[0] == 'pct':
        now, orig = pr * (1 - how[1] / 100), pr; note = f"{how[1]}% comes off at checkout"
    else:
        now, orig = pr * (1 - how[1] / 100), was; note = f"marked {m(slug, pr)}, extra {how[1]}% in the cart"
    off = round(100 * (1 - now / orig))
    HIT.append(dict(rank=r, slug=slug, k=k, brand=NAME[slug], name=nm, why=why, url=x['url'], now=m(slug, now), orig=m(slug, orig), off=off, note=note, frames=FRN[k]))
MARQ = ["Sounder archive up to 69% off", "Puttwell 60% off", "Eastside half price", "Devereux 50% at checkout", "PMO archive half price",
        "Mantra up to 50% off", "Radmor extra 30% off", "Kingfisher sale now open"]
BR = [  # name, deal, site
 ('Sounder','Archive Sale: past-season chinos, cords and knits, as much as 69% off.','https://soundergolf.com/'),
 ('Puttwell','Everything in the sale section is 60% off.','https://puttwellgolfclub.com/'),
 ('Eastside Golf','Sale section at half price; some Flash Sale pieces take an extra 25% in the cart.','https://eastsidegolf.com/'),
 ('Radmor','Final Sale Holiday 2026: marked-down pieces take an extra 30% at checkout. No returns.','https://radmorgolf.com/'),
 ('Purple Mountain Observatory','Up to 30% off select styles, and the Archive at half price.','https://purplemountainobservatory.co.uk/'),
 ('Mantra Golf','Best of Sale: hoodies and polos as much as 50% off.','https://mantragolf.com/'),
 ('Devereux Golf','Last Chance Sale: up to 50% off at checkout, final sale.','https://devereuxgolf.com/'),
 ('Kingfisher Golf','New Sale section: polos and caps about 25 to 30% off.','https://kingfisher-golf.com/'),
]
N = len(HIT)
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"


def gallery(it):
    fr = it['frames']; label = H.unescape(f"{it['brand']} {it['name']}").replace('"', '')
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
    return (f'<div class="product-gallery"><div class="pg-track">{imgs}</div>'
            f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
            f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div></div>')


def row(it):
    tone = "g" if it['rank'] % 2 else "s"
    note = f'<span class="ph-note">{it["note"]}</span>' if it['note'] else ""
    return (f'\n<article class="ph-row ph-{tone}{" ph-flip" if it["rank"] % 2 == 0 else ""}" id="no-{it["rank"]}">\n  <div class="ph-gal">{gallery(it)}<div class="ph-stamp"><b>{it["off"]}%</b>OFF</div></div>\n'
            f'  <div class="ph-txt"><div class="ph-rank">{it["rank"]:02d}</div><div class="ph-brand">{it["brand"]}</div>'
            f'<h3 class="ph-name">{it["name"]}</h3>'
            f'<div class="ph-price"><span class="now">{it["now"]}</span> <s>{it["orig"]}</s>{note}</div>'
            f'<p class="ph-why">{it["why"]}</p>'
            f'<a href="{it["url"]}" target="_blank" rel="noopener" class="ph-shop">Shop {it["brand"]} &#8599;</a></div>\n</article>\n')


def marquee():
    run = "".join(f'<span>{t}</span><i>&#9679;</i>' for t in MARQ)
    return f'\n<div class="ph-marq" aria-label="Sales running now"><div class="ph-marq-in">{run}{run}</div></div>\n'


def hits():
    pick = [(2, "Under $50"), (3, "Under $100"), (4, "The splurge")]
    tiles = "".join(f'<a class="ph-hit" href="#no-{r}"><span class="lab">{lab}</span><span class="it">{HIT[r-1]["brand"]} {HIT[r-1]["name"].split(",")[0]}</span>'
                    f'<span class="pr">{HIT[r-1]["now"]}</span></a>' for r, lab in pick)
    return f'\n<section class="products ph-hits-wrap"><div class="ph-hits">{tiles}</div></section>\n'


def band(a, b, kick):
    figs = "".join(f'<figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for f, alt, cap in (a, b))
    return f'\n<section class="ph-band"><p class="ph-band-kick">{kick}</p><div class="ph-band-grid">{figs}</div></section>\n'


def table():
    rows = "".join(f'<tr><td><a href="{s}" target="_blank" rel="noopener">{n}</a></td><td>{d}</td></tr>\n' for n, d, s in BR)
    return ('\n<section class="products" style="margin-top:56px">\n  <h2 class="products-hdr" id="all-sales">Every Sale Running Now</h2>\n'
            '  <p class="cat-kicker">Each brand gets one line, checked December 26, 2026.</p>\n'
            '  <div style="overflow-x:auto"><table class="bf-table"><thead><tr><th>Brand</th><th>The deal</th></tr></thead><tbody>\n' + rows +
            '</tbody></table></div>\n</section>\n')


TAKE = """
<section class="products ph-take">
  <div class="writeup-body" style="max-width:760px">
    <p class="ph-lede">The best golf sales of the year are happening right now, and nobody is talking about them.</p>
    <p>The gift rush is over, winter stock has to clear before spring, and the small brands are cutting deeper than they did on Black Friday. Devereux went from 30% to half off. Eastside went from 40% to half. Radmor is stacking another 30% on pieces it already marked down.</p>
    <p>Here are the twelve pieces we would buy before they are gone, ranked. Most of it is final sale and the good sizes go first, so check the size chart and then move. Sounder and Purple Mountain Observatory price in pounds; the dollar figures are rough.</p>
    <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">disclosure</a></div>
  </div>
</section>
"""
CLOSE = """
<section class="products" style="margin-top:8px;padding-top:48px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="last-word">Spend the Gift Card on Spring</h2>
    <p>Buy what you will wear in March: a mid-layer, a pair of chinos, a polo for the first warm round. A wrong size on a final-sale piece costs you the whole price, so measure twice.</p>
    <p>Missed November? Our <a href="/drops/black-friday-2026-independent-golf-brands">Black Friday 2026 roundup</a> has the brands that ran sales then. These deals were checked on December 26, 2026, and they move daily this week.</p>
  </div>
</section>
"""
CSS = ('<style>/*TGI-PH26*/'
 '.ph-marq{background:var(--flag);color:#F4F1EA;overflow:hidden;white-space:nowrap;border-block:2px solid var(--ink);margin:0 0 8px}'
 '.ph-marq-in{display:inline-block;padding:14px 0;animation:phm 38s linear infinite;font-family:var(--mono);font-size:14px;letter-spacing:.14em;text-transform:uppercase}'
 '.ph-marq-in span{padding:0 18px}.ph-marq-in i{font-style:normal;opacity:.6;font-size:9px;vertical-align:middle}'
 '@keyframes phm{from{transform:translateX(0)}to{transform:translateX(-50%)}}@media(prefers-reduced-motion:reduce){.ph-marq-in{animation:none}}'
 '.ph-lede{font-family:var(--serif);font-size:clamp(28px,3.6vw,42px);line-height:1.12;margin:0 0 22px}'
 '.ph-hits{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.ph-hit{display:flex;flex-direction:column;gap:8px;padding:22px 22px 20px;background:var(--grass);color:#F4F1EA;border-bottom:none!important;text-decoration:none}'
 '.ph-hit .lab{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}.ph-hit .it{font-family:var(--serif);font-size:24px;line-height:1.1}.ph-hit .pr{font-family:var(--display);font-size:44px;line-height:1;color:#F2C14E}'
 '.ph-hit:hover{background:#22391f}@media(max-width:720px){.ph-hits{grid-template-columns:1fr}}'
 '.ph-list{max-width:1180px;margin:40px auto 0;padding:0 24px}.ph-list-hdr{font-family:var(--display);font-size:clamp(56px,9vw,120px);line-height:.9;margin:0 0 28px}'
 '.ph-row{display:grid;grid-template-columns:minmax(0,46%) minmax(0,1fr);gap:44px;align-items:center;padding:40px;margin:0 0 20px}'
 '.ph-g{background:var(--grass);color:#F4F1EA}.ph-s{background:#E8E2D6;color:var(--ink)}.ph-flip{grid-template-columns:minmax(0,1fr) minmax(0,46%)}.ph-flip .ph-gal{order:2}.ph-flip .ph-stamp{right:auto;left:-18px;transform:rotate(8deg)}'
 '.ph-gal{position:relative}.ph-stamp{position:absolute;top:-18px;right:-18px;width:112px;height:112px;border-radius:50%;background:var(--flag);color:#F4F1EA;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-10deg);font-family:var(--mono);font-size:12px;letter-spacing:.16em;box-shadow:0 6px 18px rgba(0,0,0,.18);z-index:3}'
 '.ph-stamp b{font-family:var(--display);font-size:40px;letter-spacing:0;line-height:.95;font-weight:400}'
 '.ph-rank{font-family:var(--display);font-size:clamp(84px,11vw,150px);line-height:.8;opacity:.9;margin:0 0 12px}.ph-g .ph-rank{color:#F2C14E}.ph-s .ph-rank{color:var(--grass)}'
 '.ph-brand{font-family:var(--mono);font-size:12px;letter-spacing:.16em;text-transform:uppercase;opacity:.8;margin:0 0 6px}'
 '.ph-name{font-family:var(--serif);font-size:clamp(30px,3.4vw,44px);line-height:1.05;margin:0 0 14px;font-weight:400}'
 '.ph-price{font-family:var(--mono);font-size:15px;margin:0 0 16px}.ph-price .now{font-size:26px;font-weight:500}.ph-price s{opacity:.55;margin-left:6px}.ph-note{display:block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;opacity:.7;margin-top:6px}'
 '.ph-why{font-size:17px;line-height:1.55;margin:0 0 22px;max-width:46ch}'
 '.ph-shop{display:inline-block;font-family:var(--mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;padding:13px 20px;border:2px solid currentColor!important;text-decoration:none}'
 '.ph-g .ph-shop:hover{background:#F4F1EA;color:var(--grass)}.ph-s .ph-shop:hover{background:var(--grass);color:#F4F1EA}'
 '@media(max-width:820px){.ph-row,.ph-flip{grid-template-columns:1fr;padding:24px;gap:24px}.ph-flip .ph-gal{order:0}.ph-flip .ph-stamp{left:auto;right:-6px}.ph-stamp{width:88px;height:88px;top:-12px;right:-6px}.ph-stamp b{font-size:30px}}'
 '.ph-band{max-width:1180px;margin:44px auto 64px;padding:0 24px}.ph-band-kick{font-family:var(--display);font-size:clamp(36px,5vw,64px);line-height:1;margin:0 0 20px;color:var(--grass)}'
 '.ph-band-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.ph-band-grid img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}@media(max-width:600px){.ph-band-grid{grid-template-columns:1fr}}'
 '.bf-table{width:100%;border-collapse:collapse;font-size:15px}.bf-table th,.bf-table td{text-align:left;padding:11px 10px;border-bottom:1px solid rgba(45,74,43,.2);vertical-align:top}.bf-table th{font-family:var(--mono);font-size:10px;letter-spacing:.08em;text-transform:uppercase}.bf-table a{border-bottom:1px solid currentColor}'
 '</style>\n')
BANDS = {
 4: ((('band-1', 'A golfer in a Radmor knit polo standing under an oak on the course', 'Radmor'),
      ('band-2', 'A golfer in a green Puttwell long-sleeve tee sitting at the range', 'Puttwell')), "Dress for the first round of 2027."),
 8: ((('band-3', 'A man in a red Sounder knitted polo and white trousers', 'Sounder'),
      ('band-4', 'A golfer in a Mantra hoodie in front of a sea cliff', 'Mantra Golf')), "Layers now. Polos for March."),
}


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for it in HIT:
        items.append({"@type": "ListItem", "position": pos, "url": it["url"], "name": H.unescape(f'{it["brand"]} {it["name"]}')})
        pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-12-26", "dateModified": "2026-12-26",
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
    for it in HIT:
        assert all((ROOT / f.lstrip("/")).is_file() for f in it['frames']), it['k']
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
    <span>8 brands &middot; {N} ranked picks &middot; deals checked December 26, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="A golfer in a Mantra hoodie finishing his swing on a clifftop tee above the sea" fetchpriority="high" /></div></div>
"""
    body += marquee() + TAKE + hits()
    body += '\n<section class="ph-list">\n  <h2 class="ph-list-hdr" id="hit-list">The Hit List</h2>\n</section>\n'
    for it in HIT:
        body += '<div class="ph-list">' + row(it) + '</div>'
        if it['rank'] in BANDS:
            (a, b), kick = BANDS[it['rank']]; body += band(a, b, kick)
    body += table() + CLOSE
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    print(f"  {N} ranked picks")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    for leak in ("Mackem",):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="ph-row ') != N: bad.append("row count")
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
