#!/usr/bin/env python3
"""build-local-rule-revisit.py — Brand Revisited: Local Rule. 16 December 2026. Cloned from build-walker-revisit.py.
Lenny: "Let's do a brand revisited Local Rule" -> options sheet (88) -> "build it" (no picks named: the FW26 pieces plus the best of
the in-stock range, colors merged per card, as in the Walker revisit).
FACTS: research/local-rule-revisit/catalogue.json (local-rule.com products.json, read Dec 16), news.json (Caddie Program page,
gift shop page, FAQ stockists), our Sept 20 Brand to Know and our Nov 16 five-drops post. Prices in SEK as the store charges them,
US figure approximate (1 kr ~ $0.096). No founder interviews since September, so no new founder quotes. Never "worth".
Images: Local Rule's own product photos; none reused from earlier TGI posts (research/local-rule-revisit/dupscan.json).
"""
import html as H
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-mackem-golf.html"

TITLE = "Local Rule Revisited: Pleated Trousers, a Caddie Program and FW26 From Stockholm"
DESC = ("Back to Local Rule: the Stockholm brand's FW26 layers, Pleated Trousers in five colors, reworked Tech Pants, "
        "a new Caddie Program and a gift shop, with 25 picks in kronor.")
H1 = "Brand Revisited: Local Rule"
BC = "Brand Revisited: Local Rule"
SLUG = "brand-revisited-local-rule"
IMG = "/images/local-rule-revisit"
SHOP = "https://local-rule.com/products/"
L = "Local Rule"
R = 0.096
def kr(n, was=None):
    s = f"{n:,} kr (~${round(n * R):,})"
    return s + (f' <s style="opacity:.5">{was:,} kr</s>' if was else "")
