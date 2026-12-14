#!/usr/bin/env python3
"""build-good-shot-essay.py — Field Note: The Good Shot Is In There. 13 December 2026.
Restart of the frustration post (Lenny, Dec 13: 'I don't really like any of this, let's start over').
He chose: a short personal essay. Last version missed on: didn't sound like him, title/angle (break-80 framing), too long.
Text is built almost entirely from his own Dec 4 answers (research/break-80-note/answers.md), in his wording; no research,
no numbered plan, no product picks. Photos: Lenny only, frames from his own DJI videos (images/break-80-note/).
Writes to held-break-80-note/ until he approves; it is not wired to the homepage, sitemap or search.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
SLUG = "the-good-shot-is-in-there"
OUT = ROOT / ("drops" if "--live" in sys.argv else "held-break-80-note") / f"{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/break-80-note"

TITLE = "The Good Shot Is In There: A Field Note on Golf Frustration"
DESC = ("A short field note on the frustrating part of getting better at golf: knowing the good shot is in you, "
        "the backyard reps, and why a bad round never ruins my day.")
H1 = "The Good Shot Is In There"

ESSAY_A = [
 "My game is objectively in a better spot than it was a year ago. I&rsquo;m driving the ball longer. My irons are more consistent. I know where I&rsquo;m at a little bit more. But in doing that, I&rsquo;ve found more gaps. More places to improve, more things I want to work on.",
 "That&rsquo;s the frustrating part. I know I have a good shot in me. I&rsquo;m fully committed, and then a minor tweak in my body, or the way I stand over the ball, throws everything into a little bit of a funk. It throws off a great approach. It ruins a fantastic drive. It pulls a putt a few feet left or right.",
 "I&rsquo;ve never had a round where it all clicked. I&rsquo;m always facing down a double-bogey putt, or chipping out of the rough, or looking for a ball in the woods. But I&rsquo;ve had holes where I&rsquo;m really playing the game. I&rsquo;m committed, I&rsquo;m focused, and I string a couple of excellent shots together. Right now, for my game, I&rsquo;ll take it.",
]
ESSAY_B = [
 "So I practice. Landon Ashworth has been making <a href=\"https://www.youtube.com/@LandonAshworthDirects\" target=\"_blank\" rel=\"noopener\">videos about getting back to scratch</a>, and the thing that stuck with me was making your body surrender to relentless practice. I&rsquo;ve got some foot spray and a chipping mat in the backyard, and I hit the ball at about 5% power, over and over and over again. Contact. Turning my hands over. The middle of the face. Feeling my body, feeling my hands. One thing will break, either me or my golf swing. I&rsquo;m not going to quit before the miracle happens.",
 "I do have a number. I want to break 80 with one ball kept in play for all 18 holes. I shoot pretty consistently in the low 80s. I shot 78 at Lions once, but I lost a ball and maybe got a generous stroke or two, so I don&rsquo;t count it. There&rsquo;s a little Daruma doll on my windowsill with &ldquo;break 80&rdquo; written underneath and one eye colored in. I look at it every day.",
]
ESSAY_C = [
 "And when it goes badly? Nothing. You dust yourself off. Who cares? It&rsquo;s golf. This is a game to be enjoyed and cherished and loved. I get in the car, turn on music, call my wife to tell her I&rsquo;m on my way home, and have a great dinner. I love getting the exercise. It&rsquo;s fun to have a goal.",
 "The second I break 80 with that one ball, I&rsquo;ll want to do it again, then shoot 75. The goalposts are always going to move. Right now I have my eye on one very specific thing, and it keeps me coming back.",
]

CSS = ('<style>/*TGI-GOODSHOT*/section.products.b80[data-btk] .writeup-body{text-align:left!important;max-width:680px;margin:0 auto}'
       'section.products.b80[data-btk] .writeup-body p{font-family:var(--serif);font-size:20px;line-height:1.65;margin:0 0 20px}'
       '.b80-photo{margin:34px 0}.b80-photo img{width:100%;display:block}.b80-photo figcaption{margin-top:10px;text-align:left}</style>\n')


def pq(q, who):
    return (f'\n<div class="pull-quote" style="margin:56px auto 24px">\n  <div class="pull-quote-inner">'
            f'&ldquo;{q}&rdquo;<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def prose(paras, tag=None, h2=None, anchor=None):
    hd = (f'    <div class="drop-tag grass">{tag}</div>\n' if tag else "") + (f'    <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n' if h2 else "")
    ps = "\n".join(p if p.startswith("<") else f"    <p>{p}</p>" for p in paras)
    return f'\n<section class="products b80" data-btk="coda" style="margin-top:8px;">\n  <div class="writeup-body">\n{hd}{ps}\n  </div>\n</section>\n'


def photo(f, alt, cap):
    return f'    <figure class="b80-photo"><img src="{IMG}/{f}" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>'


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-12-13", "dateModified": "2026-12-13",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington",
                    "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Field Notes", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": "The Good Shot Is In There", "item": URL}]},
    ]
    t, d = H.escape(H.unescape(TITLE), quote=True), H.escape(DESC, quote=True)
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
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    head_rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", head_rest, flags=re.S)
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Field Notes</a><span>/</span>
  The Good Shot Is In There</div>

<header class="drop-header">
  <h1>{H1}</h1>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; December 13, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>A field note</span><span class="dot"></span>
    <span>On the frustrating part of getting better</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Lenny chipping on his backyard mat, and holding up a ball marker" fetchpriority="high" /></div></div>
"""
    body += prose(ESSAY_A + [photo("wedge.jpg", "Lenny holding up a wedge with a worn, ball-marked face", "Backyard, Austin")])
    body += pq("I&rsquo;m not going to quit before the miracle happens.", "Lenny Harrington")
    body += prose(ESSAY_B + [photo("chip.jpg", "Lenny chipping on the backyard mat", "About 5% power, over and over")])
    body += prose(ESSAY_C + [photo("marker.jpg", "Lenny in a camo cap holding up a ball marker in his backyard", "Who cares? It&rsquo;s golf.")])
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", above)
    bad = []
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("word " + w)
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)} ({len(txt.split())} words)")


if __name__ == "__main__":
    main("--apply" in sys.argv)
