#!/usr/bin/env python3
"""Editorial bodies for taxonomy pages that have earned one.

build-brand-taxonomy.py generates eighteen pages from a title, a description and
an intro. That is the right floor for a page whose job is routing. It is not
enough for a page someone might arrive at from a search engine having never
heard of us.

This module holds the long-form body for the pages we choose to build out, keyed
by taxonomy slug. A slug absent from BODIES renders exactly as before, so
nothing here can break the other seventeen.

Each entry:
  top     -- sections rendered BETWEEN the intro and the brand grid. Explainer
             material: what the category is, how to read it, what the words mean.
  bottom  -- sections rendered AFTER the brand grid. For gorpcore this is one
             carousel per brand (tax_brands.py), four products each.
  faq     -- [(question, answer)] rendered as a visible FAQ and merged into the
             page's JSON-LD as a FAQPage entity.

HOUSE RULES THAT APPLY HERE AS THEY DO TO POSTS: no 'worth'; no ranking other
brands down; every price read from the brand's own store with the date stated;
never a currency we have not verified.

PRICES IN THIS FILE WERE READ 9/17/26. Sounder charges in sterling and Left of
Field in Australian dollars, because that is what their own stores charge — do
not silently convert them to dollars, and do not copy the site's older Left of
Field figures, which are in USD and do not reconcile against the AUD list price.
"""
import tax_brands

