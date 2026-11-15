import json
from html import escape
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, ElementTree

from docutils import nodes


def page_context(app, pagename, templatename, context, doctree):
    base = app.config.html_baseurl.rstrip("/") + "/"
    path = "" if pagename == "index" else app.builder.get_target_uri(pagename)
    url = base + path
    context["pageurl"] = url
    context.setdefault("metatags", "")
    if doctree is None:
        context["metatags"] += '<meta name="robots" content="noindex, follow" />'
        return
    title_node = next(doctree.findall(nodes.title), None)
    title = title_node.astext() if title_node is not None else app.config.project
    paragraph = next(doctree.findall(nodes.paragraph), None)
    description = " ".join(paragraph.astext().split()) if paragraph is not None else title
    if len(description) > 170:
        description = description[:167].rsplit(" ", 1)[0] + "…"
    full_title = f"{title} | LumiSTEM Wiki"
    tags = [
        ("name", "description", description),
        ("name", "robots", "index, follow, max-image-preview:large"),
        ("property", "og:type", "article"),
        ("property", "og:locale", "vi_VN"),
        ("property", "og:site_name", "LumiSTEM Wiki"),
        ("property", "og:title", full_title),
        ("property", "og:description", description),
        ("property", "og:url", url),
        ("property", "og:image", "https://lumistem.org/LumiSTEM.png"),
        ("property", "og:image:alt", "Logo LumiSTEM"),
        ("name", "twitter:card", "summary"),
        ("name", "twitter:title", full_title),
        ("name", "twitter:description", description),
        ("name", "twitter:image", "https://lumistem.org/LumiSTEM.png"),
    ]
    context["metatags"] += "\n".join(
        f'<meta {attribute}="{key}" content="{escape(value, quote=True)}" />'
        for attribute, key, value in tags
    )
    data = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "headline": title,
        "description": description,
        "url": url,
        "inLanguage": "vi",
        "isPartOf": {"@type": "WebSite", "name": "LumiSTEM Wiki", "url": base},
        "publisher": {"@type": "Organization", "name": "LumiSTEM", "url": "https://lumistem.org/"},
    }
    context["metatags"] += '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + "</script>"


def build_files(app, exception):
    if exception is not None or app.builder.format != "html":
        return
    base = app.config.html_baseurl.rstrip("/") + "/"
    root = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for docname in sorted(app.env.found_docs):
        path = "" if docname == "index" else app.builder.get_target_uri(docname)
        SubElement(SubElement(root, "url"), "loc").text = base + path
    output = Path(app.outdir)
    ElementTree(root).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (output / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n", encoding="utf-8")
    (output / "CNAME").write_text("wiki.lumistem.org\n", encoding="utf-8")


def setup(app):
    app.connect("html-page-context", page_context)
    app.connect("build-finished", build_files)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