P = {
 # New for FW26
 "n1": (L, "Pleated Trousers, Navy, Olive, Off-White, Beige or Black", kr(1499), "pleated-trousers-navy",
   "A tailored trouser made easier: soft cotton twill with a little stretch, a high rise, one front pleat, a straight leg and a hook-and-bar front. Local Rule says plenty of its customers play golf in them. Restocked this fall with off-white and olive added, and sold by waist and inseam."),
 "n2": (L, "Lightweight Tech Pants, Five Colors", kr(1299), "lightweight-tech-pants-new-black",
   "The bestseller, reworked. One straight fit instead of two, an elastic waistband and waist-and-inseam sizing, in the same stretch ripstop that repels water and dries fast, with a gusseted crotch. Black, light grey, dusty olive, dark navy and beige."),
 "n3": (L, "Midlayer Q-zip, Navy, Light Green, Dark Green or Light Brown", kr(999), "midlayer-q-zip-navy",
   "A nylon-elastane interlock quarter-zip with laser-cut vents, warm without bulk and thin enough to wear under the anorak. It was a pre-order when we wrote about it on November 16; it is in stock now in all four colors, XS to 2XL."),
 "n4": (L, "Tech Anorak, Navy or Dusty Olive", kr(1799), "tech-anorak-navy",
   "Three-layer waterproof, windproof fabric, a vent across the upper back and a pullover cut with a half zip, so there is no open front to catch the wind. GOLF-WORK-WEAR lettering at the hem. It was 1,439 kr on pre-order in November and is in stock now, XS to 2XL."),
 "n5": (L, "Tech Vest, Black or Light Green", kr(1499), "tech-vest-black",
   "Four-way stretch nylon twill with a water-repellent finish, stretch binding at the arms and a two-way zip that opens from the bottom. The layer for a dewy first tee."),
 "n7": (L, "Tech Shorts, Five Colors", kr(999), "tech-shorts-dark-navy",
   "The tech pants&rsquo; ripstop, cut short, with a zip side pocket. Four colors went up on November 24 and the black pair on December 4, the newest thing in the shop. For the trip somewhere warm."),
 # Polos and layers
 "n6": (L, "Lightweight Tech Polo, Seven Colors", kr(699), "lightweight-tech-polo-forest-green",
   "The ultra-light polyester-elastane polo with mesh ribbing and a split hem, and the one Local Rule says The Wall Street Journal picked out. Forest green and dark navy, shown here, are new this fall; gray, light blue, blue, dark red and light brown are still in stock."),
 "l4": (L, "Performance Polo, White, Dark Navy or Dark Green", kr(799), "performance-polo-white",
   "Polyester with the texture of pique, four-way stretch, a collar that holds its shape and a small LR on the chest. It does not look technical, which is the point."),
 "l3": (L, "Long-Sleeve Performance Polo, White, Dark Navy or Dark Green", kr(899), "long-sleeve-performance-polo-white",
   "The same pique-look polo with long sleeves, for cold mornings and under a midlayer."),
 "l1": (L, "Q-zip Fleece Sweatshirt, Ivy Green, Light Blue or Black", kr(1099), "q-zip-fleece-sweatshirt-ivy-green",
   "Recycled polyester fleece with the zip hidden under the placket, inspired by the Swedish archipelago. Light blue runs XS to 2XL; ivy green and black are down to XS, S and M."),
 "l2": (L, "Fleece Pullover, Dark Green, Blue or Beige", kr(999, 1299), "fleece-pullover-dark-green",
   "Thermolite insulation under a breathable fleece, a quarter zip with a stand-up collar and a zipped chest pocket. Marked down from 1,299 kr; blue has every size, green and beige only XS and S."),
 # Hats
 "h1": (L, "6-panel Cotton Cap, Gray, Light Green or Stone", kr(499), "6-panel-cotton-cap-gray",
   "An unstructured six-panel with a snapback and a rubber patch carrying the embroidered Irons logo."),
 "h2": (L, "LR Cotton Cap, Red, Beige or Blue", kr(499), "lr-cotton-cap-red",
   "The dad cap: soft cotton, an unstructured crown, LR on the front and the italic logo on the side."),
 "h3": (L, "Baseball Cap, Black or White", kr(499), "baseball-cap-black-1",
   "A structured crown, a flat visor and a snapback, in a wool blend, with LR on the front."),
 "h4": (L, "Beanie, Grey or Off-White", kr(599), "beanie-grey",
   "70% wool, ribbed, with a fold-up cuff and a woven label. No pom pom."),
 "h5": (L, "Pom Pom Beanie, Burgundy", kr(599), "pom-pom-beanie",
   "The retro one, with a cuff, a pom pom and the logo embroidered on the front. The beanie in the photo at the top of this page."),
 "h6": (L, "Visor, Military Green or Navy", kr(299), "visor-military-green",
   "Recycled polyester with a water-repellent finish, made in Portugal, with the italic logo embroidered on the front. For next summer."),
 # The gift shop
 "g1": (L, "LR Players Glove", kr(349), "lr-players-glove-lh",
   "Cabretta leather with the LR monogram. The left-hand glove runs S to 2XL; the right-hand one is down to a small."),
 "g2": (L, "Fleece Neckwarmer, Dark Green, White or Navy", kr(349), "fleece-neckwarmer-dark-green",
   "Light fleece that keeps the wind off your neck and pulls up under any jacket. One of the cheapest things in the gift shop."),
 "g3": (L, "Iron Logo Towel, Blue, Dark Green or Dark Red", kr(399), "iron-logo-towel-royal-blue",
   "Microfiber on one side for clubs, cotton on the other for hands, with or without a carabiner."),
 "g4": (L, "2-pack Crew Socks, Black", kr(399), "crew-socks-phantom-black",
   "Ribbed cotton crew socks with reinforced heels and toes, two pairs to a pack."),
 "g5": (L, "Local Rule &times; Nalgene Bottle", f"250&ndash;280 kr (~${round(250 * R)}&ndash;{round(280 * R)})", "nalgene-waterbottle-0-5l",
   "The Nalgene Sustain narrow-mouth bottle with Local Rule all over it: 250 kr for half a liter, 280 kr for a liter."),
 # Marked down
 "x1": (L, "Tech Polo &rsquo;25, White, Navy or Forest Green", kr(249, 699), "tech-polo-navy-25",
   "Last season&rsquo;s tech polo at about a third of its price. Mostly XS and 2XL left."),
 "x2": (L, "Lightweight Tech Pants &rsquo;25, Four Colors", kr(649, 1299), "tech-pants-dusty-olive",
   "The old version of the tech pants, in tapered and regular fits and letter sizes, at half price. Dusty olive has every size."),
 "x3": (L, "Cargo Shorts &rsquo;25, Light Green or Grey", kr(299, 999), "cargo-shorts-light-green-copy",
   "Last summer&rsquo;s cargo shorts at 70% off, in a handful of sizes."),
}
SECTIONS = [
 ("New for Fall/Winter &rsquo;26", "fw26", ["n1", "n2", "n3", "n4", "n5", "n7"],
  "<strong>Six pieces &middot; 999&ndash;1,799 kr</strong>The core, reworked: new colors, one fit for the tech pants and two outer layers."),
 ("Polos and Layers", "layers", ["n6", "l4", "l3", "l1", "l2"],
  "<strong>Five pieces &middot; 699&ndash;1,099 kr</strong>What goes under the anorak, from the tech polo to the fleece."),
 ("Hats", "hats", ["h1", "h2", "h3", "h4", "h5", "h6"],
  "<strong>Six pieces &middot; 299&ndash;599 kr</strong>Two dad caps, a structured cap, two beanies and a visor for later."),
 ("The Gift Shop", "gifts", ["g1", "g2", "g3", "g4", "g5"],
  "<strong>Five pieces &middot; 250&ndash;399 kr</strong>From Local Rule&rsquo;s Christmas gift shop, all under 500 kr."),
 ("Marked Down", "sale", ["x1", "x2", "x3"],
  "<strong>Three pieces &middot; 249&ndash;649 kr</strong>Older seasons, cut by half or more, in the sizes that are left."),
]
N = 25
PQ = {
 "fw26": ("Rain or wind, keep playing.", "Local Rule, on the Tech Anorak"),
 "layers": ("Most technical golf polos look technical. This one doesn&rsquo;t.", "Local Rule, on the Performance Polo"),
 "gifts": ("You spend hours beside golfers in exactly the conditions Local Rule is made for.", "Local Rule, on the Caddie Program"),
}
BANDS = {
 "fw26-after": ("On the Course", "From Local Rule&rsquo;s own course shoots: the midlayer, the towel and the tech shorts out on the links.",
   [("band-1", "A golfer in a sage Local Rule midlayer with a Local Rule towel over his shoulder on a grassy links slope", "Midlayer and towel"),
    ("band-2", "A golfer in a white tee, tech shorts and a cream cap hitting a chip under a blue sky", "Tech Shorts, beige"),
    ("band-3", "A man in a pale yellow Local Rule cotton cap and a white Local Rule tee on a golf course", "Cotton Cap and tee")]),
 "hats-after": ("Cold Rounds", "Beanies and caps, worn the way Local Rule shoots them.",
   [("band-4", "A golfer in a burgundy Local Rule pom pom beanie and a dark jacket holding a club on a grey day", "Pom Pom Beanie"),
    ("band-5", "A golfer in a cream pom pom beanie and an olive jacket at the top of his swing", "Winter swing"),
    ("band-6", "A man in a black Local Rule baseball cap with a white LR and a black sweatshirt", "Baseball Cap, black")]),
}
TAKE = """
<section class="products" data-btk="take">
  <div class="writeup-body mag-drop">
    <div class="drop-tag grass">The TGI Take</div>
    <p>We profiled Local Rule on September 20, and in November we covered two of its new layers before they shipped. Three months on, the Stockholm brand has put out its whole fall/winter collection, restocked its Pleated Trousers with two new colors, reworked its best-selling Tech Pants, opened a Christmas gift shop and started a program for caddies.</p>
    <p><strong>What&rsquo;s new.</strong> FW26 is the core, rethought rather than replaced. The Tech Pants now come in one straight fit instead of two, with an elastic waistband and waist-and-inseam sizing. The Pleated Trousers are back in five colors, off-white and olive among them. The Midlayer Q-zip and the Tech Anorak, pre-orders when we wrote about them, are in stock, and the Tech Vest and Tech Shorts are back. Prices are in kronor, as Local Rule charges them, with a rough US figure.</p>
    <p><strong>The Caddie Program.</strong> The newest thing on the site is not a garment. Caddies can now apply to wear Local Rule on the bag: they get a cap, a technical polo, tech shorts and crew socks, 10% of every order through their code back as store credit, 15% off for the golfers they send and 20% off for themselves. Applicants have to be 18 or older and, in Local Rule&rsquo;s words, don&rsquo;t need a social following. If you buy one thing, make it the Lightweight Tech Pants at 1,299 kr.</p>
  </div>
  <aside class="sidebar">
    <div class="sidebar-card">
      <div class="sidebar-label">What&rsquo;s New</div>
      <div class="sidebar-detail"><span class="l">FW26 collection</span><span>In stock</span></div>
      <div class="sidebar-detail"><span class="l">Pleated Trousers</span><span>Five colors</span></div>
      <div class="sidebar-detail"><span class="l">Tech Pants</span><span>One fit, new sizing</span></div>
      <div class="sidebar-detail"><span class="l">Caddie Program</span><span>New</span></div>
      <div class="sidebar-detail"><span class="l">Range here</span><span>249&ndash;1,799 kr</span></div>
      <div class="sidebar-detail"><span class="l">Our pick</span><span>Lightweight Tech Pants</span></div>
      <a href="https://local-rule.com" class="sidebar-cta" target="_blank" rel="noopener">Shop Local Rule &#8599;</a>
      <div class="hashtags">
        <span class="hashtag">#LocalRule</span>
        <span class="hashtag">#Stockholm</span>
        <span class="hashtag">#BrandRevisited</span>
      </div>
    </div>
  <div class="aff-disclosure" style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;text-transform:uppercase;opacity:.5;margin-top:14px;line-height:1.6;">Some links may earn TGI a commission &mdash; <a href="/disclosure" style="border-bottom:1px solid currentColor;">details</a></div>
  </aside>
</section>
"""
IDEA = """
<section class="products" data-btk="idea" style="margin-top:8px;padding-bottom:24px">
  <div style="text-align:center"><div class="drop-tag grass">The Idea</div>
  <h2 class="products-hdr" id="idea">What Local Rule Is Going For</h2></div>
  <div class="mag-split">
    <figure><img src="/images/local-rule-revisit/idea.jpg" alt="A golfer in a navy Local Rule midlayer, beige shorts and a white cap sitting on a links slope with an iron" loading="lazy" /><figcaption>Midlayer Q-zip, navy, on the course</figcaption></figure>
    <div class="mag-text">
      <p>A local rule is the extra sheet a club prints for its own course, the sanctioned exception to the general rules of golf. The brand has always used the name to say where it stands: golf clothes that look like Swedish sportswear rather than pro-shop stock, quiet enough to wear off the course.</p>
      <p><strong>The core, again and again.</strong> Local Rule does not work in big new collections. It drops through the year in small runs and keeps returning to the same pieces: the tech polo, the tech pants, the pleated trouser, the midlayer. FW26 is that habit at its clearest. Almost nothing here is a new silhouette; most of it is a known piece in a new color or a better fit.</p>
      <p><strong>Built for weather.</strong> The fall line reads like a layering system, and Local Rule writes it up that way: a pique-look polo, a midlayer over it, a vest or a waterproof anorak on top, a neckwarmer and a beanie for the walk. Its pitch for the anorak is four words long, and that is the whole idea.</p>
    </div>
  </div>
</section>
"""
STORY = """
<section class="products" data-btk="story" style="margin-top:8px;padding-bottom:48px">
  <div style="text-align:center"><div class="drop-tag grass">The Story</div>
  <h2 class="products-hdr" id="story">Stockholm, Portugal, Bor&aring;s, and Now the Bag</h2></div>
  <div class="writeup-body mag-drop">
    <p>Local Rule launched in Stockholm in May 2022 with eighteen garments: polos, windbreakers, vests and trousers, plus bucket hats, caps, tees, towels and a golf bag. The collection was designed in Sweden and made in Portugal from mostly Italian fabric, and it came from two men who had spent years making advertising for other companies.</p>
  </div>
  <div class="mag-gap"></div>
  <div style="text-align:center"><div class="mag-kick">The Founders</div></div>
  <div class="founders">
    <div class="founder"><div class="fn">Simon Madeling</div><div class="fr">Co-founder &middot; CEO</div>
      <p>Founded and ran the Stockholm advertising agency Think Agency. At launch he told the Swedish trade title Golfbranschen that after seven years of running their own consultancy and making creative work for clients, they decided to build a brand of their own.</p></div>
    <div class="founder"><div class="fn">David Zetterlund</div><div class="fr">Co-founder &middot; Marketing and product</div>
      <p>A partner and strategist at Think Agency before Local Rule, and now the one who runs marketing and product. His name was on the July 2025 post announcing that production was moving home to Bor&aring;s.</p></div>
    <div class="founder"><div class="fn">Henrik Svensson</div><div class="fr">Co-founder &middot; Operations</div>
      <p>Came in to run operations as the first collection took shape. By 2023, Golfbranschen named all three, Svensson, Zetterlund and Madeling, as the brand&rsquo;s founders.</p></div>
  </div>
  <div class="mag-quote"><div class="qq">&ldquo;&Auml;nda sedan vi var sm&aring; har vi k&auml;nt att kl&auml;derna k&auml;nns l&ouml;jliga men inget annat fanns, och inget annat fick b&auml;ras.&rdquo;</div>
    <div class="tr">In English: ever since we were small we have felt that the clothes were ridiculous, but nothing else existed, and nothing else was allowed to be worn.</div>
    <div class="who">&mdash; David Zetterlund, co-founder, to Golfbranschen, May 2023</div></div>
  <div class="mag-split rev">
    <figure><img src="/images/local-rule-revisit/story-1.jpg" alt="A navy Local Rule baseball cap with a white LR sitting on a wooden block" loading="lazy" /><figcaption>From the FW25 line sheet</figcaption></figure>
    <div class="mag-text">
      <div class="mag-kick">2025 and 2026</div>
      <h3>Making the local part literal</h3>
      <p>In July 2025 Local Rule began moving production home to Bor&aring;s, a city with a long textile history: the shorts first, then the socks. By 2026 the ripstop headcovers carried Made in Sweden in their own spec list.</p>
      <p>In March 2026 it opened its first shop, a 55-square-meter space on Humleg&aring;rdsgatan in Stockholm, after years of selling online and through Stadium and Dormy. Its own FAQ lists two international stockists: Soft Hands Club in the UK and Bisque Golf in Amsterdam.</p>
    </div>
  </div>
  <div class="mag-gap"></div>
  <div class="mag-split">
    <figure class="wide"><img src="/images/local-rule-revisit/story-2.jpg" alt="Three Local Rule x NNRG milled putters with iridescent purple, blue and copper finishes" loading="lazy" /><figcaption>Local Rule &times; NNRG, April 2025. Sold out.</figcaption></figure>
    <div class="mag-text">
      <div class="mag-kick">The one-offs</div>
      <h3>A putter, a football shirt, a bottle</h3>
      <p>The side projects have stayed small and strange. In April 2025 Local Rule released a milled putter with New Energy Golf, finished in the greens, blues and purples of the northern lights, at 7,999 kr; it is long sold out. There has been a Swedish football jersey and, still in stock, a Nalgene bottle with Local Rule printed all over it.</p>
    </div>
  </div>
  <div class="mag-gap"></div>
  <div class="mag-split rev">
    <figure><img src="/images/local-rule-revisit/story-4.jpg" alt="A smiling golfer in a burgundy Local Rule pom pom beanie and a navy vest beside a flag on a links course" loading="lazy" /><figcaption>Pom Pom Beanie, burgundy</figcaption></figure>
    <div class="mag-text">
      <div class="mag-kick">Now</div>
      <h3>On the bag</h3>
      <p>The Caddie Program is a small, telling move for a three-person company. Rather than paying for reach, it is asking the people who walk eighteen holes for a living to wear the clothes and recommend them when they mean it. We found no new press on Local Rule since September and no new collaboration; the news this winter is on the brand&rsquo;s own site.</p>
      <p>For more, read our <a href="/drops/brand-to-know-local-rule">Local Rule Brand to Know</a>, the <a href="/drops/five-small-golf-drops-november-2026">November drops</a> where we first covered the anorak and midlayer, and the <a href="/brands/local-rule">Local Rule brand page</a>.</p>
    </div>
  </div>
</section>
"""
FAQ = []
LOOKBOOK = ""
FRN = json.loads((ROOT / "research/local-rule-revisit/frames.json").read_text())
OUT = ROOT / f"drops/{SLUG}.html"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
MAG_CSS = '''<style>/*TGI-MAG*/
.mag-dek{font-family:var(--serif);font-style:italic;font-size:clamp(19px,2vw,24px);line-height:1.4;max-width:760px;margin:14px auto 0;text-align:center;color:#3f443e}
.mag-drop>p:first-of-type::first-letter{float:left;font-family:var(--serif);font-weight:600;font-size:64px;line-height:.82;padding:6px 10px 0 0;color:var(--grass)}
.mag-split{max-width:1100px;margin:0 auto;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:56px;align-items:center}
.mag-split.rev{grid-template-columns:minmax(0,7fr) minmax(0,5fr)}.mag-split.rev>figure{order:2}
.mag-split figure{margin:0}.mag-split figure img{width:100%;display:block;aspect-ratio:4/5;object-fit:cover;border:.5px solid var(--ink)}
.mag-split figure.wide img{aspect-ratio:3/2}
.mag-split figcaption,.mag-fig figcaption{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;opacity:.5;margin-top:9px;line-height:1.5}
.mag-text{text-align:left;font-size:17px;line-height:1.75}.mag-text p{margin:0 0 16px}.mag-text h3{font-family:var(--serif);font-weight:600;font-size:24px;margin:0 0 12px;letter-spacing:-.01em}
.mag-kick{font-family:var(--mono);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--grass);margin-bottom:10px}
.founders{max-width:1100px;margin:8px auto 0;display:grid;grid-template-columns:repeat(3,1fr);gap:28px;text-align:left}
.founder{border-top:1px solid var(--ink);padding-top:16px}.founder .fn{font-family:var(--serif);font-weight:600;font-size:23px;line-height:1.15}
.founder .fr{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--grass);margin:6px 0 10px}
.founder p{font-size:15.5px;line-height:1.65;margin:0}
.mag-quote{max-width:820px;margin:56px auto;text-align:center}.mag-quote .qq{font-family:var(--serif);font-size:clamp(22px,2.6vw,30px);line-height:1.35;color:var(--grass)}
.mag-quote .tr{font-family:var(--serif);font-style:italic;font-size:17px;opacity:.75;margin-top:14px}.mag-quote .who{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;opacity:.5;margin-top:12px}
.mag-gap{height:56px}
@media(max-width:820px){.mag-split,.mag-split.rev{grid-template-columns:1fr;gap:22px}.mag-split.rev>figure{order:0}.founders{grid-template-columns:1fr;gap:20px}.mag-drop>p:first-of-type::first-letter{font-size:52px}}
</style>
'''
GRID_CSS = MAG_CSS + ('<style>/*TGI-R3-GRID*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}</style>\n')
def card(k, idx):
    brand, item, price, handle, copy = P[k]
    url = handle if handle.startswith("http") else SHOP + handle
    fr = FRN[k]
    label = H.unescape(f"{brand} {item}").replace('"', "")
    imgs = "".join(f'<div class="pg-frame"><img src="{f}" alt="{H.escape(label)} &middot; view {j+1} of {len(fr)}" loading="lazy" /></div>'
                   for j, f in enumerate(fr))
    dots = "".join(f'<button class="pg-dot{" on" if j == 0 else ""}" data-i="{j}" aria-label="View image {j+1}"></button>'
                   for j in range(len(fr)))
    return (f'<div class="product-card" id="p-{idx}" data-frames="{len(fr)}"><div class="product-gallery">'
            f'<div class="pg-track">{imgs}</div>'
            f'<button class="pg-arw prev" aria-label="Previous image">&#8249;</button>'
            f'<button class="pg-arw next" aria-label="Next image">&#8250;</button>'
            f'<span class="pg-count">1/{len(fr)}</span><div class="pg-dots">{dots}</div></div>'
            f'<div class="product-body"><div class="product-brand">{brand}</div>'
            f'<div class="product-name">{item} &middot; {price}</div>'
            f'<div class="product-desc">{copy}</div>'
            f'<a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>')


