"""Build both static pages with Python 3.9+. No runtime templating or API calls."""
from pathlib import Path
from html import escape
import json
from string import Template

ROOT = Path(__file__).resolve().parent
BASE = "https://kellanz.github.io/"
EMAIL = "zjw70700870@163.com"
SCHOLAR = "https://scholar.google.com/citations?user=p9QdtxMAAAAJ"
GITHUB = "https://github.com/KellanZ"
ORCID = "https://orcid.org/0009-0000-1521-9310"
SP = "IEEE Symposium on Security and Privacy"
PAPERS = [
    dict(slug="browser", year="2027", venue="IEEE S&P", conference=SP, pages="736–754",
         title="What I See Is What You Leak: Detection and Measurement of Browser-Visible Secrets in the Wild",
         authors="Jiawei Zhou, Lingyun Ying, Zidong Zhang, Yacong Gu",
         pdf="file/sp2027-final.pdf", record="2osOgNQ5qMEC",
         figure=("KeySifter system architecture · IEEE S&P 2027, Fig. 2", "KeySifter 系统架构 · IEEE S&P 2027，图 2")),
    dict(slug="hubs", year="2026", venue="ACM CCS", conference="ACM Conference on Computer and Communications Security",
         title="Your Space is My Zone: Demystifying the Security Risks of AI-Powered Applications on Pre-Trained Model Hubs",
         authors="Yacong Gu, Lingyun Ying, Zidong Zhang, Yingyuan Pu, Xiaoxue Huang, Jiawei Zhou, Wenjie Zhu, Donghong Sun, Haixin Duan",
         pdf="https://arxiv.org/pdf/2606.30373", record="9yKSN-GCB0IC", arxiv="https://arxiv.org/abs/2606.30373",
         figure=("Architecture of an AI application on a model hub · ACM CCS 2026, Fig. 1", "模型托管平台上的 AI 应用架构 · ACM CCS 2026，图 1")),
    dict(slug="leakage", year="2025", venue="IEEE S&P", conference=SP, pages="449–467",
         title="Hey, Your Secrets Leaked! Detecting and Characterizing Secret Leakage in the Wild",
         authors="Jiawei Zhou, Zidong Zhang, Lingyun Ying, Huajun Chai, Jiuxin Cao, Haixin Duan",
         pdf="file/sp2025c2-final593.pdf", record="d1gkVwhDpl0C",
         figure=("KEYSENTIAL workflow · IEEE S&P 2025, Fig. 1", "KEYSENTIAL 工作流程 · IEEE S&P 2025，图 1")),
]


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#i-{name}"/></svg>'


def link(url, label, cls=""):
    attrs = ' target="_blank" rel="noopener noreferrer"' if url.startswith(("http", "file/", "../file/")) else ""
    return f'<a class="{cls}" href="{escape(url)}"{attrs}>{label}</a>'


def schema(url, lang, intro):
    author = BASE + "#jiawei-zhou"
    articles = []
    for p in PAPERS:
        authors = [{"@type": "Person", "name": name, **({"@id": author} if name == "Jiawei Zhou" else {})}
                   for name in p["authors"].split(", ")]
        articles.append({
            "@type": "ScholarlyArticle", "@id": BASE + "#" + p["slug"],
            "headline": p["title"], "author": authors, "datePublished": p["year"],
            "isPartOf": {"@type": "PublicationIssue", "name": p["conference"] + " " + p["year"]},
            "url": p.get("arxiv", BASE + p["pdf"]),
            "image": BASE + "assets/" + p["slug"] + ".png",
        })
    return json.dumps({
        "@context": "https://schema.org", "@graph": [
            {"@type": "ProfilePage", "url": url, "inLanguage": lang, "description": intro,
             "mainEntity": {"@id": author}, "hasPart": [{"@id": a["@id"]} for a in articles]},
            {"@type": "Person", "@id": author, "name": "Jiawei Zhou", "alternateName": "Kellan",
             "url": BASE, "image": BASE + "assets/avatar.png", "jobTitle": "Security Researcher",
             "affiliation": {"@type": "Organization", "name": "Xingtu Lab"},
             "sameAs": [SCHOLAR, GITHUB, ORCID],
             "knowsAbout": ["Software supply chain security", "Secret leakage", "AI security"]},
            *articles,
        ]}, ensure_ascii=False, indent=2)