GORP_TOP = """
<section class="tx-sec">
  <h2>What gorpcore means once it reaches a golf course</h2>
  <p>Gorp is trail mix &mdash; good old raisins and peanuts. Gorpcore is what happened when the
  clothing built for carrying that trail mix up a mountain became something people wore because
  they liked how it looked. The golf version arrives late and sideways, and the reason it works is
  more practical than the name suggests.</p>
  <p>Golf already had technical clothing. It simply called it performance, cut it in a polo shape,
  and made it out of shiny polyester. What changes under gorpcore is not the technology but the
  reference: the benchmark stops being a tour player in a Sunday red and starts being hiking,
  climbing and camping kit. That shift matters on the course because a golfer who walks is doing
  roughly a four-mile hike with weather exposure and a load hanging off one shoulder. Outdoor gear
  is designed for exactly that problem. Golf performance apparel is designed around a swing.</p>
  <p>Which is why the pieces on this page skew toward outer layers, bags and trousers rather than
  polos. The polo was never the thing gorpcore had an argument with.</p>
</section>

<section class="tx-sec">
  <h2>The materials, decoded</h2>
  <p>Most of the vocabulary here is borrowed wholesale from outdoor retail, and it is genuinely
  descriptive rather than decorative &mdash; each of these words names a specific construction you
  can see or feel. Here is what the ones you will actually encounter mean.</p>
  <dl class="tx-gloss">
    <dt>Ripstop</dt>
    <dd>The faint grid you can see in the cloth. A reinforcing thread is woven in every few
    millimetres, so a tear runs to the next square and stops rather than opening up the panel.
    <strong>Sounder</strong>'s Pac Mach range uses a Japanese recycled-polyester ripstop light
    enough that the jacket stuffs into a bag made from the same cloth.</dd>

    <dt>Dyneema composite</dt>
    <dd>Not a weave at all &mdash; a laminate, with ultra-high-molecular-weight polyethylene fibre
    laid in sheets between films. It reads matte and slightly papery in the hand and takes no
    leather trim. <strong>Sentinel Golf</strong> builds its Basecamp Walker from it.</dd>

    <dt>X-Pac</dt>
    <dd>A laminated sailcloth construction, usually with a visible X-shaped reinforcing grid. It is
    the standard material for small hard-wearing carry items; Sentinel's rangefinder case pairs an
    RX30 face with a 1.5mm neoprene lining.</dd>

    <dt>Saltex</dt>
    <dd>A nylon woven in Japan, given a salt bath and then heat-treated, which leaves it reacting
    to humidity rather than sitting dead. Sentinel's collaboration with Chicago's 1733 wraps it
    around cotton batting and a 400D packcloth lining.</dd>

    <dt>Polar fleece</dt>
    <dd>Sounder's Himalayas range is Italian polar fleece made up in Portugal &mdash; and the name
    is the joke the whole category runs on. It is called Himalayas after the Ladies' Putting Course
    at St Andrews, not the mountain range.</dd>

    <dt>Hydrostatic head</dt>
    <dd>The millimetre figure on a waterproof: how tall a column of water the fabric holds back
    before it lets go. Sounder's jacket with Protected Species is rated to 15,000mm, with laser-cut
    and heat-welded seams and a two-year waterproof guarantee.</dd>

    <dt>The gusset</dt>
    <dd>The oldest idea here and still the best. A diamond panel set into the crotch of a trouser
    lets the leg travel without the waistband following it. <strong>Gramicci</strong> put one in a
    climbing pant in 1982 alongside an integrated webbing belt, and neither detail has needed
    revising since.</dd>
  </dl>
</section>

<section class="tx-sec">
  <h2>Two routes in, and they behave differently</h2>
  <p>The brands below arrive at the same place from opposite directions, and it is the single most
  useful thing to know before you shop the category.</p>
  <p><strong>Adopted.</strong> <strong>Gramicci</strong> has been making the same climbing pant
  since 1982 and got pulled onto golf courses by golfers, not by a marketing plan.
  <strong>Carhartt WIP</strong> has made workwear-derived clothing in Europe under licence since
  1994 and turns up on this page because of one pique polo. <strong>Arc&rsquo;teryx</strong>,
  <strong>Salomon</strong>, <strong>Goldwin</strong> and <strong>Purple Mountain Observatory</strong>
  come from mountains and trails. None of these set out to dress a golfer first. The fit is
  roomier than golf cuts, the fabrics are heavier, and nothing has been engineered around a
  shoulder turn.</p>
  <p><strong>Built.</strong> <strong>Sentinel Golf</strong>, <strong>Sounder</strong>,
  <strong>Left of Field Golf</strong>, <strong>Agronomy Workshop</strong>,
  <strong>Odd Ritual</strong>, <strong>Sunday Golf</strong> and <strong>Ghost Golf</strong> went the
  other way, taking outdoor materials and outdoor hardware and making golf product out of them on
  purpose. Left of Field designed its Elements line after a trip to Barnbougle and named the pieces
  after the coast around it. Sentinel put Dyneema on a bag pattern that had been settled since the
  1990s. These fit like golf clothing and behave like outdoor clothing, which is the combination
  most people are actually looking for.</p>
  <p>A third position sits between them and is the reason this page is not just a fabric list.
  <strong>Agronomy Workshop</strong> and <strong>Odd Ritual</strong> work in heavy cotton and cotton
  twill rather than laminates &mdash; a 17.5oz work shirt made in Los Angeles, a 230gsm twill caddie
  jacket made in Cape Town. No membrane, no rating, no grid in the weave. They belong here because
  gorpcore has always had a workwear half, and because a cotton shirt that shrugs off a morning is
  solving the same problem by older means.</p>
</section>
"""

