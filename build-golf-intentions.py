#!/usr/bin/env python3
"""build-golf-intentions.py — What's Your Golf Intention for 2027? 1 January 2027.
Lenny: TGI guide voice, interactive, less product; one large hero photo with everyone's intentions on it in different sizes;
no approval step, slurs flagged (handled in the Google Sheet script, golf-intentions-setup/).
ENDPOINT empty -> writes held-golf-intentions/ in demo mode (nothing sent). ENDPOINT set -> writes drops/. Dry run without --apply.
"""
import html as H, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent
DONOR = ROOT / "drops/brand-to-know-manors.html"
ENDPOINT = "https://script.google.com/macros/s/AKfycbxLi00016Y518S0tex-mBTQz_OY_xYzLtv2czMMiUD8seVE5YWpaY6vnNzG8VQ14PlO/exec"  # the Web app URL from Google, ending in /exec
SLUG = "golf-intentions-2027"
URL = f"https://thegrassyissue.com/drops/{SLUG}"
IMG = "/images/golf-intentions"
TITLE = "What's Your Golf Intention for 2027? Add Yours"
DESC = "Write your golf intention for 2027 on the page with everyone else's, then read a short guide to picking one you can use on every hole."
H1 = "What&rsquo;s Your Golf Intention for 2027?"
DATE = "2027-01-01"

TAKE = [
 "I want to break 80 with one ball kept in play for all 18 holes. I shot a 78 at Lions once, but I lost a ball and maybe took a generous stroke or two, so it doesn&rsquo;t feel right to count it.",
 "My scores are usually in the low 80s. The number is good to chase, but it gives me nothing to do on the fourth tee when I&rsquo;m already five over. Keeping one ball in play does. I can choose it on every hole, and it changes the club I hit off the tee, the line I take over water and the shot I play out of the trees.",
 "I have a little Daruma doll on my windowsill. I wrote &ldquo;break 80&rdquo; underneath it, colored in one eye, and I look at it every day. The other eye gets filled in when it happens. The clubs and gear I&rsquo;m using to get there are in <a href=\"/drops/break-80-kit\">The Break 80 Kit</a>.",
]
RESEARCH = [
 "I wanted to know if writing it on the bottom of a doll was doing anything. It probably is. Gail Matthews, a psychologist at Dominican University of California, split 149 people into five groups and gave them four weeks to work on a goal. The people who wrote theirs down got significantly further than the people who only thought about it. The ones who also sent a friend a progress report every week did best of all. It&rsquo;s a small study, and people graded their own progress.",
 "A much bigger review backs up the second half. It covered 138 studies and almost 20,000 people, and found that checking your progress makes you more likely to reach a goal. The effect was larger when people wrote that progress down or shared it. Most of those goals were about health, so golf is my leap.",
 "You may have heard the one about the Yale or Harvard class where the 3 percent with written goals out-earned everyone else. Nobody has ever found that study.",
 "What you write matters too. A 2022 review of 27 sports studies found that goals about how you play had a much bigger effect on performance than goals about the result. So I keep the number on the doll, and I play for the one ball.",
]
STEPS = [
 ("Name what you want.", "It can be a number or a feeling. Mine is 79. Yours could be to stop dreading the first tee."),
 ("Turn it into something you can do on every hole.", "I keep mine short enough to say out loud on a tee box."),
 ("Decide now what happens when it goes wrong.", "Write it as an if and a then, like: if I hit one in the trees, then I chip out sideways. Across 94 tests of this kind of plan, people who made one were more likely to follow through."),
]
BORROW = [
 ("Keep one ball in play.", "This one is mine, and you&rsquo;re welcome to it."),
 ("Carry one swing thought.", "Pick it on the range and leave the rest there. I wrote about that in <a href=\"/drops/one-swing-thought\">One Swing Thought</a>."),
 ("Walk more rounds.", "I walk most of mine. Choose a number for the year and count them."),
 ("Play with someone new once a month.", "Book a single and enjoy the group you get."),
 ("Leave the phone in the bag.", "It comes out for one photo."),
 ("Play the course you keep putting off.", "Pick the date first. My trip this year is <a href=\"/drops/pnw-golf-trip-gamble-sands-chambers-bay\">the Pacific Northwest</a>."),
]
KEEP = [
 "Put it somewhere you&rsquo;ll see every day. After a round, answer one question: did I do it? Yes or no is enough, and the page above will keep count for you on this device. Add your email when you write yours and I&rsquo;ll check in four times a year.",
 "When I have a bad round, I dust myself off. I get in the car, turn on some music and call my wife to tell her I&rsquo;m on my way home. It&rsquo;s golf, and it&rsquo;s fun to have a goal. The second I break 80 with that one ball, I&rsquo;ll have a new one.",
]
SOURCES = [
 ("Matthews, &ldquo;Goals Research Summary,&rdquo; Dominican University of California (also covers the Yale and Harvard myth)", "https://www.dominican.edu/sites/default/files/2020-02/gailmatthews-harvard-goals-researchsummary.pdf"),
 ("Harkin et al., &ldquo;Does Monitoring Goal Progress Promote Goal Attainment?&rdquo; <em>Psychological Bulletin</em>, 2016", "https://www.apa.org/news/press/releases/2015/10/progress-goals"),
 ("Williamson et al., &ldquo;The performance and psychological effects of goal setting in sport,&rdquo; <em>International Review of Sport and Exercise Psychology</em>, 2022", "https://doi.org/10.1080/1750984X.2022.2116723"),
 ("Gollwitzer &amp; Sheeran, &ldquo;Implementation intentions and goal achievement,&rdquo; <em>Advances in Experimental Social Psychology</em>, 2006", "https://doi.org/10.1016/S0065-2601(06)38002-1"),
]

