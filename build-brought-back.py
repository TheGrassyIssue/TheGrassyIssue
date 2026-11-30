#!/usr/bin/env python3
"""build-brought-back.py — Brought Back: six revived golf brands. 30 November 2026 (v2).
Lenny: "let's revisit 3 as an updated post" -> "Brought back", "2-3 picks per brand".
v2 (Lenny, 30 Nov): "formatting is terrible. needs to be tighter and formatted similar to the Mind, Body, Spirit post"
-> editorial layout cloned from build-mind-body-spirit.py: single hero, intro with epigraph, numbered TOC strip,
one spread per brand (numbered header, wide lead image, story + facts panel with the picks, three-image mosaic), at-a-glance table.
Facts: TGI's own brand posts (Penfold, Forrester's, Jones, Sounder, Ashworth) + mackenziegolfbags.com story page.
Prices checked Nov 30, 2026 (Jones: last check Aug 14, its site blocks our checker). v1 kept in research/brought-back/.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
exec(open(ROOT / "research/brought-back/content.py", encoding="utf-8").read())
exec(open(ROOT / "research/brought-back/css.py", encoding="utf-8").read())
OUT = ROOT / f"drops/{SLUG}.html"
BC = "Brought Back"

# per brand: place line, lead alt, lead caption, facts, mosaic [(img, alt, caption, link or None)]
L = lambda k, n: f"life-{k}-{n}.jpg"
X = {
 "penfold": ("Birmingham, England &rarr; Pennsylvania", "A golfer in Penfold walking toward the hills with a Sunday bag", "Penfold &times; Sweetens Cove. Photo: Penfold Golf",
   {"Founded": "1927, by A. E. Penfold, in Birmingham", "Went quiet": "After being sold, and sold again", "Came back": "January 2020, from an attic in Pennsylvania", "Brought back by": "Gavin Perrett, a licensee"},
   [(L("penfold", 2), "A golfer in a Penfold polo walking a fairway with a Sunday bag", "On course, Stoke Park"),
    (L("penfold", 6), "Golfers sitting in a shelter beside the course", "Between rounds"),
    (L("penfold", 4), "A golfer lacing his shoes in a wood-paneled locker room beside a Penfold bag", "The locker room")],
   [(L("penfold", 5), "A Penfold striped rugby hung over a wooden gate at sunset", "The rugby"),
    (L("penfold", 7), "The tan waxed canvas of a Penfold Sunday bag up close", "Millerain waxed canvas"),
    ("band-penfold.jpg", "A vintage Penfold advertisement for the Penfold 75 ball", "From the archive")]),
 "forresters": ("Portland, Oregon", "Two golfers carrying bags through tall dune grass, one in a mustard Forrester's vest", "Forrester&rsquo;s Fall/Winter 2026. Photo: Forrester&rsquo;s",
   {"Founded": "1951, by Fiske Forrester", "Went quiet": "After a 2002 merger into Jones Golf", "Came back": "2025", "Brought back by": "Matt Lemman, who had revived Jones"},
   [(L("forresters", 1), "A man in a blue Forrester's quarter-zip holding a carry bag in dune grass", "Range Quarter Zip"),
    (L("forresters", 2), "A man in a mustard Forrester's windblocker vest walking on a boardwalk", "Windblocker Vest"),
    (L("forresters", 3), "A man in a brown Forrester's pile fleece vest walking away through dune grass", "Fleece Vest")],
   [(L("forresters", 4), "A man in a loden Forrester's rain suit with a carry bag on wooden steps", "The Weather Proof suit"),
    (L("forresters", 5), "A man in a Forrester's script F snapback", "Monotype F Snapback"),
    (L("forresters", 6), "A man in a black Forrester's merino hoodie in dune grass", "Range Sweater Hoodie")]),
 "jones": ("Portland, Oregon", "A golfer carrying an Original Jones bag up a fairway", "The Original, carried. Photo: Jones Sports Co.",
   {"Founded": "1971, by George Jones, a Portland taxi driver", "Went quiet": "Sold in 1990; effectively gone by the early 2000s", "Came back": "2011", "Brought back by": "The Lemman family and Chris Carnahan"},
   [(L("jones", 1), "A Jones Texas Trouper bag in front of a locker room bench", "The Trouper, in the locker room"),
    (L("jones", 2), "A man in a gray sweater beside a black Jones bag in a barn doorway", "At the barn"),
    (L("jones", 3), "An Original Jones bag lying in the fairway of a links course", "The Original on the links")],
   [(L("jones", 4), "A golfer walking a fairway with a white Original Jones bag on his shoulder", "The Original, collegiate edition"),
    (L("jones", 5), "A man in a denim jacket beside a Jones Rover against a stone wall", "The Rover"),
    (L("jones", 6), "A golfer leaning on a Jones Rover stand bag on the course", "Rover, at rest")]),
 "sounder": ("Ivoryton, Connecticut &rarr; London", "Golfers walking up a links fairway in Sounder clothes", "Sounder on the links. Photo: Sounder",
   {"Founded": "The 1970s, as Pratt-Read&rsquo;s club brand", "Went quiet": "1982, when a dam burst and flooded the warehouse", "Came back": "March 2021, as clothing", "Brought back by": "Cathal McAteer and James Day"},
   [(L("sounder", 1), "A golfer in a striped Sounder polo carrying a bag past a red flag", "Carrying in Spain"),
    (L("sounder", 2), "A golfer in a Sounder stripe sweater mid-swing on a links course", "Mid-swing"),
    (L("sounder", 3), "A golfer in a Sounder polo walking off a green with a club", "Trevose")],
   [(L("sounder", 4), "A golfer bent over a putt at sunset under trees", "Late light"),
    (L("sounder", 5), "Golfers with bags on a links course at sunset", "First tee, last light"),
    (L("sounder", 6), "A golfer in a red Sounder Pac Mach jacket on a beach with a club", "Pac Mach jacket")]),
 "mackenzie": ("St Andrews &rarr; Oregon", "A golfer carrying a MacKenzie carry bag across a course", "The Walker in use. Photo: MacKenzie Golf Bags",
   {"Founded": "1985, after a round with caddie Rick MacKenzie", "Came back": "2006", "Brought back by": "Todd Rohrer", "Made": "By hand in Oregon; about ten weeks to order"},
   [(L("mackenzie", 1), "A golfer carrying a MacKenzie bag on his shoulder on a hill", "Out on the hill"),
    (L("mackenzie", 2), "A MacKenzie carry bag standing in the dunes", "In the dunes"),
    (L("mackenzie", 3), "A MacKenzie bag standing on a links course above the sea", "On the links")],
   [(L("mackenzie", 4), "A MacKenzie carry bag leaning on an old car with the door open", "Fyfe &times; MacKenzie"),
    (L("mackenzie", 5), "MacKenzie carry bags leaning on a vintage car", "Fyfe &times; MacKenzie"),
    (L("mackenzie", 6), "A navy MacKenzie carry bag lying on a putting green", "Quiet Golf &times; Sugarloaf &times; MacKenzie")]),
 "ashworth": ("California", "A golfer carrying his bag under a big oak on a hillside course", "Ashworth, 2026. Photo: Ashworth",
   {"Founded": "1987, by John Ashworth", "Drifted": "Ashworth left in 1997; sold in 2008 and again after", "Came back": "US relaunch, 2023", "Brought back by": "Eddie Fadel, then John Ashworth himself (December 2024)"},
   [(L("ashworth", 1), "A golfer in a cream Ashworth sweater mid-swing in low sun", "The swing"),
    (L("ashworth", 2), "A golfer in an Ashworth polo walking under palm trees", "Under the palms"),
    (L("ashworth", 3), "A golfer in Ashworth walking a wide fairway toward the dunes", "The walk")],
   [(L("ashworth", 4), "A smiling golfer in an Ashworth sweater vest over a striped polo", "Sweater vest, striped polo"),
    (L("ashworth", 5), "A golfer in a striped Ashworth polo carrying his bag", "Carrying"),
    (L("ashworth", 6), "A golfer in a pale yellow Ashworth polo", "The polo")]),
}
FOCAL = {"life-mackenzie-2.jpg": "50% 68%", "life-mackenzie-3.jpg": "50% 88%", "life-penfold-6.jpg": "50% 85%", "life-jones-3.jpg": "30% 95%"}  # default 50% 20% keeps heads in frame; override per image after checking renders
PQ = {
 "penfold": ("People don&rsquo;t realize that we weren&rsquo;t revived&mdash;we just weren&rsquo;t really doing anything.", "Gavin Perrett, Penfold Golf"),
 "jones": ("Just the name, that was all.", "Matt Lemman, on what came with Jones in 2011"),
 "mackenzie": ("The MacKenzie mantra has always been simple, beautiful, useful.", "Todd Rohrer, who revived MacKenzie in 2006"),
}

INTRO = """
<section class="bb-intro">
  <div class="bb-epi">Old golf brands rarely die. They wait for someone who remembers them.<span>Six comebacks, oldest first</span></div>
  <div class="bb-lede">
    <p>Old golf brands get sold, sold again and left in a drawer, and every so often someone who remembers them buys the name and starts over. Sometimes that person gets the archive. More often they get the name and very little else.</p>
    <p>These six came back, and each one came back differently: from an attic, from a dam that washed a warehouse away, from bags rebuilt by hand because nobody kept the patterns, and from a founder who walked back in the door 27 years after he left. Each spread has the story, the facts and the two or three things we would buy from each brand today.</p>
  </div>