GORP_FAQ = [
 ("What does gorpcore mean in golf?",
  "Gorpcore describes outdoor and hiking clothing worn as a style choice rather than for a hike "
  "&mdash; gorp being trail mix. In golf it means ripstop, fleece, laminated bag fabrics, webbing "
  "and bucket hats replacing the shiny polyester that the category used to call performance. The "
  "practical case is that walking eighteen holes is closer to a four-mile hike with a load than it "
  "is to any other sport, so equipment designed for hiking tends to do the job well."),
 ("Is gorpcore allowed under a golf dress code?",
  "Usually, but the checks are the same ones as always and have nothing to do with the fabric. "
  "Most private clubs still ask for a collar, still refuse denim, and many still ask that a hat be "
  "worn forward. A ripstop jacket, a fleece and a gusseted cotton trouser pass those tests without "
  "difficulty. The pieces that draw attention are collarless tops and cargo pockets, so if you are "
  "playing somewhere with a printed code, that is the pair to check before you go."),
 ("How is this different from technical golf apparel?",
  "Mostly by reference point rather than by technology. Technical golf apparel takes a golf "
  "silhouette and improves the fabric. Gorpcore takes an outdoor silhouette &mdash; a shell, a "
  "fleece, a gusseted trouser &mdash; and brings it to the course largely as it is. You can see the "
  "difference in what each one optimises: a golf polo is cut around the swing, while a hiking shell "
  "is cut around carrying something for several hours in weather."),
 ("Which of these brands actually make golf-specific products?",
  "Sentinel Golf, Left of Field Golf, Sounder, Sunday Golf, Ghost Golf, Agronomy Workshop and Odd "
  "Ritual all design for golf directly. Gramicci and Carhartt WIP make outdoor and workwear "
  "clothing that golfers adopted, so nothing in either range is built around a golf swing. "
  "Arc&rsquo;teryx, Salomon and Purple Mountain Observatory are outdoor labels golfers borrow from; "
  "Goldwin, a Japanese ski-wear maker, has made golf clothes alongside its mountain lines since 1981."),
 ("What should I buy first?",
  "An outer layer, because it is where the difference is most obvious and most useful. A packable "
  "ripstop jacket covers the wind and the shower you did not plan for and takes up almost no room "
  "in the bag; a proper waterproof with a stated hydrostatic head and welded seams is the step up "
  "from that. Bags and trousers are the deeper end of the category and are easier to judge once you "
  "have lived with one piece of it."),
]


BODIES = {
 "gorpcore": {"top": GORP_TOP,
              "bottom": tax_brands.brands_section(tax_brands.GORP_BRANDS),
              "faq": GORP_FAQ},
}


# ------------------------------------------------------------------ independent
# 4 Oct 2026. Lenny approved the "independent golf brands" SEO plan (steps 1-3): one page per search,
# make this page the definitive answer (answer-first definition, at-a-glance table, sections by what the
# brands make, FAQ, visible updated date), and cross-link the three brand pages with the exact search words.
# Everything below is generated from data/brands.json at build time, so counts and rows never go stale.
import json as _json, datetime as _dt, html as _html, os as _os2
_B = _json.load(open(_os2.path.join(_os2.path.dirname(_os2.path.abspath(__file__)), "data", "brands.json"), encoding="utf-8"))
_IND = sorted((b for b in _B if "independent" in b.get("tags", [])), key=lambda b: b["name"].lower())
_N, _ALL = len(_IND), len(_B)
_today = _dt.date.today()
_ASOF = f"{_today:%B} {_today.day}, {_today.year}"
_CAT = [("apparel", "Independent golf apparel brands", "clothing"),
        ("headcovers", "Independent golf headcover makers", "headcovers"),
        ("bags", "Independent golf bag brands", "golf bags"),
        ("headwear", "Independent golf hat brands", "hats and caps"),
        ("accessories", "Independent golf accessory brands", "accessories, from ball markers to towels")]
_LAB = {"apparel": "Apparel", "headcovers": "Headcovers", "bags": "Bags", "headwear": "Headwear",
        "accessories": "Accessories", "equipment": "Equipment", "art": "Art", "community": "Community"}
def _e(s): return _html.escape(s or "", quote=True)
def _loc(b):
    l = (b.get("loc") or "").strip(" —-")
    return l if l and l != "—" else "&mdash;"
def _link(b): return f'<a href="/brands/{b["slug"]}">{_e(b["name"])}</a>'

_rows = "\n".join(
    f'<tr><td>{_link(b)}</td><td>{_e(_loc(b)) if _loc(b) != "&mdash;" else "&mdash;"}</td>'
    f'<td>{", ".join(_LAB.get(c, c.title()) for c in b.get("cats", []))}</td></tr>' for b in _IND)
