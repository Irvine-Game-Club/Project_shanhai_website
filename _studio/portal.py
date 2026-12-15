from html import escape as e

wordmark = '<img src="img/pawfun-white.png" width="952" height="193" alt="PawFun Studios">'
paw = """<svg viewBox="0 0 56 52" aria-hidden="true" fill="currentColor">
<ellipse cx="8" cy="21" rx="6" ry="8" transform="rotate(-28 8 21)"/>
<ellipse cx="20" cy="10" rx="6.4" ry="8.6" transform="rotate(-11 20 10)"/>
<ellipse cx="36" cy="10" rx="6.4" ry="8.6" transform="rotate(11 36 10)"/>
<ellipse cx="48" cy="21" rx="6" ry="8" transform="rotate(28 48 21)"/>
<path fill-rule="evenodd" d="M28 21C19 21 8 34 8 42Q8 52 20 49Q28 46 36 49Q48 52 48 42C48 34 37 21 28 21M24 28L35 35 24 42Z"/></svg>"""


def build(data,lang,languages,ui,file,links,entries):
    t = languages[lang]
    home,visit,soon,more,nxt,prev = map(e,data["labels"][lang])
    logo = f'<a class="brand" href="#home">{wordmark}</a>'
    options = "".join(f'<a lang="{k}" href="{file("index",k)}">{e(v[0])}</a>' for k,v in languages.items())
    blog = file("blog",lang)
    slides,cards,dots = [],[],[]
    for i,g in enumerate(data["games"]):
        num = f"{i+1:02}"
        name = e(g.get(lang,g.get("name",soon)))
        kind = "rose" if i%2 else "night"
        hidden = "hidden" if i else ""
        if "page" in g:
            url = file(g["page"],lang)
            art,character,title = (e(g[k]) for k in ("art","character","logo"))
            slides.append(f"""<section class="slide live" {hidden} style="background-image:url('{art}')">
              <img class="character" src="{character}" alt="">
              <div class="focus"><h1><img src="{title}" alt="{name}"></h1>
              <div class="actions"><a href="{url}">{visit} ↗</a>
              <a class="alpha" href="{url}#alpha">{e(ui[lang][0])}</a></div></div></section>""")
            cards.append(f"""<a class="card" href="{url}"><div class="art" style="background-image:url('{art}')">
              <img loading="lazy" src="{character}" alt=""></div><strong>{name} <span>↗</span></strong></a>""")
        else:
            motif = f'<div class="orbit">{paw}</div>'
            slides.append(f'<section class="slide future {kind}" {hidden}>{motif}<small>PAWFUN STUDIOS　/　{num}</small><h2>{name}</h2></section>')
            cards.append(f'<div class="card"><div class="art {kind}">{motif}<small>{num}</small></div><strong>{name}</strong></div>')
        dots.append(f'<button class="dot" aria-label="{num} {name}" aria-pressed="{str(not i).lower()}"></button>')
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>PawFun Studios | {e(t[1])}</title>
{links("index")}<link rel="stylesheet" href="portal.css"></head>
<body id="home"><header>{logo}<nav><a href="#home">{home}</a><a href="#games">{e(t[1])}</a><a href="{blog}">{e(t[2])}</a></nav>
<details><summary>◎　{e(t[0])} ⌄</summary><div>{options}</div></details></header>
<main><div class="hero" aria-live="polite">{''.join(slides)}
<div class="controls"><button aria-label="{prev}" id="prev">‹</button>{''.join(dots)}<button aria-label="{nxt}" id="next">›</button></div></div>
<section class="wrap" id="games"><h2>{e(t[1])}</h2><div class="cards">{''.join(cards)}</div></section>
<section class="wrap news"><div class="row"><h2>{e(t[2])}</h2><a href="{blog}">{more} →</a></div>
{''.join(entries[:3])}</section></main><footer>{logo}<span>© PawFun Studios</span></footer>
<script src="portal.js"></script></body></html>"""
