#!/usr/bin/env python3
"""build-guest-guide-st-andre.py — Guest Field Guide No. 05: Atlanta, according to St. André. 29 December 2026.
SOURCE: Aaron Chewning's intake answers (research/guest-atlanta-st-andre/answers.txt, email 21 Dec 2026). His words are
kept word for word, trimmed; square brackets mark our edits. Facts checked 29 Dec 2026 (research/guest-atlanta-st-andre/facts.md).
Photos: St. André's Dropbox folder from Billy Stahlmann (29 Dec), framed by research/guest-atlanta-st-andre/frame.py; no
course is named in a caption because the folder doesn't say where each was shot. Products: standre.golf, USD, 29 Dec 2026.
Held until Lenny approves: builds to held-guest-st-andre/ unless --live. Reuses the CSS and helpers of the Hinotori guide.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
_src = (ROOT / "build-guest-guide-sounder.py").read_text(encoding="utf-8")
exec(_src.split("# ---------- WHERE WE PLAY ----------")[0].split('"""', 2)[2])
_h = (ROOT / "build-guest-guide-hinotori.py").read_text(encoding="utf-8")
exec(_h[_h.index("CSS = CSS.replace"):_h.index("# ---------- WHERE I PLAY ----------")])

SLUG = "guest-field-guide-atlanta-st-andre"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/guest-atlanta-st-andre"
TITLE = "Atlanta, According to St. André: Three Courses, Tacos and It&rsquo;s Just Golf"
DESC = ("Guest Field Guide No. 05. Aaron Chewning of St. André on Atlanta golf: Druid Hills, Bobby Jones and Heritage "
        "Golf Links, plus tacos, Decatur pubs and the Plaza Theatre.")
H1 = "Atlanta, According to St. André"
FR = json.loads((ROOT / "research/guest-atlanta-st-andre/frames.json").read_text(encoding="utf-8"))
AC = "Aaron Chewning"
SA = "St. André"
CSS = CSS.replace("</style>", '@media(min-width:821px){.gg-course.nophoto{grid-template-columns:minmax(0,1fr)!important}}.gg-course.nophoto>div:first-child{max-width:860px}</style>')