# Plan B: three putters, three new balls, one brand each. Prices: Takomo Oct 7, Hanna and Gambit Oct 15, Vice web listing, Snell Dec 31, Seed Jan 1.
PLANB = [
 ("t", 3, "Takomo", "Lumo M1 Putter", "$219", "https://takomogolf.com/products/lumo-m1-putter",
  "A new mallet is good for at least two rounds of confidence. The Lumo M1 is low torque, comes with a SuperStroke grip and a headcover, and costs less than most putters that promise the same thing."),
 ("h", 3, "Hanna Golf", "Salt Lake Zip Putter", "$330", "https://hannagolf.com/products/salt-lake-zip-milled-putter",
  "Hanna mills this zero-torque fang from stainless steel. It can also scoop a ball off the green, which saves your back after the third putt."),
 ("g", 3, "Gambit Golf", "GP-W1 Putter", "$325", "https://gambitgolf.com/products/gp-w1",
  "Gambit mills this wide blade in Ohio, with a center shaft and the name in copper script on the back. It looks like a classic putter and holds steadier through the stroke."),
 ("v", 1, "Vice Golf", "Pro Royal Gold, Dozen", "$44.99", "https://vicegolf.com/products/vice-pro-royal-gold",
  "This ball is half purple and half gold, so it&rsquo;s very hard to lose. It suits anyone trying to finish with the ball they started with."),
 ("e", 3, "Seed Golf", "Favourites Sampler, Dozen", "$39", "https://seedgolf.co/products/favourites",
  "Seed designs its balls in Ireland, and this new box holds three each of four of them. Pick the SD-01 Classics for four finishes on one ball, or the Pro Selection for four different builds. Then choose one and stick with it."),
 ("s", 3, "Snell Golf", "PR4, Dozen", "$30.99", "https://www.snellgolf.com/products/pr4-golf-ball",
  "Snell&rsquo;s new four-piece ball comes in white or a yellow you can see from the next fairway. It&rsquo;s built for faster swings, with low spin off the driver."),
]
GRID_CSS = ('<style>/*TGI-AG-GRID*/.products-grid[data-n]{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}.products-grid[data-n]>.product-card{flex:0 0 calc((100% - 48px)/3);min-width:0}@media(max-width:820px){.products-grid[data-n]>.product-card{flex-basis:calc((100% - 24px)/2)}}.products-grid[data-n="4"]{max-width:820px;margin-left:auto;margin-right:auto}.products-grid[data-n="4"]>.product-card{flex-basis:calc((100% - 24px)/2)}@media(max-width:480px){.products-grid[data-n]>.product-card{flex-basis:100%}}@media(max-width:720px){.ig-grid>figure:last-child:nth-child(3){grid-column:1/-1}}.product-card[data-frames="1"] .pg-arw,.product-card[data-frames="1"] .pg-count,.product-card[data-frames="1"] .pg-dots{display:none!important}</style>\n')


