#!/usr/bin/env python3
"""build-guest-guide-hinotori.py — Guest Field Guide No. 03: Minnesota, according to Hinotori. 13 December 2026.
SOURCE: Wyatt Wentland's intake answers (research/guest-minnesota-hinotori/answers.md, Dec 9 + Dec 13 emails). His words
are kept word for word, trimmed. Edits: "honestly" cut twice (house banned word); revenue figures and the
"what changed this year" answer left out (Lenny, 13 Dec: the guide is about the guide, not the business).
Facts checked 13 Dec 2026 (research/guest-minnesota-hinotori/facts.md). Photos: Wyatt's attachments and Drive, plus stills
from Hinotori's first big production (course not named, so never captioned as one of his courses). Products:
hinotorigolf.com, USD, 13 Dec 2026.
DRAFT FOR WYATT'S APPROVAL: writes to held-guest-hinotori/ by default; --live writes drops/. Not wired anywhere.
Reuses the CSS and helpers of build-guest-guide-sounder.py / build-guest-guide-sloat.py. No FAQ.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
_src = (ROOT / "build-guest-guide-sounder.py").read_text(encoding="utf-8")
exec(_src.split("# ---------- WHERE WE PLAY ----------")[0].split('"""', 2)[2])

SLUG = "guest-field-guide-minnesota-hinotori"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/guest-minnesota-hinotori"
TITLE = "Minnesota, According to Hinotori: Five Rounds and a Brisket"
DESC = ("Guest Field Guide No. 03. Wyatt Wentland of Hinotori on Minnesota golf: Albion Ridges, Wild Marsh, Fox Hollow, "
        "two trips up north, Big Bore brisket and an interview.")
H1 = "Minnesota, According to Hinotori"
FR = json.loads((ROOT / "research/guest-minnesota-hinotori/frames.json").read_text(encoding="utf-8"))
PROD = "From Hinotori&rsquo;s first big shoot"
WW = "Wyatt Wentland"
CSS = CSS.replace("</style>", '.gg-course.nophoto{grid-template-columns:70px minmax(0,1fr)!important}.gg-course.nophoto>div:nth-child(2){max-width:760px}'
                  '.gg-hit .v{color:#2D4A2B!important;font-size:23px!important;line-height:1.35!important}.gg-ivg{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:48px;max-width:1100px;margin:0 auto 10px;align-items:start}.gg-ivg .gg-q,.gg-ivg .gg-a{max-width:none!important;margin-left:0!important;margin-right:0!important}.gg-ivg .gg-q:first-child{margin-top:6px!important}.gg-ivside{display:flex;flex-direction:column;gap:22px;padding-top:8px}.gg-ivside figure{margin:0}.gg-ivside img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}.gg-ivside figcaption{font-family:var(--mono);font-size:9.5px;letter-spacing:.08em;text-transform:uppercase;opacity:.55;margin-top:7px}.gg-iv>h3{max-width:1100px!important}@media(max-width:860px){.gg-ivg{grid-template-columns:1fr;gap:18px}.gg-ivside{display:grid;grid-template-columns:1fr 1fr;gap:12px}}'
                  '@media(min-width:821px){.gg-course{grid-template-columns:minmax(0,1fr) minmax(0,600px)!important;gap:26px!important;padding:22px 0!important;align-items:center!important}}.gg-head{display:flex;align-items:baseline;gap:14px}.gg-head .gg-num{font-size:40px!important}.gg-course h3{margin-bottom:2px!important}.gg-course p{margin:0 0 10px!important}.gg-course .gg-photos img{aspect-ratio:4/5!important}.gg-course .gg-photos figure:only-child img{aspect-ratio:2/1!important}'
                  '.gg-rest.noimg{grid-template-columns:1fr!important}.gg-rest.noimg .gg-rt{max-width:820px}.gg-say{font-family:var(--serif);font-size:clamp(21px,2vw,25px);line-height:1.5;color:#2D4A2B;max-width:820px;margin:6px auto 4px;text-align:left}</style>')


def course(n, name, where, rows, facts, ps=()):
    body = "".join(f'<p><span class="gg-lbl">{k}</span>{v}</p>' for k, v in rows)
    return (f'<div class="gg-course{"" if ps else " nophoto"}"><div><div class="gg-head"><span class="gg-num">{n}</span><h3>{name}</h3></div><div class="gg-where">{where}</div>'
            f'{body}<div class="gg-facts">{facts}</div></div>{photos(list(ps))}</div>')