# ---------- WHERE I PLAY ----------
COURSES = [
 ("01", "Druid Hills Golf Club", "Druid Hills, Atlanta &middot; private &middot; 18 holes",
  [("The course", "A private club founded in 1912 as part of the Druid Hills neighborhood plan. Herbert Barker laid out the first course, A. W. Tillinghast reworked it in 1935 and Bob Cupp restored it in 2003. It still hosts the Dogwood Invitational, the amateur event it first held in 1941, and the Dogwood is the club&rsquo;s biggest event every year."),
   ("Aaron&rsquo;s take", "&ldquo;My home course. I&rsquo;ve been a member for two years now and played it many times over the past decade with a few different friends. It&rsquo;s a wonderful course steeped in tradition and full of great folks, both on the staff and in the membership.&rdquo;"),
   ("The hole he loves", "&ldquo;#6. A short par 3 that&rsquo;s sneaky tough.&rdquo;"),
   ("One tip", "&ldquo;Get the draw working. LOTS of doglegs left.&rdquo;")],
  "Members and their guests only. 740 Clifton Rd NE, Atlanta.",
  [("c-dh-a.jpg", "The sun setting over a Druid Hills fairway framed by pines", "Druid Hills &middot; Druid Hills Golf Club"),
   ("c-dh-b.jpg", "Druid Hills Golf Club from the air, the clubhouse and pool in front of tree-lined fairways", "From above &middot; Druid Hills Golf Club")]),
 ("02", "Bobby Jones Golf Course", "Buckhead, Atlanta &middot; public &middot; reversible nine",
  [("The course", "Atlanta&rsquo;s oldest public course, rebuilt by Bob Cupp and reopened in 2018 as a nine-hole layout you can play in either direction, the Azalea one way and the Magnolia the other. The greens are big doubles with two pins. There&rsquo;s a short course for kids named Cupp Links, a large range, and Boone&rsquo;s restaurant in the clubhouse. The National Golf Course Owners Association named it its 2025 national course of the year."),
   ("Aaron&rsquo;s take", "&ldquo;It&rsquo;s the hub of public golf in Atlanta. Killer range, a super fun reversible nine-hole design, a free-to-play short course + putting course and the best golf course restaurant around.&rdquo;"),
   ("The holes he loves", "&ldquo;The two par 5s. Whichever way the course is routed that day, they&rsquo;re a great time (and gettable in two).&rdquo;"),
   ("One tip", "&ldquo;Get a beer and a bite at Boone&rsquo;s afterward.&rdquo;")],
  "2205 Northside Dr NW, Atlanta.",
  [("c-bj-a.jpg", "Bobby Jones Golf Course from the air with the Atlanta skyline behind", "Bobby Jones &middot; Bobby Jones Golf Course"),
   ("c-bj-b.jpg", "Pink cosmos flowers in front of a Bobby Jones fairway", "In bloom &middot; Bobby Jones Golf Course")]),
 ("03", "Heritage Golf Links", "Tucker &middot; public, with memberships &middot; 18 holes",
  [("The course", "Opened in 1996 as Heritage Golf Club and nominated by Golf Digest that year as one of the best new courses in America. It&rsquo;s built around a 20-acre lake with real elevation change, and it still carries one of the highest slope ratings in Georgia. The range was renovated recently, and there&rsquo;s a night range now."),
   ("Aaron&rsquo;s take", "&ldquo;I grew up playing it, and it&rsquo;s become our main content home since starting St. André. The current management team has done an incredible job with it, from addressing pace-of-play issues to completely redoing the green complexes and adding affordable membership options. It rules.&rdquo;"),
   ("The hole he loves", "&ldquo;#5. A BEAST of a par 3. I&rsquo;m talking 250-ish from the tips and very downhill. I never don&rsquo;t double it, but it&rsquo;s always a fun challenge.&rdquo;"),
   ("One tip", "&ldquo;DON&rsquo;T think about the cars on the road holes. DON&rsquo;T THINK ABOUT &rsquo;EM.&rdquo;")],
  "4445 Britt Rd, Tucker.",
  [("c-hg-a.jpg", "Two golfers on the back tee of the downhill par-3 fifth at Heritage Golf Links", "No. 5 from the tips &middot; Heritage Golf Links"),
   ("c-hg-b.jpg", "A wide fairway and a lone tree with the lake beyond at Heritage Golf Links", "From the 9th green &middot; Heritage Golf Links")]),
]

# ---------- AFTER ----------
AFTER = [
 ("Eat", [("Taqueria del Sol", "Decatur and around town", "Best tacos around. No need to overcomplicate this one."),
          ("Home Grown", "968 Memorial Dr SE &middot; Reynoldstown", "An affordable, Michelin-recommended Southern diner? Heaven."),
          ("Kimball House", "303 E Howard Ave &middot; Decatur", "Rolls to start, steak tartare, one of the fish entrées and any of their cocktails.")]),
 ("Drink", [("O&rsquo;Sullivan&rsquo;s", "111 Sycamore St &middot; Decatur Square", "An Irish pub right on the Decatur Square. Best Carlsbergs in the city."),
            ("Atkins Park", "Virginia-Highland", "An Atlanta institution, the city&rsquo;s oldest continuously operating tavern and one of our favorite spots."),
            ("Bob &amp; Harriet&rsquo;s Home Bar", "1992 Hosea L Williams Dr NE &middot; Kirkwood", "Our local dive bar. Saturday karaoke rips.")]),
 ("Hang out", [("Plaza Theatre", "Poncey-Highland", "A historic independent movie theater with a ton of personality. Got engaged here! As a massive horror movie creepo, it&rsquo;s one of my favorite places in the city."),
               ("Brick Store Pub", "Decatur Square", "One of those places where you meet a friend for a beer and accidentally spend four hours together. Beer garden out back is as cozy as it gets (compliment)."),
               ("Jolene Jolene", "Kirkwood", "A new very cool addition to Atlanta&rsquo;s sports culture that we&rsquo;re stoked to have in our neighborhood.")]),
]
NOTES = {"Kimball House": "Michelin-recognized; cocktails won a 2024 Michelin award.",
         "Home Grown": "Breakfast and lunch only. A Michelin Bib Gourmand in 2026.",
         "Atkins Park": "Opened as a deli in 1922; it calls itself Atlanta&rsquo;s oldest continuously licensed tavern.",
         "Jolene Jolene": "Atlanta&rsquo;s first women&rsquo;s sports bar. It started as pop-ups at Pullman Yards in 2025.",
         "Bob &amp; Harriet&rsquo;s Home Bar": "Karaoke runs Saturday nights; check the cover before you go."}


