#!/usr/bin/env python3
"""build-drops-of-the-week-dec4.py — Best drops of the week (Nov 28 - Dec 4), 5 Dec 2026: Mizuno x Walker, Fyfe AMS/SCT, Left of Field, Sentinel Basecamp, Srixon x Manors, D&D x Florentine. Lenny: "find 2 more... build it". Picks are ours. Cloned from build-december-drops.py.
Old header: December drops roundup, 2 Dec 2026: Sentinel Basecamp 002, Srixon x Manors Lost Swing, Seamus Black Sheep, Malbon Holiday 26 + Bark Camo, Oakley x Metalwood.
Lenny: "build it, I want bigger extra special really good lifestyle images. Make this post really eyecatching and engaging... all outbound links tagged... good pull quotes". Picks are ours.
Editorial layout: full-bleed chapter openers with overlay, big 2-up/3-up lifestyle rows, a five-tile at-a-glance strip, two pull quotes for Sentinel.
Sources: research/five-drops-dec/*.json (stores checked Dec 2). Cloned from build-home-goods-dec.py.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

exec(open(pathlib.Path(__file__).resolve().parent.joinpath('research/drops-week-dec4/content.py')).read())
FRN = json.loads((ROOT / "research/drops-week-dec4/frames.json").read_text())
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
GRID_CSS = ('<style>/*TGI-AG-GRID*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}'
  '/*TGI-DD*/.dd-open{position:relative;margin:64px 0 0;width:100%;display:flex;gap:6px;background:#111}.dd-open figure{margin:0;flex:1;position:relative;overflow:hidden}.dd-open img{display:block;width:100%;height:100%;object-fit:cover;max-height:88vh}.dd-open.one img{aspect-ratio:20/11}.dd-open.two img{aspect-ratio:4/5;object-position:50% 15%}'
  '.dd-ov{position:absolute;left:0;right:0;bottom:0;padding:110px 6vw 42px;background:linear-gradient(to top,rgba(10,14,10,.82),rgba(10,14,10,0));color:#F3EFE6;pointer-events:none}.dd-ov .k{font-family:var(--mono,monospace);font-size:12px;letter-spacing:.2em;text-transform:uppercase;opacity:.85}.dd-ov .l{font-family:var(--serif,Georgia,serif);font-size:clamp(28px,4.6vw,64px);line-height:1.02;margin-top:10px;max-width:16ch}'
  '.dd-row{display:grid;gap:10px;max-width:1440px;margin:26px auto;padding:0 2vw}.dd-row.c1{grid-template-columns:1fr}.dd-row.c2{grid-template-columns:1fr 1fr}.dd-row.c3{grid-template-columns:1fr 1fr 1fr}.dd-row figure{margin:0}.dd-row img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}.dd-row.c1 img{aspect-ratio:20/11}.dd-row figcaption{font-family:var(--mono,monospace);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;opacity:.6;margin-top:8px}'
  '@media(max-width:760px){.dd-open.two{flex-direction:column}.dd-open.two figure:nth-child(2){display:none}.dd-row.c2,.dd-row.c3{grid-template-columns:1fr}.dd-ov{padding:70px 22px 26px}}'
  '.dd-glance{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;max-width:1440px;margin:30px auto 10px;padding:0 2vw}.dd-glance a{display:block;color:inherit;text-decoration:none;border-bottom:none}.dd-glance img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;transition:transform .35s}.dd-glance a:hover img{transform:scale(1.03)}.dd-glance .gi{overflow:hidden}.dd-glance .n{font-family:var(--mono,monospace);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;opacity:.6;margin-top:10px}.dd-glance .b{font-size:17px;line-height:1.2;margin-top:4px}.dd-glance .p{font-family:var(--mono,monospace);font-size:11px;opacity:.7;margin-top:3px}'
  '@media(max-width:900px){.dd-glance{grid-template-columns:repeat(3,1fr)}}@media(max-width:560px){.dd-glance{grid-template-columns:repeat(2,1fr)}}.dd-sub{text-align:center;font-family:var(--mono,monospace);font-size:12px;letter-spacing:.16em;text-transform:uppercase;opacity:.7;margin:22px 0 4px}'
  '</style>\n')
def card(k, idx):
    brand, item, price, url, copy = P[k]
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
            items.append({"@type": "ListItem", "position": pos, "url": P[h][3], "name": H.unescape(f"{P[h][0]} {P[h][1]}")})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": DATE, "dateModified": DATE,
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


def swatch(k):
    a, ha, b, hb = PAIRS[k]
    cell = 'flex:1;padding:26px 18px 20px;font-family:var(--mono,monospace);font-size:11px;letter-spacing:.14em;text-transform:uppercase;line-height:1.7'
    return (f'  <div style="display:flex;max-width:620px;margin:6px auto 22px;border:1px solid rgba(20,20,20,.2)">'
            f'<div style="{cell};background:{ha};color:{hb}"><strong>{a}</strong><br>{ha}</div>'
            f'<div style="{cell};background:{hb};color:{ha}"><strong>{b}</strong><br>{hb}</div></div>\n')


def pqs(q, who):
    return (f'\n<div class="pull-quote" style="margin:56px auto 30px">\n  <div class="pull-quote-inner">'
            f'&ldquo;{q}&rdquo;<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def opener(anchor, h2):
    imgs, kick, line = OPEN[anchor]
    figs = "".join(f'<figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" />'
                   + (f'<div class="dd-ov"><div class="k">{kick}</div><div class="l">{line}</div></div>' if j == 0 else '')
                   + '</figure>' for j, (f, alt) in enumerate(imgs))
    return f'\n<div class="dd-open {"one" if len(imgs) == 1 else "two"}">{figs}</div>\n'


def rows(anchor):
    out = ""
    for r in ROWS.get(anchor, []):
        figs = "".join(f'<figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption>{cap}</figcaption></figure>' for f, alt, cap in r)
        out += f'<div class="dd-row c{len(r)}">{figs}</div>\n'
    return out


def section(sec, n0):
    h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    q = PQ.get(anchor, [])
    r = ROWS.get(anchor, [])
    first_rows = rows(anchor) if len(r) < 3 else "".join(
        f'<div class="dd-row c{len(x)}">' + "".join(f'<figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption>{cap}</figcaption></figure>' for f, alt, cap in x) + '</div>\n' for x in r[:2])
    late_rows = "" if len(r) < 3 else "".join(
        f'<div class="dd-row c{len(x)}">' + "".join(f'<figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption>{cap}</figcaption></figure>' for f, alt, cap in x) + '</div>\n' for x in r[2:])
    return (opener(anchor, h2) +
            f'\n<section class="products" style="margin-top:0;border-top:none">\n'
            f'  <div class="drop-tag grass">{len(ids)} picks</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n'
            f'  <p class="dd-sub">{kicker}</p>\n'
            f'  <div class="writeup-body" style="max-width:760px;margin:18px auto 10px">\n    {IDEA[anchor]}\n  </div>\n</section>\n'
            f'{first_rows}'
            + (pqs(*q[0]) if q else '') + late_rows +
            f'\n<section class="products" style="margin-top:0;border-top:none;padding-top:10px">\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n'
            + (pqs(*q[1]) if len(q) > 1 else '')), n0 + len(ids)


def glance():
    tiles = "".join(f'<a href="#{a}"><div class="gi"><img src="{IMG}/{f}.jpg" alt="{H.unescape(b)}: {H.unescape(t)}" loading="lazy" /></div>'
                    f'<div class="n">Drop 0{i}</div><div class="b">{b}</div><div class="p">{t} &middot; {pr}</div></a>'
                    for i, (a, f, b, t, pr) in enumerate(GLANCE, 1))
    return f'\n<div class="dd-glance">{tiles}</div>\n'


def lookbooks():
    figs = "\n".join(f'  <figure><img src="{IMG}/life-{n}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for n, alt, cap in LIFE)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">{len(LIFE)} photos</div>\n'
            f'  <h2 class="products-hdr" id="lookbooks">From the Lookbooks and In the Wild</h2>\n'
            f'  <p class="cat-kicker"><strong>The pairings on people</strong>Every photo here is the brand&rsquo;s own, from its lookbook, its store or its feed. Royal blue to forest green, in the order above.</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def main(apply_):
    ids = [k for s in SECTIONS for k in s[2]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(P), (len(ids), set(P) ^ set(ids))
    for s in SECTIONS: assert len(s[2]) == SECN[s[1]], s[0]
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
    <span>The Drop Report &middot; Week of December 4, 2026</span><span class="dot"></span>
    <span>@@META@@</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{HERO_ALT}" fetchpriority="high" /></div></div>
"""
    body = body.replace("@@META@@", META)
    body += TAKE
    body += glance()
    n = 1
    for s in SECTIONS:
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
    for leak in ("Pins &amp; Aces", "Pins & Aces"):
        if leak in above: bad.append("leak " + leak)
    if fin.count('class="product-card"') != N: bad.append("card count")
    if re.search(r"\b(worth|genuinely|honestly|straightforward|selling out)\b", re.sub(r"<[^>]+>", " ", above), re.I): bad.append("banned word")
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
