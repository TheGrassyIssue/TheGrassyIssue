#!/usr/bin/env python3
"""build-btk-course-maps.py — Brand to Know: Course Maps, 4 December 2026. Cloned from build-btk-forresters.py.
Lenny: "let's do a brand to know - https://course-maps.com/ I want the images extra big and detailed then the products normal sized",
then "build it, find texas courses i've played and bethpage black". No Texas course is in the Course Maps catalog, so the Texas
courses (the ones he has played and TGI has covered) are a custom-order table. Big bands use native-resolution store images.
FACTS: course-maps.com (products.json, FAQ, footer address, product pages Dec 4 2026); a 2020 interview with Sev Saiz on a golf blog
(quotes; not named or linked per the no-other-golf-publications rule). Photos: Course Maps' own store images.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
exec(open(ROOT / 'research/course-maps/content.py', encoding='utf-8').read())
CSS = ('<style>/*TGI-COURSEMAPS-BTK*/'
       '.products-grid[data-n]{grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}'
       '@media(max-width:1024px){.products-grid[data-n]{grid-template-columns:repeat(2,minmax(0,1fr))}}'
       '.fb-h{font-family:var(--serif);font-weight:600;font-size:clamp(22px,2.4vw,28px);margin:36px 0 12px}'
       '.fb-tbl{width:100%;border-collapse:collapse;margin:14px 0 22px;font-size:14.5px}.fb-tbl th{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;text-align:left;color:#2D4A2B;padding:8px 10px;border-bottom:.5px solid var(--ink)}'
       '.fb-tbl td{padding:10px;border-bottom:.5px solid rgba(20,20,20,.18);vertical-align:top;line-height:1.45}.fb-tbl td:first-child{font-family:var(--serif);font-size:17px;white-space:nowrap}'
       '.fb-pq{font-family:var(--serif);font-size:clamp(22px,2.4vw,28px);line-height:1.35;color:#2D4A2B;margin:24px 0;padding:4px 0 4px 20px;border-left:2px solid #2D4A2B}'
       '.fb-src{font-family:var(--mono);font-size:10px;letter-spacing:.06em;opacity:.6;line-height:1.7;margin-top:22px}'
       '@media(max-width:820px){.fb-tbl .hm{display:none}.fb-tbl td:first-child{white-space:normal}}'
       '@media(max-width:820px){.bk-founder{grid-template-columns:1fr!important}.bk-look{grid-template-columns:repeat(2,1fr)!important}.gy-stats{grid-template-columns:repeat(2,1fr)!important}.gy-mini{grid-template-columns:1fr!important}}'
       '@media(max-width:640px){.products-grid.products-grid[data-n]{grid-template-columns:1fr!important;gap:22px;max-width:440px;margin-left:auto;margin-right:auto}.bk-look.bk-look{grid-template-columns:1fr!important}}'
       '@media(min-width:1025px){.products-grid.products-grid[data-n="3"]{grid-template-columns:repeat(3,minmax(0,1fr));max-width:calc(75% - 5px);margin-left:auto;margin-right:auto}.products-grid.products-grid[data-n="5"]{grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}}'
              '.fb-tbl{max-width:1100px;margin-left:auto!important;margin-right:auto!important}'
       '.cm-wide{max-width:1100px;margin:6px auto 30px}.cm-wide img{width:100%;aspect-ratio:2/1;object-fit:cover;display:block;border:.5px solid var(--ink)}.cm-wide figcaption{text-align:left;margin-top:10px}'
       '.products-grid.products-grid.products-grid.products-grid[data-n="2"]{grid-template-columns:repeat(2,minmax(0,1fr))!important;justify-content:stretch;gap:28px;max-width:1100px;margin-left:auto;margin-right:auto}'
       '@media(max-width:640px){.products-grid.products-grid.products-grid.products-grid.products-grid[data-n="2"]{grid-template-columns:1fr!important;max-width:440px}}'
       '.cm-credit{max-width:1100px;margin:0 auto;font-family:var(--mono);font-size:9px;letter-spacing:.1em;text-transform:uppercase;opacity:.45;text-align:center}'
       '</style>\n')


def card(k):
    brand, name, price, url, copy = P[k]
    fr = FRAMES[k]
    label = H.escape(H.unescape(re.sub(r"<[^>]+>", "", f"{brand} {name}")).replace('"', ""), quote=True)
    imgs = "".join(f'<div class="pg-frame"><img src="{IMG}/{f}" alt="{label}{f" &middot; view {j+1} of {len(fr)}" if len(fr) > 1 else ""}" loading="lazy" /></div>' for j, f in enumerate(fr))
    nav = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
        nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    return (f'<div class="product-card" id="p-{k.lower()}" data-frames="{len(fr)}"><div class="product-gallery"><div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body"><div class="product-brand">{brand}</div><div class="product-name">{name} &middot; {price}</div>'
            f'<div class="product-desc">{copy}</div><a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


def band(k):
    figs = "".join(f'<figure><img src="{IMG}/{s}" alt="{a}" loading="lazy" /><figcaption class="ig-cap">{c}</figcaption></figure>' for s, a, c in BANDS[k][1])
    return f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">{BANDS[k][0]}</div>\n  <div class="ig-grid" style="margin-top:18px">{figs}</div>\n</section>\n'


def pq(text, who):
    return (f'\n<div class="pull-quote" style="margin:56px auto 24px">\n  <div class="pull-quote-inner">&ldquo;{text}&rdquo;'
            f'<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def group(k, tag, cap, intro, ids, pair=""):
    cards = "\n".join(card(i) for i in ids)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">{len(ids)} picks</div>\n'
            f'  <h2 class="products-hdr" id="{k}">{cap}</h2>\n  <p class="cat-kicker"><strong>{tag}</strong>{intro}</p>\n{pair}'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n')


exec(open(ROOT / 'research/course-maps/take.py', encoding='utf-8').read())
def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    ids = [i for g in GROUPS for i in g[4]]
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC, "url": URL, "image": og,
         "datePublished": "2026-12-04", "dateModified": "2026-12-04",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington", "url": "https://thegrassyissue.com/about"},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": TITLE, "itemListElement": [
            {"@type": "ListItem", "position": n, "name": H.unescape(re.sub(r"<[^>]+>", "", f"{P[i][0]} {P[i][1]}")), "url": P[i][3]} for n, i in enumerate(ids, 1)]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Drops & Brands", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": "Brand to Know: Course Maps", "item": URL}]},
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
<link rel="canonical" href="{URL}" />
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""


def main(apply_):
    ids = [i for g in GROUPS for i in g[4]]
    assert len(ids) == len(set(ids)) == NPICK, len(ids)
    for i in ids:
        assert i in P and i in FRAMES, i
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    head_rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", head_rest, flags=re.S)
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    rel = "".join(f'<li style="padding:10px 0;border-bottom:.5px solid rgba(20,20,20,.2)"><a href="{u}">{t}</a> &mdash; {d_}</li>' for u, t, d_ in RELATED)
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Brand to Know</a><span>/</span>
  Course Maps</div>

<header class="drop-header">
  <h1>{H1}</h1>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated December 4, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>Brooklyn, New York &middot; since 2020</span><span class="dot"></span>
    <span>{NPICK} prints and custom orders &middot; prices checked December 4, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Close-up of Course Maps Vintage Series prints on cream paper, showing hand-drawn holes, bunkers and hatched water" fetchpriority="high" /></div></div>
"""
    body += TAKE + NUMBERS
    BP, CU = GROUPS
    body += group(*BP, pair=WIDE_BETHPAGE)
    body += pq("The courses that people love &hellip; are the local muni courses, the small country clubs, or the hidden gems that are off the beaten path.", "Sev Saiz, Course Maps founder")
    body += WORDS + TEXAS_HTML
    body += group(*CU, pair=WIDE_CUSTOM) + CREDIT
    body += f"""
<section class="products" style="padding-top:44px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="last-word">Map the Muni</h2>
    <p>Anyone can sell you a poster of a course you&rsquo;ll never play. Course Maps will draw the one you play every Saturday, and the detail holds up when you get close: every bunker, every green, the card down to the yard. Buy Bethpage if it&rsquo;s your course, or your trip. Order the custom map if there&rsquo;s a muni you love. For me that&rsquo;s Lions.</p>
    <div class="drop-tag grass" style="margin-top:34px">More Like This</div>
    <ul style="list-style:none;padding:0;margin:10px 0 0;font-size:17px">{rel}</ul>
  </div>
</section>
"""
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    if not apply_:
        print("  dry run — pass --apply"); return
    o = ROOT / f"drops/{SLUG}.html"
    o.write_text(out, encoding="utf-8")
    fin = o.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", above)
    bad = []
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out", "Pins &amp; Aces"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("word " + w)
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if fin.count('class="product-card"') != NPICK: bad.append("card count")
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote drops/{SLUG}.html · {NPICK} picks")


if __name__ == "__main__":
    main("--apply" in sys.argv)