RIMG = {
 "Taqueria del Sol": [("r-tds.jpg", "Tacos, rice, chips, queso and salsas on plates at Taqueria del Sol", "Taqueria del Sol via Visit Decatur")],
 "Home Grown": [("r-hgr.jpg", "Yellow counter stools and booths under a Claudell&rsquo;s Diner sign at Home Grown", "Home Grown")],
 "Kimball House": [("r-kh.jpg", "Bentwood chairs and leather banquettes in the Kimball House dining room", "Kimball House")],
 "O&rsquo;Sullivan&rsquo;s": [("r-osu.jpg", "Fish and chips on newspaper with a pint at O&rsquo;Sullivan&rsquo;s", "O&rsquo;Sullivan&rsquo;s via Visit Decatur")],
 "Atkins Park": [("r-ap.jpg", "A packed bar watching a game at Atkins Park", "Atkins Park")],
 "Bob &amp; Harriet&rsquo;s Home Bar": [("r-hb.jpg", "The bar, high tops and colorful murals inside Bob &amp; Harriet&rsquo;s Home Bar", "Bob &amp; Harriet&rsquo;s Home Bar")],
 "Plaza Theatre": [("r-pl.jpg", "The Plaza Theatre&rsquo;s red, white and blue marquee-style logo", "Plaza Theatre")],
 "Jolene Jolene": [("r-jj.jpg", "The orange Jolene Jolene script logo with a cat in a cap on pale blue", "Jolene Jolene")],
 "Brick Store Pub": [("r-bs.jpg", "The red brick front of Brick Store Pub at dusk", "Brick Store Pub")],
}
SPOT_CSS = ('.sa-kind{display:flex;align-items:baseline;gap:14px;margin:46px 0 18px;padding-bottom:10px;border-bottom:1.5px solid #141414}'
            '.sa-kind h3{font-family:var(--serif);font-size:30px;margin:0}.sa-kind span{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;opacity:.6}'
            '.sa-spots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px}'
            '.sa-spot{background:#fff;border:1px solid rgba(20,20,20,.14);display:flex;flex-direction:column}'
            '.sa-spot img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}'
            '.sa-sb{padding:18px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}'
            '.sa-sb b{font-family:var(--serif);font-size:24px;font-weight:600;line-height:1.15}'
            '.sa-sb .w{font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;opacity:.6}'
            '.sa-sb .t{font-family:var(--serif);font-size:18px;line-height:1.5}'
            '.sa-sb .n{font-family:var(--mono);font-size:11px;line-height:1.55;opacity:.7;margin-top:auto;padding-top:8px;border-top:1px dashed rgba(20,20,20,.2)}'
            '.sa-sb .cr{font-family:var(--mono);font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;opacity:.5}'
            '@media(max-width:900px){.sa-spots{grid-template-columns:1fr}}')
CSS = CSS.replace("</style>", SPOT_CSS + "</style>")
KINDS = {"Eat": "Three tables", "Drink": "Three bars", "Hang out": "Three more stops"}
LINKS = {"Taqueria del Sol": "https://www.taqueriadelsol.com/", "Home Grown": "https://www.homegrownga.com/",
         "Kimball House": "https://www.kimball-house.com/", "O&rsquo;Sullivan&rsquo;s": "https://osullivanspub.com/",
         "Atkins Park": "https://www.atkinspark.com/", "Bob &amp; Harriet&rsquo;s Home Bar": "https://www.homebaratl.com/",
         "Plaza Theatre": "https://www.plazaatlanta.com/", "Brick Store Pub": "https://www.brickstorepub.com/",
         "Jolene Jolene": "https://www.instagram.com/jolenejoleneatl/"}
LINKLBL = {"Jolene Jolene": "Instagram"}
CSS = CSS.replace("</style>", '.sa-sb b a{color:inherit;text-decoration:none}.sa-sb b a:hover{text-decoration:underline}.sa-spot>a img{display:block}'
                  '.sa-go{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#141414;text-decoration:none;border-bottom:1px solid #141414;align-self:flex-start;margin-top:6px;padding-bottom:2px}.sa-go:hover{opacity:.6}</style>')