def planb():
    cards = ""
    for n, (k, c, brand, item, price, url, copy) in enumerate(PLANB, 1):
        lab = H.escape(f"{brand} {item}")
        fr = "".join(f'<div class="pg-frame"><img src="{IMG}/b-{k}-{i}.jpg" alt="{lab} &middot; view {i} of {c}" loading="lazy" /></div>' for i in range(1, c + 1))
        nav = ('<button class="pg-arw prev" aria-label="Previous image">&#8249;</button><button class="pg-arw next" aria-label="Next image">&#8250;</button>'
               f'<span class="pg-count">1/{c}</span><div class="pg-dots">' + "".join(f'<button class="pg-dot{" on" if i == 0 else ""}" data-i="{i}" aria-label="View image {i+1}"></button>' for i in range(c)) + '</div>') if c > 1 else ""
        cards += (f'<div class="product-card" id="p-{n}" data-frames="{c}"><div class="product-gallery"><div class="pg-track">{fr}</div>{nav}</div>'
                  f'<div class="product-body"><div class="product-brand">{brand}</div><div class="product-name">{item} &middot; {price}</div><div class="product-desc">{copy}</div>'
                  f'<a href="{url}" target="_blank" rel="noopener" class="product-link">Shop &#8599;</a></div></div>\n')
    return (f'\n<section class="products" style="margin-top:8px;">\n  <div class="drop-tag grass">Plan B</div>\n  <h2 class="products-hdr" id="plan-b">If This Doesn&rsquo;t Work</h2>\n'
            f'  <p class="cat-kicker"><strong>Three putters, three new balls</strong>You can always do what golfers have always done, and buy a putter.</p>\n'
            f'    <div class="products-grid" data-n="{len(PLANB)}">\n{cards}    </div>\n</section>\n')


