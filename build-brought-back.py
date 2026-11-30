#!/usr/bin/env python3
"""build-brought-back.py — Brought Back: six revived golf brands, 30 November 2026.
Lenny: "let's revisit 3 as an updated post" -> angle "Brought back", "2-3 picks per brand". Facts from TGI's own verified brand posts + mackenziegolfbags.com story page; prices checked Nov 30 (Jones: last check Aug 14, its site blocks our checker).
Lenny: "Let's just do a brand to know- https://www.forrestersouterwear.com/" then "build the brand to know page" (no picks given; 23 chosen by Claude, on-model first).
FACTS: forrestersouterwear.com (about-us, layering-system, product pages, products.json Nov 30 2026); Just Style (Jun 2002 Yoshida deal); Hypebeast/Magzoid (2025 relaunch, Lemman quote); The Golf Wire press releases (RS1/RS2 Lemman quotes). No links to other golf publications.
OLD NOTES (Greyson template):
Lenny: "Let's do a brand to know - https://greysonclothiers.com/" / "Are they independently owned?" -> VC-backed ($20M Series A, Feb 2025), said so in the post.
Lenny: "push as much on model and lifestyle images as possible and find some good pull quotes" (no picks given; 22 chosen by Claude, on-model first).
FACTS: greysonclothiers.com/pages/our-story; GOLF.com (Apr 2023) for Schaefer's Duke / Polo Ralph Lauren story and Morgan Hoffmann co-founding;
TRENDYGOLF interview (wolf, joggers, Eastside Golf); WWD / PR Newswire / DBusiness (Feb 2025 raise). Prices/stock: products.json Nov 28, 2026.
No links to other golf publications. Photos: Greyson's own (product pages + site banners); no athlete/celebrity images used.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
exec(open(ROOT / 'research/brought-back/content.py', encoding='utf-8').read())
CSS = ('<style>/*TGI-BROUGHT-BACK*/'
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
       '.bb-story{max-width:760px;margin:0 auto 26px;font-size:17px;line-height:1.7}.bb-story p{margin:0 0 14px}.bb-more{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase}'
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


def group(k, tag, cap, intro, ids):
    cards = "\n".join(card(i) for i in ids)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">{len(ids)} picks</div>\n'
            f'  <h2 class="products-hdr" id="{k}">{cap}</h2>\n  <p class="cat-kicker"><strong>{tag}</strong>{intro}</p>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    ids = [i for g in BRANDS for i in g[8]]
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC, "url": URL, "image": og,
         "datePublished": "2026-11-30", "dateModified": "2026-11-30",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington", "url": "https://thegrassyissue.com/about"},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": TITLE, "itemListElement": [
            {"@type": "ListItem", "position": n, "name": H.unescape(re.sub(r"<[^>]+>", "", f"{P[i][0]} {P[i][1]}")), "url": P[i][3]} for n, i in enumerate(ids, 1)]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Drops & Brands", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": "Brought Back", "item": URL}]},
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


def section(key, name, born, back, kicker, story, link, linklabel, ids):
    cards = "\n".join(card(i) for i in ids)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">{born} &rarr; {back}</div>\n'
            f'  <h2 class="products-hdr" id="{key}">{name} &mdash; {kicker}</h2>\n'
            f'  <div class="bb-story">{story}<p class="bb-more"><a href="{link}">Read the {linklabel} &rarr;</a></p></div>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n')


def band(items):
    figs = "".join(f'<figure><img src="{IMG}/{s}" alt="{a}" loading="lazy" /><figcaption class="ig-cap">{c}</figcaption></figure>' for s, a, c in items)
    return f'\n<section class="products" style="margin-top:8px;">\n  <div class="ig-grid" style="margin-top:18px">{figs}</div>\n</section>\n'


def main(apply_):
    ids = [i for g in BRANDS for i in g[8]]
    assert len(ids) == len(set(ids)) == NPICK, len(ids)
    for i in ids:
        assert i in P and i in FRAMES, i
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    head_rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", head_rest, flags=re.S)
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    rel = "".join(f'<li style="padding:10px 0;border-bottom:.5px solid rgba(20,20,20,.2)"><a href="{u}">{t}</a> &mdash; {d_}</li>' for u, t, d_ in RELATED)
    rows = "".join(f'<tr><td>{n}</td><td>{b_}</td><td>{k}</td><td>{bk}</td></tr>' for _, n, b_, bk, k, *_ in BRANDS)
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Drops &amp; Brands</a><span>/</span>
  Brought Back</div>

<header class="drop-header">
  <h1>{H1}</h1>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated November 30, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>Six brands &middot; 1927 to 1987</span><span class="dot"></span>
    <span>{NPICK} picks &middot; prices checked November 30, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Penfold's old Birmingham factory, two golfers carrying bags through dune grass, and a golfer carrying a MacKenzie bag" fetchpriority="high" /></div></div>

<section class="products" data-btk="take">
  <div class="writeup-body" style="max-width:760px;margin:0 auto">
    <div class="drop-tag grass">The TGI Take</div>
    <p>Old golf brands rarely die. They get sold, sold again and left in a drawer, and every so often someone who remembers them buys the name and starts over. Sometimes that someone has the archive. More often they have the name and very little else.</p>
    <p>These six came back, and each one came back differently: from an attic, from a dam that washed a warehouse away, from bags rebuilt by hand because nobody kept the patterns, and from a founder who walked back in the door after 27 years. Oldest first, with two or three things to buy from each.</p>
    <table class="fb-tbl" style="margin-top:26px">
      <thead><tr><th>Brand</th><th>Born</th><th>The comeback</th><th>Back in</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
</section>
"""
    S = {b_[0]: b_ for b_ in BRANDS}
    body += section(*S["penfold"])
    body += band([("band-penfold.jpg", "A vintage Penfold advertisement for the Penfold 75 golf ball", "Penfold, from the archive")])
    body += pq("People don&rsquo;t realize that we weren&rsquo;t revived&mdash;we just weren&rsquo;t really doing anything.", "Gavin Perrett, Penfold Golf")
    body += section(*S["forresters"]) + section(*S["jones"])
    body += pq("Just the name, that was all.", "Matt Lemman, on what came with Jones in 2011")
    body += section(*S["sounder"]) + section(*S["mackenzie"])
    body += band([("band-mk.jpg", "A MacKenzie craftsman cutting leather on a workbench", "MacKenzie, built by hand"),
                  ("band-jones.jpg", "A golfer with a Jones carry bag on the course", "Jones, still made in Portland")])
    body += pq("The MacKenzie mantra has always been simple, beautiful, useful.", "Todd Rohrer, who revived MacKenzie in 2006")
    body += section(*S["ashworth"])
    body += f"""
<section class="products" style="padding-top:44px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="last-word">What Comes Back</h2>
    <p>The comebacks that work keep the one thing people remembered and leave the rest alone: Jones kept the bag, MacKenzie kept the Walker, Penfold kept the playing-card suits, Ashworth kept the Golfman. Forrester&rsquo;s is the newest, and it is still finding out which of its old pieces people missed. If you know a golf brand that should come back next, or we got a detail wrong, <a href="/work-with-us">tell us</a>.</p>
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
