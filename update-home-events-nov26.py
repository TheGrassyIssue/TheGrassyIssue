#!/usr/bin/env python3
"""update-home-events-nov26.py — rebuild the homepage "Austin Events" module, 28 Nov 2026.
Lenny: "all the Austin events on the homepage are out of date". The module still showed Golf for Joy (Nov 8-9),
the Austin Championship (Nov 12-15), the Joe Black Cup (Nov 16-17) and an NCAA men's regional at UT Golf Club
(May 2027) that the NCAA never awarded to Austin (2027 men's hosts: TPC Myrtle Beach, Pfau, Karsten Creek,
Rawls, Gallery, Tennessee National). Replaced with what is actually on: Butler leagues (every Wednesday),
the Golfinity Tour (monthly), RGC Austin (ongoing) and the Hill Country Amateur (May 15-16, 2027), all checked
on the organizers' own pages 28 Nov 2026. refresh-home-events.py (now in the deploy) drops dated cards once played.
Winter update, same day (Lenny: "the austin golf calendar lives on the homepage towards the bottom and the events
page"): added Back Nine's Winter Bash (Nov 30-Dec 13, thebackninegolf.com), Five Iron opening at 501 Congress
(December, no day published; label "Opens Dec" has no day so refresh-home-events keeps it — retire it once open)
and Opera on the Greens (Mon May 10, 2027, Onion Creek, austinopera.org). The "full calendar" link now goes to /events.
Later the same day (Lenny): "Max of four events on the homepage in a single row ... These are just for cool and
interesting and casual golf events around Austin and within driving distance." So the module is four casual picks:
Five Iron opening, Butler morning league, Golfinity Tour, RGC Austin. Back Nine's Winter Bash stays on /events.
Idempotent; dry run by default.
"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent
HOME = ROOT / "index.html"
U = "utm_source=thegrassyissue&amp;utm_medium=referral&amp;utm_campaign=home&amp;utm_content=index"
EV = [
 ("https://fiveirongolf.com/", "Opens Dec", "Indoor", "/images/austin-events/five-iron-austin.jpg",
  "A rendering of Five Iron Golf's downtown Austin bays and bar", "501 Congress &middot; Downtown", "Five Iron Golf Opens",
  "Trackman bays, duckpin bowling and a full bar and kitchen on Congress. Five Iron says December; no opening day yet.", "fiveirongolf.com"),
 ("https://butlerpitchandputt.com/leagues-tourneys", "Every Wed", "League", "/images/austin-events/butler-leagues.jpg",
  "Butler Pitch &amp; Putt in downtown Austin", "Butler Pitch &amp; Putt &middot; Downtown", "Morning Social League",
  "Every Wednesday at 8am: a $3 pot, a different format each week, and singles get paired with new people. Nine holes in about an hour, breakfast after.", "butlerpitchandputt.com"),
 ("https://golfinity.com/leagues-tournaments", "Monthly", "Indoor", "/images/austin-events/golfinity.jpg",
  "Simulator bays at Golfinity Austin", "Golfinity &middot; Austin", "The Golfinity Tour",
  "A free monthly simulator series on a 300-inch screen, scored on Trackman, with championship prizes. Walk-ins welcome, rain or shine.", "golfinity.com"),
 ("https://randomgolfclub.com/collections/chapter-events", "Ongoing", "Community", "/images/event-rgc-austin.jpg",
  "Random Golf Club members on the course in Austin", "Various Austin courses", "Random Golf Club &mdash; Austin Chapter",
  "Open chapter rounds for all skill levels: show up knowing nobody and leave with a group text. Check their page for the next date.", "randomgolfclub.com"),
]
def card(h, date, typ, img, alt, venue, title, desc, src):
    return f'''    <a href="{h}?{U}" target="_blank" rel="noopener" class="event-card">
      <div class="event-img">
        <span class="event-date">{date}</span>
        <span class="event-type">{typ}</span>
        <img src="{img}" alt="{alt}" style="width:100%;height:100%;object-fit:cover;display:block;" loading="lazy" />
      </div>
      <div class="event-body">
        <div class="event-venue">{venue}</div>
        <div class="event-title">{title}</div>
        <div class="event-desc">{desc}</div>
        <div class="event-source">{src} &#8599;</div>
      </div>
    </a>
'''
def main(apply_):
    assert len(EV) <= 4, "homepage Austin Events is max four cards, one row (Lenny, 28 Nov 2026)"
    s = HOME.read_text(encoding="utf-8")
    m = re.search(r'<section class="events"[^>]*>', s); i = m.start(); j = s.index("</section>", i)
    blk = s[i:j]
    a = blk.index('<div class="events-grid">') + len('<div class="events-grid">')
    b = blk.rindex("</div>")
    new = blk[:a] + "\n" + "".join(card(*e) for e in EV) + "  " + blk[b:]
    new = re.sub(r'\d+ upcoming &mdash; see the full calendar', f'{len(EV)} upcoming &mdash; see the full calendar', new)
    new = new.replace('href="/drops/austin-golf-events-calendar"', 'href="/events"')
    for f in [e[3] for e in EV]:
        assert (ROOT / f.lstrip("/")).is_file(), f
    s = s[:i] + new + s[j:]
    if not apply_:
        print("  dry run — pass --apply"); return
    HOME.write_text(s, encoding="utf-8"); print(f"  wrote index.html — Austin Events: {len(EV)} cards")
if __name__ == "__main__":
    main("--apply" in sys.argv)