# ---------- WHERE I PLAY ----------
COURSES = [
 ("01", "Albion Ridges Golf Course", "Annandale &middot; public &middot; 27 holes",
  [("The course", "Todd Severud laid out Albion Ridges in 1991 as three nines, Granite, Rock and Boulder, so you can mix any two into your 18. It sits in open farm country with ponds and native grass between the holes, and one Golf Advisor reviewer called the greens the best in the state. There&rsquo;s a range, a putting green and a chipping green for warming up."),
   ("Wyatt&rsquo;s take", "&ldquo;My father-in-law and I play here almost every week. It&rsquo;s close to home, affordable and just a great place to get out and enjoy a round together.&rdquo;"),
   ("One tip", "&ldquo;You don&rsquo;t always need a fancy course to have a great day of golf.&rdquo;")],
  "7771 20th St NW, Annandale.",
  [("c-albion-a.jpg", "Albion Ridges from the air in early morning light, a green with two bunkers and ponds beyond", "Albion Ridges &middot; Albion Ridges Golf Club"),
   ("c-albion-b.jpg", "Fog rolling over Albion Ridges at sunrise, seen from the air", "Sunrise fog &middot; Albion Ridges Golf Club")]),
 ("02", "Wild Marsh Golf Club", "Buffalo &middot; public &middot; 18 holes",
  [("The course", "A city-run course designed by the Australian tour pro Graham Marsh. Several holes run along Mink Lake and Buffalo Lake, the fairways and greens are bentgrass, and the Tavern looks out over Mink Lake. Par 71, about 6,500 yards from the back. The Midwest Golf Course Owners Association named it its 2025 Golf Course of the Year."),
   ("Wyatt&rsquo;s take", "&ldquo;I played Wednesday night league there, and it&rsquo;s a beautiful course. You get a little bit of everything: wooded holes, marshes and a stretch along Mink Lake.&rdquo;"),
   ("One tip", "&ldquo;If you can get out in the evening, that&rsquo;s when I&rsquo;d go.&rdquo;")],
  "1710 Montrose Blvd S, Buffalo.",
  [("c-wild-a.jpg", "A green with a three-lobed bunker at Wild Marsh at sunset, a lake and fall trees beyond", "Wild Marsh &middot; Wild Marsh Golf Club"),
   ("c-wild-b.jpg", "Wild Marsh holes running along a reedy lake shore, seen from the air", "Along the lake &middot; Wild Marsh Golf Club")]),
 ("03", "Fox Hollow Golf Club", "St. Michael &middot; public &middot; 18 holes on the Crow River",
  [("The course", "Joel Goldstrand built Fox Hollow in 1989 on 150 acres along the Crow River, between Rogers and St. Michael. It hosted the 2008 U.S. Amateur Public Links, the back nine has been redesigned since, and the club calls its last four holes some of the best finishing holes in the metro. No. 3 crosses the river to an island green, about 155 to 170 yards depending on the tee, with a drop zone on the island."),
   ("Wyatt&rsquo;s take", "&ldquo;It&rsquo;s about 10 minutes from my house and easily one of the prettiest courses in Minnesota in my book. It runs along the Crow River.&rdquo;"),
   ("The hole he loves", "&ldquo;The third is a short par 3 with an island green. It looks simple until you&rsquo;re standing on the tee.&rdquo;")],
  "4780 Palmgren Ln NE, St. Michael.",
  [("c-fox-a.jpg", "Striped fairways and a pond at Fox Hollow, seen from the air", "Fox Hollow from above &middot; Fox Hollow Golf Club"),
   ("c-fox-b.jpg", "A green on the far bank of the Crow River under summer trees at Fox Hollow", "The river &middot; Fox Hollow Golf Club")]),
]
SPECIAL = [
 ("04", "The Wilderness at Fortune Bay", "Tower &middot; Lake Vermilion &middot; public resort course",
  [("The course", "Jeff Brauer cut The Wilderness through the woods at Fortune Bay Resort Casino, which is owned by the Bois Forte Band of Chippewa, and it opened in 2004. Expect birch, pine, rock and water. From the tips it&rsquo;s par 72 and a little over 7,200 yards with a 144 slope, so choose your tees with care. Golf Digest named it the best new upscale public course of 2005."),
   ("Wyatt&rsquo;s take", "&ldquo;Both are incredible places to play in northern Minnesota.&rdquo;")],
  "Fortune Bay Resort Casino, 1450 Bois Forte Road, Tower.",
  [("c-fort-a.jpg", "A fairway rising to a green framed by birch and pine at The Wilderness under a dusk sky", "The Wilderness &middot; The Wilderness at Fortune Bay"),
   ("c-fort-b.jpg", "A green beyond a boulder-lined pond with tall pines behind at The Wilderness", "Over the water &middot; The Wilderness at Fortune Bay")]),
 ("05", "Giants Ridge", "Biwabik &middot; two courses &middot; the Iron Range",
  [("The course", "Two Jeff Brauer courses about three miles apart, both run by Troon. The Legend opened in 1997 at the main lodge and plays through the pines; The Quarry came in 2003, built on an old gravel mining site. Each has its own range and clubhouse, so it works as a two-day trip."),
   ("Wyatt&rsquo;s take", "&ldquo;The scenery up there is stunning, and I&rsquo;d recommend making the drive if you ever get the chance.&rdquo;")],
  "6329 Wynne Creek Drive, Biwabik.",
  [("c-giants-wide.jpg", "A green on a point beside a lake, ringed by pines, on The Legend at Giants Ridge", "The Legend &middot; Giants Ridge")]),
]

