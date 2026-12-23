#!/usr/bin/env python3
"""build-btk-matize.py — Brand to Know: Matize, 23 December 2026. Cloned from build-btk-hatch-golf.py.
Lenny: "let's also do a brand to know - Matize", then "build it" after the 41-option sheet (picks are ours).
Facts and sources at the top of research/matize/content.py.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
exec(open(ROOT / 'research/matize/content.py', encoding='utf-8').read())
CSS = ('<style>/*TGI-MATIZE-BTK*/'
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
       '@media(min-width:1025px){.products-grid.products-grid[data-n="3"]{grid-template-columns:repeat(3,minmax(0,1fr));max-width:calc(75% - 5px);margin-left:auto;margin-right:auto}.products-grid.products-grid[data-n="6"]{grid-template-columns:repeat(3,minmax(0,1fr));max-width:calc(75% - 5px);margin-left:auto;margin-right:auto}.products-grid.products-grid[data-n="5"],.products-grid.products-grid[data-n="7"]{display:flex;flex-wrap:wrap;justify-content:center;gap:18px}.products-grid.products-grid[data-n="5"]>.product-card{flex:0 0 calc((100% - 36px)/3);min-width:0}.products-grid.products-grid[data-n="7"]>.product-card{flex:0 0 calc((100% - 54px)/4);min-width:0}}'
       '.so-tag{display:inline-block;font-family:var(--mono);font-size:9px;letter-spacing:.14em;text-transform:uppercase;background:#141414;color:#F4F1EA;padding:3px 7px;margin-bottom:6px}'
       '.ig-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0 0 34px}.ig-grid figure{margin:0}.ig-grid img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:#e8e5dc}.ig-cap{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink);opacity:.5;margin-top:8px;line-height:1.5}@media(max-width:720px){.ig-grid{grid-template-columns:repeat(2,1fr);gap:10px}}'
       '@media(min-width:1025px){.products-grid.products-grid.products-grid[data-big]{grid-template-columns:repeat(3,minmax(0,1fr));max-width:none;gap:24px}}'
       '@media(min-width:641px) and (max-width:1024px){.products-grid.products-grid[data-big]{grid-template-columns:repeat(3,minmax(0,1fr))}}'
       '[data-big] .product-name{font-size:19px}[data-big] .product-desc{font-size:15px}'
       '.gw-spread{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:48px;max-width:1040px;margin:30px auto 0;align-items:start}.gw-lede{font-size:18px;line-height:1.75;margin:0 0 26px}.gw-lede::first-letter{float:left;font-family:var(--serif);font-size:74px;line-height:.82;color:#2D4A2B;margin:6px 12px 0 0}.gw-aside{border-top:.5px solid var(--ink);border-bottom:.5px solid var(--ink);padding:16px 0;font-family:var(--serif);font-size:21px;line-height:1.4;color:#2D4A2B;margin:0 0 24px}.gw-body{font-size:16.5px;line-height:1.75;margin:0}.gw-aside span{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink);opacity:.55;margin-bottom:8px}.gw-tall{margin:0}.gw-tall img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}.gw-wide{position:relative;max-width:1100px;margin:52px auto 44px}.gw-wide img{width:100%;aspect-ratio:16/7;object-fit:cover;display:block}.gw-card{position:absolute;left:28px;bottom:-26px;max-width:340px;background:#F4F1EA;border:.5px solid var(--ink);padding:16px 18px;font-family:var(--serif);font-size:17px;line-height:1.45}.gw-card span{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#2D4A2B;margin-bottom:6px}.gw-two{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:48px;max-width:1040px;margin:58px auto 0;font-size:16.5px;line-height:1.75;align-items:start}.gw-two p{margin:0}.gw-fall{border:.5px solid var(--ink);padding:18px 20px}.gw-fall-h{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:#2D4A2B;margin-bottom:10px}.gw-fall ul{list-style:none;margin:0;padding:0}.gw-fall li{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:7px 0;border-top:.5px solid rgba(20,20,20,.15);font-size:15px;line-height:1.4}.gw-fall li span{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#2D4A2B;padding-top:2px}@media(max-width:820px){.gw-spread{grid-template-columns:1fr;gap:28px}.gw-tall{max-width:440px;margin:0 auto}.gw-wide img{aspect-ratio:4/3}.gw-card{position:static;max-width:none;border-top:none}.gw-two{grid-template-columns:1fr;gap:24px;margin-top:30px}}'
       '/*bigger boxes: 3 across, larger type, lifestyle frame first*/.products-grid.products-grid.products-grid[data-n]{display:flex!important;flex-wrap:wrap;justify-content:center;gap:34px 26px;max-width:1180px;margin-left:auto;margin-right:auto}.products-grid.products-grid.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 52px)/3)!important;min-width:0;background:#F1ECE1;border:.5px solid rgba(20,20,20,.14);transition:transform .25s,box-shadow .25s}.products-grid[data-n]>.product-card:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(20,20,20,.10)}.products-grid[data-n] .product-body{padding:18px 20px 22px}.products-grid[data-n] .product-brand{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:#2D4A2B}.products-grid[data-n] .product-name{font-family:var(--serif);font-size:21px;line-height:1.25;margin:6px 0 10px}.products-grid[data-n] .product-desc{font-size:15px;line-height:1.6;text-rendering:geometricPrecision}.products-grid[data-n] .product-link{display:inline-block;margin-top:14px;font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;border:1px solid #2D4A2B;color:#2D4A2B;padding:9px 14px}.products-grid[data-n] .product-link:hover{background:#2D4A2B;color:#F4F1EA}@media(max-width:1024px){.products-grid.products-grid.products-grid[data-n]>.product-card{flex-basis:calc((100% - 26px)/2)!important}}@media(max-width:640px){.products-grid.products-grid.products-grid[data-n]{max-width:460px}.products-grid.products-grid.products-grid[data-n]>.product-card{flex-basis:100%!important}}'
       '</style>\n')


def card(k):
    brand, name, price, url, copy = P[k]
    fr = FRAMES[k]
    label = H.escape(H.unescape(re.sub(r"<[^>]+>", "", f"{brand} {name}")).replace('"', ""), quote=True)
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{label}{f" &middot; view {j+1} of {len(fr)}" if len(fr) > 1 else ""}" loading="lazy" /></div>' for j, f in enumerate(fr))
    nav = ""
    if len(fr) > 1:
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
        nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>')
    so = "sold out" in price
    tag = '<div class="so-tag">Sold out</div>' if so else ""
    return (f'<div class="product-card{" so" if so else ""}" id="p-{k.lower()}" data-frames="{len(fr)}"><div class="product-gallery"><div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body">{tag}<div class="product-brand">{brand}</div><div class="product-name">{name} &middot; {price}</div>'
            f'<div class="product-desc">{copy}</div><a href="{url}" target="_blank" rel="noopener" class="product-link">{"See it" if so else "Shop"} &#8599;</a></div></div>')


def band(k):
    figs = "".join(f'<figure><img src="{IMG}/{s}.jpg" alt="{a}" loading="lazy" /><figcaption class="ig-cap">{c}</figcaption></figure>' for s, a, c in BANDS[k][1])
    two = ";grid-template-columns:repeat(2,1fr);max-width:820px;margin-left:auto;margin-right:auto" if len(BANDS[k][1]) == 2 else ""
    return f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">{BANDS[k][0]}</div>\n  <div class="ig-grid" style="margin-top:18px{two}">{figs}</div>\n</section>\n'


def crew():
    cards = "".join(
        f'<figure style="margin:0"><img src="{IMG}/{f}.jpg" alt="{a}" loading="lazy" style="width:100%;aspect-ratio:4/5;object-fit:cover;display:block" />'
        f'<figcaption style="padding-top:12px"><div style="font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;opacity:.55">{kind}</div>'
        f'<div style="font-family:var(--serif);font-size:22px;margin:4px 0 6px;color:#2D4A2B">{name}</div>'
        f'<p style="font-size:14.5px;line-height:1.55;margin:0">{txt}</p></figcaption></figure>'
        for f, a, kind, name, txt in CREW)
    return (f'\n<section class="products" style="margin-top:8px;padding-top:40px">\n  <h2 class="products-hdr" id="meet-the-crew">Meet the Crew</h2>\n'
            f'  <p class="cat-kicker"><strong>The Hatch Lore</strong>{CREW_INTRO}</p>\n'
            f'  <div class="ig-grid crew-grid" style="gap:28px 18px;margin-top:18px">{cards}</div>\n</section>\n')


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
    ids = [i for g in GROUPS for i in g[4]]
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC, "url": URL, "image": og,
         "datePublished": "2026-12-23", "dateModified": "2026-12-23",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington", "url": "https://thegrassyissue.com/about"},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": TITLE, "itemListElement": [
            {"@type": "ListItem", "position": n, "name": H.unescape(re.sub(r"<[^>]+>", "", f"{P[i][0]} {P[i][1]}")), "url": P[i][3]} for n, i in enumerate(ids, 1)]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Drops & Brands", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": "Brand to Know: Matize", "item": URL}]},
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
  Matize</div>

<header class="drop-header">
  <h1>{H1}</h1>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated December 23, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>Northern Portugal, made in Portugal</span><span class="dot"></span>
    <span>{NPICK} picks &middot; prices checked December 23, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Two men in Matize clothes standing on a golf course in Tróia, Portugal, with pine trees behind them and their reflection in a pond" fetchpriority="high" /></div></div>
"""
    body += TAKE + NUMBERS + STORY + band("craft")
    FW, PN, CO, CL = GROUPS
    body += group(*PN) + band("peninsula")
    body += pq("For us, Made in Portugal is not just something we put on a label.", "Matize, The Portuguese Standard")
    body += group(*FW) + band("fall")
    body += group(*CO)
    body += pq("The name is a combination of our own: MArcos, TIago, and ZE (Jos&eacute;&rsquo;s nickname).", "The founders, on the name")
    body += group(*CL)
    rel = "".join(f'<li style="padding:10px 0;border-bottom:.5px solid rgba(20,20,20,.2)"><a href="{u}">{t}</a> &mdash; {d_}</li>' for u, t, d_ in RELATED)
    body += f"""
<section class="products" style="padding-top:44px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="last-word">For the Course and Everything After</h2>
    <p>That line is on Matize&rsquo;s About page, and it fits. These are golf clothes you would wear to a long lunch on the coast, made close to home by people who grew up in the game. Start with an Alba knit polo or the Two Tone jacket, add a Mogshade headcover, and watch for the next drop. Prices are in euros; the shop ships worldwide.</p>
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
    if len(re.findall(r'class="product-card[ "]', fin)) != NPICK: bad.append("card count")
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote drops/{SLUG}.html · {NPICK} picks")


if __name__ == "__main__":
    main("--apply" in sys.argv)
