#!/usr/bin/env python3
"""build-one-swing-thought.py — Field Note: One Swing Thought. 13 December 2026.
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
SLUG = "one-swing-thought"
OUT = ROOT / ("drops" if "--live" in sys.argv else "held-break-80-note") / f"{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/one-swing-thought"

TITLE = "One Swing Thought: Rebuilding My Golf Swing From Scratch"
DESC = ("A field note on quieting the running list of swing thoughts: baby swings on the back deck, the range in Round Rock, "
        "the sim at ATX Indoor Golf Club, and getting back to a single swing feel.")
H1 = "One Swing Thought"

LIST = ["I&rsquo;m lifting my head.", "Hit it inside out.", "Find the center of the face.", "Get compression.", "Turn my hands over.", "Hit down on the ball."]

ESSAY_A = [
 "That&rsquo;s the running thought in my head over every shot, that ceaseless monkey on my back. And it&rsquo;s the main problem with my game right now.",
 "My game is objectively in a better spot than it was a year ago. I&rsquo;m driving the ball longer. My irons are more consistent. I know where I&rsquo;m at a little bit more. But in doing that, I&rsquo;ve found more gaps, more places to improve, more things I want to work on.",
 "That&rsquo;s the frustrating part. I know I have a good shot in me. I&rsquo;m fully committed, and then a minor tweak in my body, or the way I stand over the ball, throws everything into a little bit of a funk. It throws off a great approach. It ruins a fantastic drive. It pulls a putt a few feet left or right.",
 "I&rsquo;ve never had a round where it all clicked. I&rsquo;m always facing down a double-bogey putt, or chipping out of the rough, or looking for a ball in the woods. But I&rsquo;ve had holes where I&rsquo;m really playing the game, committed and focused, stringing a couple of excellent shots together.",
 "So I&rsquo;m starting over. The point is to get back to a single swing feel, identify one swing thought and rebuild from scratch.",
]
PRACTICE = [
 "<h3>The back deck</h3>",
 "I&rsquo;ve got a golf mat on my back deck, and I just hit little baby swings, at about 5% power, over and over and over again. The whole point is to get my hands moving, find the center of the face and develop a feel. Some foot spray on the clubface shows exactly where each one hit. I&rsquo;m only focusing on contact: turning my hands over, finding the middle of the face, squaring it up, feeling my body, feeling my hands.",
 "PHOTO_SEQ",
 "<h3>The short game</h3>",
 "I want to be deadly within 50 yards of the pin, so the work is distance and trajectory. I practice with one wedge and change the height of the shot by moving the ball around in my stance.",
 "<h3>The sim</h3>",
 "I also practice at <a href=\"https://atxindoorgolfclub.com/\" target=\"_blank\" rel=\"noopener\">ATX Indoor Golf Club</a>, and I&rsquo;ve been hitting the simulators a ton. On TrackMan I work one number at a time. Lately that&rsquo;s been driver path and face-to-path. It&rsquo;s also how I had the first hole at Bethpage Black memorized before I ever played it.",
 "SIMGUIDE",
 "<h3>The range</h3>",
 "When I want to hit full swings, I go to the driving range in Round Rock: <a href=\"https://drivingrangerr.com/\" target=\"_blank\" rel=\"noopener\">The Driving Range</a> on Greenlawn Boulevard. It&rsquo;s 35 acres built only for practice, with no course attached. The tee is all grass, with targets from 40 to 300 yards, and the wedge range has its own grass tee. There&rsquo;s a chipping green with a bunker and a free putting green too.",
 "It&rsquo;s lit until 10:30pm every night, so it works after a day of work. Buckets ran $10 to $19.75 when we last checked, plus $2 on weekends and after 5pm. It&rsquo;s our top pick in <a href=\"/drops/8-best-practice-facilities-around-austin\">the Austin practice facilities guide</a>.",
 "The range is where the baby swings from the deck have to turn into a full swing, with the same feel and the same one thought.",
 "PHOTO_DRIVE",
]
BASELINE = [
 ("Name the list.", "Every thought that shows up over the ball. Mine are at the top of this page."),
 ("Start small.", "Baby swings on the deck mat until the foot spray says center of the face, again and again."),
 ("One number at a time.", "On the sim, pick one TrackMan number and leave the rest alone."),
 ("Then full swings.", "The range in Round Rock, with the same feel from the deck."),
 ("Take one thought to the course.", "Not six. One."),
]
WHY = [
 "There&rsquo;s some research behind wanting fewer thoughts. In a 2002 study by Sian Beilock and colleagues, experienced golfers putted better when a second task pulled their attention away from the stroke than when they were told to pay attention to each step of it. Thinking through the mechanics broke up a skill they already had. (Beginners showed the opposite pattern, which makes sense: they don&rsquo;t have the skill yet.)",
 "Where you point the one thought seems to matter too. In a 1999 study by Gabriele Wulf and colleagues, beginners hitting pitch shots were more accurate when they focused on the swing of the club than when they focused on the swing of their arms. A few lines on my list are about my body (my head, my hands). A few are about the club and the ball (the center of the face, compression). That&rsquo;s a good place to start cutting.",
]
ESSAY_C = [
 "Landon Ashworth has been making <a href=\"https://www.youtube.com/@LandonAshworthDirects\" target=\"_blank\" rel=\"noopener\">videos about getting back to scratch</a>, and the thing that stuck with me was making your body surrender to relentless practice. One thing will break, either me or my golf swing. I&rsquo;m not going to quit before the miracle happens.",
 "And when a round goes badly? Nothing. You dust yourself off. Who cares? It&rsquo;s golf. This is a game to be enjoyed and cherished and loved. I get in the car, turn on music, call my wife to tell her I&rsquo;m on my way home, and have a great dinner. I love getting the exercise.",
 "I do have a goal: break 80 with one ball kept in play for all 18 holes. The second I do it, I&rsquo;ll want to do it again, then shoot 75. The goalposts are always going to move. Right now I have my eye on one very specific thing, and it keeps me coming back.",
]
SOURCES = [
 ("Beilock, Carr, MacMahon &amp; Starkes, &ldquo;When Paying Attention Becomes Counterproductive,&rdquo; <em>Journal of Experimental Psychology: Applied</em>, 2002", "https://pubmed.ncbi.nlm.nih.gov/12009178/"),
 ("Wulf, Lauterbach &amp; Toole, &ldquo;The Learning Advantages of an External Focus of Attention in Golf,&rdquo; <em>Research Quarterly for Exercise and Sport</em>, 1999", "https://doi.org/10.1080/02701367.1999.10608029"),
]

CSS = ('<style>/*TGI-GOODSHOT*/section.products.b80[data-btk] .writeup-body{text-align:left!important;max-width:680px;margin:0 auto}'
       'section.products.b80[data-btk] .writeup-body p{font-family:var(--serif);font-size:20px;line-height:1.65;margin:0 0 20px}'
       'section.products.b80[data-btk] .writeup-body h3{font-family:var(--serif);font-weight:600;font-size:24px;margin:34px 0 10px}.osw-list{list-style:none!important;padding:0!important;margin:6px 0 30px!important;font-family:var(--serif);font-size:clamp(26px,3.4vw,38px)!important;line-height:1.3;color:#2D4A2B}.osw-list li{margin:0 0 4px;list-style:none!important;font-size:inherit!important}.osw-list li::marker{content:''}.osw-list li s{text-decoration-thickness:2px;opacity:.6}.osw-steps{counter-reset:s;list-style:none!important;padding:0!important;margin:8px 0 0!important}.osw-steps li{counter-increment:s;position:relative;padding:0 0 18px 52px;list-style:none!important;font-family:var(--serif);font-size:19px;line-height:1.55}.osw-steps li::marker{content:''}.osw-steps li:before{content:counter(s);position:absolute;left:0;top:2px;width:34px;height:34px;border-radius:50%;background:#2D4A2B;color:#fff;font-family:var(--mono);font-size:13px;display:flex;align-items:center;justify-content:center}.osw-steps strong{display:block;font-size:22px}.osw-guide{display:block;border:1px solid #2D4A2B;background:#E8E2D6;padding:18px 22px;margin:6px 0 26px;text-decoration:none;color:#1a1a1a}.osw-guide:hover{background:#dfe6d9}.osw-guide-k{display:block;font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#2D4A2B;margin-bottom:6px}.osw-guide-t{display:block;font-family:var(--serif);font-weight:600;font-size:22px;line-height:1.25}.osw-guide-d{display:block;font-family:var(--serif);font-size:16px;opacity:.8;margin-top:4px}.osw-src{font-family:var(--mono);font-size:10px;letter-spacing:.06em;line-height:1.8;opacity:.7;margin-top:18px}.osw-src a{border-bottom:1px solid currentColor}.b80-photo.wide{margin:34px -60px}@media(max-width:820px){.b80-photo.wide{margin:30px 0}}.b80-photo{margin:34px 0}.b80-photo img{width:100%;display:block}.b80-photo figcaption{margin-top:10px;text-align:left}</style>\n')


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
            {"@type": "ListItem", "position": 3, "name": "One Swing Thought", "item": URL}]},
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
  One Swing Thought</div>

<header class="drop-header">
  <h1>{H1}</h1>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; December 13, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>A field note</span><span class="dot"></span>
    <span>Rebuilding a swing from scratch</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Three swings: Lenny on a Texas tee at sunset, at the top of his backswing at Sedgewood, and in a red polo at LumberJack National" fetchpriority="high" /></div></div>
"""
    lst = '<ul class="osw-list">' + "".join(f"<li><s>{x}</s></li>" for x in LIST) + "</ul>"
    body += prose([lst] + ESSAY_A)
    body += pq("That ceaseless monkey on my back.", "Lenny Harrington")
    seq = ('    <figure class="b80-photo wide"><img src="' + IMG + '/deck-sequence.jpg" alt="Five frames of Lenny hitting a baby swing on the golf mat on his back deck, from address to finish" loading="lazy" />'
           '<figcaption class="ig-cap">Baby swings on the back deck, Austin</figcaption></figure>')
    guide = ('<a class="osw-guide" href="/drops/austin-indoor-golf-simulators"><span class="osw-guide-k">Field Guide</span>'
             '<span class="osw-guide-t">Every Indoor Golf Simulator in Austin, Ranked</span><span class="osw-guide-d">Where to hit when you want TrackMan numbers, a 24/7 door code or a BYOB bay &rarr;</span></a>')
    rep = {"SIMGUIDE": guide, "PHOTO_SEQ": seq, "PHOTO_DRIVE": photo("drive.jpg", "Lenny in a white tee and black shorts watching his drive at sunset", "Jimmy Clay, Austin")}
    body += prose([rep.get(p, p) for p in PRACTICE], tag="Rebuilding", h2="What Practice Looks Like", anchor="practice")
    steps = '<ol class="osw-steps">' + "".join(f"<li><strong>{h}</strong>{d_}</li>" for h, d_ in BASELINE) + "</ol>"
    body += prose([steps], tag="The Rebuild", h2="Getting Back to Baseline", anchor="baseline")
    src = "<br>".join(f'<a href="{u}" target="_blank" rel="noopener">{x}</a>' for x, u in SOURCES)
    body += prose(WHY + [f'<div class="osw-src"><strong>Sources.</strong><br>{src}</div>'], tag="Why It Works", h2="Fewer Thoughts, Better Shots", anchor="why-one-thought")
    body += pq("Who cares? It&rsquo;s golf. This is a game to be enjoyed and cherished and loved.", "Lenny Harrington")
    body += prose(ESSAY_C + [photo("stella.jpg", "Lenny putting at the Sedgewood Club with Stella, a golden mixed lab, sitting on the green", "Sedgewood, with Stella")],
                  tag="The Long Game", h2="Why I Keep Coming Back", anchor="coming-back")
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