# ---------- INTERVIEW ----------
IV = [
 ("Hinotori", [
  ("Where did the name come from, and what&rsquo;s your connection to Japanese art and legend?",
   ["I grew up watching anime, especially Dragon Ball, Naruto and One Piece. Those stories were a huge part of my childhood, and I always loved the messages behind them. It&rsquo;s carried over into my appreciation for Japanese art and mythology.",
    "One of our long-term goals has been to create officially licensed anime collections, and we&rsquo;ve actually signed our first one for 2027. I can&rsquo;t share which series yet, but I&rsquo;m incredibly excited about it."], None),
  ("Why start with a glove?",
   ["Hinotori was originally intended to be a golf glove company. I loved the idea of making something visually unique without sacrificing quality or performance. The hats were an afterthought, but people fell in love with them, and they&rsquo;ve become the biggest part of our business. I still absolutely love our gloves, though!"], None),
  ("What are you most excited about next?",
   ["Spring 2027. We&rsquo;re expanding into apparel with traditional polos, blade polos and some other styles I&rsquo;ve wanted to explore for a long time. We also have quite a few new hat designs coming. It&rsquo;s going to be a really fun year for us creatively."], None),
  ("How much of the outdoor artwork comes from Minnesota, and who draws it?",
   ["A lot of my inspiration comes from just being outside. I love hiking, visiting national parks, golfing and appreciating nature. I&rsquo;ll come up with an idea and work with a handful of incredibly talented artists to bring it to life. I&rsquo;m definitely not an Adobe Illustrator guy myself, so without them, Hinotori wouldn&rsquo;t look the way it does today."], None),
  ("What&rsquo;s the story behind Ryujin?",
   ["My main artist and I came up with the idea of building a collection around Ryujin, the water dragon from Japanese mythology. I thought the artwork would look incredible wrapping around a headcover, and once we saw the concept come together, I knew we needed to make a mini collection out of it. It&rsquo;s one of my favorite things we&rsquo;ve created."], None),
  ("How did The Time Keeper marker come together?",
   ["Luxury Ball Marks has roots in Rogers, Minnesota, which is right down the road from me. We originally connected on Instagram. Rather than just making another ball marker ourselves, I thought it would be a lot of fun to collaborate with someone who specializes in making such beautiful pieces."], None),
  ("How much do hunting and fishing show up in the brand?",
   ["They&rsquo;re definitely part of my life. I deer hunt every year and enjoy duck hunting when I can find the time, which is a little harder these days with a young daughter! Hinotori is first and foremost a golf brand, but I love bringing elements of the outdoors into our designs."], None),
  ("What&rsquo;s the piece you&rsquo;re proudest of?",
   ["The Blue Jay hat, without question. I&rsquo;ve always thought blue jays were beautiful birds. I had no idea that one design would end up being such a big part of launching the brand and getting Hinotori to where it is today. It&rsquo;ll always have a special place for me."], None),
 ]),
 ("The game and you", [
  ("How did you get hooked on golf?",
   ["I started playing in 2023, the year I got married. I went out for fun one day and was immediately hooked. I come from a weightlifting background, so I love having something I can continually work at and improve upon.",
    "Between the business, my full-time job and being a dad, I don&rsquo;t get to play nearly as much as I&rsquo;d like, but I&rsquo;m still obsessed."], None),
  ("What&rsquo;s the round you still tell people about?",
   ["Pebble Beach. It&rsquo;s an absolutely stunning course, and I&rsquo;m really grateful I got to experience it."], None),
  ("Who&rsquo;s in your regular group?",
   ["My father-in-law is my usual playing partner and one of my best friends. We try to get out at least once a week whenever the Minnesota weather allows it."], None),
 ]),
 ("Minnesota", [
  ("What do people outside the state miss about Minnesota golf?",
   ["The quality and variety of golf we have here. Between all the lakes, forests and beautiful landscapes, Minnesota has some incredible courses. Wisconsin deserves a lot of credit, too. I think the Midwest as a whole is underrated when it comes to golf. If only our season were a little longer!"], None),
  ("What does golf look like in the winter?",
   ["Simulators! I have one in my garage, so whenever I can sneak away for a little while, that&rsquo;s where you&rsquo;ll find me. Having a young daughter and running a business makes it a little harder to find time, but having a simulator at home definitely helps."], None),
  ("How does Minnesota show up in what you make?",
   ["More indirectly through my love of wildlife and the outdoors. We have a loon design, naturally, but we&rsquo;re building Hinotori as a national brand rather than exclusively a Minnesota brand. I&rsquo;d love to explore some more regional collections in the future."], None),
 ]),
]
IVSIDE = {
 "Hinotori": [("b-glove.jpg", "A white Hinotori glove with a phoenix badge and a cherry blossom cuff held up to the camera under pines", PROD),
              ("b-map.jpg", "A golfer tipping a white Hinotori cap with a course-map patch", PROD),
              ("b-bts.jpg", "A film crew with lights and a camera rig setting up on a golf course on a bright summer day", "Behind the scenes &middot; Hinotori")],
 "The game and you": [("b-crew-spring.jpg", "Three golfers in Hinotori caps taking a selfie on a cart path in early spring", f"Spring round &middot; {WW}")],
 "Minnesota": [("b-crew-fall.jpg", "Four golfers by their carts in front of yellow and orange fall trees and a cattail marsh", f"Fall round &middot; {WW}")],
}
IVB_UNUSED = {
 "Hinotori": [("b-glove.jpg", "A white Hinotori glove with a phoenix badge and a cherry blossom cuff held up to the camera under pines", PROD),
              ("b-bts.jpg", "A film crew with lights and a camera rig setting up on a golf course on a bright summer day", "Behind the scenes on the shoot &middot; Hinotori")],
 "The game and you": [("b-crew-spring.jpg", "Three golfers in Hinotori caps taking a selfie on a cart path in early spring", f"Spring round &middot; {WW}"),
                      ("b-crew-fall.jpg", "Four golfers by their carts in front of yellow and orange fall trees and a cattail marsh", f"Fall round &middot; {WW}")],
}
IVPQ = {
 "Hinotori": ("I&rsquo;m definitely not an Adobe Illustrator guy myself.", "Wyatt Wentland, on the artists behind Hinotori"),
 "The game and you": ("I went out for fun one day and was immediately hooked.", "Wyatt Wentland"),
}