def after():
    out = []
    day = ('<div class="gg-rest" style="margin-top:28px"><div class="gg-rt"><span class="gg-kind">A perfect day</span><b>Kirkwood to Decatur</b>'
           '<span class="w">Coffee, a morning round, tacos, beers</span>'
           '<span class="t">&ldquo;A coffee from Taproom in Kirkwood (my neighborhood), a morning round at Druid Hills with my BFFs, tacos at Taqueria del Sol and a couple beers around Decatur.&rdquo;</span>'
           '<span class="gg-cap">Taproom Coffee is at 1963 Hosea L Williams Dr SE, Kirkwood.</span></div>'
           f'<div class="gg-rimgs" data-n="2"><img src="{IMG}/b-polo.jpg" alt="Aaron Chewning in a light blue polo laughing on a fairway lined with pines" loading="lazy" />'
           f'<img src="{IMG}/b-four.jpg" alt="Four golfers in caps posing by the flag on a sunny green" loading="lazy" /></div></div>')
    out.append('<div class="gg-rests">' + day + "</div>")
    for kind, rows in AFTER:
        cards = []
        for n, w, t in rows:
            imgs = [x for x in RIMG.get(n, []) if (ROOT / ("images/guest-atlanta-st-andre/" + x[0])).is_file()]
            pic = "".join(f'<img src="{IMG}/{f}" alt="{a}" loading="lazy" />' for f, a, c in imgs[:1])
            cr = f'<span class="cr">Photo: {imgs[0][2]}</span>' if imgs else ""
            note = f'<span class="n">{NOTES[n]}</span>' if n in NOTES else ""
            u = LINKS.get(n)
            ln = (lambda x: f'<a href="{u}" target="_blank" rel="noopener">{x}</a>') if u else (lambda x: x)
            go = f'<a class="sa-go" href="{u}" target="_blank" rel="noopener">{LINKLBL.get(n, "Website")} &#8599;</a>' if u else ""
            cards.append(f'<div class="sa-spot">{ln(pic) if pic else ""}<div class="sa-sb"><b>{ln(n)}</b><span class="w">{w}</span>'
                         f'<span class="t">&ldquo;{t}&rdquo;</span>{note}{go}{cr}</div></div>')
        out.append(f'<div class="sa-kind"><h3>{kind}</h3><span>{KINDS[kind]}</span></div><div class="sa-spots">{"".join(cards)}</div>')
    return "".join(out)