def faq_html():
    rows = "\n".join(f'    <details open class="faq-q"><summary>{H.escape(q)}</summary><p>{H.escape(a)}</p></details>'
                     for q, a in FAQ)
    return (f'\n<section class="products" style="border-top:none;padding-top:48px">\n'
            f'  <h2 class="products-hdr" id="faq">The Questions</h2>\n  <div class="faq">\n{rows}\n  </div>\n</section>\n\n')




def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    items, pos = [], 1
    for sec in SECTIONS:
        for h in sec[2]:
            items.append({"@type": "ListItem", "position": pos, "url": (P[h][3] if P[h][3].startswith("http") else SHOP + P[h][3]), "name": H.unescape(f"{P[h][0]} {P[h][1]}")})
            pos += 1
    blocks = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
         "url": URL, "image": og, "datePublished": "2026-12-16", "dateModified": "2026-12-16",
         "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington",
                    "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
         "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"},
         "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": TITLE, "itemListElement": items},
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
<meta name="twitter:title" content="{t}" />
<meta name="twitter:description" content="{d}" />
<link rel="canonical" href="{URL}" />
<link rel="preload" as="image" href="{IMG}/hero.jpg" />
{ld}"""



def pq(k):
    q, who = PQ[k]
    return (f'\n<div class="pull-quote" style="margin:56px auto 24px">\n  <div class="pull-quote-inner">'
            f'&ldquo;{q}&rdquo;<span class="pull-quote-attr">&mdash; {who}</span></div>\n</div>\n')


def band(k):
    kick, line, items = BANDS[k]
    figs = "\n".join(f'  <figure><img src="{IMG}/{f}.jpg" alt="{alt}" loading="lazy" /><figcaption class="ig-cap">{cap}</figcaption></figure>' for f, alt, cap in items)
    return (f'\n<section class="products" style="margin-top:8px;">\n  <p class="cat-kicker"><strong>{kick}</strong>{line}</p>\n'
            f'  <div class="ig-grid">\n{figs}\n</div>\n</section>\n')


def section(sec, n0):
    h2, anchor, ids, kicker = sec
    cards = "\n".join(card(k, n0 + j) for j, k in enumerate(ids))
    return (f'\n<section class="products" style="margin-top:8px;">\n'
            f'  <div class="drop-tag grass">{len(ids)} {"pick" if len(ids)==1 else "picks"}</div>\n'
            f'  <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n'
            f'  <p class="cat-kicker">{kicker}</p>\n'
            f'    <div class="products-grid" data-n="{len(ids)}">\n{cards}\n    </div>\n</section>\n'), n0 + len(ids)


def main(apply_):
    ids = [k for s in SECTIONS for k in s[2]]
    assert len(ids) == N == len(set(ids)) and set(ids) == set(P), (len(ids), set(P) ^ set(ids))
    for k in ids:
        assert FRN[k] and all((ROOT / f.lstrip("/")).is_file() for f in FRN[k]), k
    d = DONOR.read_text(encoding="utf-8")
    head_rest = d[d.index("<style>"):d.index('<div class="breadcrumb">')]
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Drops &amp; Brands</a><span>/</span>
  {BC}</div>

<header class="drop-header">
  <h1>{H1}</h1>
  <p class="mag-dek">Three months after our profile, the Stockholm label has rebuilt its core for winter, brought back its trousers in five colors and started kitting out caddies.</p>
  <div class="drop-meta">
    <span>Brand Revisited &middot; Stockholm, Sweden &middot; Since 2022</span><span class="dot"></span>
    <span>25 picks &middot; prices in kronor, checked December 16, 2026</span>
  </div>
</header>

<div class="drop-hero"><div class="drop-hero-img"><img src="{IMG}/hero.jpg" alt="Two golfers in Local Rule on the course: one pitching in a navy midlayer and beige shorts, one chipping in a white tee and tech shorts" fetchpriority="high" /></div></div>
"""
    body += TAKE + IDEA  # Lenny 28 Oct: the story closes the post in place of The Questions
    n = 1
    for s in SECTIONS:
        if s[1] + "-before" in BANDS: body += band(s[1] + "-before")
        if s[1] in BANDS: body += band(s[1])
        if s[1] in PQ: body += pq(s[1])
        o, n = section(s, n); body += o
        if s[1] + "-after" in BANDS: body += band(s[1] + "-after")
    body += STORY
    out = head_top() + head_rest.replace("</head>", GRID_CSS + "</head>", 1) + body + tail
    print(f"  {n-1} cards")
    if not apply_:
        print("  dry run — pass --apply"); return
    OUT.write_text(out, encoding="utf-8")
    fin = OUT.read_text(encoding="utf-8")
    above = re.sub(r"<style\b.*?</style>|<!--.*?-->", "", fin[:fin.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S)
    bad = []
    if fin.count('class="product-card"') != N: bad.append("card count")
    if re.search(r"\bworth\b", re.sub(r"\bFort\s+Worth\b", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<script\b.*?</script>", " ", above))), re.I): bad.append("banned word")
    for f in set(re.findall(rf'src="({IMG}/[^"]+)"', fin)):
        if not (ROOT / f.lstrip("/")).is_file(): bad.append("missing " + f)
    for href in set(re.findall(r'href="(/(?:drops|guides)/[^"#]+)"', above)):
        if not (ROOT / (href.lstrip("/") + ".html")).is_file(): bad.append("dead link " + href)
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print(f"  wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main("--apply" in sys.argv)