# ---------- FAVORITE PIECES ----------
PIECES = [
 ("bluejay", "https://hinotorigolf.com/products/blue-jay-hat", "Blue Jay Performance Hat", "$35", None,
  "The piece Wyatt is proudest of, and the design that launched the brand."),
 ("loon", "https://hinotorigolf.com/products/loon-performance-hat", "Loon Performance Hat", "$35", None,
  "Minnesota&rsquo;s state bird. &ldquo;We have a loon design, naturally.&rdquo;"),
 ("ryujin", "https://hinotorigolf.com/products/ryujin-barrel-headcover", "Ryujin Barrel Headcover", "From $45", "$58",
  "The water dragon from Japanese myth, drawn to wrap all the way around the cover."),
 ("glove", "https://hinotorigolf.com/products/cherry-blossom", "Men&rsquo;s Cherry Blossom Signature Glove", "$28", None,
  "Where Hinotori started: AAA Cabretta leather with a cherry blossom cuff."),
 ("marker", "https://hinotorigolf.com/products/the-time-keeper-ball-marker", "The Time Keeper Ball Marker", "$65", "$78",
  "Made with Luxury Ball Marks, from just down the road in Rogers."),
 ("camo", "https://hinotorigolf.com/products/duck-camo-barrel-headcover", "Duck Camo Barrel Headcover", "$38", "$58",
  "For the duck hunter in the group. Wyatt is one."),
]


