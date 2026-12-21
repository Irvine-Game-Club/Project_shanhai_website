"""Build local HTML only. No network access or git operations."""
import json, re, sys, shutil
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
src = ROOT/"_studio/content"
tpl = ROOT/"_studio/templates"
out = ROOT
if not (out/"CNAME").is_file() or (out/"CNAME").read_text().strip()!="pawfunstudios.com":
    sys.exit("Missing website checkout or unexpected CNAME")


def read(p):
    return json.loads(p.read_text("utf-8-sig"))


sys.path.insert(0,str(ROOT/"_studio"))
import portal, studio
portal_data = read(src/"portal.json")
show_first = any(g.get("page") == "shanhai" and portal.revealed(g) for g in portal_data["games"])
catalog = read(src/"content.json")
ui = read(src/"alpha.json")
accounts = read(src/"social.json")
studio_labels = read(src/"studio.json")
languages = catalog["translations"]
posts = {p.stem: read(p) for p in sorted((src/"posts").glob("*.json"), reverse=True)}
original = (tpl/"shanhai.html").read_text("utf8")
strings = ["Get Alpha Access","Leave your email to begin a magical journey.","Email address",
           "Pre-register Alpha Access","We’ll only use your email for Alpha Access updates.",
           "Success!","You're on the list! We'll email you Alpha Access when the demo is ready.",
           "Close","Submitting...","Something went wrong. Please try again."]


def file(page,lang):
    return page+("" if lang=="en" else "-"+lang)+".html"


def links(page):
    return "".join(f'<link rel="alternate" hreflang="{k}" href="https://pawfunstudios.com/{file(page,k)}">' for k in languages)


def nav(page,lang):
    options = "".join(f'<a hreflang="{k}" lang="{k}" href="{file(page,k)}">{esc(t[0])}</a>' for k,t in languages.items())
    label = languages[lang]
    return (f'<nav class="pf"><a href="{file("index",lang)}">{portal.wordmark}</a>'
            f'<a href="{file("blog",lang)}">{esc(label[2])}</a>'
            f'<details><summary>{esc(label[0])}</summary><div>{options}</div></details></nav>')


def page_html(page,lang,title,content):
    footer = "PawFun Studios" if not show_first or page.startswith("post-studio-") else "PawFun Studios · 山海事务管理局 / Mountain &amp; Sea Agency"
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | PawFun Studios</title>{links(page)}
<link rel="stylesheet" href="pawfun.css?v=teaser1"></head><body>{nav(page,lang)}
<header class="cover"><h1>{esc(title)}</h1></header><main>{content}</main>
<footer>{footer}</footer></body></html>"""


pages = {}
for lang,t in languages.items():
    labels = ui[lang]
    html = original.replace('lang="zh-CN"',f'lang="{lang}"')
    for i,word in enumerate(strings):
        if word=="Close":
            html = html.replace('aria-label="Close"',f'aria-label="{labels[i]}"').replace(">Close<",">"+labels[i]+"<")
        else:
            html = html.replace(word,labels[i])
    html = re.sub(r'<img class="(\w+-cta-bg)"[^>]+>',r'<span class="\1" aria-hidden="true">'+esc(labels[0])+'</span>',html)
    html = html.replace("</head>",links("shanhai")+'<link rel="stylesheet" href="pawfun.css"></head>')
    html = html.replace("<body>","<body>"+nav("shanhai",lang))
    html = html.replace("const formData = new FormData(alphaForm);",
        'if (["file:","http:"].includes(location.protocol) || !["pawfunstudios.com","www.pawfunstudios.com"].includes(location.hostname)) {'
        'alphaMessage.textContent='+json.dumps(labels[10])+';alphaSubmit.disabled=false;alphaSubmit.textContent='+
        json.dumps(labels[3])+';return;} const formData = new FormData(alphaForm);')
    if show_first:
        pages[file("shanhai",lang)] = html.replace("</script>",'if(location.hash==="#alpha") openAlphaModal();</script>')
    else:
        soon = portal_data["labels"][lang][2]
        games = f'<article><a class="button" href="{file("index",lang)}#games">{esc(t[1])} →</a></article>'
        pages[file("shanhai",lang)] = page_html("shanhai",lang,soon,games)
    entries = []
    for slug,post in posts.items():
        if not re.fullmatch("[a-z0-9-]+",slug):
            raise ValueError("Invalid post slug")
        title,*body = post[lang]
        page = "post-"+slug
        if slug.startswith("studio-"):
            series = "PawFun Studios"
            email = studio.contact
            # The offline copy contains the address in plain text. Make it the
            # article's action without printing the same address twice.
            heading, text = body[-1]
            body[-1] = (heading, text.removesuffix("\n\n" + email))
            cta = f'<a class="button" href="mailto:{esc(email)}">{esc(email)} →</a>'
        elif show_first:
            series = "Mountain &amp; Sea Agency"
            cta = f'<a class="button" href="{file("shanhai",lang)}#alpha">{esc(labels[0])} →</a>'
        else:
            series = "PawFun Studios"
            cta = f'<a class="button" href="{file("index",lang)}#games">{esc(t[1])} →</a>'
        entry = "".join(f'<h2>{esc(h)}</h2><p>{esc(p)}</p>' for h,p in body)
        summary = body[0][1][:110] + ("…" if len(body[0][1]) > 110 else "")
        entries.append(f'<a class="entry" href="{file(page,lang)}"><small>{series}</small><h2>{esc(title)} ↗</h2>{esc(summary)}</a>')
        pages[file(page,lang)] = page_html(page,lang,title,"<article>"+entry+cta+"</article>")
    pages[file("blog",lang)] = page_html("blog",lang,t[2],'<div class="items">'+"".join(entries)+"</div>")
    pages[file("index",lang)] = portal.build(portal_data,lang,languages,ui,file,links,entries,studio_labels[lang],accounts)
(out/"pawfun-stars.svg").write_text(studio.starfield(),encoding="utf8")
for asset in ("portal.css","portal.js"):
    shutil.copyfile(tpl/asset,out/asset)
for name,html in pages.items():
    (out/name).write_text(html,encoding="utf8")
shutil.copyfile(tpl/"style.css",out/"pawfun.css")
print("Local HTML files:",len(pages))
