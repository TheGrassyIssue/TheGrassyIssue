#!/usr/bin/env python3
"""build-austin-bbq-vol2.py — The Austin BBQ Field Guide, Vol. 2. 29 November 2026. Cloned from build-food-trucks.py.

Lenny: "Let's do Vol 2 of the Austin BBQ field guide" -> mix of Austin spots Vol. 1 missed and day trips paired with a
round, 12 like Vol. 1 -> after the 22-option sheet: "lead with two goose", then "increase to just include all these
options". So: all 22 verified options, Two Goose first; then Smitty's removed (Lenny: no first-party photo -> "remove it"), so 21. Closed/held ones (Kerlin, Valentina's, Hays Co., Brotherton's;
reserves City Market Luling, LJ's, Sam's) are not here.

FACTS: research/austin-bbq-vol2/options.json (each spot's own site first, read 28-29 Nov 2026; Texas Monthly and the
Michelin Guide for recognitions, with sources). Where sources disagree on hours we print the spot's own site and say
check before you go. Golf pairings are public courses checked on their own or the operator's site.
Not repeated: Louie Mueller's "#1 or #2 every year" claim (outdated); the "oldest in Texas" claims are attributed.
Snow's: Giddings is a city course that sells memberships and posts no daily rate, so the card says call first.
Miller's: serving from a trailer after a Feb 2026 kitchen fire. Two Goose: its site's star rating and Eater line unverified,
not used.

PHOTOS: each spot's own photography, framed by research/austin-bbq-vol2/frame.py. Salt Lick's photos are from its official Goldbelly shop
(its own site shows only video). A pit-lore strip (Lenny picked it) sits between South and East. Parish reuses the food-truck guide's frames of Parish's own photos.
No quotes (field-guide standing preference). Dry run by default.
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
SLUG = "austin-bbq-field-guide-vol-2"
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/austin-bbq-vol2"
FR = json.loads((ROOT / "research/austin-bbq-vol2/frames.json").read_text())

TITLE = "The Austin BBQ Field Guide, Vol. 2: 21 More Stops, From Clarksville to Lockhart"
DESC = ("Twenty-one more barbecue stops: ten around Austin that Vol. 1 missed and eleven day trips from Lockhart to Llano, "
        "each paired with a public course. Hours checked November 29, 2026.")
H1 = "The Austin BBQ Field Guide, Vol. 2"
N = 21

# key -> (name, where, order, copy, hours, url, round-or-None)
T = {
 # ---- Around Austin
 "twogoose": ("Two Goose Market &amp; Barbecue", "Clarksville &middot; 706 N Lamar Blvd",
   "Big Honkin&rsquo; Burrito",
   "This is the barbecue joint that takes breakfast seriously. It opened at the turn of the year with a 1956 Spartan trailer for a kitchen and an Oyler rotisserie smoker burning post oak, and the bestseller is a brisket, potato and egg burrito. Lunch brings trays and sandwiches like the 512 Banh Mi.",
   "Wed&ndash;Sat 7am&ndash;2pm &middot; Sun 10am&ndash;2pm &middot; closed Mon&ndash;Tue", "https://www.twogoosebbq.com/",
   "Lions Municipal is about seven minutes away. Eat at 7, tee off by 8."),
 "distant": ("Distant Relatives", "At Meanwhile Brewing &middot; 3901 Promontory Point Dr",
   "Smoked chicken with chile vinegar butter",
   "Damien Brockway calls it modern African American barbecue, smoked over pecan and mixed hardwoods. It holds a Michelin Bib Gourmand for 2026. The sides rotate; recently that meant black-eyed peas with burnt ends.",
   "Wed&ndash;Sun noon&ndash;8pm", "https://www.distatantrelativesatx.com/",
   "Roy Kizer and Jimmy Clay are about ten minutes south."),
 "parish": ("Parish Barbecue", "At Austin Beerworks Sprinkle Valley &middot; 10300 Springdale Rd",
   "Brisket, pork ribs, Boudin of the Week",
   "Central Texas barbecue with a Louisiana accent: Cajun rubs, Tabasco glazes, crawfish cornbread dressing and pistolettes with Tabasco honey butter. It moved here in May 2026 and kept its Michelin Bib Gourmand.",
   "Thu&ndash;Sun from 11am; Saturday hours differ by source, so check before you go", "https://toast.app/r/parish-barbecue-10300-springdale-rd/order/item-squirt_b6912645-e1dd-4edc-9e3f-ecde14caf77d",
   "Morris Williams is about fifteen minutes away."),
 "kemuri": ("Kemuri Tatsu-ya", "East Austin &middot; 2713 E 2nd St",
   "Brisket dipping ramen &middot; $17",
   "Kemuri means smoke in Japanese. Tatsu Aikawa&rsquo;s izakaya sits in a former barbecue joint and puts post oak next to binchotan: aka miso brisket at $15, Berkshire pork belly burnt ends and the BBQ Boat at $55. It is dinner only and takes reservations, and it holds a Michelin Bib Gourmand.",
   "Mon&ndash;Thu 5&ndash;10pm &middot; Fri&ndash;Sat 4&ndash;11pm &middot; Sun 4&ndash;10pm", "https://www.kemuri-tatsuya.com/",
   "Riverside and Morris Williams are both under ten minutes away. Play late, eat later."),
 "rollin": ("Rollin Smoke", "Inside Chalmers &middot; 1700 E Cesar Chavez St",
   "The Playboy sandwich &middot; $19",
   "Kyle Stallings, from Tyler, started it as a food truck in 2011 and now cooks inside Chalmers bar. The Playboy stacks brisket, pulled pork and sausage. Texas Monthly gave it a 2025 Honorable Mention. It is 21 and over on weekends.",
   "Mon 5&ndash;9pm (limited) &middot; Wed noon&ndash;9pm &middot; Thu&ndash;Sat noon&ndash;10pm &middot; Sun noon&ndash;9pm", "https://rollinsmokeatxbbq.com/",
   "Riverside is about ten minutes away."),
 "browns": ("Brown&rsquo;s Bar-B-Que", "Outside Corner Bar &middot; 1901 S Lamar Blvd",
   "Beef ribs &middot; $27/lb",
   "A family trailer since 2011 that started as backyard cookouts and ACL pop-ups. They split their own wood and give brisket ($34/lb) a 21-hour post-oak smoke. Get the candied pork belly bites, and on Sundays run a $15 bar tab for a free plate.",
   "Tue&ndash;Sat 11am&ndash;7pm &middot; Sun 11am&ndash;5pm, per its site; other listings say later, so check", "https://brownsbbqatx.com/",
   "Butler Pitch &amp; Putt is five minutes away, Lions about ten."),
 "lamberts": ("Lamberts", "Downtown &middot; 401 W 2nd St",
   "Texas Prime brisket with a Parker House roll &middot; $32",
   "The sit-down option. It opened in 2006 in the restored Schneider Brothers Building, the first restaurant from the McGuire Moorman Lambert group. Try the country-style ribs with aji amarillo, and on Mondays the whiskey is half off.",
   "Mon&ndash;Thu 11am&ndash;10pm &middot; Fri 11am&ndash;10:30pm &middot; Sat 11:30am&ndash;10:30pm &middot; Sun 11:30am&ndash;10pm", "https://lambertsaustin.com/",
   "Lions is about ten minutes west. It suits a group dinner after a round."),
 "moreno": ("Moreno Barbecue", "Southpark Meadows &middot; 9900 S IH-35",
   "Sunday smoked Akaushi barbacoa",
   "Bo Moreno calls it Tex-Mex craft barbecue: Prime Angus brisket off an offset smoker, jalape&ntilde;o-gouda sausage and tortillas made in-house with beef tallow. It moved from a truck to this restaurant in 2021.",
   "Tue&ndash;Thu 11am&ndash;8pm &middot; Fri&ndash;Sat 11am&ndash;9pm &middot; Sun 9am&ndash;7pm, until sold out", "https://www.morenobbq.com/",
   "Jimmy Clay and Roy Kizer are about fifteen minutes away."),
 "rockys": ("Rocky&rsquo;s Texas BBQ", "Leander &middot; Wildfire Park, 209 W Broade St",
   "Triple Threat plate",
   "Rocky Stubblefield is the grandson of C.B. &ldquo;Stubb&rdquo; Stubblefield. He opened this trailer in 2025 and cooks baby backs on a charcoal-and-oak cabinet smoker. The Liquid Gold chicken sandwich is the sleeper.",
   "Wed&ndash;Sat from 9am (breakfast) and 11am (barbecue); closing times vary by day, until sold out", "https://rockystexasbbq.com/",
   "Crystal Falls, Leander&rsquo;s city course, is about ten minutes away."),
 "saltlick": ("The Salt Lick", "Driftwood &middot; 18300 FM 1826",
   "Family Style, all you can eat &middot; $34.95",
   "Thurman Roberts and his sons built the stone open pit in 1967, and it still greets you at the door. Meat is seared and then slow-cooked over coals. It is BYOB, with Salt Lick Cellars next door and live music on the patio.",
   "Sun&ndash;Thu 11am&ndash;9pm &middot; Fri&ndash;Sat 11am&ndash;10pm", "https://www.saltlickbbq.com/driftwood",
   "Grey Rock, about twenty minutes north on FM 1826, takes public tee times."),
 # ---- South: Lockhart, Seguin, San Antonio
 "barbs": ("Barbs B Q", "Lockhart &middot; 102 E Market St",
   "Molotov pork ribs",
   "Chuck Charnichart&rsquo;s pink-and-cartoon joint opened in 2023 and gives Lockhart barbecue a Mexican lean: serrano-glazed ribs, black-pepper turkey, green spaghetti. It made Texas Monthly&rsquo;s 2025 Top 50, holds a 2026 Michelin Bib Gourmand, and Charnichart won Michelin&rsquo;s 2025 Young Chef Award.",
   "Fri&ndash;Sun from 11am until sold out, per the banner on its site; sources differ, so check", "https://www.barbsbq.com/",
   "Lockhart State Park&rsquo;s 9 holes are ten minutes away. Get in line first, play after. The course is closed Wednesdays."),
 "blacks": ("Black&rsquo;s Barbecue", "Lockhart &middot; 215 N Main St",
   "Brisket, cut to order at the counter",
   "The Black family has run it since it opened in 1932, and it calls itself the oldest barbecue joint in Texas. It cooks over local post oak with the original family rub. It is also the easiest of the Lockhart three to plan around, open daily from 10am.",
   "Sun&ndash;Thu 10am&ndash;8pm &middot; Fri&ndash;Sat 10am&ndash;8:30pm", "https://www.blacksbbq.com/",
   "Play Lockhart State Park at 7:30am, then lunch here."),
 "kreuz": ("Kreuz Market", "Lockhart &middot; 619 N Colorado St",
   "House sausage and pork spare ribs",
   "Salt and pepper, post oak and nothing else. The line runs back to 1900. When Kreuz moved to this building in 1999, the pitmaster carried hot coals from the old pits to light the new ones.",
   "Mon&ndash;Thu 10:30am&ndash;7pm &middot; Fri&ndash;Sat 10:30am&ndash;8pm &middot; Sun 10:30am&ndash;6pm", "https://www.kreuzmarket.com/",
   "Lockhart State Park is ten minutes away. Kreuz is open late enough for golf first."),
 "burntbean": ("Burnt Bean Co.", "Seguin &middot; 108 S Austin St",
   "Beef cheek pastrami",
   "Texas Monthly&rsquo;s No. 1 barbecue joint in 2025. Competition-circuit rivals Ernest Servantes and Dave Kirkland opened it in 2020, and its two pits are named Amelia and Belia. On Sundays it opens at 8am for a Tejano breakfast with brisket huevos rancheros.",
   "Thu&ndash;Sat 11am&ndash;3pm &middot; Sun 8am&ndash;3pm, or until sold out &middot; closed Dec 24&ndash;27", "https://www.burntbeanco.com/",
   "Starcke Park, Seguin&rsquo;s city 18, reopened in May after a renovation and is five minutes away. Eat first; it sells out."),
 "twomsmoke": ("2M Smokehouse", "San Antonio &middot; 2731 S WW White Rd",
   "House sausages and chicharr&oacute;n mac &amp; cheese",
   "Esaul Ramos Jr. named it for his grandparents and opened it in 2016, with fence-post tables he built by hand. The sausages lean South Texas and Mexican. It is on Texas Monthly&rsquo;s 2025 Top 50 and recommended by Michelin.",
   "Thu&ndash;Sun 11am&ndash;4pm", "https://www.2msmokehousesatx.com/",
   "Brackenridge Park, the city course just north of downtown, is about twenty minutes away. Eat at 11, play in the afternoon."),
 # ---- East: Elgin, Taylor, Lexington
 "southside": ("Southside Market &amp; Barbeque", "Elgin &middot; 1212 US-290",
   "Elgin hot sausage",
   "Founded in 1882 and run by the Bracewell family since 1968, it calls itself the oldest barbecue joint in Texas and makes its own sausage on site. Get pork steaks too. It is open from 9am every day, so there is no sell-out pressure.",
   "Sun&ndash;Thu 9am&ndash;8pm &middot; Fri&ndash;Sat 9am&ndash;9pm", "https://southsidemarket.com/",
   "ShadowGlen in Manor is on the way out of town. Play 18, then keep going east."),
 "meyers": ("Meyer&rsquo;s Elgin Smokehouse", "Elgin &middot; 188 US-290",
   "Meyer&rsquo;s original smoked sausage",
   "The recipe came over from Germany with Henry Meyer in the late 1800s, and the family opened this smokehouse in 1998. Have the sausage with Hermina Meyer&rsquo;s sauce and Buddy Meyer&rsquo;s beans. It is just down 290 from Southside, so a two-sausage day is possible.",
   "Daily 10am&ndash;8pm", "https://meyersbarbecue.com/",
   "ShadowGlen is about twenty minutes back toward Austin."),
 "louiemueller": ("Louie Mueller Barbecue", "Taylor &middot; 206 W 2nd St",
   "The beef rib",
   "Three generations of Muellers have run it since 1949. Texas Monthly credits an early pitmaster here with being among the first to wrap brisket in butcher paper. It is on Texas Monthly&rsquo;s 2025 Top 50.",
   "Wed&ndash;Fri 11am&ndash;7:30pm &middot; Sat 11am&ndash;4pm &middot; closed Sun&ndash;Tue", "https://www.louiemuellerbarbecue.com/",
   "Mustang Creek, a 9-hole course a mile away, takes public tee times from 7am. Play, then walk in at 11."),
 "snows": ("Snow&rsquo;s BBQ", "Lexington &middot; 516 Main St",
   "Pork steak",
   "It is open one day a week, and the line forms before dawn. Snow&rsquo;s opened in 2003 and has made every Texas Monthly Top 50 since 2008, at No. 1 in 2008 and 2017. It is on the 2025 list too. Brisket and spare ribs round out the tray.",
   "Saturday only, 8am until sold out", "https://snowsbbq.com/",
   "Giddings&rsquo; 9-hole city course is about twenty minutes south. It sells memberships and posts no daily rate, so call (979) 542-3777 first."),
 # ---- North & West: Belton, Llano
 "millers": ("Miller&rsquo;s Smokehouse", "Belton &middot; 300 E Central Ave",
   "Brisket and St. Louis ribs",
   "It started in 2008 in the front room of the family&rsquo;s taxidermy shop and is on Texas Monthly&rsquo;s 2025 Top 50. A kitchen fire in February closed the building, and it is serving from a trailer out front while it rebuilds. The menu is shorter, so check before you drive.",
   "Trailer: Mon&ndash;Wed 11am&ndash;3pm &middot; Thu&ndash;Sun 11am&ndash;8pm, or until sold out", "https://millerssmokehouse.com/",
   "Sammons in Temple is about fifteen minutes north. Play first."),
 "coopers": ("Cooper&rsquo;s Old Time Pit Bar-B-Que", "Llano &middot; 604 W Young St",
   "The Big Chop",
   "The Wootan family has smoked here since 1962, over an open mesquite pit. Get the thick pork chop, a beef rib and, Thursday to Saturday evenings, a ribeye.",
   "Sun&ndash;Thu 11am&ndash;8pm &middot; Fri&ndash;Sat 11am&ndash;9pm", "https://coopersbbqllano.com/",
   "Llano River Golf Course, the city&rsquo;s 18 on the river, is five minutes away. Play at 8, lunch at 11."),
}

SECTIONS = [
    ("austin", "Around Austin", "around-austin", ["twogoose", "distant", "parish", "kemuri", "rollin", "browns", "lamberts", "moreno", "rockys", "saltlick"],
     "<strong>Ten stops &middot; none of them in Vol. 1</strong>Breakfast trays in Clarksville, Michelin trailers behind breweries, an izakaya that smokes brisket and the old stone pit in Driftwood. Each card names the nearest public course."),
    ("south", "South: Lockhart, Seguin &amp; San Antonio", "south", ["barbs", "blacks", "kreuz", "burntbean", "twomsmoke"],
     "<strong>Five stops &middot; 40 to 75 minutes</strong>Lockhart has three joints within a mile of each other and a $10 state-park nine. Seguin has the 2025 No. 1, and 2M rewards the extra half hour."),
    ("east", "East: Elgin, Taylor &amp; Lexington", "east", ["southside", "meyers", "louiemueller", "snows"],
     "<strong>Four stops &middot; 35 to 60 minutes</strong>The sausage towns and Saturday-only Snow&rsquo;s. ShadowGlen sits right on US-290 on the way out."),
    ("north", "North &amp; West: Belton &amp; Llano", "north-west", ["millers", "coopers"],
     "<strong>Two stops &middot; about an hour or more</strong>A rebuild in Belton and the open mesquite pit in Llano, each with a city course nearby."),
]

BANDS = {
    "south": ("Signs of the trade &middot; the joints&rsquo; own photos",
              "Six reasons to pull over.",
              [("sign-1", "A hand-painted sign reading SO SO GOOD with two pink geese at Two Goose", "Two Goose, Clarksville"),
               ("sign-2", "The front of Black&rsquo;s Barbecue in Lockhart, with trucks parked outside", "Black&rsquo;s, Lockhart"),
               ("sign-3", "The neon Southside Market &amp; Barbeque sign at dusk", "Southside Market, Elgin"),
               ("sign-4", "A vintage billboard shaped like a sausage reading Meyer&rsquo;s Elgin Sausage, Turn Left at Light", "Meyer&rsquo;s, Elgin"),
               ("sign-5", "A black-and-white photo of the Louie Mueller Barbecue storefront in 1988", "Louie Mueller, 1988"),
               ("sign-6", "The turquoise 2M Smokehouse building with a painted steer and Barbecue Con Ganas lettering", "2M Smokehouse, San Antonio")]),
}

TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body">
    <div class="drop-tag grass">The TGI Take</div>
    <p>Vol. 1 covered the twelve barbecue stops we send people to after a round in town. This one goes further. It has ten Austin spots we left out the first time and eleven day trips into the barbecue belt, each paired with a public course you can play the same day.</p>
    <p>Start with <strong>Two Goose</strong> in Clarksville. It opens at 7am, does a brisket breakfast burrito and is seven minutes from Lions. For a day trip, <strong>Lockhart</strong> is the easy one: three joints within a mile of each other and a $10 nine-hole course in the state park. <strong>Burnt Bean</strong> in Seguin is the one to plan a Saturday around.</p>
    <p>Every spot was checked on its own website on November 29, 2026. A few have moved, changed hours or rebuilt this year, and we say so on the card. Barbecue sells out, so check before you drive. For the first twelve, see <a href="/drops/austin-bbq-field-guide">Vol. 1</a>. For trucks, see our <a href="/drops/austin-food-truck-field-guide">Food Truck Field Guide</a>.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">The Field Guide, Vol. 2</div>
      <div class="sidebar-detail"><span class="l">Stops</span><span>21</span></div>
      <div class="sidebar-detail"><span class="l">Around Austin</span><span>10</span></div>
      <div class="sidebar-detail"><span class="l">Day trips</span><span>11, each with a course</span></div>
      <div class="sidebar-detail"><span class="l">Earliest</span><span>Two Goose, 7am</span></div>
      <div class="sidebar-detail"><span class="l">One day only</span><span>Snow&rsquo;s, Saturdays</span></div>
      <div class="sidebar-detail"><span class="l">Cheapest round</span><span>Lockhart State Park, $10</span></div>
      <div class="sidebar-detail"><span class="l">Checked</span><span>29 Nov 2026</span></div>
      <a href="#south" class="sidebar-cta">Jump to the day trips &darr;</a>
      <div class="hashtags">
        <span class="hashtag">#AustinBBQ</span>
        <span class="hashtag">#TexasBBQ</span>
        <span class="hashtag">#MuniGolf</span>
        <span class="hashtag">#TheGrassyIssue</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""

FAQ = [
    ("What are the best barbecue day trips from Austin?",
     "Lockhart is the easiest, with Black's, Kreuz Market and Barbs B Q within a mile of each other, about 40 minutes away. Seguin (Burnt Bean Co.), Taylor (Louie Mueller), Elgin (Southside Market and Meyer's), Lexington (Snow's, Saturdays only) and Llano (Cooper's) are all within about an hour and a half."),
    ("Is there a golf course near Lockhart's barbecue?",
     "Yes. Lockhart State Park has a 9-hole course about ten minutes from downtown Lockhart. Tee times can be booked online up to 30 days ahead with a park day pass, the green fee is $10 for 18, and it is closed on Wednesdays."),
    ("Which Austin barbecue spots open for breakfast?",
     "In this guide, Two Goose opens at 7am Wednesday to Saturday, Snow's opens at 8am on Saturdays, Burnt Bean does a Tejano breakfast from 8am on Sundays, and Moreno and Rocky's serve breakfast on some days."),
    ("Which barbecue spots in this guide have Michelin recognition?",
     "Distant Relatives, Parish Barbecue, Kemuri Tatsu-ya, Barbs B Q and Burnt Bean Co. hold 2026 Bib Gourmands, and 2M Smokehouse is recommended in the guide."),
]


LORE = [
 ("kreuz-3", "The coals that moved", "Kreuz Market, Lockhart",
  "When Kreuz moved into its current building in 1999, pitmaster Roy Perez carried hot coals from the old pits down the road to light the new ones."),
 ("saltlick-1", "No. 14 of 54", "The Salt Lick, Driftwood",
  "Thurman and Hisako Roberts wrote a yellow legal pad of 54 ways they could stay in Driftwood. A barbecue joint was No. 14. The stone pit went up in 1967."),
 ("louiemueller-1", "The paper wrap", "Louie Mueller, Taylor",
  "Texas Monthly credits Fred Fountaine, an early pitmaster here, as one of the first anywhere to wrap brisket in butcher paper."),
 ("burntbean-2", "Amelia and Belia", "Burnt Bean Co., Seguin",
  "The two pits at the 2025 No. 1 have names. The joint&rsquo;s own name comes from a co-worker&rsquo;s joke that Ernest Servantes would burn the beans."),
 ("snows-3", "Fifty deep by 4:45", "Snow&rsquo;s BBQ, Lexington",
  "Open one day a week. Texas Monthly found the Saturday line about fifty people deep before 5am."),
 ("rockys-2", "A new name", "Rocky&rsquo;s Texas BBQ, Leander",
  "Rocky Stubblefield opened as Stubblefield&rsquo;s in 2025 and renamed it that August after the company that owns his grandfather Stubb&rsquo;s sauce brand advised a change."),
]


def lore():
    tiles = "\n".join(
        f'    <div class="bbq-lore-t"><img src="{IMG}/{f}.jpg" alt="{H.unescape(where)}" loading="lazy" />'
        f'<div class="bbq-lore-b"><span class="bbq-lore-w">{where}</span><span class="bbq-lore-h">{h}</span><p>{t}</p></div></div>'
        for f, h, where, t in LORE)
    return (f'\n<section class="products bbq-lore" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">Pit Lore</div>\n'
            f'  <h2 class="products-hdr" id="pit-lore">Six Stories From the Pits</h2>\n'
            f'  <p class="cat-kicker">The small facts that make the drive.</p>\n'
            f'  <div class="bbq-lore-g">\n{tiles}\n  </div>\n</section>\n')


def band(key):
    kick, line, items = BANDS[key]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>'
                     for f, alt, cap in items)
    return (f'\n<section class="products bbq-signs" style="margin-top:8px;">\n'
            f'  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def card(k, idx):
    name, where, dish, copy, hours, url, rnd = T[k]
    fr = FR[k]
    label = H.unescape(name).replace('"', "")
    if fr:
        imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; photo {j+1} of {len(fr)}" loading="lazy" /></div>'
                       for j, f in enumerate(fr))
        dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>'
                       for j in range(len(fr)))
        gal = (f'<div class="product-gallery"><div class="pg-track">{imgs}</div>'
               f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
               f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div></div>')
    else:
        gal = (f'<div class="bbq-type"><span class="bbq-type-k">Stop {idx:02d}</span><span class="bbq-type-n">{name}</span>'
               f'<span class="bbq-type-w">{where}</span></div>')
    rl = f'<div class="product-desc bbq-round"><strong>The round:</strong> {rnd}</div>' if rnd else ""
    return (f'<div class="product-card" id="stop-{idx}" data-frames="{len(fr) or 1}">{gal}'
            f'<div class="product-body"><div class="product-brand">Stop {idx:02d} &middot; {where}</div>'
            f'<div class="product-name">{name} &middot; {dish}</div>'
            f'<div class="product-desc">{copy}</div>{rl}'
            f'<div class="product-desc" style="font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;opacity:.7;margin-top:8px">{hours}</div>'
            f'<a href="{H.escape(url)}" target="_blank" rel="noopener" class="product-link">Hours &amp; menu &#8599;</a></div></div>')


CSS = ('<style>/*TGI-BBQ2*/.bbq-type{aspect-ratio:4/5;background:rgb(232,226,214);display:flex;flex-direction:column;justify-content:center;'
       'align-items:center;text-align:center;padding:24px;border-bottom:.5px solid var(--ink,#141414)}'
       '.bbq-type-k{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--grass);margin-bottom:12px}'
       '.bbq-type-n{font-family:var(--serif);font-weight:600;font-size:clamp(26px,3vw,36px);line-height:1.05;margin-bottom:10px}'
       '.bbq-type-w{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;opacity:.65}'
       '.bbq-lore-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;max-width:1240px;margin:0 auto}'
       '.bbq-lore-t{display:grid;grid-template-columns:120px minmax(0,1fr);gap:14px;align-items:start;border-top:.5px solid var(--ink,#141414);padding-top:14px;text-align:left}'
       '.bbq-lore-t img{width:120px;aspect-ratio:4/5;object-fit:cover;display:block}'
       '.bbq-lore-w{display:block;font-family:var(--mono);font-size:9px;letter-spacing:.14em;text-transform:uppercase;color:var(--grass);margin-bottom:4px}'
       '.bbq-lore-h{display:block;font-family:var(--serif);font-weight:600;font-size:19px;line-height:1.15;margin-bottom:6px}'
       '.bbq-lore-b p{font-family:var(--serif);font-size:14.5px;line-height:1.45;margin:0}'
       '@media(max-width:900px){.bbq-lore-g{grid-template-columns:1fr 1fr}}@media(max-width:560px){.bbq-lore-g{grid-template-columns:1fr}}'
       '.bbq-signs .ig-grid img{aspect-ratio:3/2!important;object-fit:cover}'
       '.bbq-round{margin-top:10px;padding-top:10px;border-top:.5px solid rgba(20,20,20,.18)}.bbq-round strong{color:var(--grass)}</style>\n')


def section(sec, n0):
    key, h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(ids)} Stops</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n'
            f'  <p class="cat-kicker">{kicker}</p>\n'
            f'    <div class="products-grid">\n{cards}\n    </div>\n</section>\n'), n0 + len(ids)


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>'
                     for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:40px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n'
            f'  <p style="text-align:center;margin-top:32px"><a href="/field-guide" style="display:inline-block;font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;border:.5px solid var(--ink);padding:10px 14px;">&larr; Part of the Austin Golf Field Guide</a></p>\n'
            f'</section>\n\n')


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for _, _, _, ids, _ in SECTIONS:
        for k in ids:
            items.append({"@type": "ListItem", "position": pos, "url": T[k][5], "name": H.unescape(T[k][0])})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-11-29", "dateModified": "2026-11-29",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington",
                    "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@context": "https://schema.org", "@type": "ItemList", "name": TITLE, "itemListElement": items},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
            {"@type": "ListItem", "position": 2, "name": "Field Notes", "item": "https://thegrassyissue.com/#feed"},
            {"@type": "ListItem", "position": 3, "name": "Austin BBQ Field Guide, Vol. 2", "item": URL}]},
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
<meta name="twitter:title" content="{t}" />
<meta name="twitter:description" content="{d}" />
<link rel="canonical" href="{URL}" />
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""


def main(apply_):
    ids = [k for s in SECTIONS for k in s[3]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(T), (len(ids), set(T) ^ set(ids))
    for k in ids:
        assert k in FR, f"{k} has no frames entry"
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    head_rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", head_rest, flags=re.S)  # donor's own schema
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Field Notes</a><span>/</span>
  Austin BBQ Field Guide, Vol. 2</div>

<header class="drop-header">
  <h1>{H1}</h1>
  <div class="drop-meta">
    <span>21 more stops</span><span class="dot"></span>
    <span>10 in Austin &middot; 11 day trips with a round</span><span class="dot"></span>
    <span>Checked November 29, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Beef ribs cooking over the open mesquite pit at Cooper&rsquo;s in Llano, with embers glowing underneath" fetchpriority="high" /></div></div>
"""
    body += TAKE
    n = 1
    for sec in SECTIONS:
        if sec[0] in BANDS:
            body += band(sec[0])
        s, n = section(sec, n)
        body += s
        if sec[0] == "south":
            body += lore()
    body += faq_html()
    out = head_top() + head_rest.replace("</head>", CSS + "</head>", 1) + body + tail
    print(f"  {n-1} stops")
    if not apply_:
        print("  dry run — pass --apply")
        return
    OUT.write_text(out, encoding="utf-8")
    verify()


def verify():
    fin = OUT.read_text(encoding="utf-8")
    bad = []
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    for leak in ("Kerlin", "Valentina", "Hays Co", "Brotherton", "Manors", "#1 or #2", "Eater"):
        if leak in above:
            bad.append(f"should not appear: {leak}")
    if fin.count('class="product-card"') != N:
        bad.append("card count")
    if 'class="pull-quote"' in above:
        bad.append("a pull-quote got in")
    txt = re.sub(r"<[^>]+>", " ", above)
    for w in ("worth", "genuinely", "honestly", "straightforward"):
        if re.search(rf"\b{w}\b", txt, re.I):
            bad.append("banned word " + w)
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file():
            bad.append(f"missing {f}")
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file():
            bad.append("dead link " + href)
    if bad:
        OUT.unlink()
        sys.exit("! removed. " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