# ---------- INTERVIEW ----------
IV = [
 ("St. André", [
  ("The name crosses St Andrews with André 3000. Who came up with it, and how fast did it stick?",
   ["That was my idea initially. We wanted something that would look good on a shirt, wasn&rsquo;t a pun or a joke, and was rooted in our love for Atlanta. Once St. André popped up and checked all those boxes, it was a pretty easy decision."], None),
  ("The tagline is It&rsquo;s Just Golf. What does that mean to you?",
   ["You can look at it a couple different ways. It&rsquo;s a reminder not to take this game, or ourselves, too seriously, but it can also be a declaration of complete addiction. &ldquo;Hey man, how&rsquo;s life?&rdquo; &ldquo;It&rsquo;s JUST golf.&rdquo; DOUBLE MEANING. MASTERFUL MARKETING, BABY!! WOW!"], None),
  ("The sketches came before the shop. When did you realize people wanted to wear it?",
   ["Still not sure that&rsquo;s the case! Ha. We think of it more as merch than a clothing line. If people connect with our brand, videos and ethos and want to rep it, hell yeah. We just want to make sure those legends have some high-quality, fun stuff to wear."], None),
  ("What design are you most excited about right now, and what&rsquo;s next?",
   ["I&rsquo;m always drawn to stuff that feels like it could&rsquo;ve been pulled out of your grandfather&rsquo;s closet, but with something subtly ridiculous about it. Right now, I&rsquo;m particularly into our cat merch and mermaid hat &mdash; both a little ridiculous with a solid retro vibe to &rsquo;em. Hopefully more in that vein soon.",
    "Tony Knapton (of Radry Golf) runs our entire e-commerce operation, from collaborating with us on designs to managing the website and fulfillment. Anything good or cool we&rsquo;ve done on that side of things is thanks to Big T."], None),
 ]),
 ("The game and you", [
  ("You played on your high school team in Snellville. How did you get hooked on golf?",
   ["I was all-in on baseball growing up until half the guys (not me) went through puberty and started throwing 80 MPH lasers. Pivoted to golf, and it&rsquo;s been a love affair ever since."], None),
  ("What&rsquo;s the round you still tell people about?",
   ["Playing Pebble Beach with some of my best pals last spring. Did I cry walking up #6? MAYBE. Just a magical place."], None),
  ("What golf superstition or habit can&rsquo;t you shake?",
   ["All-weather gloves. I am a SWEATY boy in the summer, so I wear them year-round to keep them from feeling alien in the winter months."], None),
  ("Who&rsquo;s in your regular group, and how did you all find each other?",
   ["Most of my longtime best friends play golf (hell yeah), and two of them joined the same club as me around the same time I did. Getting to spend that much time with people you&rsquo;ve loved for years as a grown adult absolutely RULES."], None),
 ]),
 ("Atlanta", [
  ("How does Atlanta show up in what you make?",
   ["We&rsquo;re incredibly proud to be building an entertainment company in Atlanta, and I&rsquo;d love for St. André to eventually feel synonymous with the city. Atlanta is creative, diverse, ridiculous and unapologetically itself&hellip; all things we aspire to be as a brand."], None),
  ("Atlanta&rsquo;s golf scene in one sentence?",
   ["A really cool collision of old-school Southern golf tradition and a new generation of golfers who are making the game their own."], None),
 ]),
]
IVSIDE = {
 "St. André": [("b-cart-1.jpg", "Aaron Chewning in a golf cart talking with a camera operator holding a rig", f"On set &middot; {SA}"),
               ("b-warning.jpg", "A camera operator filming a golfer holding a drink beside a warning sign on a tee", f"Behind the scenes &middot; {SA}"),
               ("b-tree.jpg", "Aaron Chewning in a camo cap and eye black leaning on a pine tree, mid-sentence", f"{AC} &middot; {SA}")],
 "The game and you": [("b-coast.jpg", "Four golfers in caps on a fairway with the ocean behind them", f"A round with the crew &middot; {SA}"),
                      ("b-group-2.jpg", "Three golfers on a green, one holding up a bottle, all smiling", f"The group &middot; {SA}")],
 "Atlanta": [("b-walk.jpg", "Aaron Chewning in a navy quarter-zip walking off a green with his putter", f"{AC} &middot; {SA}")],
}
IVPQ = {
 "St. André": ("We think of it more as merch than a clothing line.", "Aaron Chewning, on St. André"),
 "The game and you": ("Did I cry walking up #6? MAYBE.", "Aaron Chewning, on Pebble Beach"),
}

# ---------- FAVORITE PIECES ----------
PIECES = [
 ("towel", "https://standre.golf/products/pspsps-jacquard-towel", "Pspsps Jacquard Towel", "$45", None,
  "The cat merch Aaron is into right now: cream cats chasing golf balls on royal blue, in 550gsm cotton jacquard, cut to drape over your clubs."),
 ("meow", "https://standre.golf/products/meow-tee", "Meow Tee", "$35", None,
  "The cat runs across the back of a washed cotton tee, in black or blue."),
 ("mermaid", "https://standre.golf/products/mermaid-5-panel-hat", "Mermaid 5-Panel Hat", "$25", None,
  "&ldquo;Found your ball.&rdquo; The mermaid hat he named, embroidered on a cream cotton five-panel."),
 ("bird", "https://standre.golf/products/bird-watchers-5-panel-hat", "Bird Watchers 5-Panel Hat", "$25", None,
  "It looks like it came out of a grandfather&rsquo;s closet, and the back says &ldquo;Oh, there&rsquo;s one!&rdquo;"),
 ("glove", "https://standre.golf/products/palm-x-st-andre-glove", "Palm &times; St. André Glove", "$18", None,
  "St. André made it with Palm Golf: AAA Cabretta leather with a checkered tab."),
 ("trucker", "https://standre.golf/products/wordmark-trucker-hat", "Wordmark Trucker Hat", "$35", None,
  "The script wordmark sits on a royal blue foam trucker."),
]


