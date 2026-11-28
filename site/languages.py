"""Render paired English and Chinese pages in one static MkDocs build."""
from urllib.parse import urljoin

from mkdocs.structure.nav import Navigation


CHINESE_PREFIX = "zh/"
CHINESE_SECTION = "简体中文"


def on_config(config):
    config.nav = [*config.nav, {CHINESE_SECTION: config.extra["zh_nav"]}]
    return config


def on_nav(nav, *, config, files):
    global chinese_nav, destinations
    chinese_section = nav.items[-1]
    if chinese_section.title != CHINESE_SECTION:
        raise ValueError("Chinese navigation section is missing")

    english_pages = [page for page in nav.pages if not page.file.src_uri.startswith(CHINESE_PREFIX)]
    chinese_pages = [page for page in nav.pages if page.file.src_uri.startswith(CHINESE_PREFIX)]
    english_nav = Navigation(nav.items[:-1], english_pages)
    chinese_nav = Navigation(chinese_section.children, chinese_pages)
    chinese_nav.homepage = chinese_pages[0]
    for item in chinese_nav.items:
        item.parent = None

    english_pages[-1].next_page = None
    chinese_pages[0].previous_page = None
    destinations = {file.src_uri: urljoin("/", file.url) for file in files.documentation_pages()}
    return english_nav


def on_page_context(context, *, page, config, nav):
    source = page.file.src_uri
    chinese = source.startswith(CHINESE_PREFIX)
    partner = source.removeprefix(CHINESE_PREFIX) if chinese else CHINESE_PREFIX + source
    exact_target = destinations.get(partner)
    if chinese:
        context["nav"] = chinese_nav
        extra = {**config.extra, "homepage": chinese_nav.homepage.url}
        context["config"] = {
            **config,
            "theme": {**config.theme, "language": "zh"},
            "site_description": "AiBTC 平台指南、构建工具、钱包签名、公开验证与支持。",
            "extra": extra,
        }

    lang = "en" if chinese else "zh"
    context["language_switch"] = {
        "url": exact_target or ("/" if chinese else "/zh/"),
        "lang": lang,
        "label": "English" if chinese else ("简体中文" if exact_target else "中文首页"),
    }
    if exact_target:
        context["language_alternate"] = urljoin(config.site_url, exact_target)
    return context