def piece(k, url, name, price, was, why):
    fr = FR[k]
    label = esc_attr(f"Hinotori {H.unescape(name)}")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{label} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
    nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
           f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>') if len(fr) > 1 else ""
    pr = price + (f'<span class="gg-was">{was}</span>' if was else "")
    return (f'<div class="product-card" id="p-{k}" data-frames="{len(fr)}"><div class="product-gallery"><div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body"><div class="product-brand">Hinotori</div><div class="product-name">{name} &middot; {pr}</div>'
            f'<div class="product-desc">{why}</div><a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


HITS = [("Handicap", "Around 13.5"), ("Walk or ride", "Walk, with an electric push cart"),
        ("Club I&rsquo;d keep", "&ldquo;My 58-degree wedge. That thing is a weapon.&rdquo;"), ("Dream course", "Banff Springs in Canada"),
        ("One word for my swing", "Unconventional"), ("On the speaker", "A little bit of everything"),
        ("Based in", "Hanover, Minnesota"), ("Minnesota golf in one sentence", "&ldquo;Incredibly underrated.&rdquo;")]

RELATED = [
 ("/drops/swell-marks-hinotori-studio-grain-indie-golf-brands", "Swell Marks, Hinotori and Studio Grain", "Where we first wrote about Hinotori and the gloves."),
 ("/drops/guest-field-guide-london-sounder", "Guest Field Guide No. 02: London", "Sounder on heathland by train and the pubs after."),
 ("/drops/guest-field-guide-san-francisco-sloat", "Guest Field Guide No. 01: San Francisco", "SLOAT&rsquo;s founders on fog, surf and the Presidio."),
]


def interview():
    out = []
    for grp, qs in IV:
        out.append(f"<h3>{grp}</h3>")
        qa = "".join(f'<div class="gg-q">{q}</div><div class="gg-a">' + "".join(f"<p>{p}</p>" for p in a) + "</div>" for q, a, who in qs)
        side = "".join(f'<figure><img src="{IMG}/{f}" alt="{al}" loading="lazy" /><figcaption>{c}</figcaption></figure>' for f, al, c in IVSIDE.get(grp, []))
        out.append(f'<div class="gg-ivg"><div class="gg-ivtext">{qa}</div><aside class="gg-ivside">{side}</aside></div>')
        if grp in IVPQ:
            out.append(pq(*IVPQ[grp]))
    return '<div class="gg-iv">' + "".join(out) + "</div>"


def after():
    return ('<div class="gg-rests">'
            '<div class="gg-rest"><div class="gg-rt"><span class="gg-kind">Eat</span><b>Big Bore Barbecue</b>'
            '<span class="w">10940 4th St NE, Hanover &middot; wood-fired barbecue</span>'
            '<span class="t">&ldquo;People come from all over Minnesota for the BBQ. If you&rsquo;re in town for a round, go there after and get the brisket.&rdquo;</span>'
            '<span class="gg-cap">Texas-style, dry-rubbed and smoked over wood. Hours change by season; check <a href="https://bigborebarbecue.com" target="_blank" rel="noopener">bigborebarbecue.com</a> before you drive over. Photos: Big Bore Barbecue</span></div>'
            f'<div class="gg-rimgs" data-n="2"><img src="{IMG}/r-bb-1.jpg" alt="The rusted Big Bore Barbecue Co sign over the wooden building and patio tables in Hanover" loading="lazy" />'
            f'<img src="{IMG}/r-bb-2.jpg" alt="Trays of smoked ribs, chopped brisket, sandwiches, tacos and sides at Big Bore Barbecue" loading="lazy" /></div></div>'
            '<div class="gg-rest noimg"><div class="gg-rt"><span class="gg-kind">Winter</span><b>The garage sim</b>'
            '<span class="w">Hanover &middot; November to April</span>'
            '<span class="t">&ldquo;Simulators! I have one in my garage, so whenever I can sneak away for a little while, that&rsquo;s where you&rsquo;ll find me.&rdquo;</span>'
            '<span class="gg-cap">Wyatt&rsquo;s off-season. If you&rsquo;re visiting in winter, bring a coat and book a sim.</span></div></div>'
            '</div>')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC, "url": URL, "image": og,
         "datePublished": "2026-12-14", "dateModified": "2026-12-14",
         "author": [{"@type": "Person", "name": WW}],
         "editor": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington", "url": "https://thegrassyissue.com/about"},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "about": {"@type": "Place", "name": "Minnesota, United States"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Field Guide", "item": "https://thegrassyissue.com/field-guide"},
            {"@type": "ListItem", "position": 3, "name": "Guest Field Guide No. 03: Minnesota", "item": URL}]},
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
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet" />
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