def piece(k, url, name, price, was, why):
    fr = FR[k]
    label = esc_attr(f"St. André {H.unescape(name)}")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{label} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
    nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
           f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>') if len(fr) > 1 else ""
    return (f'<div class="product-card" id="p-{k}" data-frames="{len(fr)}"><div class="product-gallery"><div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body"><div class="product-brand">St. André</div><div class="product-name">{name} &middot; {price}</div>'
            f'<div class="product-desc">{why}</div><a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


HITS = [("Handicap", "3.9"), ("Walk or ride", "Ride"), ("Club I&rsquo;d keep", "62-degree Vokey"),
        ("Dream course", "&ldquo;A certain course two hours east of Atlanta that seems low-key pretty good.&rdquo;"),
        ("Post-round order", "Poke bowl"), ("One word for my swing", "&ldquo;Thicc&rdquo;"),
        ("On the speaker", "&ldquo;Bubblegrunge. Still unsure what that is, but Spotify said it was my top genre this year.&rdquo;"),
        ("Grew up", "Snellville, on the high school team")]

RELATED = [
 ("/drops/brand-to-know-st-andre", "Brand to Know: St. André", "Where we first wrote about Aaron, the sketches and the shop."),
 ("/drops/guest-field-guide-portugal-mogshade", "Guest Field Guide No. 04: Portugal", "Mogshade on the Algarve, Lisbon and the Comporta coast."),
 ("/drops/guest-field-guide-minnesota-hinotori", "Guest Field Guide No. 03: Minnesota", "Hinotori on five rounds and a brisket."),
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


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": H.unescape(TITLE), "description": DESC, "url": URL, "image": og,
         "datePublished": "2026-12-29", "dateModified": "2026-12-29",
         "author": [{"@type": "Person", "name": AC}],
         "editor": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington", "url": "https://thegrassyissue.com/about"},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "about": {"@type": "Place", "name": "Atlanta, Georgia, United States"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Field Guide", "item": "https://thegrassyissue.com/field-guide"},
            {"@type": "ListItem", "position": 3, "name": "Guest Field Guide No. 05: Atlanta", "item": URL}]},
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
  Guest Field Guide No. 05</div>

<header class="drop-header">
  <div class="gg-kick">Guest Field Guide No. 05 &middot; Atlanta</div>
  <h1>{H1}</h1>
  <p class="gg-dek">&ldquo;It&rsquo;s just golf.&rdquo; Aaron Chewning of St. André on his home club, the hub of public golf, the course where he grew up and the tacos after.</p>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated December 29, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>3 courses</span><span class="dot"></span><span>9 spots</span><span class="dot"></span><span>6 pieces</span><span class="dot"></span><span>1 interview</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Aaron Chewning grinning with a club over his shoulder on a sandy hardpan" fetchpriority="high" /></div></div>

<section class="products gg-top" style="margin-top:8px;">
  <div class="gg-idea">
    <div class="drop-tag grass">The Idea</div>
    <p><strong>We hand our Field Guide to the people who make the clothes.</strong> Each Guest Field Guide is a place told by an independent golf brand: the courses they play, where they eat after, what they wear, and an interview about the game. They write it; we edit, check the facts and lay it out. No one paid for this.</p>
    <p><strong>No. 05 is Atlanta, by St. André.</strong> Aaron Chewning calls St. André a comedy and entertainment company for golfers first and a shop second: sketches and videos, then the merch. The name crosses St Andrews with André 3000. We first wrote about it in <a href="/drops/brand-to-know-st-andre">our Brand to Know</a>.</p>
  </div>
  <div class="gg-guide2">
    <figure><img src="{IMG}/guide-a.jpg" alt="Aaron Chewning in a pinstriped St. André jersey in front of framed Atlanta posters" loading="lazy" /><figcaption>{AC} &middot; {SA}</figcaption></figure>
    <figure><img src="{IMG}/guide-b.jpg" alt="Aaron Chewning in a blue hoodie on a fairway beside a lake" loading="lazy" /><figcaption>{AC} &middot; {SA}</figcaption></figure>
    <div class="gg-gtext">
      <div class="drop-tag grass">Your Guide</div>
      <h3>{AC}, St. André</h3>
      <p class="gg-gq">&ldquo;A comedy and entertainment company for people who are hopelessly in love with this objectively ridiculous game.&rdquo;</p>
      <p class="gg-gb">Aaron grew up in Snellville, played on his high school team and lives in Kirkwood. He plays to a 3.9, rides and wears all-weather gloves year-round.</p>
      <p class="gg-gl"><a href="https://www.instagram.com/standregolf/" target="_blank" rel="noopener">@standregolf</a> &middot; <a href="https://standre.golf" target="_blank" rel="noopener">standre.golf</a></p>
    </div>
  </div>
