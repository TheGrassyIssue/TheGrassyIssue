#!/usr/bin/env python3
"""update-events-page-nov26.py — refresh /events "Around Town & Beyond", 28 Nov 2026 (Lenny: "update the events block on the website").
- The Austin Championship (Nov 12-16, 2026) has been played: moved to Past events with the result
  (Chad Ramey, -20, 268, final round Monday Nov 16 after rain; Ben Kohles 2nd).
- Upcoming now: RGC Austin (kept), Butler Pitch & Putt leagues (weekly, verified live 28 Nov), Golfinity Tour
  (year-round, free, verified 28 Nov), 26th Hill Country Amateur, Crystal Falls, May 15-16 2027 (verified on crystalfallsgolf.com 28 Nov).
- Winter update (same day; Lenny: "the austin golf calendar lives on the homepage towards the bottom and the events page"):
  Back Nine Winter Bash (Nov 30-Dec 13), Five Iron opening at 501 Congress (December, no day published),
  Opera on the Greens (Mon May 10, 2027, Onion Creek). The "Every upcoming Austin golf date" link to the
  September post is removed: this page is the calendar.
- Scope (Lenny, later 28 Nov): "Remove the past events from the page. These are just for cool and interesting and
  casual golf events around Austin and within driving distance." Past-events section removed (and not re-added);
  Opera on the Greens (charity outing) and the Hill Country Amateur (championship) dropped as not casual;
  hero line rewritten to say what the page is for.
Idempotent: replaces the content between the Around Town list markers. Dry run by default.
"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent
P = ROOT / "events/index.html"
U = "utm_source=thegrassyissue&amp;utm_medium=referral&amp;utm_campaign=events&amp;utm_content=events"

def card(href, img, alt, badge_cls, badge, h3, p, meta):
    return f'''
    <a class="event-card" href="{href}" target="_blank" rel="noopener">
      <div class="event-card-img">
        <img src="{img}" alt="{alt}" loading="lazy" />
      </div>
      <div class="event-card-body">
        <div class="event-card-badges">
          <span class="badge {badge_cls}">{badge}</span>
        </div>
        <h3>{h3}</h3>
        <p>{p}</p>
        <div class="event-card-meta">{meta}</div>
      </div>
    </a>
'''

UPCOMING = [
 card(f"https://thebackninegolf.com/local/eastaustintx/tournaments/?{U}", "/images/austin-events/back-nine-winter-bash-wide.jpg", "Back Nine Winter Bash, 11/30 to 12/13",
      "badge-tournament", "Indoor &middot; Nov&ndash;Dec", "Back Nine Winter Bash &rsquo;26",
      "The first major of Back Nine&rsquo;s indoor season: two rounds of stroke play on Torrey Pines South, played whenever you like inside the two-week window, with every Back Nine location on one leaderboard. Handicaps are levelled, so you do not need a low one to win. $50; entry closes December 12 at 11:59pm.",
      "Back Nine &middot; East Austin &middot; Nov 30&ndash;Dec 13, 2026"),
 card(f"https://fiveirongolf.com/?{U}", "/images/austin-events/five-iron-austin.jpg", "A rendering of Five Iron Golf&rsquo;s downtown Austin bays and bar",
      "badge-community", "Opening &middot; December", "Five Iron Golf Opens on Congress",
      "The biggest change to Austin&rsquo;s indoor golf this winter: Trackman bays, duckpin bowling, a full bar and kitchen, lessons and Callaway fitting at 501 Congress. Five Iron says December but has not published an opening day. A founding membership at $159 a month is capped at 100 people.",
      "501 Congress Ave &middot; Downtown Austin &middot; December 2026"),
 card(f"https://randomgolfclub.com/collections/chapter-events?{U}", "/images/event-rgc-austin.jpg", "Random Golf Club community members on the course together",
      "badge-community", "Community", "Random Golf Club &mdash; Austin Chapter",
      "The global community of local golfers runs chapter events right here in Austin. Open invitations, all skill levels, and the kind of rounds where you show up knowing nobody and leave with a group text. Check their page for upcoming dates.",
      "Various Austin Courses &middot; Ongoing"),
 card(f"https://butlerpitchandputt.com/leagues-tourneys?{U}", "/images/austin-events/butler-leagues.jpg", "Golfers on the short course at Butler Pitch &amp; Putt in downtown Austin",
      "badge-community", "League &middot; Weekly", "Butler Pitch &amp; Putt Leagues",
      "The easiest winter golf in Austin. The Morning Social League tees off every Wednesday at 8am: a $3 pot, a different format each week, and singles get paired with new people. Nine holes, about an hour, breakfast after.",
      "Butler Pitch &amp; Putt &middot; Downtown Austin &middot; Every Wednesday"),
 card(f"https://golfinity.com/leagues-tournaments?{U}", "/images/austin-events/golfinity.jpg", "Simulator bays at Golfinity in Austin",
      "badge-community", "Indoor &middot; Monthly", "The Golfinity Tour",
      "A free monthly simulator series that runs all year on Golfinity&rsquo;s 300-inch screen, scored on Trackman, with championship prizes at the end. Walk-ins welcome, no membership needed, and it does not care if it is raining.",
      "Golfinity &middot; Austin, TX &middot; Monthly, year-round"),
]
PAST_NEW = card(f"https://www.pgatour.com/tournaments/2026/austin-championship/R2026558?{U}", "/images/event-good-good.jpg", "Omni Barton Creek Resort overlooking Fazio Canyons golf course at dusk",
      "badge-pga", "Played &middot; Nov 2026", "The Austin Championship",
      "The PGA Tour&rsquo;s first visit to Austin since 2023, played on Omni Barton Creek&rsquo;s Fazio Canyons course. Rain pushed the final round to Monday, and Chad Ramey closed with a 65 to win at 20 under, two clear of Ben Kohles, for his second Tour title.",
      "Omni Barton Creek &middot; Austin, TX &middot; Nov 12&ndash;16, 2026")

HERO = ("Cool, casual golf around Austin and within a drive of it: leagues you can walk into on your own, "
        "simulator nights, community rounds and the things we host ourselves. Nothing here needs a handicap certificate.")

def main(apply_):
    s = P.read_text(encoding="utf-8")
    a = s.index('<div class="events-list">', s.index('Around Town &amp; Beyond'))
    a += len('<div class="events-list">')
    b = s.index('</div>\n</section>', a)
    s = s[:a] + "\n" + "".join(UPCOMING) + "\n  " + s[b:]
    # no past-events section on this page (Lenny, 28 Nov 2026)
    s = re.sub(r'<section class="events-grid" style="opacity:\.75">\s*<h2 class="events-grid-header">Past events.*?</section>\n?', '', s, flags=re.S)
    s = re.sub(r'(<header class="events-hero">\s*<h1>Events</h1>\s*<p>).*?(</p>)',
               lambda m: m.group(1) + HERO + m.group(2), s, count=1, flags=re.S)
    for a, b in [("Golf events in Austin and beyond. Charity classics, walking tournaments, and community rounds — curated by The Grassy Issue.",
                  "Casual golf events in Austin and within driving distance: social leagues, simulator nights, community rounds and TGI outings."),
                 ("Golf events in Austin and beyond. Charity classics, walking tournaments, and community rounds.",
                  "Casual golf events in Austin and within driving distance: social leagues, simulator nights, community rounds and TGI outings.")]:
        s = s.replace(a, b)
    assert 'Past events' not in s
    s = re.sub(r'\n\s*<p[^>]*><a href="/drops/austin-golf-events-calendar"[^>]*>Every upcoming Austin golf date &rarr;</a></p>', '', s)
    if not apply_:
        print("  dry run — pass --apply"); return
    P.write_text(s, encoding="utf-8"); print("  wrote events/index.html")

if __name__ == "__main__":
    main("--apply" in sys.argv)
