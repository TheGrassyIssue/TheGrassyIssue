#!/usr/bin/env python3
"""build-break-80-note.py — Field Note: Not Before the Miracle. 4 December 2026. Structure cloned from build-slow-round.py.

Lenny (30 Nov): a personal post on setting a golf goal or intention, and a guide to navigating the game when frustrated.
Chose: interview format in his own words, essay + practical guide, a few small objects, light cited research.
His answers (4 Dec, verbatim in research/break-80-note/answers.md) are used lightly trimmed; nothing is invented about
how he plays or feels. Unanswered: how frustration shows up, the mid-round reset (left out, not guessed).
FACTS: Daimonya (daruma tradition, Takasaki); Vine, Moore & Wilson 2011, Frontiers in Psychology (quiet eye, 22 elite
golfers, 1.9 fewer putts per round); 2022 goal-setting meta-analysis, International Review of Sport and Exercise
Psychology (process d=1.36, performance d=0.44, outcome d=0.09); Kingston & Hardy 1997, The Sport Psychologist.
Landon Ashworth: youtube.com/@LandonAshworthDirects (back-to-scratch series); his line is given as Lenny remembers it.
Prices: Rite in the Rain No. 4 ($14.95) and Nation Golf pencils ($4) checked Dec 4, 2026; Daruma sold via Daimonya's
Amazon store (price not checked: Amazon blocks our fetcher). No links to golf publications.
PHOTOS: Lenny only (4 Dec: 'use images of me only'): frames from his own DJI videos in ~/Desktop/Golf Pics (Oct 16, Oct 21, Nov 3, Dec 1 backyard mat, Dec 3). Products: brand images.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
SLUG = "breaking-80-one-ball-golf-frustration"
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/break-80-note"

TITLE = "Not Before the Miracle: Chasing 79 With One Ball"
DESC = ("A field note on golf frustration and setting a goal: my game is better than a year ago, I shoot in the low 80s, "
        "and I want to break 80 with one ball for all 18. A Daruma doll, a backyard mat and a plan.")
H1 = "Not Before the Miracle"

OPEN = [
 "Every golfer has a number. Mine is 79.",
 "I shoot pretty consistently in the low 80s. I shot 78 once, at Lions, and I don&rsquo;t count it. This is a field note about the space between those two numbers: the frustration of knowing the good shot is in you, the work I&rsquo;m putting in to find it more often, and why none of it ruins my day.",
 "I answered a handful of questions as plainly as I could. The answers are below, lightly trimmed. After them is the plan I&rsquo;m actually following, with a little of the research behind it, and the three small things that sit on my windowsill and in my bag.",
]

QA = [
 ("Where is your game right now, compared to a year ago?",
  ["It objectively is in a better spot. I&rsquo;m driving the ball longer, getting more consistency with my irons. The game is more predictable. I know where I&rsquo;m at a little bit more.",
   "But in doing so, I&rsquo;ve found more gaps in my game, more places to improve, more things that I want to work on, and a desire for more consistency."]),
 ("What makes it frustrating?",
  ["When it gets really frustrating is knowing that I have a good shot in me. I&rsquo;m fully committed, and yet a minor tweak in body mechanics, or a slight change in the way that I approach the ball or stand against it squarely, throws things into just a little bit of a funk. It throws off a great approach, or ruins a fantastic drive, or pulls a putt a few feet to the left or the right."]),
 ("Tell me about a round that felt right.",
  ["I have yet to have a round where it all clicked just right. I&rsquo;m always facing down a double-bogey putt or chipping out of the rough or searching for a ball in the woods.",
   "But I&rsquo;ve had holes where I&rsquo;m really playing the game. I&rsquo;m really committing to the shot. I&rsquo;m focused, and I&rsquo;m stringing a couple of excellent shots together. And right now, for my game, I&rsquo;ll take it."]),
 ("What&rsquo;s the goal?",
  ["Break 80 consistently. I&rsquo;ve shot a 78 at Lions once, but from losing a ball and maybe a generous stroke or two, I&rsquo;m just not counting it. Doesn&rsquo;t feel right. I want to break 80 with one ball kept in play for all 18 holes. That&rsquo;s the goal, inshallah.",
   "I think it&rsquo;s just mindset and consistency and squaring up the face and keeping the ball in play. Not having one errant slice, or a wedge that flies the green. Just dial in the numbers and keep it all together.",
   "And oddly enough, the thing that really keeps me focused is a little Japanese Daruma doll. I&rsquo;ve written &ldquo;break 80&rdquo; underneath it and colored in one eye, and I put it on my windowsill and look at it every day."]),
 ("Why do you keep coming back when the game is unkind?",
  ["Landon Ashworth has been doing YouTube videos about getting back to scratch, and the thing he said that really stuck with me was making your body surrender to relentless practice. And so I have.",
   "I&rsquo;ve got some foot spray and a backyard chipping mat, and I&rsquo;m hitting the ball with about 5% power, over and over and over again. I&rsquo;m only focusing on contact: turning my hands over, finding the middle of the face, squaring it up, feeling my body, feeling my hands. And one thing will break. Either I do or my golf swing. And I&rsquo;m not going to quit before the miracle happens."]),
 ("What happens after a bad round?",
  ["Nothing. You just dust yourself off. Who cares? It&rsquo;s golf. This is a game to be enjoyed and cherished and loved.",
   "I get in the car, I turn on music, I call my wife and let her know I&rsquo;m on my way home, I have a great dinner, I feel fantastic. I love getting the exercise. It&rsquo;s fun to have a goal.",
   "And the second I break 80 with that one ball, I&rsquo;m going to have a new goal: to do it again, to shoot 75, mid-70s. Who knows? The goalposts are always going to be moving. But right now I have my eye on one very specific thing, and it keeps me coming back."]),
]

STEPS = [
 ("Pick one number and put it where you&rsquo;ll see it",
  "A Daruma doll is sold with blank eyes. You paint one eye when you set a goal and the second when you reach it, and the doll sits somewhere you&rsquo;ll see it every day until then. The tradition comes from Takasaki, in Japan, where families like the Nakatas at Daimonya still paint them by hand. Mine has one eye filled in and &ldquo;break 80&rdquo; written underneath, and it lives on the windowsill."),
 ("Make the rules honest",
  "One ball, all 18 holes, every putt holed. That&rsquo;s why the 78 at Lions doesn&rsquo;t count. A goal you can fudge is a goal you can&rsquo;t trust, and the whole point is to trust it when you finally sign the card."),
 ("Chase the process, not the score",
  "The score is the goal; the work is somewhere else. A 2022 meta-analysis of goal-setting research in sport found that process goals (what you do on each swing) had a much larger effect on performance than outcome goals (the result you want), and an earlier study of golfers by Kingston and Hardy found that training with process goals improved confidence and anxiety control. My process is small and boring on purpose: contact, a square face, the middle of the club."),
 ("Make your body surrender to relentless practice",
  "This is the line I took from Landon Ashworth. On the backyard mat it means hundreds of chips at about 5% power, with foot spray on the clubface so every ball leaves a mark showing exactly where it hit. No targets, no score, nothing but strike. It is dull, and it is the most useful thing I do."),
 ("Get deadly inside 50 yards",
  "The other half of the plan is the short game. I want to be deadly within 50 yards of the pin, so the work is distance and trajectory control. I practice with one wedge and change the height of the shot by moving the ball around in my stance."),
 ("Take the reps indoors",
  "I&rsquo;ve been hitting the simulators a ton. I played Bethpage Black on a sim enough to have the first hole memorized before I ever stood on it, and when I finally did, I made par. (If you&rsquo;re in Austin, here are <a href=\"/drops/austin-indoor-golf-simulators\">the indoor sims we like</a>.)"),
 ("Give your eyes a job before you putt",
  "If you take one thing from the research on routines, take this one. In a 2011 study, 22 elite golfers were split into two groups, and one was trained to hold a steady gaze on the back of the ball before and during the stroke, a skill researchers call the quiet eye, built into their pre-shot routine. Under pressure, that group holed more putts, and on the course they took 1.9 fewer putts per round. The wider evidence on routines is more mixed, so keep yours short and the same every time, and let it end with still eyes."),
 ("Keep the bag tight and the closet small",
  "I play 12 or 13 clubs and I know them really, really well. My bag is tight and tidy, and I walk most rounds. Same with clothes: I&rsquo;d rather have two excellent things than a closet full of things I never wear. When I put on the Sentinel pants, I know a great round is coming; the Manors trousers when the weather suits them; a handful of polos I don&rsquo;t stray from. Fewer choices on the first tee means less to think about over the ball. (Everything I play and wear is in <a href=\"/drops/whats-in-my-golf-closet\">What&rsquo;s in My Golf Closet</a>.)"),
 ("Leave the bad round in the parking lot",
  "Music on, call home, a great dinner. The round is over the moment the car starts. Who cares? It&rsquo;s golf."),
 ("Clear your head on purpose",
  "When I need to clear my head, I go back to the same few things: walking the round with the phone put away, a range session or a solo nine, or an early or late round when the course is quiet."),
 ("Expect the goalposts to move",
  "Break 80 with one ball. Then do it again. Then 75. The game doesn&rsquo;t end at a number, and that&rsquo;s the good news."),
]

P = [
 ("Daimonya", "Daruma doll", "via Daimonya&rsquo;s Amazon store", "https://daimonya.com/shop-for-daruma", "daruma.jpg",
  "Hand-painted in Takasaki by a family that has made them for five generations, in a dozen colors with different meanings. Paint the left eye when you set the goal. Write it on the bottom."),
 ("Rite in the Rain", "Golf Notebook No. 4", "$14.95", "https://www.riteintherain.com/no-4-golf-notebook", "notebook.jpg",
  "A 3.5 by 6 inch all-weather notebook, made in the USA, with pages for scores and stats, yardages for every club, and notes. Log the one-ball rounds here, with nothing fudged."),
 ("Nation Golf Co.", "Nation Golf Pencils (3)", "$4", "https://nationgolfco.com/products/perfecto-pitch-repair-ball-marker-combo-copy", "pencil.jpg",
  "Three blue pencils for the bag, from the San Clemente brand built on a grandfather&rsquo;s tournament. For the day you write down 79."),
]

CLOSE = [
 "One eye on the Daruma is still blank. That&rsquo;s fine. I&rsquo;ve got a tight bag, a backyard mat, a goal I can see from the kitchen and a game that is better than it was a year ago, with more gaps in it than ever. That&rsquo;s what better looks like.",
 "When it happens, I&rsquo;ll paint the other eye and pick a new number. Until then, I&rsquo;m going to keep trying. I&rsquo;m not going to quit before the miracle happens.",
]

SOURCES = [
 ("Vine, Moore &amp; Wilson, &ldquo;Quiet Eye Training Facilitates Competitive Putting Performance in Elite Golfers,&rdquo; <em>Frontiers in Psychology</em>, 2011", "https://www.frontiersin.org/articles/10.3389/fpsyg.2011.00008/full"),
 ("Goal-setting meta-analysis, <em>International Review of Sport and Exercise Psychology</em>, 2022", "https://www.tandfonline.com/doi/full/10.1080/1750984X.2022.2116723"),
 ("Kingston &amp; Hardy, &ldquo;Effects of Different Types of Goals on Processes That Support Performance,&rdquo; <em>The Sport Psychologist</em>, 1997", None),
 ("Daimonya, on how to use a Daruma doll", "https://daimonya.com/shop-for-daruma"),
 ("Landon Ashworth on YouTube", "https://www.youtube.com/@LandonAshworthDirects"),
]

RELATED = [
 ("/drops/break-80-kit", "The Break 80 Kit, Revisited", "22 things between you and 79"),
 ("/drops/whats-in-my-golf-closet", "What&rsquo;s in My Golf Closet", "the bag and the two pairs of trousers"),
 ("/drops/in-defense-of-the-slow-round", "In Defense of the Slow Round", "what you can control on a slow day"),
]

CSS = ('<style>/*TGI-B80NOTE*/section.products.b80[data-btk] .writeup-body{text-align:left!important}section.products.b80[data-btk] .writeup-body p{margin:0 0 16px}'
       '.b80-q{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#2D4A2B;margin:34px 0 10px}'
       '.b80-a p{font-family:var(--serif);font-size:19px;line-height:1.6}'
       '.b80-photo{margin:30px 0}.b80-photo img{width:100%;display:block}.b80-photo figcaption{margin-top:10px;text-align:left}'
       '.b80-steps{counter-reset:s;list-style:none;margin:10px 0 0;padding:0}.b80-steps li{counter-increment:s;position:relative;padding:0 0 22px 56px;margin:0}'
       '.b80-steps li:before{content:counter(s,decimal-leading-zero);position:absolute;left:0;top:2px;font-family:var(--mono);font-size:12px;letter-spacing:.1em;color:#fff;background:#2D4A2B;padding:4px 7px}'
       '.b80-steps h3{font-family:var(--serif);font-weight:600;font-size:21px;margin:0 0 6px}.b80-steps p{margin:0!important}'
       '.products-grid[data-n="3"]{grid-template-columns:repeat(3,minmax(0,1fr));max-width:1000px;margin:0 auto}'
       '@media(max-width:820px){.products-grid[data-n="3"]{grid-template-columns:1fr;max-width:440px}}'
       '.b80-src{font-family:var(--mono);font-size:10px;letter-spacing:.06em;line-height:1.8;opacity:.7;margin-top:22px}.b80-src a{border-bottom:1px solid currentColor}</style>\n')


def pq(q, who):
    return (f'\n<div class="pull-quote" style="margin:56px auto 24px">\n  <div class="pull-quote-inner">'
            f'&ldquo;{q}&rdquo;<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def prose(paras, tag=None, h2=None, anchor=None):
    hd = (f'    <div class="drop-tag grass">{tag}</div>\n' if tag else "") + (f'    <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n' if h2 else "")
    ps = "\n".join(p if p.startswith("<") else f"    <p>{p}</p>" for p in paras)
    return f'\n<section class="products b80" data-btk="coda" style="margin-top:8px;">\n  <div class="writeup-body">\n{hd}{ps}\n  </div>\n</section>\n'


def photo(f, alt, cap):
    return f'    <figure class="b80-photo"><img src="{IMG}/{f}" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>'


def qa_block():
    out = []
    photos = {1: photo("talk.jpg", "Lenny Harrington in a dark cap and black tee in his Austin backyard", "Backyard, Austin"),
              4: photo("wedge.jpg", "Lenny holding up a wedge with a worn, ball-marked face", "Where the work shows")}
    for i, (q, ans) in enumerate(QA):
        out.append(f'    <div class="b80-q">{q}</div>\n    <div class="b80-a">' + "".join(f"<p>{a}</p>" for a in ans) + "</div>")
        if i in photos: out.append(photos[i])
    return out


def card(b, n, price, url, img, copy):
    label = H.escape(H.unescape(re.sub(r"<[^>]+>", "", f"{b} {n}")), quote=True)
    return (f'<div class="product-card"><div class="product-gallery"><div class="pg-track"><div class="pg-frame"><img src="{IMG}/{img}" alt="{label}" loading="lazy" /></div></div></div>'
            f'<div class="product-body"><div class="product-brand">{b}</div><div class="product-name">{n} &middot; {price}</div>'
            f'<div class="product-desc">{copy}</div><a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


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
            {"@type": "ListItem", "position": 3, "name": "Not Before the Miracle", "item": URL}]},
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
  Not Before the Miracle</div>

<header class="drop-header">
  <h1>{H1}</h1>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated December 13, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>Chasing 79 with one ball</span><span class="dot"></span>
    <span>A field note, in my own words</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Lenny chipping on his backyard mat, and holding up a ball marker" fetchpriority="high" /></div></div>
"""
    body += prose(OPEN)
    body += prose(qa_block(), tag="In My Own Words", h2="Six Questions, Answered", anchor="in-my-own-words")
    body += pq("I&rsquo;m not going to quit before the miracle happens.", "Lenny Harrington")
    steps = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in STEPS)
    body += prose(["The plan, such as it is. Some of it comes from my own answers, some from research, and all of it is what I&rsquo;m actually doing.",
                   f'    <ol class="b80-steps">{steps}</ol>',
                   photo("pack.jpg", "Lenny in a white cap packing his black stand bag in the backyard", "Twelve or thirteen clubs, known well"),
                   ], tag="The Practical Guide", h2="How I&rsquo;m Going After 79", anchor="how-im-going-after-79")
    body += pq("Who cares? It&rsquo;s golf. This is a game to be enjoyed and cherished and loved.", "Lenny Harrington")
    cards = "\n".join(card(*p) for p in P)
    body += (f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">{len(P)} small things</div>\n'
             f'  <h2 class="products-hdr" id="small-things">The Windowsill and the Bag</h2>\n'
             f'  <p class="cat-kicker"><strong>Small objects.</strong>A doll to look at every day, a notebook for the honest rounds, and a pencil for the day it happens.</p>\n'
             f'    <div class="products-grid" data-n="{len(P)}">\n{cards}\n    </div>\n</section>\n')
    src = "<br>".join((f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' if u else t) for t, u in SOURCES)
    rel = "".join(f'<li style="padding:10px 0;border-bottom:.5px solid rgba(20,20,20,.2)"><a href="{u}">{t}</a> &mdash; {d_}</li>' for u, t, d_ in RELATED)
    body += prose(CLOSE + [photo("marker.jpg", "Lenny in a camo cap holding up a ball marker in his backyard", "For the day it happens"),
                           f'    <div class="b80-src"><strong>Sources.</strong><br>{src}</div>',
                           '    <div class="drop-tag grass" style="margin-top:34px">More Like This</div>',
                           f'    <ul style="list-style:none;padding:0;margin:10px 0 0;font-size:17px">{rel}</ul>'],
                  tag="The Last Word", h2="One Eye Still Blank", anchor="last-word")
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", above)
    bad = []
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("word " + w)
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)} ({len(txt.split())} words)")


if __name__ == "__main__":
    main("--apply" in sys.argv)