</section>
"""
    body += pq("It&rsquo;s a reminder not to take this game, or ourselves, too seriously.", "Aaron Chewning, on It&rsquo;s Just Golf")
    body += section("Quick Hits", "Aaron, in One Line Each", "quick-hits", f'<div class="gg-hits">{hits}</div>')
    body += section("Where I Play", "Three Rounds Around Atlanta", "courses",
                    '<div class="gg-wrap">' + "".join(course(*c) for c in COURSES) + "</div>",
                    "<strong>A home club, the public hub and where he grew up.</strong> Notes in mono are ours, checked December 29, 2026.")
    body += ('<section class="products" style="padding-top:0!important;border-top:none">' + band([
        ("b-swing.jpg", "Aaron Chewning swinging through a tee shot with sand flying, azaleas behind", f"{AC} &middot; {SA}"),
        ("b-tee.jpg", "A golfer at the top of his backswing on an open fairway", f"Off the tee &middot; {SA}"),
        ("b-lake.jpg", "A golfer finishing his swing beside a lake under a big oak", f"By the water &middot; {SA}")]) + '</section>')
    body += pq("I never don&rsquo;t double it, but it&rsquo;s always a fun challenge.", "Aaron Chewning, on No. 5 at Heritage")
    body += section("After the Round", "Tacos, Pubs and the Plaza", "after", after(),
                    "<strong>Nine spots, mostly on the east side.</strong> Most sit in Kirkwood, Decatur and Virginia-Highland.")
    body += ('<section class="products" style="padding-top:0!important;border-top:none">' + two([
        ("b-dino.jpg", "Aaron Chewning lining up a putt beside a giant green dinosaur on a mini golf course", f"Mini golf counts &middot; {SA}"),
        ("b-selfie.jpg", "Four golfers in caps squeezed into a selfie on a sunny course", f"The crew &middot; {SA}")]) + '</section>')
    body += section("In Your Words", "Cats, Mermaids and André 3000", "interview", interview(), "<strong>The Interview</strong>")
    body += pq("Atlanta is creative, diverse, ridiculous and unapologetically itself.", "Aaron Chewning")
    body += section("Favorite Pieces", "Pack This", "pieces",
                    '<div class="products-grid" data-n="6">' + "\n".join(piece(*p) for p in PIECES) + "</div>",
                    "<strong>Six from the shop.</strong> We picked these for Aaron to sign off. Prices are in USD from standre.golf, checked December 29, 2026.")
    body += f"""
<section class="products" style="padding-top:44px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">Come Play</div>
    <h2 class="products-hdr" id="come-play">Start at Bobby Jones</h2>
    <p>Bobby Jones is the public course in the middle of town: play the reversible nine, then eat at Boone&rsquo;s. Drive out to Heritage in Tucker for the par-3 fifth, and finish with tacos and a beer in Decatur. Follow <a href="https://www.instagram.com/standregolf/" target="_blank" rel="noopener">@standregolf</a> for the videos.</p>
    <p>If you run a small golf brand and want to write a guide to your place, <a href="/work-with-us">tell us</a>. If we got a detail wrong, tell us that too.</p>
    <p class="gg-facts" style="margin-top:18px">St. André shot the guide photos. Course and restaurant photos come from each place, credited on the photo; product photos come from standre.golf.</p>
    <div class="drop-tag grass" style="margin-top:34px">More Like This</div>
    <ul style="list-style:none;padding:0;margin:10px 0 0;font-size:17px">{rel}</ul>
  </div>
</section>
"""
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    o = ROOT / (f"drops/{SLUG}.html" if live else f"held-guest-st-andre/{SLUG}.html")
    o.parent.mkdir(exist_ok=True)
    o.write_text(out, encoding="utf-8")
    fin = o.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", above)
    bad = []
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{re.escape(w)}\b", txt, re.I): bad.append("word " + w)
    for f in set(re.findall(r'src="(/images/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {o.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--live" in sys.argv)
