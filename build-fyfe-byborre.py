#!/usr/bin/env python3
"""build-fyfe-byborre.py — Fyfe x Bisque x BYBORRE (AMS / SCT), 3 Dec 2026. Cloned from build-fyfe-gra.py.
Lenny: "Let's just do a deep dive on the new Fyfe Collection." All 26 pieces, Fyfe's lookbook (four chapters).
FACTS: fyfegolf.com collection + product JSON + lookbook page (Dec 3); USD prices read from the collection page in Chrome (US presentment);
Bisque store page (bisquegolf.com/pages/golf-store-amsterdam); Neil Rennie quote from our Fyfe BTK (Wandering Golfers 2022); Sentinel x BYBORRE from our Sentinel BTK.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

exec(open(ROOT / 'research/fyfe-byborre/content.py').read())
SHOP = ''
FAQ = []
LOOKBOOK = ''
GRA_CSS = """<style>/*GRA*/
.gra-bleed{position:relative;width:100vw;margin-left:calc(50% - 50vw);margin-top:48px;overflow:hidden;background:#111}
.gra-bleed img{display:block;width:100%;height:min(78vh,820px);object-fit:cover}
.gra-cap{position:absolute;left:0;right:0;bottom:0;padding:48px 6vw 40px;background:linear-gradient(transparent,rgba(10,14,10,.72));color:#f3efe6}
.gra-cap .gra-num{font-family:var(--mono);font-size:12px;letter-spacing:.24em;text-transform:uppercase;opacity:.85;margin:0 0 6px}
.gra-cap h2{font-size:clamp(34px,6vw,76px);line-height:1;margin:0 0 10px;color:#f3efe6;font-weight:500}
.gra-cap .gra-line{font-style:italic;font-size:clamp(16px,2vw,22px);margin:0;opacity:.95}
.gra-close .gra-cap{text-align:center}.gra-close .gra-big{font-size:clamp(32px,5vw,64px);font-style:italic;margin:0;color:#f3efe6}
.gra-collage{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:clamp(150px,19vw,260px);gap:10px;max-width:1240px;margin:10px auto 0;padding:0 16px}
.gra-collage figure{margin:0;overflow:hidden;position:relative}.gra-collage img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .8s ease}
.gra-collage figure:hover img{transform:scale(1.03)}
.gra-collage .w2{grid-column:span 2}.gra-collage .w3{grid-column:span 3}.gra-collage .w4{grid-column:span 4}.gra-collage .t{grid-row:span 2}
.gra-manifesto{max-width:880px;margin:24px auto 44px;text-align:center;padding:0 20px}
.gra-manifesto .gra-kick{font-family:var(--mono);font-size:11px;letter-spacing:.22em;text-transform:uppercase;opacity:.6;margin:0 0 14px}
.gra-manifesto .gra-big{font-size:clamp(28px,4.2vw,50px);line-height:1.12;font-style:italic;margin:0 0 18px}
.gra-manifesto .gra-small{font-size:17px;line-height:1.7;opacity:.85;margin:0}
.gra-open{display:block}
@media(max-width:760px){.gra-collage{grid-template-columns:repeat(2,1fr);grid-auto-rows:44vw}.gra-collage .w2,.gra-collage .w3,.gra-collage .w4{grid-column:span 1}.gra-collage .w4{grid-column:span 2}.gra-collage .t{grid-row:span 1}.gra-bleed img{height:62vh}}
</style>
"""
FRN = json.loads((ROOT / "research/fyfe-byborre/frames.json").read_text())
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
    num, title, line, big, bigalt, tiles = CH[k]
    figs = "\n".join(f'    <figure class="{cls}"><img src="{IMG}/{f}" alt="{alt}" loading="lazy" /></figure>' for f, cls, alt in tiles)
    return (f'\n<div class="gra-bleed" id="ch-{k}"><img src="{IMG}/{big}" alt="{bigalt}" loading="lazy" />\n'
            f'  <div class="gra-cap"><p class="gra-num">Chapter {num}</p><h2>{title}</h2><p class="gra-line">{line}</p></div></div>\n'
            f'  <div class="gra-collage">\n{figs}\n  </div>\n')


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
    <span>The Drop &middot; Fyfe Golf &middot; Amsterdam / Scotland</span><span class="dot"></span>
    <span>{META}</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="{HERO_ALT}" fetchpriority="high" /></div></div>
"""
    body += TAKE  # Lenny 28 Oct: the story closes the post in place of The Questions
    n = 1
    for s in SECTIONS:
        if s[1] + "-before" in BANDS: body += band(s[1] + "-before")
        if s[1] in BANDS: body += band(s[1])
        if s[1] in PQ: body += pq(s[1])
        o, n = section(s, n); body += o
        if s[1] + "-after" in BANDS: body += band(s[1] + "-after")
    body += STORY
    out = head_top() + head_rest.replace("</head>", GRID_CSS + GRA_CSS + "</head>", 1) + body + tail
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    if fin.count('class="product-card"') != N: bad.append("card count")
    if re.search(r"\bworth\b", re.sub(r"\bFort\s+Worth\b", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<script\b.*?</script>", " ", above))), re.I): bad.append("banned word")
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