def main(live):
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    head_rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", head_rest, flags=re.S)
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    rel = "".join(f'<li style="padding:10px 0;border-bottom:.5px solid rgba(20,20,20,.2)"><a href="{u}">{t}</a> &mdash; {d_}</li>' for u, t, d_ in RELATED)
    hits = "".join(f'<div class="gg-hit"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in HITS)
    two = lambda items: band(items).replace('class="gg-band"', 'class="gg-band" style="grid-template-columns:repeat(2,minmax(0,1fr))"', 1)
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/field-guide">Field Guide</a><span>/</span>
  Guest Field Guide No. 03</div>

<header class="drop-header">
  <div class="gg-kick">Guest Field Guide No. 03 &middot; Minnesota</div>
  <h1>{H1}</h1>
  <p class="gg-dek">&ldquo;Incredibly underrated.&rdquo; Wyatt Wentland of Hinotori on the courses, the brisket and the garage sim that make up his Minnesota golf.</p>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated December 14, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>5 courses</span><span class="dot"></span><span>6 pieces</span><span class="dot"></span><span>1 interview</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Golfers on a fairway at sunset seen between tall pine trunks" fetchpriority="high" /></div></div>

<section class="products gg-top" style="margin-top:8px;">
  <div class="gg-idea">
    <div class="drop-tag grass">The Idea</div>
    <p><strong>We hand our Field Guide to the people who make the clothes.</strong> Each Guest Field Guide is a place told by an independent golf brand: the courses they play, where they eat after, what they wear, and an interview about the game. They write it; we edit, check the facts and lay it out. No one paid for this.</p>
    <p><strong>No. 03 is Minnesota, by Hinotori.</strong> Wyatt Wentland started Hinotori out of his garage in Hanover, northwest of the Twin Cities. It was meant to be a glove company; then the hats took over, birds, fish and dragons drawn with a handful of artists. We first wrote about it in <a href="/drops/swell-marks-hinotori-studio-grain-indie-golf-brands#hinotori-golf">our roundup of three indie brands</a>, for the cherry blossom and dragon gloves.</p>
  </div>
  <div class="gg-guide2">
    <figure><img src="{IMG}/guide-a.jpg" alt="Wyatt Wentland in a Hinotori cap with an embroidered course patch and a duck camo shirt" loading="lazy" /><figcaption>{WW} &middot; Hinotori</figcaption></figure>
    <figure><img src="{IMG}/guide-b.jpg" alt="A golfer in the Hinotori Blue Jay cap and a Hinotori glove looking down at the tee" loading="lazy" /><figcaption>The Blue Jay cap &middot; Hinotori</figcaption></figure>
    <div class="gg-gtext">
      <div class="drop-tag grass">Your Guide</div>
      <h3>{WW}, Hinotori</h3>
      <p class="gg-gq">&ldquo;A passion project I started out of my garage that has grown into something far bigger than I ever imagined.&rdquo;</p>
      <p class="gg-gb">Wyatt took up golf in 2023, the year he got married, after a background in weightlifting. He plays to about a 13.5, walks with an electric push cart and calls his swing unconventional.</p>
      <p class="gg-gl"><a href="https://www.instagram.com/hinotorigolf/" target="_blank" rel="noopener">@hinotorigolf</a> &middot; <a href="https://hinotorigolf.com" target="_blank" rel="noopener">hinotorigolf.com</a></p>
    </div>
  </div>
</section>
"""
    body += pq("My 58-degree wedge. That thing is a weapon.", "Wyatt Wentland, on the club he&rsquo;d keep")
    body += section("Quick Hits", "Wyatt, in One Line Each", "quick-hits", f'<div class="gg-hits">{hits}</div>')
    body += section("Where I Play", "Three Rounds Close to Home", "every-week",
                    '<div class="gg-wrap">' + "".join(course(*c) for c in COURSES) + "</div>",
                    "<strong>Northwest of the Twin Cities.</strong> A weekly round with his father-in-law, a league night and a river course ten minutes from the house. Notes in mono are ours, checked December 13, 2026.")
    body += ('<section class="products" style="padding-top:0!important;border-top:none">' + band([
        ("b-bridge.jpg", "Four golfers carrying their bags across a wooden footbridge framed by pines", PROD),
        ("b-pond.jpg", "A green beside a pond below wooded hills in golden light, with four golfers on it", PROD),
        ("b-pines.jpg", "Pine trunks framing a fairway at sunset with golfers in the distance", PROD)]) + '</section>')
    body += section("Where I Play", "Two Rounds Up North", "special-days",
                    '<div class="gg-wrap">' + "".join(course(*c) for c in SPECIAL) + "</div>",
                    "<strong>Special days.</strong> Up north on the Iron Range and Lake Vermilion.")
    body += pq("It looks simple until you&rsquo;re standing on the tee.", "Wyatt Wentland, on No. 3 at Fox Hollow")
    body += section("After the Round", "Brisket, Then the Garage", "after", after(),
                    "<strong>One stop and one off-season.</strong>")
    body += ('<section class="products" style="padding-top:0!important;border-top:none">' + two([
        ("b-hill.jpg", "A grassy hilltop looking down to a green beside a pond in golden-hour light", PROD),
        ("b-sand.jpg", "A golfer splashing out of a greenside bunker with sand in the air", PROD)]) + '</section>')
    body += section("In Your Words", "The Interview", "interview", interview(), "<strong>Answers from Wyatt.</strong>")
    body += pq("Hinotori is first and foremost a golf brand.", "Wyatt Wentland")
    body += section("Favorite Pieces", "Pack This", "pieces",
                    '<div class="products-grid" data-n="6">' + "\n".join(piece(*p) for p in PIECES) + "</div>",
                    "<strong>Six from the shop.</strong> Our picks and notes, for Wyatt to sign off. Prices in USD from hinotorigolf.com, checked December 13, 2026; three are on sale.")
    body += f"""
<section class="products" style="padding-top:44px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">Come Play</div>
    <h2 class="products-hdr" id="come-play">Start at Albion Ridges</h2>
    <p>Wyatt&rsquo;s weekly round is Albion Ridges in Annandale. Go in the evening at Wild Marsh, play the island green at Fox Hollow, then drive to Hanover for brisket. Follow <a href="https://www.instagram.com/hinotorigolf/" target="_blank" rel="noopener">@hinotorigolf</a> for the spring 2027 polos.</p>
    <p>If you run a small golf brand and want to write a guide to your place, <a href="/work-with-us">tell us</a>. If we got a detail wrong, tell us that too.</p>
    <p class="gg-facts" style="margin-top:18px">Photos: Wyatt Wentland and Hinotori, including stills from Hinotori&rsquo;s first big production; product photos from hinotorigolf.com.</p>
    <div class="drop-tag grass" style="margin-top:34px">More Like This</div>
    <ul style="list-style:none;padding:0;margin:10px 0 0;font-size:17px">{rel}</ul>
  </div>
</section>
"""
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    o = ROOT / (f"drops/{SLUG}.html" if live else f"held-guest-hinotori/{SLUG}.html")
    o.parent.mkdir(exist_ok=True)
    o.write_text(out, encoding="utf-8")
    fin = o.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", above)
    bad = []
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out", "56,000", "1.5 million", "revenue"):
        if re.search(rf"\b{re.escape(w)}\b", txt, re.I): bad.append("word " + w)
    for f in set(re.findall(r'src="(/images/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {o.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--live" in sys.argv)
