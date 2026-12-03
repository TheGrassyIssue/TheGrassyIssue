#!/usr/bin/env python3
"""build-guest-guide-sounder.py — Guest Field Guide No. 02: London, according to Sounder. 30 November 2026.
SOURCE: Jon Davie's intake answers (research/guest-london-sounder/answers.md). His words are kept word for word, trimmed;
square brackets mark our edits (Lincoln Castle holds Magna Carta, not the Domesday Book; "worth" and the unverified
Big Ben distance cut; Rye's Jubilee hole count dropped because sources disagree). Facts checked 30 Nov 2026
(research/guest-london-sounder/facts.md). Photos: Jon's Drive folder (RND, Addington, Highgate by Ben Ingham), Sounder,
Wikimedia Commons (research/guest-london-sounder/commons/meta.json). Products: soundergolf.com/en-us, USD, 30 Nov 2026.
Reuses the CSS and helpers of build-guest-guide-sloat.py. No FAQ.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
exec((ROOT / "build-guest-guide-sloat.py").read_text(encoding="utf-8").split('if __name__ == "__main__":')[0])

SLUG = "guest-field-guide-london-sounder"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/guest-london-sounder"
TITLE = "London, According to Sounder: Where the Brand Plays, Eats and Drinks"
DESC = ("Guest Field Guide No. 02. Jon Davie of Sounder on London golf by train: Highgate, The Addington, Rye and "
        "New Zealand, a country membership at Royal North Devon, the pubs after the round, and an interview.")
H1 = "London, According to Sounder"
FR = json.loads((ROOT / "research/guest-london-sounder/frames.json").read_text(encoding="utf-8"))
# the olive and navy studio shots sit in "The Bag" band, so the product card keeps the other two (no repeats)
FR["bag"] = [f for f in FR["bag"] if not f.endswith(("p-bag-1.jpg", "p-bag-3.jpg"))]
BI = "Ben Ingham for Sounder"
CSS = CSS.replace("</style>", '.gg-rest.noimg{grid-template-columns:1fr}.gg-rest.noimg .gg-rt{max-width:760px}'
                  '.gg-sold{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:#8a3b2a}'
                  '.gg-was{text-decoration:line-through;opacity:.55;margin-left:4px}'
                  '/*SOUNDER-DEC3*/.drop-header .gg-kick{text-align:center}.gg-dek{font-size:clamp(20px,2.2vw,25px)!important;max-width:820px!important;margin:16px auto 18px!important}'
                  '.gg-top{padding-top:44px!important}.gg-idea{max-width:860px;margin:0 auto;text-align:left}.gg-idea .drop-tag{display:table;margin:0 auto 14px}.gg-idea p{font-size:19px;line-height:1.7;margin:0 0 14px}'
                  '.gg-guide2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.05fr);gap:16px;max-width:1240px;margin:40px auto 0;align-items:center}'
                  '.gg-guide2 figure{margin:0}.gg-guide2 img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}.gg-guide2 figcaption{font-family:var(--mono);font-size:9.5px;letter-spacing:.08em;text-transform:uppercase;opacity:.55;margin-top:7px}'
                  '.gg-gtext{padding:0 6px 0 22px;text-align:left}.gg-gtext .drop-tag{margin-bottom:12px}.gg-gtext h3{font-family:var(--serif);font-weight:600;font-size:clamp(26px,2.4vw,32px);margin:0 0 14px}'
                  '.gg-gq{font-family:var(--serif);font-size:clamp(20px,1.8vw,23px);line-height:1.5;margin:0 0 16px;color:#2D4A2B}.gg-gb{font-size:17px;line-height:1.7;margin:0 0 12px}.gg-gl{font-family:var(--mono);font-size:11px;letter-spacing:.08em;margin:0}'
                  '@media(max-width:900px){.gg-guide2{grid-template-columns:1fr 1fr}.gg-gtext{grid-column:1/-1;padding:8px 0 0}}'
                  '.gg-course p{font-size:18px!important;line-height:1.7}@media(min-width:821px){.gg-course{grid-template-columns:70px minmax(0,1fr) minmax(0,520px)!important;gap:30px!important}.gg-rest{grid-template-columns:minmax(0,340px) minmax(0,1fr)!important;gap:30px!important}}'
                  '.gg-hit .v{font-size:19px!important}.gg-rt .t{font-size:19px!important}.gg-rt b{font-size:24px!important}.gg-rest{padding:24px 0!important}'
                  '.gg-spot b{font-size:21px!important}.gg-spot span.t{font-size:17.5px!important;line-height:1.6}'
                  '.gg-iv{max-width:1100px!important}.gg-iv .gg-q,.gg-iv .gg-a,.gg-iv h3{max-width:860px!important}.gg-q{font-size:22px!important;margin:30px auto 10px!important}.gg-a p{font-size:18.5px!important;line-height:1.72!important}'
                  '.gg-iv .gg-band{max-width:1100px;margin:28px auto 8px}.gg-iv .pull-quote{margin:44px auto 10px!important}'
                  '.writeup-body p{font-size:18.5px;line-height:1.7}.cat-kicker{font-size:17px}</style>')

# ---------- WHERE WE PLAY ----------
COURSES = [
 ("01", "Highgate Golf Club", "Highgate, north London &middot; members&rsquo; club &middot; 18 holes",
  "Because it&rsquo;s home. Basically the closest course to central London.",
  "13. A short dog leg par 4 that&rsquo;s all about finding the right angle. Hit the right tee shot and it&rsquo;s a birdie chance; chicken out and you can rack up a big number.",
  "Looks easy on the scorecard, but don&rsquo;t be fooled by the yardage.",
  'Founded 1904, on the edge of Hampstead Heath; a short, hilly parkland course. Visitors with a handicap can book Monday, Tuesday, Thursday and Friday; weekends are members and guests. <a href="https://www.highgategc.co.uk/" target="_blank" rel="noopener">highgategc.co.uk</a>',
  [("hg-1.jpg", "A golfer and his trolley in low evening sun on a fairway at Highgate Golf Club", f"Highgate &middot; {BI}"),
   ("hg-2.jpg", "Highgate Golf Club from the air, with the City of London skyline on the horizon", "Highgate from above &middot; Highgate Golf Club")]),
 ("02", "Royal North Devon", "Westward Ho!, Devon &middot; five hours west &middot; 18 holes",
  "Admittedly it&rsquo;s a five hour drive, so it&rsquo;s not technically in London. But [I&rsquo;m] proud to be a country member here. Feels like a home away from home, and despite the Royal prefix, it&rsquo;s the least pretentious place you could possibly imagine. [England&rsquo;s oldest links,] played over common land shared with sheep, horses, dog walkers, surfers and families heading to the beach.",
  "The 5th. Beautiful par 3 surrounded by a necklace of riveted links bunkers. When you reach the green you get the full sea view for the first time in the round.",
  "Avoid the sea rushes at all costs.",
  'Founded in 1864 on Northam Burrows, the oldest links course in England. Visitors book online up to 30 days ahead. <a href="https://www.royalnorthdevongolfclub.co.uk/" target="_blank" rel="noopener">royalnorthdevongolfclub.co.uk</a>',
  [("rnd-a.jpg", "A flag on a green at Royal North Devon with the sea and headland behind", f"Royal North Devon &middot; {BI}"),
   ("rnd-b.jpg", "A golfer blasting out of a riveted bunker at Royal North Devon", f"Royal North Devon &middot; {BI}")]),
 ("03", "The Addington", "Croydon, south London &middot; heathland &middot; 18 holes",
  "A heathland classic, lovingly restored by our good friend Ryan Noades.",
  "12. A rollercoaster par 5 with risk-reward calculations on every shot.",
  "Another one for the train. Forget battling the South London traffic: it&rsquo;s only a short taxi ride from the distinctly unglamorous station at East Croydon.",
  'J.F. Abercromby and H.S. Colt laid it out in 1913; restoration began in 2020 under managing director Ryan Noades, whose family owns the club. Visitors book online, any day. <a href="https://addingtongolf.com/" target="_blank" rel="noopener">addingtongolf.com</a>',
  [("add-a.jpg", "The wooden footbridges of The Addington in golden light", f"The Addington &middot; {BI}"),
   ("add-b.jpg", "A tee at The Addington looking down the fairway toward a footbridge", f"The Addington &middot; {BI}")]),
]
SPECIAL = [
 ("04", "Rye Golf Club", "Camber, East Sussex &middot; private links",
  "Old school links golf, two balls only, and anything more than 3 hours for a round is considered unacceptable. Get the 07.30 train from London, make the first tee for 10am, jacket and tie for lunch at 1, afternoon round at 3, back in London for 8pm.",
  None, "Don&rsquo;t miss the Jubilee course.",
  'Founded 1894. All play is two-ball, foursomes preferred in the morning. Visitors realistically need a member&rsquo;s introduction. About 70 minutes from St Pancras, changing at Ashford, then a taxi. The Jubilee is the club&rsquo;s shorter second course, on ground the receding sea left behind. <a href="https://www.ryegolfclub.co.uk/" target="_blank" rel="noopener">ryegolfclub.co.uk</a>',
  [("rye-a.jpg", "Two golfers in silhouette on a tee at Rye", "Rye &middot; Sounder"),
   ("rye-b.jpg", "Rye's links in late light: rough, a green and the dunes running toward the hills", "The links &middot; Rye Golf Club")]),
 ("05", "New Zealand Golf Club", "Woodham, Surrey &middot; private heathland",
  "Not as well known as some of its Surrey neighbours, but that&rsquo;s why you may find yourself being the only four ball on the course.",
  None, "Another one to tackle by train, not least so you can enjoy a proper lunch and explore the club&rsquo;s legendary wine list.",
  'Opened 1895, laid out by Samuel Mure Fergusson. Some weekday visitor play by arrangement with the office, none at weekends. West Byfleet station, on the Waterloo line, is about a mile away. <a href="https://www.nzgc.org/" target="_blank" rel="noopener">nzgc.org</a>',
  [("nz-1.jpg", "Morning sun rising over a fairway and pines at New Zealand Golf Club", "New Zealand &middot; Sounder")]),
]

# ---------- AFTER THE ROUND ----------
AFTER = [
 ("Eat", [
   ("Red Lion &amp; Sun", "North Road, Highgate Village", "Gastro pub in Highgate, 5 mins from the golf club. Sunday roasts and a table by the open fire after a winter round."),
   ("Noble Rot", "51 Lamb&rsquo;s Conduit Street, Bloomsbury", "Simple British food and a serious wine list, with a casual wine bar at the front and a more formal restaurant out back."),
   ("The Tamil Prince", "Hemingford Road, Islington", "A north London pub converted into a top-quality Indian restaurant. Book ahead, or they open for breakfast if you can&rsquo;t get a table for dinner.")]),
 ("Drink", [
   ("The Wrestlers", "North Road, Highgate", "Highgate is pretty gentrified these days, but the Wrestlers remains a proper pub, and a short walk from the golf club."),
   ("The Southampton Arms", "Highgate Road, Kentish Town end", "Cask beers and ciders from independent breweries all over the UK."),
   ("The terrace at Highgate", "Highgate Golf Club", "Overlooking the 18th green, watching the sun set over the north London suburbs and matches reaching a conclusion in front of you.")]),
 ("Hang out", [
   ("Urban Golf", "James Day&rsquo;s indoor golf venue", "The UK&rsquo;s original indoor golf venue, and our office, clubhouse and spiritual home.<span class=\"gg-facts\" style=\"display:block;margin-top:6px\">Opened in Soho in 2004. The Smithfield site closed in July 2026; a new flagship near St Paul&rsquo;s was due this autumn, so check <a href=\"https://urbangolf.co.uk/\" target=\"_blank\" rel=\"noopener\">urbangolf.co.uk</a> before you go.</span>"),
   ("Coal Drops Yard", "King&rsquo;s Cross", "We used to go to raves here when we first moved to London 30 years ago. Now it&rsquo;s all bars, restaurants and boutiques in restored warehouse buildings."),
   ("London Museum", "West Smithfield", "Re-launched at a new site in the old Smithfield Market, [it] tells the story of the world&rsquo;s greatest city from the Romans through to today.<span class=\"gg-facts\" style=\"display:block;margin-top:6px\">Opened November 28, 2026, in the restored General Market. Free, with timed tickets.</span>")]),
 ("Visit", [
   ("The Hampstead Heath ponds", "Year-round, outdoor, unheated", "A delight in summer, a serious undertaking in winter.<span class=\"gg-facts\" style=\"display:block;margin-top:6px\">The Men&rsquo;s and Ladies&rsquo; ponds open all year; the Mixed Pond is seasonal.</span>"),
   ("Lamb&rsquo;s Conduit Street", "Bloomsbury", "Home to our founder Cathal&rsquo;s store Folk, one of a dozen or so independent retailers, coffee shops, galleries and restaurants (as well as Noble Rot, see above)."),
   ("Lincoln", "Under two hours by train", "A medieval walled city dominated by the enormous cathedral, with a proper castle that&rsquo;s home to an original [1215 Magna Carta]. All this, yet it&rsquo;s mysteriously devoid of the tourists you&rsquo;ll find in better known places like Bath or York.<span class=\"gg-facts\" style=\"display:block;margin-top:6px\">Direct LNER trains from King&rsquo;s Cross take just under two hours. The cathedral was begun in 1072 and rebuilt in Gothic style from the 1190s.</span>")]),
]
SP = {"The Hampstead Heath ponds": ("sp-pond.jpg", "The Highgate Men's Pond on Hampstead Heath under a summer sky", "Highgate Men&rsquo;s Pond &middot; Bloodholds, CC BY-SA 4.0"),
      "Lamb&rsquo;s Conduit Street": ("sp-lcs.jpg", "Shopfronts on Lamb's Conduit Street", "Lamb&rsquo;s Conduit Street &middot; Thomas Woodtli, CC BY-SA 2.0"),
      "Lincoln": ("sp-lincoln.jpg", "The west front of Lincoln Cathedral", "Lincoln Cathedral &middot; Colin Smith, CC BY-SA 2.0")}
RIMG = {
 "Red Lion &amp; Sun": [("r-rls-1.jpg", "Roast beef and Yorkshire pudding by the open fire at the Red Lion and Sun"), ("r-rls-2.jpg", "A spaniel in the open front door of the Red Lion and Sun"),
                         ("r-rls-3.jpg", "The Red Lion and Sun and its front garden tables in the sun"), ("r-rls-4.jpg", "Oysters, lemon and a pint of stout at the Red Lion and Sun")],
 "Noble Rot": [("r-noble-1.jpg", "Red banquettes and set tables in the dining room at Noble Rot"), ("r-noble-2.jpg", "The open fire in the bar at Noble Rot"),
               ("r-noble-3.jpg", "Burgundy bottles lit on the back bar at Noble Rot"), ("r-noble-4.jpg", "A candlelit table for two under prints at Noble Rot")],
 "The Tamil Prince": [("r-tamil-1.jpg", "Whole fried fish, dosa and prawns on the table at The Tamil Prince"), ("r-tamil-2.jpg", "A full spread of curries and breads at The Tamil Prince"),
                      ("r-tamil-3.jpg", "The teal dining room at The Tamil Prince"), ("r-tamil-4.jpg", "Bar stools at the window counter of The Tamil Prince")],
 "The Wrestlers": [("r-wr-1.jpg", "A table by the inglenook fire at The Wrestlers"), ("r-wr-2.jpg", "The bar and hand pumps at The Wrestlers"),
                   ("r-wr-3.jpg", "Ale pump clips on the bar at The Wrestlers"), ("r-wr-4.jpg", "Sun through the leaded windows of The Wrestlers")],
 "The Southampton Arms": [("r-sa-1.jpg", "The Ale, Cider, Meat sign on the Southampton Arms"), ("r-sa-2.jpg", "The front of the Southampton Arms on Highgate Road")],
 "The terrace at Highgate": [("r-hgt-1.jpg", "The 18th green at Highgate Golf Club in golden hour"), ("r-hgt-2.jpg", "The 18th fairway running up to the clubhouse at Highgate"),
                             ("r-hgt-3.jpg", "A golfer walking a Highgate fairway in evening light")],
}
RCRED = {"Red Lion &amp; Sun": "Photos: Red Lion &amp; Sun",
         "Noble Rot": "Photos: Noble Rot",
         "The Tamil Prince": "Photos: The Tamil Prince &middot; Breakfast is weekends only, 8:30 to 10:30am.",
         "The Wrestlers": "Photos: The Wrestlers",
         "The Southampton Arms": "Photos: Ewan Munro, CC BY-SA 2.0",
         "The terrace at Highgate": "Photos: Highgate Golf Club"}
HO = {"Urban Golf": ("sp-urban.jpg", "A golfer at address in front of a simulator screen at Urban Golf", "Urban Golf"),
      "Coal Drops Yard": ("sp-cdy.jpg", "The kissing roofs over Coal Drops Yard at King's Cross", "Coal Drops Yard &middot; ClemRutter, CC BY-SA 4.0"),
      "London Museum": ("sp-museum.jpg", "The domed hall of the new London Museum in the old General Market at West Smithfield", "London Museum")}


def hoimg(n):
    f, a, c = HO[n]
    return f'<figure style="margin:0 0 10px"><img src="{IMG}/{f}" alt="{a}" loading="lazy" style="width:100%;aspect-ratio:4/5;object-fit:cover;display:block" /><figcaption class="gg-cap">{c}</figcaption></figure>'



def after():
    rows = []
    for h in ("Eat", "Drink"):
        for n, w, t in dict(AFTER)[h]:
            imgs = RIMG.get(n, [])
            g = "".join(f'<img src="{IMG}/{f}" alt="{a}" loading="lazy" />' for f, a in imgs)
            gal = f'<div class="gg-rimgs" data-n="{len(imgs)}">{g}</div>' if imgs else ""
            rows.append(f'<div class="gg-rest{"" if imgs else " noimg"}"><div class="gg-rt"><span class="gg-kind">{h}</span><b>{n}</b><span class="w">{w}</span>'
                        f'<span class="t">&ldquo;{t}&rdquo;</span><span class="gg-cap">{RCRED.get(n, "")}</span></div>{gal}</div>')
    def q(t):  # quote Jon's line, keep our mono note outside the quote marks
        i = t.find('<span class="gg-facts"')
        return f"&ldquo;{t}&rdquo;" if i < 0 else f"&ldquo;{t[:i]}&rdquo;{t[i:]}"
    ho = "".join(f'<div class="gg-spot">{hoimg(n)}<b>{n}</b><span class="w">{w}</span><span class="t">{q(t)}</span></div>' for n, w, t in dict(AFTER)["Hang out"])
    vi = "".join(f'<div class="gg-spot">{spimg(n)}<b>{n}</b><span class="w">{w}</span><span class="t">{q(t)}</span></div>' for n, w, t in dict(AFTER)["Visit"])
    return ('<div class="gg-rests">' + "".join(rows) + '</div>'
            '<div class="gg-col" style="margin-top:30px"><h3>Hang out</h3><div class="gg-cols" style="margin-top:0">' + ho + '</div></div>'
            + '<div class="gg-col" style="margin-top:30px"><h3>Visit</h3><div class="gg-cols" style="margin-top:0">' + vi + '</div></div>')


# ---------- INTERVIEW ----------
IV = [
 ("The game and you", [
  ("How did you get hooked on golf?",
   ["10 or 11, dropped off at the course with my little brother, [to] play 54 holes before mum picked us up when it got dark.",
    "Like a lot of people [I] got distracted by teenage life and college, then moving to London and starting a career and a family. Hardly played in my 20s, picked it up again in my 30s and now fully hooked again&hellip; not least as it&rsquo;s the only sport I can still get better at."], None),
 ]),
 ("Your people", [
  ("Who&rsquo;s in your regular group, and how did you all find each other?",
   ["James and Cathal, the co-founders of Sounder, plus our good mates Matt, an American lawyer called John and a couple of others.",
    "We all met at Urban Golf, the indoor golf centre that James opened in central London back in 2004, and now we&rsquo;re all members at the same golf club."], None),
  ("Who made you feel like you belonged in golf?",
   ["I learnt to play at a small club in Devon. Junior membership was only about &pound;25 a year, and it had no pretensions, so we never really felt like we didn&rsquo;t belong.",
    "I think that&rsquo;s one of the great things about golf in the UK. It&rsquo;s accessible and affordable, and while we&rsquo;re lucky enough to enjoy world-class heathland and links golf, there are literally thousands of clubs like the place I started, where everyone is welcome."], None),
 ]),
 ("Your style", [
  ("What&rsquo;s your on-course uniform?",
   ["Our Play Well Polo and Good Walk shorts, then a single strap bag and 9 or 10 clubs."], None),
 ]),
 ("Your place", [
  ("What does your home course feel like at your favourite time of day?",
   ["Highgate is perfect for a midweek after-work round in the summer. It&rsquo;s easy for everyone to get to, we congregate on the terrace or on the putting green, no tee times and at least four options for starting holes if there&rsquo;s even a hint of a queue on the first.",
    "Lots of little loops so you can play five holes, nine holes, 13 holes, 16 holes or a full 18. The half-way house is an honesty bar, which you can visit three times, dogs are welcome and it&rsquo;s close enough to leave the car and walk home."], None),
 ]),
 ("Your brand", [
  ("What&rsquo;s the piece you&rsquo;re proudest of, and what&rsquo;s the story behind it?",
   ["Our golf bag is a favourite, designed from scratch and hand-made in England at a specialist leather workshop.",
    "It would have been so much easier to add our logo to an import from the far east, or to collab with a bag brand. But then the best things in life aren&rsquo;t easy, are they?"], None),
 ]),
]
IVB = {
 "The game and you": [("b-rnd1.jpg", "Rolling links fairways at Royal North Devon", f"Royal North Devon &middot; {BI}"),
                      ("b-rnd-s.jpg", "Two golfers carrying their bags across a links at sunset", "Westward Ho! &middot; Sounder"),
                      ("b-links-s.jpg", "Mist over links ground at dawn", "A Devon links at dawn &middot; Sounder")],
 "Your people": [("b-urban-1.jpg", "Friends on the sofas in front of a simulator screen at Urban Golf", "Urban Golf"),
                 ("b-firsttee.jpg", "Four golfers with carry bags on a links at sunrise", "First tee &middot; Sounder"),
                 ("b-urban-4.jpg", "Pints being poured at the Urban Golf bar", "Urban Golf")],
 "Your style": [("b-trevose.jpg", "A golfer in an olive Sounder polo on a links", "Trevose &middot; Sounder"),
                ("b-pacmach.jpg", "A golfer in a red Pac Mach jacket and beanie on a beach at dusk", "Pac Mach &middot; Sounder")],
}
# green pull quotes inside the interview, after these groups (Jon's words, verbatim)
IVPQ = {
 "The game and you": ("Dropped off at the course with my little brother, [to] play 54 holes before mum picked us up when it got dark.", "Jon Davie, on starting out"),
 "Your people": ("There are literally thousands of clubs like the place I started, where everyone is welcome.", "Jon Davie"),
 "Your place": ("The half-way house is an honesty bar, which you can visit three times.", "Jon Davie, on Highgate"),
}


def interview():
    out = []
    for grp, qs in IV:
        out.append(f"<h3>{grp}</h3>")
        for q, a, who in qs:
            out.append(f'<div class="gg-q">{q}</div><div class="gg-a">' + "".join(f"<p>{p}</p>" for p in a) + "</div>")
        if grp in IVB:
            b = band(IVB[grp])
            if len(IVB[grp]) == 2:
                b = b.replace('class="gg-band"', 'class="gg-band" style="grid-template-columns:repeat(2,minmax(0,1fr))"', 1)
            out.append(b)
        if grp in IVPQ:
            out.append(pq(*IVPQ[grp]))
    return '<div class="gg-iv">' + "".join(out) + "</div>"


# ---------- FAVORITE PIECES ----------
SU = "https://soundergolf.com/en-us/products/"
PIECES = [
 ("grenson", "the-sounder-x-grenson-golf-shoe", "Sounder x Grenson Golf Shoe", "$659", None, True,
  "Hand-made by Grenson in Northampton: Goodyear welted, leather sole. White and tan, both sold out in every size."),
 ("eden", "eden-base-layer-with-pointelle-star-mid-grey-melange", "Eden Knit, Mid Grey", "$100", "$166", False,
  "Jon wears it as a base layer. Cotton and cashmere, with the pointelle star on the chest."),
 ("bag", "the-sounder-golf-bag-olive-tan", "The Sounder Golf Bag", "$526", None, True,
  "Waxed canvas and Italian veg-tanned leather, made in England in small batches. Four colorways, all sold out."),
 ("capri", "capri-collar-polo-mint-natural", "Capri Collar Polo, Mint", "$74", "$114", False,
  "Organic cotton jersey with an open Capri collar, made in Portugal."),
 ("pacmach", "pac-mach-jacket-sea-blue-ripstop", "Pac Mach Jacket, Sea Blue", "$127", "$193", False,
  "Recycled ripstop shell that packs into its own bag. Medium to XXL left."),
]


def piece(k, h, name, price, was, sold, why):
    fr = FR[k]
    label = esc_attr(f"Sounder {name}")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{label} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>' for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>' for j in range(len(fr)))
    nav = (f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
           f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div>') if len(fr) > 1 else ""
    pr = price + (f'<span class="gg-was">{was}</span>' if was else "")
    so = '<div class="gg-sold">Sold out</div>' if sold else ""
    return (f'<div class="product-card" id="p-{k}" data-frames="{len(fr)}"><div class="product-gallery"><div class="pg-track">{imgs}</div>{nav}</div>'
            f'<div class="product-body"><div class="product-brand">Sounder</div><div class="product-name">{name} &middot; {pr}</div>{so}'
            f'<div class="product-desc">{why}</div><a href="{SU}{h}" target="_blank" rel="noopener" class="product-link">{"See it" if sold else "Shop"} &#8599;</a></div></div>')


HITS = [("Handicap", "8. &ldquo;I&rsquo;m definitely the weak link in the Sounder line-up.&rdquo;"),
        ("Walk or ride", "Walk. Always walk. &ldquo;Most places in England will only let you ride if you have a letter from a doctor.&rdquo;"),
        ("Club you&rsquo;d keep", "Scotty Cameron Studio 2.5"),
        ("Dream course", "The Old Course, St Andrews. &ldquo;Never gets tired, no matter how many times you&rsquo;re lucky enough to make the pilgrimage.&rdquo;"),
        ("Post-round order", "Guinness"), ("One word for your swing", "Compact"),
        ("One word for your crew", "Boozy"), ("On the speaker", "Nothing when we&rsquo;re playing.")]

RELATED = [
 ("/drops/brand-to-know-sounder", "Brand to Know: Sounder", "Our profile of the brand, the knitwear and the name."),
 ("/drops/guest-field-guide-san-francisco-sloat", "Guest Field Guide No. 01: San Francisco", "SLOAT&rsquo;s founders on fog, surf and the Presidio."),
 ("/drops/london-golf-trip-drawing-it-up", "A London Golf Trip", "Our own London plan: heathland by train, galleries and shops."),
]


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC, "url": URL, "image": og,
         "datePublished": "2026-12-03", "dateModified": "2026-12-03",
         "author": [{"@type": "Person", "name": "Jon Davie"}],
         "editor": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington", "url": "https://thegrassyissue.com/about"},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "about": {"@type": "Place", "name": "London, England"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Field Guide", "item": "https://thegrassyissue.com/field-guide"},
            {"@type": "ListItem", "position": 3, "name": "Guest Field Guide No. 02: London", "item": URL}]},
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
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    head_rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", head_rest, flags=re.S)
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    rel = "".join(f'<li style="padding:10px 0;border-bottom:.5px solid rgba(20,20,20,.2)"><a href="{u}">{t}</a> &mdash; {d_}</li>' for u, t, d_ in RELATED)
    hits = "".join(f'<div class="gg-hit"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in HITS)
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/field-guide">Field Guide</a><span>/</span>
  Guest Field Guide No. 02</div>

<header class="drop-header">
  <div class="gg-kick">Guest Field Guide No. 02 &middot; London</div>
  <h1>{H1}</h1>
  <p class="gg-dek">&ldquo;It&rsquo;s all about the trains.&rdquo; Jon Davie of Sounder on the courses, pubs and people that make up his London golf.</p>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; Updated December 3, 2026</p><!--/TGI-BY-->
  <div class="drop-meta">
    <span>5 courses</span><span class="dot"></span><span>12 spots</span><span class="dot"></span><span>1 interview</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Wooden footbridges across the heather at The Addington in evening light" fetchpriority="high" /></div></div>

<section class="products gg-top" style="margin-top:8px;">
  <div class="gg-idea">
    <div class="drop-tag grass">The Idea</div>
    <p><strong>We hand our Field Guide to the people who make the clothes.</strong> Each Guest Field Guide is a city told by an independent golf brand: the courses they play, where they eat after, what they wear, and an interview about the game. They write it; we edit, check the facts and lay it out. No one paid for this.</p>
    <p><strong>No. 02 is London, by Sounder.</strong> Sounder is a London brand started by Cathal McAteer, who founded the menswear label Folk, and James Day, a former PGA professional who opened Urban Golf. They launched in 2021. Jon Davie plays in their regular group, and he wrote this guide. His words below are his own, trimmed for length; square brackets are ours.</p>
  </div>
  <div class="gg-guide2">
    <figure><img src="{IMG}/guide-a.jpg" alt="A golfer in a navy Sounder knit and red beanie carrying his bag through a London street with a small dog" loading="lazy" /><figcaption>Off to play &middot; Sounder</figcaption></figure>
    <figure><img src="{IMG}/guide-b.jpg" alt="A golfer in a striped Sounder polo carrying his bag past a red flag" loading="lazy" /><figcaption>On the course &middot; Sounder</figcaption></figure>
    <div class="gg-gtext">
      <div class="drop-tag grass">Your Guide</div>
      <h3>Jon Davie, Sounder</h3>
      <p class="gg-gq">&ldquo;Highgate is perfect for a midweek after-work round in the summer. It&rsquo;s close enough to leave the car and walk home.&rdquo;</p>
      <p class="gg-gb">Jon learned the game at a small club in Devon, lapsed in his twenties and came back in his thirties. He plays to an 8, walks every round and keeps a Scotty Cameron Studio 2.5 in the bag.</p>
      <p class="gg-gl"><a href="https://www.instagram.com/soundergolf/" target="_blank" rel="noopener">@soundergolf</a> &middot; <a href="https://soundergolf.com/en-us" target="_blank" rel="noopener">soundergolf.com</a></p>
    </div>
  </div>
</section>
"""
    body += pq("It&rsquo;s the only sport I can still get better at.", "Jon Davie, Sounder")
    body += section("Quick Hits", "Jon, in One Line Each", "quick-hits", f'<div class="gg-hits">{hits}</div>')
    body += section("Where We Play", "Three Rounds We Play All the Time", "every-week",
                    '<div class="gg-wrap">' + "".join(course(c) for c in COURSES) + "</div>",
                    "<strong>Home, and home away from home.</strong> A north London club, a links five hours west and a heathland a taxi ride from East Croydon. Notes in mono are ours, checked November 30, 2026.")
    body += section("Where We Play", "Two Rounds We Take the Train For", "special-days",
                    '<div class="gg-wrap">' + "".join(course(c) for c in SPECIAL) + "</div>",
                    "<strong>Special days.</strong> Both private, both a train ride out, both with lunch.")
    body += pq("Anything more than 3 hours for a round is considered unacceptable.", "Jon Davie, on Rye")
    body += ('<section class="products" style="padding-top:0!important;border-top:none">' + band([
        ("b-rye-air.jpg", "Rye's links from the air, between the beach and the marshes", "Rye from above &middot; Rye Golf Club"),
        ("b-rye-ch.jpg", "The Rye clubhouse low on the horizon across the links at dusk", "The clubhouse across the links &middot; Rye Golf Club")]).replace('class="gg-band"', 'class="gg-band" style="grid-template-columns:repeat(2,minmax(0,1fr));max-width:1100px;margin-left:auto;margin-right:auto"', 1) + '</section>')
    body += section("After the Round", "Where We Eat, Drink and Go", "after", after())
    body += section("Where the Name Came From", "A Club Brand from Connecticut", "name",
                    '<div class="gg-split" style="margin-top:6px"><div class="writeup-body" style="max-width:600px;margin:0!important">'
                    '<p><strong>Sounder was a set of clubs first.</strong> Pratt-Read, a piano-key maker in Ivoryton, Connecticut, started a golf division, and the wife of its vice president of manufacturing came up with the name. The clubs sold at courses across the country until 1982, when a dam burst after a rainstorm and washed the warehouse into the river.</p>'
                    '<p>Seve Ballesteros played Sounder clubs when he arrived on tour in the seventies, and Seve is the golfer who got the founders into the game. They took the name and the star. Sounder tells the whole story in <a href="https://soundergolf.com/blogs/journal/what-s-in-a-name-the-story-of-sounder" target="_blank" rel="noopener">its own journal</a>.</p></div>'
                    + band([("name-persimmon.jpg", "A vintage Sounder persimmon 3-wood stamped USA", "Sounder 3-wood, made in the USA &middot; Sounder"),
                            ("bag-harlequin.jpg", "The Sounder golf bag in its harlequin colorway", "The Sounder bag, harlequin &middot; Sounder")]).replace('class="gg-band"', 'class="gg-band" style="grid-template-columns:repeat(2,minmax(0,1fr))"', 1)
                    + '</div>')
    body += section("In Your Words", "The Interview", "interview", interview(),
                    "<strong>Answers from Jon.</strong>")
    body += pq("The best things in life aren&rsquo;t easy, are they?", "Jon Davie, on the Sounder bag")
    body += section("Favorite Pieces", "What Jon Wears Here", "pieces",
                    '<div class="products-grid" data-n="5">' + "\n".join(piece(*p) for p in PIECES) + "</div>",
                    "<strong>Jon&rsquo;s five.</strong> Our notes. Prices in USD from Sounder&rsquo;s US store, checked December 3, 2026; three are on sale, and the shoe and the bag are sold out for now.")
    body += section("The Bag", "What&rsquo;s in the Bag", "bag",
                    '<div class="gg-split" style="margin-top:6px"><div class="writeup-body" style="max-width:600px;margin:0!important">'
                    '<p><strong>The setup.</strong> &ldquo;Sounder golf bag. Miura CB-57 irons, a ten-year-old TaylorMade M3 driver, Callaway wedges and Scotty Cameron Studio 2.5 putter.&rdquo;</p>'
                    '<p><strong>The uniform.</strong> &ldquo;Our Play Well Polo and Good Walk shorts, then a single strap bag and 9 or 10 clubs.&rdquo;</p></div>'
                    + band([("p-bag-1.jpg", "The Sounder golf bag in olive and tan", "Olive / tan &middot; Sounder"),
                            ("p-bag-3.jpg", "The Sounder golf bag in navy and tan", "Navy / tan &middot; Sounder")]).replace('class="gg-band"', 'class="gg-band" style="grid-template-columns:repeat(2,minmax(0,1fr))"', 1)
                    + '</div>')
    body += f"""
<section class="products" style="padding-top:44px">
  <div class="writeup-body" style="max-width:720px;margin:0 auto">
    <div class="drop-tag grass">Come Play</div>
    <h2 class="products-hdr" id="come-play">Start at Urban Golf</h2>
    <p>Jon&rsquo;s group met at Urban Golf, and it is still Sounder&rsquo;s office and clubhouse. The new St Paul&rsquo;s site was due to open this autumn; watch <a href="https://www.instagram.com/soundergolf/" target="_blank" rel="noopener">@soundergolf</a> and <a href="https://urbangolf.co.uk/" target="_blank" rel="noopener">urbangolf.co.uk</a> for dates.</p>
    <p>If you run a small golf brand and want to write a guide to your city, <a href="/work-with-us">tell us</a>. If we got a detail wrong, tell us that too.</p>
    <p class="gg-facts" style="margin-top:18px">Photos: Highgate, Royal North Devon and The Addington by Ben Ingham for Sounder; Rye, New Zealand, Devon, lifestyle and product photos by Sounder. From the venues&rsquo; own sites: Highgate Golf Club, Rye Golf Club, Red Lion &amp; Sun, Noble Rot, The Tamil Prince, The Wrestlers, Urban Golf and London Museum. Via Wikimedia Commons: Southampton Arms by Ewan Munro (<a href="https://creativecommons.org/licenses/by-sa/2.0/" target="_blank" rel="noopener">CC BY-SA 2.0</a>); Lamb&rsquo;s Conduit Street by Thomas Woodtli (CC BY-SA 2.0); Coal Drops Yard by ClemRutter (<a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>); Highgate Men&rsquo;s Pond by Bloodholds (CC BY-SA 4.0); Lincoln Cathedral by Colin Smith (CC BY-SA 2.0). Cropped.</p>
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
    for w in ("worth", "genuinely", "honestly", "straightforward", "selling out", "Manors", "SLOAT founders", "Domesday", "Doomsday"):
        if re.search(rf"\b{w}\b", txt, re.I): bad.append("word " + w)
    for f in set(re.findall(r'src="(/images/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote drops/{SLUG}.html")


if __name__ == "__main__":
    main("--apply" in sys.argv)
