from pathlib import Path
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re, json, sys

site = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(site/"_studio"))
import portal
class Parser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "data-panel" in a:
            assert f'<dialog id="{a["data-panel"]}"' in html
        for k in ("src","href","srcset"):
            if k not in a:
                continue
            u = urlsplit(a[k])
            if u.scheme=="mailto":
                assert u.path=="pawfunstudios@gmail.com"
                continue
            if u.scheme:
                assert u.hostname=="pawfunstudios.com" or (k=="href" and a.get("target")=="_blank" and a[k] in accounts.values())
                continue
            target = site/u.path if u.path else current
            assert target.is_file(), target
            if u.fragment:
                dest = target.read_text("utf8")
                assert f'id="{u.fragment}"' in dest or (u.fragment=="alpha" and "openAlphaModal();" in dest)

accounts = json.loads((site/"_studio/content/social.json").read_text("utf8"))
pages = list(site.glob("*.html"))
data = json.loads((site/"_studio/content/portal.json").read_text("utf8"))
games = data["games"]
announced = [g for g in games if portal.revealed(g)]
show_first = any(g.get("page") == "shanhai" for g in announced)
assert len(pages)>=24
for current in pages:
    html = current.read_text("utf8")
    Parser().feed(html)
    lang = re.search(r'<html lang="([^"]+)"',html)[1]
    soon = data["labels"][lang][2]
    if not show_first:
        for private in ("Mountain &amp; Sea Agency", "山海事务管理局", "山海事務管理局", "#alpha",
                        "openAlphaModal", "img/shanhai", "img/title.png", "forms.gle", "docs.google.com/forms"):
            assert private not in html, (current.name, private)
    assert html.count('src="img/pawfun-white.png"') == (2 if current.name.startswith("index") else 1)
    assert html.count('rel="alternate"')==6
    if current.name.startswith("index"):
        assert html.count('class="card"')==len(games) and html.count('class="dot"')==len(games)+1
        assert html.count('class="slide opener"') == 1
        cover = html.split('class="slide opener"', 1)[1].split('</section>', 1)[0]
        assert '<img src="img/npc_cat_idle.gif" width="1024" height="1024"' in cover
        assert 'media="(prefers-reduced-motion: reduce)" srcset="img/pawfun-cat-still.png"' in cover
        assert html.count('aria-pressed="true"') == 1 and 'class="intro"' in html
        assert 'class="gate partnerships" data-panel="business"' in html
        assert 'class="gate join"' not in html
        top = html.split('<nav id="primary">')[1].split('</nav>')[0]
        bottom = html.split('<div class="sitemap">')[1].split('</div>')[0]
        assert re.sub(r' aria-current="location"', '',top)==bottom.strip()
        assert html.count('src="img/social/') == len(accounts)
        social = html.split('<div class="social">',1)[1].split('</div>',1)[0]
        assert "linkedin" not in social.lower() and "xiaohongshu.svg" in social
        assert social.count("<section>")==3 and social.count("<li>")==len(accounts)
        assert social.count('aria-disabled="true"')==sum(not v for v in accounts.values())
        assert len(re.findall(r'<img src="img/social/[^>]+>[^<]+',social))==len(accounts)
        for network, url in accounts.items():
            prefix = (f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">'
                      if url else '<span aria-disabled="true">')
            icon = f'<img src="img/social/{network.lower()}.'
            assert social.count(prefix + icon) == 1, (current.name, network)
        assert html.split('class="wrap gateways">',1)[1].split('</section>',1)[0].count("<small>")==2
        assert html.count("<dialog ") == 2 and html.count('data-panel=') == 2
        assert html.count('mailto:pawfunstudios@gmail.com')==(4 if show_first else 3)
        assert 'aria-controls="primary"' in html and 'id="primary"' in html
        assert html.count('class="slide live"')==len(announced)
        assert html.count(f'<h1>{soon}</h1>')==len(games)-len(announced)
        assert html.count(f'<strong>{soon}</strong>')==len(games)-len(announced)
        for game in announced:
            assert f'srcset="{game.get("mobile", game["art"])}"' in html
        ids = re.findall(r'\bid="([^"]+)"',html)
        assert len(ids)==len(set(ids))
        for target in re.findall(r'aria-labelledby="([^"]+)"',html):
            assert target in ids
    if current.name.startswith("shanhai") and not show_first:
        assert f'<h1>{soon}</h1>' in html and '<form' not in html
    elif current.name.startswith("shanhai"):
        assert html.index("location.hostname")<html.index("await fetch")
        assert 'location.hash==="#alpha"' in html
    for path in re.findall(r"url\(['\"]?(img/[^)'\"]+)",html):
        assert (site/path).is_file()
    assert 'post-playtest-feedback' not in html
assert not list(site.glob("post-playtest-feedback*.html"))
print("Site OK:",len(pages))