_cats = ""
for key, h2, noun in _CAT:
    ms = [b for b in _IND if key in b.get("cats", [])]
    if not ms: continue
    _cats += (f'<h3 class="tx-cat-h">{h2} <span class="tx-cat-n">{len(ms)}</span></h3>'
              f'<p>{len(ms)} of the {_N} make {noun}: ' + ", ".join(_link(b) for b in ms) + ".</p>\n")

IND_TOP = f"""
<section class="tx-sec">
  <div class="tx-updated">Updated {_ASOF} &middot; {_N} of the {_ALL} brands in the Index</div>
  <h2>Every independent golf brand in the Index, at a glance</h2>
  <p class="tx-sec-lead">Where each one is based and what it makes. Click a name for its page, its store and every post
  we have written about it.</p>
  <div class="tx-table-wrap"><table class="tx-table">
    <thead><tr><th>Brand</th><th>Based</th><th>Makes</th></tr></thead>
    <tbody>
{_rows}
    </tbody>
  </table></div>
</section>

<style>
#tx .tx-updated{{font-family:var(--bx-mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--bx-ink60);margin:0 0 14px}}
#tx .tx-table-wrap{{overflow-x:auto;margin:14px 0 0}}
#tx .tx-table{{width:100%;border-collapse:collapse;font-size:15px;line-height:1.4}}
#tx .tx-table th{{text-align:left;font-family:var(--bx-mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;padding:8px 10px 8px 0;border-bottom:1px solid var(--bx-ink,#141414)}}
#tx .tx-table td{{padding:8px 10px 8px 0;border-bottom:1px solid var(--bx-rule,#e6e4df);vertical-align:top}}
#tx .tx-intro a,#tx .tx-faq a{{color:inherit;text-decoration:none;border-bottom:1px solid currentColor}}
#tx .tx-table td a,#tx .tx-sec p a{{color:inherit;text-decoration:none;border-bottom:1px solid rgba(20,20,20,.3)}}
#tx .tx-cat-h{{font-family:var(--bx-serif,Georgia,serif);font-size:19px;margin:24px 0 6px;font-weight:600}}
#tx .tx-cat-n{{font-family:var(--bx-mono);font-size:11px;letter-spacing:.1em;opacity:.55;margin-left:6px}}
</style>
"""

IND_BOTTOM = """
<section class="tx-sec">
  <h2>Where to go next</h2>
  <p>For our ranked shortlist, the brands we have written about most, see
  <a href="/brands/best-independent-golf-brands">the 25 best independent golf brands</a>. For every brand we cover,
  independent or not, browse <a href="/brands">the full golf brand directory</a>.</p>
</section>
"""

IND_FAQ = [
 ("What is an independent golf brand?",
  "A golf brand owned by its founders or a family, with no parent company, licensing group or outside investors "
  "deciding what it makes. That is the definition The Grassy Issue uses for this list."),
 ("What are the best independent golf brands?",
  'Our ranked shortlist is <a href="/brands/best-independent-golf-brands">Our 25 Best Independent Golf Brands</a>, '
  "the independents we have written about most this year, each with who owns it and where it is based."),
 ("How many independent golf brands are there?",
  f"There is no official count. The Grassy Issue's Brand Index lists {_N} that meet our definition, out of {_ALL} "
  "golf brands in total, and the list grows as we cover new ones."),
 ("Where can I buy independent golf brands?",
  "Mostly direct from each brand's own online store. Every brand page in the Index links straight to the brand's "
  "shop, along with every post we have written about it."),
 ("Are big golf companies on this list?",
  "No. Brands owned by a larger group or backed by outside investors appear in the full brand directory, but not "
  "on the independent list."),
]

# PARKED 4 Oct 2026 (Lenny: "i don't love the design - lets table this for now"). Re-enable by uncommenting.
# BODIES["independent"] = {"top": IND_TOP, "bottom": IND_BOTTOM, "faq": IND_FAQ}