</section>
"""


def brand_html(b, n, flip):
    key, name, born, back, kicker, story, link, linklabel, ids = b
    place, lalt, lcap, facts, mos, rowimgs = X[key]
    fx = "".join(f'<div class="k">{H.escape(k)}</div><div class="v">{v}</div>' for k, v in facts.items())
    picks = "".join(f'<div class="pk"><a href="{P[i][3]}" target="_blank" rel="noopener">{P[i][1]}</a><b>{P[i][2]}</b></div>' for i in ids)
    fx += f'<div class="k">Buy now</div>{picks}<a class="go" href="{link}">Read the {linklabel} &rarr;</a>'
    def fig(img, alt, cap):
        pos = FOCAL.get(img, "50% 20%")
        return f'<figure><img src="{IMG}/{img}" alt="{H.escape(H.unescape(alt), quote=True)}" loading="lazy" style="object-position:{pos}" /><figcaption>{cap}</figcaption></figure>'
    figs = "".join(fig(*m) for m in mos)
    row = "".join(fig(*m) for m in rowimgs)
    q = ""
    if key in PQ:
        qq, who = PQ[key]
        q = (f'\n<div class="pull-quote" style="margin:56px auto 0"><div class="pull-quote-inner">&ldquo;{qq}&rdquo;'
             f'<span class="pull-quote-attr">&mdash; {who}</span></div></div>\n')
    return (f'\n<article class="bb-c" id="{key}">\n  <div class="bb-c-hd"><div class="num">{n:02d}</div><div><h3>{name} &mdash; {kicker}</h3>'
            f'<div class="where">{place} &middot; {born} &rarr; {back}</div></div></div>\n'
            f'  <figure class="bb-lead"><img src="{IMG}/lead-{key}.jpg" alt="{H.escape(lalt, quote=True)}" loading="lazy" /><figcaption>{lcap}</figcaption></figure>\n'
            f'  <div class="bb-body"><div class="bb-text">{story}</div><aside class="bb-facts">{fx}</aside></div>\n'
            f'  <div class="bb-mos{" flip" if flip else ""}">{figs}</div>\n  <div class="bb-row">{row}</div>\n</article>\n{q}')


def toc_html():
    lis = "".join(f'<div><span>{i:02d}</span><a href="#{b[0]}">{b[1]}</a><p>{b[2]} &rarr; {b[3]}</p></div>' for i, b in enumerate(BRANDS, 1))
    return f'\n<nav class="bb-strip" aria-label="The six brands">{lis}</nav>\n'


def table_html():
    rows = "".join(f'<tr><td><a href="#{b[0]}" style="border-bottom:none">{b[1]}</a></td><td>{b[2]}</td><td>{b[3]}</td><td>{X[b[0]][3].get("Brought back by", "")}</td><td>{b[4]}</td></tr>' for b in BRANDS)
    return (f'\n<section class="bb-table"><h2 class="bb-h2" id="at-a-glance">All Six at a Glance</h2><table><thead><tr>'
            f'<th>Brand</th><th>Born</th><th>Back</th><th>Brought back by</th><th>The comeback</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="bb-cap" style="margin-top:12px">Prices checked November 30, 2026, except Jones, last checked in August.</p></section>\n')


STRIP_CSS = """<style>/*TGI-BB-STRIP*/
.bb-strip{max-width:1200px;margin:40px auto 0;padding:0 32px;display:grid;grid-template-columns:repeat(6,1fr);border-top:.5px solid var(--ink);border-bottom:.5px solid var(--ink)}
.bb-strip>div{padding:18px 16px;border-right:.5px solid rgba(20,20,20,.2)}.bb-strip>div:last-child{border-right:none}
.bb-strip span{font-family:var(--mono);font-size:10px;opacity:.5;display:block;margin-bottom:6px}
.bb-strip a{font-family:var(--serif);font-size:20px;border-bottom:none;color:var(--grass)}
.bb-strip p{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;opacity:.55;margin-top:6px}
.bb-intro{max-width:1100px}
.bb-row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:12px}.bb-row figure{margin:0;position:relative;overflow:hidden;aspect-ratio:4/5}.bb-row img{width:100%;height:100%;object-fit:cover;display:block}.bb-row figcaption{position:absolute;left:0;bottom:0;right:0;padding:24px 14px 10px;font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#F4F1EA;background:linear-gradient(transparent,rgba(0,0,0,.55))}
@media(max-width:900px){.bb-strip{grid-template-columns:repeat(3,1fr)}.bb-strip>div:nth-child(3){border-right:none}.bb-strip>div:nth-child(-n+3){border-bottom:.5px solid rgba(20,20,20,.2)}}
@media(max-width:600px){.bb-row{grid-template-columns:1fr 1fr}.bb-row figure:nth-child(3){display:none}.bb-table th:nth-child(5),.bb-table td:nth-child(5){display:none}.bb-strip{padding-left:18px;padding-right:18px;grid-template-columns:repeat(2,1fr)}.bb-strip>div{border-right:none!important;border-bottom:.5px solid rgba(20,20,20,.2)}}
</style>
"""


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    ids = [i for b in BRANDS for i in b[8]]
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
<link rel="canonical" href="{URL}" />
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""


def main(apply_):
    ids = [i for b in BRANDS for i in b[8]]
    assert len(ids) == len(set(ids)) == NPICK
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    head_rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", head_rest, flags=re.S)
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    rel = "".join(f'<li style="padding:10px 0;border-bottom:.5px solid rgba(20,20,20,.2)"><a href="{u}">{t}</a> &mdash; {d_}</li>' for u, t, d_ in RELATED)
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Drops &amp; Brands</a><span>/</span>
  {BC}</div>

<header class="drop-header">
  <h1>{H1}</h1>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated November 30, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>The Edit</span><span class="dot"></span>
    <span>Six brands &middot; {NPICK} picks &middot; prices checked November 30, 2026</span>
  </div>
</header>

<div class="bb-hero"><img src="{IMG}/hero.jpg" alt="Two golfers carrying Penfold Sunday bags down a fairway lined with pines" fetchpriority="high" />
<div class="bb-cap">Penfold Sunday bags at Pinehurst. Photo: Penfold Golf</div></div>
"""
    body += INTRO + toc_html()
    for n, b in enumerate(BRANDS, 1):
        body += brand_html(b, n, n % 2 == 0)
    body += table_html()
    body += f"""
<section class="products" style="padding-top:44px;border-top:none">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">The Last Word</div>
    <h2 class="products-hdr" id="last-word">What Comes Back</h2>
    <p>The comebacks that work keep the one thing people remembered and leave the rest alone: Jones kept the bag, MacKenzie kept the Walker, Penfold kept the playing-card suits, Ashworth kept the Golfman. Forrester&rsquo;s is the newest, and it is still finding out which of its old pieces people missed. If you know a golf brand that should come back next, or we got a detail wrong, <a href="/work-with-us">tell us</a>.</p>
    <div class="drop-tag grass" style="margin-top:34px">More Like This</div>
    <ul style="list-style:none;padding:0;margin:10px 0 0;font-size:17px">{rel}</ul>
  </div>
</section>
"""
    out = head_top() + head_rest.replace("</head>", CSS + STRIP_CSS + "</head>", 1) + body + tail
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", above)
    bad = []
    if fin.count('class="bb-c"') != 6: bad.append("brand count")
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("banned word " + w)
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)} · {NPICK} picks")


if __name__ == "__main__":
    main("--apply" in sys.argv)
