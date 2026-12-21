from html import escape as e
from urllib.parse import quote, urlsplit
from random import Random

contact = "pawfunstudios@gmail.com"


def starfield():
    rng = Random(38)
    specks = "".join(f'<circle cx="{rng.randrange(840)}" cy="{rng.randrange(380)}" r="{rng.choice([.55,.8,1,1.3,1.8])}" opacity="{rng.uniform(.16,.92):.2f}"/>' for _ in range(160))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="380" viewBox="0 0 840 380">
<defs><radialGradient id="glow"><stop stop-color="#fff"/><stop offset=".15" stop-color="#9ed9ff" stop-opacity=".8"/><stop offset="1" stop-color="#4d97ff" stop-opacity="0"/></radialGradient></defs>
<g fill="#c7e4ff">{specks}</g>
<g fill="url(#glow)"><circle cx="64" cy="30" r="9"/><circle cx="458" cy="200" r="12"/><circle cx="720" cy="312" r="10"/></g></svg>"""


SOCIAL_GROUPS = (
    ("YouTube", "Bilibili", "TikTok", "Douyin"),
    ("Discord", "Reddit", "HeyBox", "TapTap"),
    ("X", "Instagram", "Xiaohongshu", "Facebook"),
    ("LinkedIn",),
)
GROUP_LABELS = {
    "en": ("Videos", "Player communities", "Social updates", "Business"),
    "zh-Hans": ("视频", "玩家社区", "社交动态", "商务合作"),
    "zh-Hant": ("影片", "玩家社群", "社群動態", "商務合作"),
    "ja": ("動画", "プレイヤー交流", "ソーシャル", "ビジネス"),
    "ko": ("동영상", "플레이어 커뮤니티", "소셜 소식", "비즈니스"),
    "es": ("Vídeos", "Comunidades", "Redes sociales", "Negocios"),
}


def social_links(accounts, lang):
    labels = {"X": "X (Twitter)"}
    if lang.startswith("zh"):
        labels.update(Bilibili="B站 · Bilibili",
                      HeyBox="小黑盒", Douyin="抖音",
                      Xiaohongshu="小红书" if lang=="zh-Hans" else "小紅書")
    groups = []
    for title, platforms in zip(GROUP_LABELS[lang], SOCIAL_GROUPS, strict=True):
        items = []
        for name in platforms:
            url = accounts[name]
            ext = {"TapTap":"png","HeyBox":"png","Douyin":"ico"}.get(name,"svg")
            label = e(labels.get(name,name))
            line = f'<img src="img/social/{name.lower()}.{ext}" alt="" width="20" height="20">{label}'
            if url:
                parsed = urlsplit(url)
                if parsed.scheme != "https" or not parsed.hostname or parsed.username:
                    raise ValueError("Expected a public HTTPS URL for "+name)
                item = f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer">{line}</a>'
            else:
                item = f'<span aria-disabled="true">{line}</span>'
            items.append(f'<li>{item}</li>')
        groups.append(f'<section><h2>{e(title)}</h2><ul>{"".join(items)}</ul></section>')
    return '<div class="social">'+"".join(groups)+'</div>'


def build(labels,nav,home,alpha,game,blog,guide,back,logo,arrow,accounts,lang):
    (about,partnerships,help_title,privacy,intro,first,invite,q1,a1,q2,a2,privacy_text,
     games,guide_text,close,studio,support,business,careers,job_text,biz_text,slogan,pitch) = map(e,labels)
    def panel(key,title,content):
        return f"""<dialog id="{key}" aria-labelledby="{key}-title">
        <form method="dialog"><button aria-label="{close}">×</button></form>
        <h2 id="{key}-title">{title}</h2>{content}</dialog>"""
    def mail(subject):
        return f'<a class="contact" href="mailto:{contact}?subject={quote("PawFun Studios - "+subject)}">{contact}{arrow}</a>'
    first_link = (f'<a class="contact" href="{game}">{first}{arrow}</a>' if game else
                  f'<a class="contact" href="#games" onclick="this.closest(\'dialog\').close()">{games}{arrow}</a>')
    playtest = f"""<details><summary>{help_title}</summary><h3>{q1}</h3><p>{a1}</p>
        <a class="contact" href="{game}#alpha">{alpha}{arrow}</a>
        <h3>{q2}</h3><p>{a2}</p><a class="contact" href="{guide}">{guide_text}{arrow}</a></details>
        <details><summary>{privacy}</summary><p>{privacy_text}</p>{mail("Alpha - Email preferences")}</details>""" if game else ""
    panels = [
        panel("about",about,f"""<p>{intro}</p>{first_link}
        <details><summary>{careers}</summary><p>{job_text}</p>{mail("Careers")}</details>
        {playtest}"""),
        panel("business",partnerships,f'<p>{biz_text}</p>'+mail("Game demo or partnership"))
    ]
    return f"""<section class="cosmos" id="studio" aria-label="{studio}">
    <div class="wrap gateways">
      <button class="gate about" data-panel="about"><span>{about}</span><small>{slogan}</small><i aria-hidden="true"></i><b>{arrow}</b></button>
      <button class="gate partnerships" data-panel="business"><span>{partnerships}</span><small>{pitch}</small>
      <svg class="constellation" aria-hidden="true" viewBox="0 0 480 280" fill="none">
      <path d="M20 250 115 190 162 65 250 115 318 38 390 100 461 69M115 190 250 115 310 194 390 100M162 65 318 38" stroke="#8cd4ff" opacity=".48"/>
      <g fill="#e2f7ff"><circle cx="20" cy="250" r="3"/><circle cx="115" cy="190" r="4"/><circle cx="162" cy="65" r="3"/><circle cx="250" cy="115" r="5"/><circle cx="318" cy="38" r="4"/><circle cx="390" cy="100" r="3"/><circle cx="461" cy="69" r="3"/><circle cx="310" cy="194" r="4"/></g></svg>
      <b>{arrow}</b></button>
    </div></section>
    <footer><div class="wrap foot">
    <div class="sitemap">
    <a href="#home">{home}</a><a href="#games">{e(nav[1])}</a><a href="{blog}">{e(nav[2])}</a><a href="#studio">{studio}</a>
    </div>{social_links(accounts,lang)}{logo}<a class="mail" href="mailto:{contact}">{contact}</a>
    <small>© PawFun Studios</small><a class="up" href="#home" aria-label="{back}">{arrow}</a>
    </div></footer>{''.join(panels)}"""
