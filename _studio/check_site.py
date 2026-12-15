from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re, json

site = Path(__file__).resolve().parents[1]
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
                assert u.hostname=="pawfunstudios.com"
                continue
            target = site/u.path if u.path else current
            assert target.is_file(), target
            if u.fragment:
                dest = target.read_text("utf8")
                assert f'id="{u.fragment}"' in dest or (u.fragment=="alpha" and "openAlphaModal();" in dest)

pages = list(site.glob("*.html"))
games = json.loads((site/"_studio/content/portal.json").read_text("utf8"))["games"]
assert len(pages)>=24
for current in pages:
    html = current.read_text("utf8")
    Parser().feed(html)
    assert html.count('src="img/pawfun-white.png"') == (2 if current.name.startswith("index") else 1)
    assert html.count('rel="alternate"')==6
    if current.name.startswith("index"):
        assert html.count('class="card"')==len(games) and html.count('class="dot"')==len(games)
        assert 'class="gate partnerships" data-panel="business"' in html
        assert 'data-panel="careers"' in html and 'class="gate join"' not in html
        assert html.split('class="wrap gateways">',1)[1].split('</section>',1)[0].count("<small>")==2
        assert html.count("<dialog ") == 5 and html.count('data-panel=') == 7
        assert html.count('mailto:pawfunstudios@gmail.com')==4
        assert 'aria-controls="primary"' in html and 'id="primary"' in html
        assert 'srcset="img/shanhai_mobile_bg_121_full12.png"' in html
        ids = re.findall(r'\bid="([^"]+)"',html)
        assert len(ids)==len(set(ids))
        for target in re.findall(r'aria-labelledby="([^"]+)"',html):
            assert target in ids
    if current.name.startswith("shanhai"):
        assert html.index("location.hostname")<html.index("await fetch")
        assert 'location.hash==="#alpha"' in html
    for path in re.findall(r"url\(['\"]?(img/[^)'\"]+)",html):
        assert (site/path).is_file()
print("Site OK:",len(pages))