def build(zh):
    def tr(en, cn):
        return cn if zh else en

    lang = tr("en", "zh-CN")
    url = BASE + tr("", "zh.html")
    intro = tr("Jiawei Zhou (Kellan) is a security researcher at Xingtu Lab working on software supply chain security, secret leakage and AI security. Publications, talks and DataCon challenges.",
               "Jiawei Zhou（Kellan），Xingtu Lab 安全研究员，研究软件供应链安全、密钥泄漏与 AI 安全。浏览 IEEE S&P、ACM CCS 论文、会议演讲和 DataCon 出题经历。")
    sections = {
        "news": (tr("News", "动态"), "news"),
        "publications": (tr("Publications", "论文"), "book"),
        "talks": (tr("Talks", "演讲"), "talks"),
        "service": (tr("Service", "竞赛出题"), "service"),
        "projects": (tr("Experience", "项目经历"), "work"),
        "contact": (tr("Contact", "联系"), "mail"),
    }
    nav = "\n".join(link("#" + key, name) for key, (name, _) in sections.items())

    def profiles():
        items = [("mailto:" + EMAIL, tr("Email", "邮箱"), "mail"), (SCHOLAR, "Google Scholar", "scholar"),
                 (GITHUB, "GitHub", "github"), (ORCID, "ORCID", "orcid")]
        return "\n".join(link(href, icon(symbol) + text, "pixel button") for href, text, symbol in items)

    def section(name, content):
        label, symbol = sections[name]
        return f'''<section id="{name}" aria-labelledby="{name}-heading">
  <h2 id="{name}-heading">{label}<span class="stamp">{icon(symbol)}</span></h2>
  {content}
</section>'''

    def paper(p):
        pdf = p["pdf"]
        image = "assets/" + p["slug"] + ".png"
        title = escape(p["title"])
        fig = escape(p["figure"][zh])
        loading = "eager" if p["slug"] == "browser" else "lazy"
        venue = escape(p["venue"])
        authors = p["authors"].replace("Jiawei Zhou", "<strong>Jiawei Zhou</strong>")
        pages = ", pp. " + p["pages"] if "pages" in p else ""
        record = "https://scholar.google.com/citations?view_op=view_citation&user=p9QdtxMAAAAJ&citation_for_view=p9QdtxMAAAAJ:" + p["record"]
        actions = [link(pdf, "PDF")]
        if "arxiv" in p:
            actions.append(link(p["arxiv"], "arXiv"))
        actions.append(link(record, "Scholar"))
        citation = f'{p["authors"]}. “{p["title"]}.” {p["conference"]}, {p["year"]}{pages}.'
        actions.append(f'<button type="button" data-copy="{escape(citation)}" class="js">{tr("Copy citation","复制引用")}</button>')
        return f'''<article class="pixel panel paper" id="{p["slug"]}">
  <a href="{image}" class="figure" aria-label="{tr("Enlarge figure","放大图片")} · {fig}">
    <img src="{image}" alt="{fig}" loading="{loading}"/>
    <span aria-hidden="true">+</span>
  </a>
  <div>
    <p class="venue"><span>{venue} {p["year"]}</span> CCF A</p>
    <h3 lang="en">{link(p.get("arxiv", pdf), title)}</h3>
    <p class="authors" lang="en">{authors}</p>
    <p class="conference" lang="en">{p["conference"]}, {p["year"]}{pages}</p>
    <div class="resources">{" ".join(actions)}</div>
  </div>
</article>'''

    news = [
        ("2027", "#browser", "IEEE S&P", tr('Our paper on browser-visible secrets was accepted.', '浏览器可见密钥泄漏测量论文获录用。')),
        ("2026", "#hubs", "ACM CCS", tr('Our study of AI applications on model hubs was accepted.', '模型托管平台上 AI 应用安全研究论文获录用。')),
        ("2026", "#talks", tr("Talks", "演讲"), tr("I spoke at BCS–TSC and the Qiangwang Forum.", "在北京网络安全大会 BCS–TSC 和强网论坛作报告。")),
        ("2026", "#service", "DataCon", tr("I wrote challenges for the AI-powered Vulnerability Discovery track.", "担任智能化漏洞挖掘赛道出题人。")),
    ]
    news_list = "".join(f'<li><time>{year}</time><div>{link(anchor, label)}<span> · </span>{item}</div></li>'
                        for year, anchor, label, item in news)
    talks = [
        ("2026", tr("Beijing Cyber Security Conference · TSC", "北京网络安全大会 · TSC"),
         tr("BCS 2026 · 北京网络安全大会", "Beijing Cyber Security Conference (BCS)"), tr("Beijing", "北京")),
        ("2026", tr("Qiangwang Forum", "强网论坛"),
         tr("Software Supply Chain &amp; AI Security · 软件供应链与 AI 安全分论坛", "软件供应链与 AI 安全分论坛"), tr("Zhengzhou", "郑州")),
        ("2025", SP, link("#leakage", "Hey, Your Secrets Leaked!"), tr("San Francisco", "旧金山")),
    ]
    service = [
        ("2026", "DataCon · " + tr("AI-powered Vulnerability Discovery", "智能化漏洞挖掘赛道"),
         tr("Challenge author · 智能化漏洞挖掘赛道出题人", "出题人 · AI-powered Vulnerability Discovery")),
        ("2025", "DataCon · " + tr("Software Supply Chain Security", "软件供应链安全赛道"),
         tr("Challenge author · 软件供应链安全赛道出题人", "出题人 · Software Supply Chain Security")),
    ]
    projects = [
        ("2023–25", tr("Secret Detection and Risk Assessment", "密钥检测与风险评估"),
         tr("QI-AN-XIN Research Institute · I developed tools to detect exposed credentials and assessed leakage risks in GitLab repositories.",
            "奇安信技术研究院 · 开发密钥检测工具，评估 GitLab 代码仓库中的密钥泄漏风险。")),
        ("2022", tr("Vehicle Abnormal Behaviour Recognition", "车辆异常行为识别"),
         tr("Dasen Moyan Technology · I led a team that used YOLOv5 and DeepSORT to identify lane changes and other driving behaviours.",
            "Dasen Moyan Technology · 带领团队使用 YOLOv5 和 DeepSORT 识别车辆压线、占道和变道行为。")),
    ]

    def timeline(key, rows):
        def row(i, year, title, detail, city=None):
            location = f' <span class="location">{icon("pin")}{escape(city)}</span>' if city else ""
            return (f'<li id="{key}-{i}"><span class="date">{year}</span>'
                    f'<div><h3>{escape(title)}</h3><p>{detail}</p>{location}</div></li>')

        items = "".join(row(i, *item) for i, item in enumerate(rows, 1))
        return f'<ul class="pixel panel rows">{items}</ul>'

    contact = f'''<div class="pixel panel contact">
    {link("mailto:" + EMAIL, icon("mail") + EMAIL)}
    <button type="button" class="js" data-copy="{EMAIL}">{tr("Copy email", "复制邮箱")}</button>
  </div>'''
    content = [
        section("news", f'<ul class="pixel panel updates">{news_list}</ul>'),
        section("publications", "\n".join(map(paper, PAPERS))),
        section("talks", timeline("talks", talks)), section("service", timeline("service", service)),
        section("projects", timeline("projects", projects)), section("contact", contact),
    ]
    values = dict(
        lang=lang, url=url, base=BASE, intro=intro, schema=schema(url, lang, intro),
        title="Jiawei Zhou (Kellan) | " + tr("Security Researcher", "安全研究员") + " · Xingtu Lab",
        sprite=(ROOT / "_icons.svg").read_text(encoding="utf-8"), nav=nav,
        alt_lang=tr("zh-CN","en"), alt_url=tr("zh.html","index.html"), switch=tr("中文","EN"),
        skip=tr("Skip to content","跳转到正文"), navigation=tr("Site navigation","站点导航"),
        menu=tr("Menu","菜单"), pause=tr("Pause animation","暂停动画"), theme=tr("Dark theme","深色模式"),
        role=tr("Security Researcher","安全研究员"), profiles=profiles(),
        bio=tr('I study <a href="#publications">software supply chain security</a> and <a href="#hubs">AI security</a>. My work focuses on how secrets leak through open-source packages, web applications and AI platforms.',
               '我的研究方向是<a href="#publications">软件供应链安全</a>和 <a href="#hubs">AI 安全</a>，重点关注开源软件包、Web 应用和 AI 平台中的密钥泄漏问题。'),
        portrait=tr("Pixel illustration of a researcher wearing headphones","戴耳机的研究员像素插画"),
        content="\n".join(content), top=tr("Back to top","回到顶部"), close=tr("Close","关闭"),
        search=tr("Search","搜索"), query=tr("Search papers, talks and experience","搜索论文、演讲和项目经历"),
        city=tr("Enlarge pixel art","放大像素插画"), about=tr("About","简介"),
        scene=tr("A white Japanese sports coupe and a bicycle on a coastal road below a snowy peak", "雪山下的海岸公路，白色日系跑车和一辆公路自行车"),
        night=tr("A researcher and a cat on a rooftop overlooking a moonlit city","月光下的城市天台，一位研究员和一只猫"),
    )
    html = Template((ROOT / "_page.html").read_text(encoding="utf-8")).substitute(values)
    (ROOT / tr("index.html", "zh.html")).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build(False)
    build(True)