CSS = """<style>/*TGI-INTENT*/
.gi{--cream:#FFFBEF;--gl:rgba(20,20,20,.22);--gm:#65615A;font-family:var(--serif)}
.gi *{box-sizing:border-box}.gi .m{font:400 11px/1.5 var(--mono);letter-spacing:.1em;text-transform:uppercase}
.gi button{font:inherit;letter-spacing:inherit;text-transform:inherit;color:inherit;background:none;border:0;border-radius:0;padding:0;cursor:pointer}.gi :focus-visible{outline:2px solid var(--grass);outline-offset:4px}
.gi-hero{position:relative;height:calc(100vh - 430px);min-height:470px;max-height:900px;background:#4b5a2b url(@@IMG@@/hero.jpg) center 42%/cover;overflow:hidden;color:var(--cream)}
.gi-hero:before{content:"";position:absolute;inset:0;background:linear-gradient(rgba(30,38,30,.50),rgba(24,34,10,.36) 60%,rgba(20,30,8,.46))}
.gi-t{position:absolute;width:max-content;line-height:1.06;letter-spacing:-.015em;text-wrap:balance;overflow-wrap:anywhere;text-shadow:0 0 22px rgba(18,26,8,.45);transition:opacity .35s;cursor:default}
.gi-t small{display:block;font:400 10px/1.4 var(--mono);letter-spacing:.09em;text-transform:uppercase;margin-top:.7em}.gi-t.s small{position:absolute;top:100%;left:0;width:max-content;max-width:230px;margin-top:3px;opacity:0;transition:opacity .2s;pointer-events:none}
@media(hover:hover){.gi-hero:hover .gi-t{opacity:.34}.gi-hero .gi-t:hover{opacity:1}}.gi-t.s:hover small,.gi-t.s.on small{opacity:1}
.gi-t.in{animation:giin 1.1s ease-out both}@keyframes giin{from{opacity:0;transform:translateY(14px)}}
.gi-bar{max-width:1180px;margin:0 auto;padding:26px clamp(20px,4vw,40px) 34px}
.gi form{display:grid;grid-template-columns:1fr 1fr 1.35fr auto;gap:12px 26px;align-items:end;margin:0}.gi-big{grid-column:1/-1;display:flex;align-items:baseline;gap:.32em;font-size:clamp(25px,2.5vw,37px);line-height:1.25;letter-spacing:-.01em}.gi-big span{color:var(--grass);white-space:nowrap}
.gi input{border:0;border-bottom:1px solid var(--ink);border-radius:0;background:none;color:var(--ink);font-family:var(--serif);min-width:0;width:100%;padding:6px 0 7px;margin:0;-webkit-appearance:none}.gi-big input{font-size:inherit;letter-spacing:inherit;flex:1}.gi input.sm{font-size:17px;border-color:var(--gl);padding:9px 0}.gi input::placeholder{color:#767166;opacity:1}
.gi .gi-web{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.gi .gi-send{min-height:46px;padding:0 26px;background:var(--grass);color:var(--paper)}.gi .gi-send[disabled]{opacity:.6}
.gi-foot{grid-column:1/-1;display:flex;gap:6px 28px;flex-wrap:wrap;align-items:baseline;color:var(--gm);font-size:15px;line-height:1.45}.gi-foot span{flex:1 1 340px;max-width:660px}.gi .gi-idea{border-bottom:1px solid var(--gl);padding:10px 0 2px}.gi-err{grid-column:1/-1;margin:0;font-size:17px;color:#8E2A1E}.gi-err:empty{display:none}
.gi-you{display:none}.gi-bar.has .gi-you{display:block}.gi-bar.has form{display:none}.gi-you p{margin:0;font-size:clamp(23px,2.1vw,31px);line-height:1.2;letter-spacing:-.01em}.gi-you p.n{font-size:17px;letter-spacing:0;margin-top:12px}
.gi-acts{display:flex;gap:0 26px;flex-wrap:wrap;align-items:center;margin-top:8px}.gi .gi-acts button{min-height:44px;border-bottom:1px solid var(--ink);padding:14px 0 2px}.gi-acts span{color:var(--gm);padding-top:12px}
.gi-list{max-width:1180px;margin:0 auto;padding:30px clamp(20px,4vw,40px) 40px}.gi-list ol{list-style:none;margin:0;padding:0;columns:2;column-gap:56px;border-top:1px solid var(--ink)}.gi-list li{list-style:none;margin:0;break-inside:avoid;border-bottom:1px solid var(--gl);padding:14px 0 13px}.gi-list li b{display:block;font-weight:400;font-size:20px;line-height:1.3;overflow-wrap:anywhere}.gi-list li span{color:var(--gm)}.gi-list li.me b{color:var(--grass)}.gi .gi-more{margin-top:22px;border-bottom:1px solid var(--ink);padding:12px 0 2px}
.gi [hidden]{display:none!important}
section.products.gi-g[data-btk] .writeup-body{text-align:left!important;max-width:680px;margin:0 auto}section.products.gi-g[data-btk] .writeup-body p{font-family:var(--serif);font-size:20px;line-height:1.65;margin:0 0 20px}
.gi-steps{list-style:none!important;margin:0!important;padding:0!important;border-top:1px solid var(--ink)}.gi-steps li{list-style:none!important;padding:18px 0;margin:0;border-bottom:1px solid rgba(20,20,20,.22);font-family:var(--serif);font-size:19px;line-height:1.55}.gi-steps strong{display:block;font-size:23px;font-weight:600;line-height:1.3;margin-bottom:3px}.gi-src{font-size:14px;line-height:1.6;color:#65615A;margin-top:30px}
@media(max-width:860px){.gi form{grid-template-columns:1fr 1fr}.gi-big{flex-wrap:wrap}.gi .gi-mail{grid-column:1/-1}.gi-big input{flex-basis:100%}.gi .gi-send{grid-column:1/-1}.gi-list ol{columns:1}.gi-hero{height:150vw;max-height:720px;min-height:540px;background-image:url(@@IMG@@/hero-m.jpg);background-position:center}}
@media(prefers-reduced-motion:reduce){.gi *{animation:none!important;transition:none!important}}
</style>
""".replace("@@IMG@@", IMG)

