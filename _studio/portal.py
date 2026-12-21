from html import escape as e
import studio

wordmark = '<img src="img/pawfun-white.png" width="952" height="193" alt="PawFun Studios">'
globe = """<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4" ry="10"/><path d="M2 12h20"/></svg>"""
arrow = """<svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h16m-7-7 7 7-7 7"/></svg>"""


def revealed(game):
    return bool(game.get("page")) and game.get("revealed", True) is True


def studio_cover(lang, labels):
    # Keep the original translated slogan, breaking it at a natural phrase.
    first = {"en":"Where Fun", "zh-Hans":"让快乐", "zh-Hant":"讓快樂", "ja":"楽しさが、",
             "ko":"즐거움이", "es":"Donde la diversión"}[lang]
    slogan = labels[21]
    if not slogan.startswith(first):
        first = slogan
    rest = slogan[len(first):].strip()
    return f"""<section class="slide opener">
      <div class="night" aria-hidden="true"></div>
      <div class="sky" aria-hidden="true"><i></i><i></i><i></i></div>
      <div class="portrait" aria-hidden="true">
        <div class="moon"></div><div class="trail"></div>
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="img/pawfun-cat-still.png">
          <img src="img/npc_cat_idle.gif" width="1024" height="1024" alt="" fetchpriority="high">
        </picture>
        <div class="sparkles"><i></i><i></i><i></i><i></i><i></i></div>
      </div>
      <div class="intro">
        <p lang="en">PawFun Studios</p>
        <h1 aria-label="{e(slogan)}">{e(first)}<span>{e(rest)}</span></h1>
        <a href="#games">{e(labels[12])}{arrow}</a>
      </div>
    </section>"""


def build(data,lang,languages,ui,file,links,entries,labels,accounts):
    t = languages[lang]
    home,visit,soon,more,nxt,prev = map(e,data["labels"][lang])
    menu, directory, journal, back = map(e,data["navigation"][lang])
    logo = f'<a class="brand" href="#home">{wordmark}</a>'
    options = "".join(f'<a lang="{k}" hreflang="{k}" href="{file("index",k)}" aria-current="{str(k==lang).lower()}">{e(v[0])}</a>' for k,v in languages.items())
    blog = file("blog",lang)
    show_first = any(g.get("page") == "shanhai" and revealed(g) for g in data["games"])
    footer = studio.build(labels,t,home,e(ui[lang][0]),file("shanhai",lang) if show_first else None,blog,
                          back,logo,arrow,accounts,lang)
    slides,cards = [studio_cover(lang,labels)],[]
    dots = ['<button class="dot" aria-label="PawFun Studios" aria-pressed="true"></button>']
    for i,g in enumerate(data["games"]):
        num = f"{i+1:02}"
        name = e(g.get(lang,g.get("name",""))) if revealed(g) else soon
        kind = ("orbit", "violet", "tide")[i % 3]
        hidden = "hidden"
        if revealed(g):
            url = file(g["page"],lang)
            art,character,title = (e(g[k]) for k in ("art","character","logo"))
            portrait = e(g.get("mobile",art))
            cover = e(g.get("cover",character))
            slides.append(f"""<section class="slide live" {hidden}>
              <picture class="scene"><source media="(max-width:740px) and (orientation:portrait)" srcset="{portrait}">
              <img src="{art}" alt="" fetchpriority="high"></picture>
              <img class="character" src="{character}" alt="" decoding="async">
              <h1><img src="{title}" alt="{name}" width="648" height="438" fetchpriority="high"></h1>
              <div class="actions"><a href="{url}">{visit}{arrow}</a>
              <a class="alpha" href="{url}#alpha">{e(ui[lang][0])}</a></div></section>""")
            cards.append(f"""<a class="card" href="{url}"><div class="art painted" style="background-image:url('{art}')">
              <img loading="lazy" src="{cover}" alt=""><span class="number">{num}</span></div>
              <strong>{name}{arrow}</strong></a>""")
        else:
            motif = f'<div aria-hidden="true" class="motif"><i></i><b>{num}</b><i></i></div>'
            slides.append(f'<section class="slide future {kind}" {hidden}>{motif}<div class="teaser"><small>PAWFUN STUDIOS　/　{num}</small><h1>{name}</h1></div></section>')
            cards.append(f'<div class="card"><div class="art {kind}">{motif}<span class="number">{num}</span></div><strong>{name}</strong></div>')
        dots.append(f'<button class="dot" aria-label="{num} {name}" aria-pressed="false"></button>')
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#101b30">
<title>PawFun Studios | {e(t[1])}</title>
{links("index")}<link rel="stylesheet" href="portal.css?v=paw2"></head>
<body id="home"><header><div class="bar">{logo}
<nav id="primary"><a href="#home" aria-current="location">{home}</a><a href="#games">{e(t[1])}</a><a href="{blog}">{e(t[2])}</a><a href="#studio">{e(labels[15])}</a></nav>
<details><summary>{globe}{e(t[0])}</summary><div>{options}</div></details>
<button class="toggle" aria-controls="primary" aria-expanded="false" aria-label="{menu}"><span></span></button>
</div></header>
<main><div class="hero" aria-live="polite">{''.join(slides)}
<div class="controls"><button aria-label="{prev}" id="prev">{arrow}</button>
{''.join(dots)}<button aria-label="{nxt}" id="next">{arrow}</button></div></div>
<section class="wrap" id="games"><div class="row"><h2>{directory}</h2><span class="count">01 — {len(cards):02}</span></div><div class="cards">{''.join(cards)}</div></section>
<section class="wrap news"><div class="row"><h2>{journal}</h2><a href="{blog}">{more}{arrow}</a></div>
<div class="stories">{'<img loading="lazy" src="img/no_008.png" alt="">' if show_first else ''}{''.join(entries[:3])}</div></section></main>
{footer}
<script src="portal.js?v=paw1"></script></body></html>"""
