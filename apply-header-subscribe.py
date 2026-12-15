#!/usr/bin/env python3
"""apply-header-subscribe.py — newsletter signup in the header. 14 Dec 2026.

Lenny: "Let's also add a section to sign up for the newsletter in the header".

Desktop: a green "Subscribe" button in the nav, just left of search. Click it and a small panel drops down
under the header with the email field ("Get the next one in your inbox."). Closes on outside click or Escape.
Phones: the nav links live in the menu drawer, so the same form sits at the bottom of the drawer.
The form posts to Substack and is handled in place by apply-substack-signup.py's inline script
(run that AFTER this, so every page with the header form also gets the script).

Idempotent (marker comments). Dry run by default; --apply writes. Skips research/, held*, drafts/.
"""
import glob, re, sys

APPLY = "--apply" in sys.argv
ACTION = "https://thegrassyissue.substack.com/api/v1/free?nojs=true"
M0, M1 = "<!--TGI-HSUB-->", "<!--/TGI-HSUB-->"
D0, D1 = "<!--TGI-DSUB-->", "<!--/TGI-DSUB-->"
CSS_MARK = 'data-tgi="hsub-css"'
FORM = (f'<form action="{ACTION}" method="post" target="_blank" rel="noopener"><input type="email" name="email" placeholder="Your email" required aria-label="Email address" />'
        '<button type="submit">Subscribe &rarr;</button></form>')
HEADER = (M0 + '<div class="tgi-hsub"><button type="button" class="tgi-hsub-btn" aria-expanded="false" aria-controls="tgi-hsub-panel">Subscribe</button>'
          '<div class="tgi-hsub-panel" id="tgi-hsub-panel" hidden><div class="tgi-hsub-t">Get the next one in your inbox.'
          '<small>New brands, drops and field notes from Austin. Free, via our Substack.</small></div>' + FORM + '</div></div>' + M1)
DRAWER = (D0 + '<div class="tgi-dsub"><div class="tgi-dsub-t">Get The Grassy Issue in your inbox.</div>' + FORM + '</div>' + D1)
CSS = ('<style ' + CSS_MARK + '>'
       '.tgi-hsub{position:relative;flex:0 0 auto;margin-right:14px}@media(min-width:901px){.nav-inner>.nav-links{flex:1 1 auto;justify-content:center}}'
       '.tgi-hsub-btn{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;background:#2D4A2B;color:#f3efe6;border:1px solid #2D4A2B;padding:9px 14px;cursor:pointer;white-space:nowrap}'
       '.tgi-hsub-btn:hover,.tgi-hsub-btn[aria-expanded="true"]{background:#182817;border-color:#182817}'
       '.tgi-hsub-panel{position:absolute;right:0;top:calc(100% + 14px);width:380px;background:var(--paper,#f3efe6);border:.5px solid var(--ink);padding:18px;z-index:60;box-shadow:0 8px 24px rgba(20,20,20,.12)}'
       '.tgi-hsub-panel[hidden]{display:none}'
       '.tgi-hsub-t{font-family:var(--serif);font-size:19px;line-height:1.25;margin-bottom:12px;text-align:left}'
       '.tgi-hsub-t small{display:block;font-family:var(--mono);font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;opacity:.55;margin-top:6px}'
       '.tgi-hsub-panel form,.tgi-dsub form{display:flex;border:.5px solid var(--ink)}'
       '.tgi-hsub-panel input,.tgi-dsub input{flex:1;min-width:0;padding:11px 12px;border:none;background:transparent;font-family:var(--sans);font-size:14px;color:var(--ink);outline:none}'
       '.tgi-hsub-panel button[type=submit],.tgi-dsub button{padding:0 14px;border:none;background:var(--ink);color:var(--paper,#f3efe6);font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;cursor:pointer}'
       '.tgi-hsub-panel button[type=submit]:hover,.tgi-dsub button:hover{background:#2D4A2B}'
       '.tgi-hsub-panel .tgi-sub-done,.tgi-dsub .tgi-sub-done{flex:none;min-width:0}'
       '.tgi-dsub{width:min(340px,86vw);margin-top:18px;text-align:left}.tgi-dsub-t{font-family:var(--serif);font-size:18px;line-height:1.3;margin-bottom:10px;text-transform:none;letter-spacing:0;text-align:center}'
       '@media(max-width:900px){.tgi-hsub{display:none}}'
       '</style>\n')
JS = ("<script data-tgi=\"hsub-js\">(function(){var w=document.querySelector('.tgi-hsub');if(!w)return;var b=w.querySelector('.tgi-hsub-btn'),p=w.querySelector('.tgi-hsub-panel');"
      "function set(o){p.hidden=!o;b.setAttribute('aria-expanded',o?'true':'false');if(o){var i=p.querySelector('input');if(i)setTimeout(function(){i.focus()},30);}}"
      "b.addEventListener('click',function(e){e.stopPropagation();set(p.hidden);});"
      "document.addEventListener('click',function(e){if(!p.hidden&&!w.contains(e.target))set(false);});"
      "document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false);});})();</script>\n")


def strip(s, a, b):
    while a in s:
        i = s.index(a); j = s.index(b, i) + len(b)
        s = s[:i] + s[j:]
    return s


changed = 0
for f in sorted(glob.glob("**/*.html", recursive=True)):
    if f.startswith(("research/", "held", "drafts/")):
        continue
    s = open(f, encoding="utf-8").read()
    if '<div class="nav-inner">' not in s:
        continue
    n = s
    # replace in place when already present (keeps the file byte-stable on re-runs)
    if M0 in n:
        n = re.sub(re.escape(M0) + r'.*?' + re.escape(M1), lambda m: HEADER, n, count=1, flags=re.S)
    elif '<div id="tgi-sbox">' in n:
        n = n.replace('<div id="tgi-sbox">', HEADER + '<div id="tgi-sbox">', 1)
    else:  # no search box: end of nav-inner
        i = n.index('<div class="nav-inner">'); j = n.index('</nav>', i)
        k = n.rfind('</div>', i, j)
        n = n[:k] + HEADER + n[k:]
    if D0 in n:
        n = re.sub(re.escape(D0) + r'.*?' + re.escape(D1), lambda m: DRAWER, n, count=1, flags=re.S)
    else:
        m = re.search(r'(<div class="nav-drawer"[^>]*>.*?)(</div>)', n, re.S)
        if m:
            n = n[:m.end(1)] + DRAWER + n[m.end(1):]
    if CSS_MARK in n:
        n = re.sub(r'<style data-tgi="hsub-css">.*?</style>\n?', lambda m: CSS, n, count=1, flags=re.S)
    else:
        n = n.replace("</head>", CSS + "</head>", 1)
    if 'data-tgi="hsub-js"' in n:
        n = re.sub(r'<script data-tgi="hsub-js">.*?</script>\n?', lambda m: JS, n, count=1, flags=re.S)
    else:
        n = n.replace("</body>", JS + "</body>", 1) if "</body>" in n else n + JS
    if n != s:
        changed += 1
        if APPLY:
            open(f, "w", encoding="utf-8").write(n)
print(("wrote" if APPLY else "DRY RUN — would change"), changed, "file(s)")