WIDGET = """
<div class="gi" id="gi">
<div class="gi-hero" id="gi-h" aria-hidden="true"></div>
<div class="gi-bar" id="gi-bar"><form id="gi-f"><label class="gi-big"><span>This year I will</span><input id="gi-t" maxlength="70" required placeholder="keep one ball in play" autocomplete="off" /></label><input class="sm" id="gi-n" maxlength="24" placeholder="First name" aria-label="First name, optional" autocomplete="off" /><input class="sm" id="gi-c" maxlength="34" placeholder="Course or city" aria-label="Home course or city, optional" autocomplete="off" /><input class="sm gi-mail" id="gi-e" type="email" maxlength="120" placeholder="Email, if you&rsquo;d like us to check in" aria-label="Email, optional" autocomplete="email" /><button class="m gi-send" id="gi-go">Add mine</button><label class="gi-web" aria-hidden="true">Website<input id="gi-w" tabindex="-1" autocomplete="off" /></label><p class="gi-err" id="gi-err" role="alert"></p><div class="gi-foot"><button type="button" class="m gi-idea" id="gi-idea">Give me an idea</button><span>Your intention, name and course are public. Your email stays private. If you add it, we&rsquo;ll check in on your intention four times a year and sign you up for the TGI newsletter. Unsubscribe anytime.</span></div></form>
<div class="gi-you"><p id="gi-mt"></p><div class="gi-acts m"><span>After a round</span><button type="button" id="gi-k">I kept it</button><button type="button" id="gi-x">I didn&rsquo;t</button><button type="button" id="gi-im">Save as image</button><button type="button" id="gi-er">Erase</button></div><p class="n" id="gi-ct" role="status"></p></div></div>
<section class="gi-list" id="gi-list" hidden><h2 class="products-hdr" id="everyone">Everyone&rsquo;s Intentions</h2><ol id="gi-ol"></ol><button type="button" class="m gi-more" id="gi-more">Show all</button></section>
</div>
"""
JS = r"""
<script data-tgi="intentions">(function(){
var API=@@API@@,DEMO=!API,$=function(i){return document.getElementById('gi-'+i)},KEY='tgi-intention-2027';
var LEN={t:'break 80 with one ball',n:'Lenny',c:'Austin'},IDEAS=['keep one ball in play','carry one swing thought','walk more rounds than I ride','play with someone new each month','leave the phone in the bag','play the course I keep putting off'];
var items=[],mine=null,fresh=false,ii=0,open=false;
try{mine=JSON.parse(localStorage.getItem(KEY))}catch(e){}
function save(){try{mine?localStorage.setItem(KEY,JSON.stringify(mine)):localStorage.removeItem(KEY)}catch(e){}}
function by(o){return[o.n,o.c].filter(Boolean).join(', ')||'A golfer'}
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
function same(a,b){return a.t.toLowerCase()===b.t.toLowerCase()&&(a.n||'')===(b.n||'')}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function all(){var a=[];if(mine&&!mine.held)a.push({t:mine.t,n:mine.n,c:mine.c,me:1});if(!mine||!same(mine,LEN))a.push(LEN);return a.concat(items.filter(function(o){return!same(o,LEN)&&!(mine&&same(o,mine))}))}
function hash(s){var h=2166136261;for(var i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);return h>>>0}
function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
// Lays the words over the photo. Sizes come from each entry; the whole set shrinks, then thins out, until nothing overlaps.
function lay(){var H=$('h'),W=H.clientWidth,Ht=H.clientHeight,ph=W<700,pad=ph?18:36,list=all().slice(0,ph?16:36),base=Math.min(W*(ph?.17:.088),Ht*.22),T=[1,.74,.5,.5,.36,.28,.25,.22,.2,.2];
 if(!W)return;
 while(list.length){for(var sc=list.length<3?1.15:1;sc>.28;sc*=.94)if(tryLay(sc))return;list.pop()}
 function tryLay(sc){H.replaceChildren();var R=rng(list.length*97+Math.round(W)),n=list.length,put=[],ok=true;
  var els=list.map(function(o){var lead=o.me||(o===LEN&&!mine),r=lead?1:o===LEN?.62:T[1+hash(o.t)%9]*(o.t.length<16?1.18:o.t.length>32?.82:1);if(lead&&o.t.length>36)r=.74;
   var fs=Math.max(ph?13:15,base*r*sc),e=el('div','gi-t'+(fs<30?' s':''),cap(o.t));e.style.fontSize=fs+'px';e.style.maxWidth=Math.min(W-pad*2,fs*(r>.9?(ph?5.4:7.2):r>.5?7.5:9.5))+'px';e.append(el('small','',by(o)));if(o.me&&fresh)e.classList.add('in');e.onclick=function(){e.classList.toggle('on')};H.append(e);return{e:e,fs:fs,w:e.offsetWidth,h:e.offsetHeight}}).sort(function(a,b){return b.fs-a.fs});
  for(var i=0;i<els.length&&ok;i++){var q=els[i],g=(ph?9:13)+q.fs*.2,b=null,bs=1e9,mx=W-pad*2-q.w,my=Ht-pad*2-q.h;
   if(mx>=0&&my>=0)for(var k=0;k<700;k++){var x=pad+R()*mx,y=pad+R()*my,near=1e9,hit=false;
    for(var j=0;j<put.length;j++){var p=put[j];if(x<p.x+p.w+g&&x+q.w+g>p.x&&y<p.y+p.h+g&&y+q.h+g>p.y){hit=true;break}near=Math.min(near,Math.hypot(Math.max(p.x-x-q.w,x-p.x-p.w,0),1.3*Math.max(p.y-y-q.h,y-p.y-p.h,0)))}
    if(hit)continue;var cx=x+q.w/2,cy=y+q.h/2,s=put.length?near*(n>20?1:.15)+Math.hypot((cx-W/2)*.1,(cy-Ht/2)*.35)*(n>20?.3:-.25):Math.abs(x-W*(ph?.06:.12))+Math.abs(cy-Ht*.44);if(s<bs){bs=s;b={x:x,y:y,w:q.w,h:q.h}}}
   if(!b){ok=false;break}put.push(b);q.e.style.left=b.x+'px';q.e.style.top=b.y+'px'}
  return ok}}
function draw(){$('bar').classList.toggle('has',!!mine);
 if(mine){$('mt').textContent='This year I will '+mine.t+'.';var r=mine.r||[],k=r.filter(Boolean).length;$('ct').textContent=(mine.held?'This one is saved for you, but it won\u2019t show on the page. ':'')+(r.length?'Kept it in '+k+' of '+r.length+(r.length>1?' rounds.':' round.'):(mine.mail?'Check your inbox to confirm the newsletter, and come back after your next round.':'This device will remember yours. Come back after your next round.'))}
 var a=all();$('list').hidden=a.length<6;$('ol').replaceChildren.apply($('ol'),(open?a:a.slice(0,16)).map(function(o){var l=el('li',o.me?'me':'');l.append(el('b','',cap(o.t)),el('span','m',by(o)));return l}));$('more').hidden=open||a.length<=16;$('more').textContent='Show all '+a.length;
 lay();fresh=false}
function send(o){if(DEMO)return Promise.resolve({ok:true,status:'Live'});return fetch(API,{method:'POST',body:JSON.stringify(o)}).then(function(r){return r.json()})}
// Same Substack signup as the boxes elsewhere on the site. Substack sends its own confirmation.
function news(m){if(DEMO)return;var d=new URLSearchParams(),u=location.href,f=document.referrer||'';d.append('email',m);d.append('first_url',u);d.append('first_referrer',f);d.append('current_url',u);d.append('current_referrer',f);d.append('source','tgi-intentions');fetch('https://thegrassyissue.substack.com/api/v1/free?nojs=true',{method:'POST',mode:'no-cors',body:d}).catch(function(){})}
function load(){if(DEMO)return;fetch(API).then(function(r){return r.json()}).then(function(d){if(d&&d.ok){items=d.items.filter(function(o){return o&&o.t});draw()}}).catch(function(){})}
$('more').onclick=function(){open=true;draw()};
$('idea').onclick=function(){$('t').value=IDEAS[ii++%IDEAS.length];$('t').focus()};
$('f').onsubmit=function(e){e.preventDefault();var t=$('t').value.trim().replace(/^(this year,? )?i will\s+/i,'').replace(/\.$/,'');if(t.length<2){$('err').textContent='Write your intention first.';return}
 var id=Array.from(crypto.getRandomValues(new Uint8Array(18)),function(b){return b.toString(16).padStart(2,'0')}).join(''),o={t:t,n:$('n').value.trim(),c:$('c').value.trim(),email:$('e').value.trim(),website:$('w').value,id:id},b=$('go');
 b.disabled=true;b.textContent='Adding...';$('err').textContent='';
 send(o).then(function(r){if(!r||!r.ok)throw r&&r.error;var nl=!!o.email&&r.status==='Live';if(nl)news(o.email);mine={t:t,n:o.n,c:o.c,id:id,r:[],held:r.status!=='Live',mail:nl};save();fresh=true;draw();$('h').scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})})
 .catch(function(w){$('err').textContent=w==='email'?'That email doesn\u2019t look right. Check it and try again.':'That didn\u2019t go through. Your words are still here, so try again in a minute.'}).then(function(){b.disabled=false;b.textContent='Add mine'})};
function mark(v){mine.r=(mine.r||[]).concat(v);save();draw()}$('k').onclick=function(){mark(1)};$('x').onclick=function(){mark(0)};
$('er').onclick=function(){var old=mine,b=$('er');b.disabled=true;send({remove:1,id:old.id}).then(function(r){if(!r||!r.ok)throw 0;items=items.filter(function(o){return!same(o,old)});mine=null;save();$('t').value='';draw()}).catch(function(){$('ct').textContent='That didn\u2019t erase. Try again in a minute.'}).then(function(){b.disabled=false})};
$('im').onclick=function(){var im=new Image;im.onload=function(){var c=el('canvas');c.width=1080;c.height=1350;var x=c.getContext('2d'),w=im.height*.8,F=getComputedStyle($('mt')).fontFamily,M=getComputedStyle(document.querySelector('.gi .m')).fontFamily;x.drawImage(im,(im.width-w)*.6,0,w,im.height,0,0,1080,1350);x.fillStyle='rgba(24,32,14,.46)';x.fillRect(0,0,1080,1350);x.fillStyle='#FFFBEF';
 x.font='24px '+M;x.letterSpacing='3px';x.fillText('GOLF INTENTIONS, 2027',84,120);x.font='124px '+F;x.letterSpacing='-2px';var y=310,l='';('This year I will '+mine.t+'.').split(' ').forEach(function(q){if(l&&x.measureText(l+q).width>905){x.fillText(l,84,y);y+=132;l=''}l+=q+' '});x.fillText(l,84,y);x.font='24px '+M;x.letterSpacing='3px';x.fillText(by(mine).toUpperCase(),84,y+84);x.fillText('THEGRASSYISSUE.COM',84,1266);
 c.toBlob(function(b){var a=el('a');a.download='my-2027-golf-intention.png';a.href=URL.createObjectURL(b);a.click();setTimeout(function(){URL.revokeObjectURL(a.href)},5000)})};im.src=(getComputedStyle($('h')).backgroundImage.match(/url\("?([^")]+)/)||[])[1]};
var rt,lw=innerWidth;addEventListener('resize',function(){if(innerWidth===lw)return;lw=innerWidth;clearTimeout(rt);rt=setTimeout(lay,150)});
draw();load();if(document.fonts)document.fonts.ready.then(lay);
})();</script>
"""


def prose(paras, tag=None, h2=None, anchor=None):
    hd = (f'    <div class="drop-tag grass">{tag}</div>\n' if tag else "") + (f'    <h2 class="products-hdr" id="{anchor}">{h2}</h2>\n' if h2 else "")
    ps = "\n".join(p if p.startswith("<") else f"    <p>{p}</p>" for p in paras)
    return f'\n<section class="products gi-g" data-btk="coda" style="margin-top:8px;">\n  <div class="writeup-body">\n{hd}{ps}\n  </div>\n</section>\n'


def steps(rows):
    return '<ol class="gi-steps">' + "".join(f"<li><strong>{a}</strong>{b}</li>" for a, b in rows) + "</ol>"


def head_top():
    og = f"https://thegrassyissue.com{IMG}/og.jpg"
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC, "url": URL, "image": og, "datePublished": DATE, "dateModified": DATE,
           "author": {"@type": "Person", "@id": "https://thegrassyissue.com/about#lenny", "name": "Lenny Harrington", "url": "https://thegrassyissue.com/about", "sameAs": ["https://instagram.com/thegrassyissue"]},
           "publisher": {"@type": "Organization", "name": "The Grassy Issue", "url": "https://thegrassyissue.com/"}, "mainEntityOfPage": {"@type": "WebPage", "@id": URL}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Feed", "item": "https://thegrassyissue.com/"},
              {"@type": "ListItem", "position": 2, "name": "Field Notes", "item": "https://thegrassyissue.com/#feed"},
              {"@type": "ListItem", "position": 3, "name": "Golf Intentions 2027", "item": URL}]}]
    t, d = H.escape(TITLE, quote=True), H.escape(DESC, quote=True)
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
<link rel="preload" as="image" href="{IMG}/hero.jpg" media="(min-width: 861px)" />
<link rel="preload" as="image" href="{IMG}/hero-m.jpg" media="(max-width: 860px)" />
""" + "".join(f'<script type="application/ld+json">\n{json.dumps(b, indent=1, ensure_ascii=False)}\n</script>\n' for b in ld)


def main(apply_):
    if ENDPOINT and not re.fullmatch(r"https://script\.google\.com/macros/s/[\w-]{30,}/exec", ENDPOINT):
        sys.exit("! ENDPOINT should look like https://script.google.com/macros/s/.../exec")
    for f in ("events/social-club.html", "index.html"):
        if ENDPOINT and ENDPOINT in (ROOT / f).read_text(encoding="utf-8"): sys.exit("! that URL already belongs to " + f)
    out_p = ROOT / ("drops" if ENDPOINT else "held-golf-intentions") / f"{SLUG}.html"
    d = DONOR.read_text(encoding="utf-8")
    rest = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*', "", d[d.index("<style>"):d.index('<div class="breadcrumb">')], flags=re.S)
    tail = d[d.index('<!-- TGI-ONE-FOOTER -->'):]
    src = "<br>".join(f'<a href="{u}" target="_blank" rel="noopener">{x}</a>' for x, u in SOURCES)
    body = f"""<div class="breadcrumb">
  <a href="/">Feed</a><span>/</span>
  <a href="/#feed">Field Notes</a><span>/</span>
  Golf Intentions 2027</div>

<header class="drop-header">
  <h1>{H1}</h1>
<!--TGI-BY--><p class="tgi-byline">By <a href="/about" rel="author">Lenny Harrington</a> &middot; January 1, 2027</p><!--/TGI-BY-->
</header>
{WIDGET}"""
    body += prose(TAKE, tag="Mine for 2027", h2="Break 80 With One Ball", anchor="mine")
    body += prose(RESEARCH, tag="The Research", h2="Why Writing It Down Helps", anchor="why")
    body += prose([steps(STEPS)], tag="How To", h2="Pick One in Three Steps", anchor="how")
    body += prose([steps(BORROW)], tag="Take One", h2="Six to Borrow", anchor="borrow")
    body += prose(KEEP + [f'<div class="gi-src"><strong>Sources.</strong><br>{src}</div>'], tag="After the Round", h2="Keep It Going", anchor="keep")
    body += planb()
    out = head_top() + rest.replace("</head>", GRID_CSS + CSS + "</head>", 1) + body + JS.replace("@@API@@", json.dumps(ENDPOINT)) + tail
    if not apply_: print("  dry run, pass --apply"); return
    out_p.parent.mkdir(exist_ok=True); out_p.write_text(out, encoding="utf-8")
    txt = re.sub(r"<[^>]+>", " ", re.sub(r"<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->", "", out[:out.index('<!-- TGI-ONE-FOOTER -->')], flags=re.S))
    bad = [w for w in ("worth", "genuinely", "honestly", "straightforward", "selling out") if re.search(rf"\b{w}\b", txt, re.I)]
    bad += [u for u in re.findall(r'href="(/drops/[^"#]+)"', body) if not (ROOT / (u.lstrip("/") + ".html")).is_file()]
    if bad: sys.exit("! check failed: " + "; ".join(bad))
    print("  wrote", out_p.relative_to(ROOT), "LIVE" if ENDPOINT else "(demo, nothing is sent)")


if __name__ == "__main__":
    main("--apply" in sys.argv)
