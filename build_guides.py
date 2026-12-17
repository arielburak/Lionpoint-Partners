#!/usr/bin/env python3
"""Guides generator: /guides/ index and /guides/<slug>/ pages from guides_content.py.

Usage: python3 build_guides.py --repo .

guides_content.GUIDES is a list of dicts:
  slug     url slug (lowercase, hyphens)
  title    <= 60 chars; " | Lionpoint Partners" is appended unless already present
  meta     meta description, <= 155 chars
  h1       on-page heading
  lead     HTML, 1-2 sentences
  sections list of {"h2": str, "html": str}
  faqs     list of {"q": str, "a": str}
  related  list of site paths ("/practices/real-estate/"); only paths that exist are linked
  updated  "YYYY-MM-DD"
  published (optional) "YYYY-MM-DD", defaults to updated
  draft    (optional) True -> noindex, DRAFT banner, left out of sitemap-guides.xml

Writes sitemap-guides.xml (listed in robots.txt) with content-hash lastmod.
JSON-LD per guide: Article + FAQPage + BreadcrumbList, author/publisher = the
Organization @id. Index: CollectionPage + ItemList + BreadcrumbList.
"""
import importlib.util, os, re, sys, html, json, argparse

_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("bs", os.path.join(_here, "build_seo.py"))
bs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(bs)
DOMAIN = bs.DOMAIN; ORG_ID = bs.ORG_ID; ORG_REF = bs.ORG_REF; esc = bs.esc
SUFFIX = " | Lionpoint Partners"
OG_IMAGE = {"@type": "ImageObject", "url": DOMAIN + "/og-default.png", "width": 1200, "height": 630}


def full_title(t):
    return t if t.endswith(SUFFIX) else t + SUFFIX


def check(g):
    warn = []
    base = g["title"][:-len(SUFFIX)] if g["title"].endswith(SUFFIX) else g["title"]
    if len(base) > 60: warn.append(f"title {len(base)} chars (> 60)")
    if len(g["meta"]) > 155: warn.append(f"meta {len(g['meta'])} chars (> 155)")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", g["slug"]): warn.append("slug not lowercase-hyphen")
    for k in ("h1", "lead", "sections", "updated"):
        if not g.get(k): warn.append(f"missing {k}")
    blob = json.dumps(g, ensure_ascii=False)
    if "\u2014" in blob or "\u2013" in blob: warn.append("contains em/en dash")
    for w in warn: print(f"  WARN {g['slug']}: {w}")


def label_for(repo, path):
    """Anchor text for a related link: the target page's <title> minus the brand suffix."""
    f = os.path.join(repo, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(repo, path.strip("/"))
    if not os.path.exists(f): return None
    m = re.search(r"<title>(.*?)</title>", open(f, encoding="utf-8").read(), re.S)
    t = html.unescape(m.group(1)) if m else path
    return t.split(" | ")[0].strip()


def guide_page(repo, g):
    url = f"{DOMAIN}/guides/{g['slug']}/"
    title = full_title(g["title"])
    draft = bool(g.get("draft"))
    secs = "".join(f'<h2>{esc(s["h2"])}</h2>{s["html"]}' for s in g.get("sections", []))
    faqs = [(f["q"], f["a"]) for f in g.get("faqs", [])]
    rel = [(label_for(repo, p), p) for p in g.get("related", [])]
    rel = [(t, p) for t, p in rel if t]
    banner = '<div class="pmx-draft">Draft. Not for publication.</div>' if draft else ""
    body = (f'<section class="section"><div class="section-head">{banner}<span class="eyebrow"><span class="eyebrow-num">GD</span> Guide</span>'
            f'<h1 class="section-title">{esc(g["h1"])}</h1><p class="section-lede">{g["lead"]}</p>'
            f'<p class="pmx-note">Updated <time datetime="{g["updated"]}">{g["updated"]}</time> by Lionpoint Partners</p></div>'
            f'<div class="pmx-prose">{secs}</div></section>')
    if faqs:
        body += (f'<section class="section" style="padding-top:0"><div class="section-head"><span class="eyebrow"><span class="eyebrow-num">FAQ</span> Questions</span>'
                 f'<h2 class="section-title">Common <em>questions.</em></h2></div>{bs.faq_block(faqs)}</section>')
    if rel:
        body += bs.related_section("RL", "Related", "Keep <em>reading.</em>", rel)
    art = {"@context": "https://schema.org", "@type": "Article", "@id": url + "#article",
           "headline": g["h1"], "description": g["meta"], "url": url, "mainEntityOfPage": url,
           "datePublished": g.get("published", g["updated"]), "dateModified": g["updated"],
           "inLanguage": "en-US", "image": OG_IMAGE, "author": ORG_REF, "publisher": ORG_REF,
           "isPartOf": {"@id": DOMAIN + "/#website"}}
    crumbs = [("Home", "/"), ("Guides", "/guides/"), (g["h1"], f"/guides/{g['slug']}/")]
    return bs.page(title, g["meta"], url, crumbs, body, extra_ld=[art],
                   robots="noindex, follow" if draft else None, og_type="article")


def index_page(guides, all_draft):
    url = DOMAIN + "/guides/"
    title = "Legal Lateral Move Guides | Lionpoint Partners"
    desc = "Plain-English guides for attorneys and law firms on lateral partner moves, group moves, and associate searches, from a NALSC member legal search firm."
    cells = "".join(f'<a class="rel" href="/guides/{g["slug"]}/">{esc(g["h1"])}'
                    f'<span class="rel-meta">{"Draft &middot; " if g.get("draft") else ""}{esc(g["meta"])}</span></a>' for g in guides)
    body = ('<section class="section"><div class="section-head"><span class="eyebrow"><span class="eyebrow-num">00</span> Guides</span>'
            '<h1 class="section-title">Guides for <em>lateral moves.</em></h1>'
            '<p class="section-lede">Straight answers on how lateral moves work, written for partners, associates, and the firms hiring them. '
            'You can also browse <a href="/practices/">recruiting by practice</a> or <a href="/markets/">by market</a>.</p></div>'
            f'<div class="rel-wrap"><div class="rel-grid">{cells}</div></div></section>')
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "@id": url + "#webpage", "url": url,
            "name": title, "description": desc, "inLanguage": "en-US", "publisher": ORG_REF,
            "isPartOf": {"@id": DOMAIN + "/#website"},
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/guides/{g['slug']}/", "name": g["h1"]}
                for i, g in enumerate(guides) if not g.get("draft")]}}
    return bs.page(title, desc, url, [("Home", "/"), ("Guides", "/guides/")], body, extra_ld=[coll],
                   robots="noindex, follow" if all_draft else None)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--repo", required=True)
    a = ap.parse_args()
    import guides_content
    guides = sorted(guides_content.GUIDES, key=lambda g: g["updated"], reverse=True)
    for g in guides: check(g)
    os.makedirs(os.path.join(a.repo, "guides"), exist_ok=True)
    live = []
    for g in guides:
        p = f"guides/{g['slug']}/index.html"
        os.makedirs(os.path.join(a.repo, os.path.dirname(p)), exist_ok=True)
        open(os.path.join(a.repo, p), "w", encoding="utf-8").write(guide_page(a.repo, g))
        if not g.get("draft"): live.append(p)
    all_draft = not live
    open(os.path.join(a.repo, "guides/index.html"), "w", encoding="utf-8").write(index_page(guides, all_draft))
    from sitemap_lastmod import Lastmod
    lm = Lastmod(a.repo)
    paths = ([] if all_draft else ["guides/index.html"]) + live
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f'  <url><loc>{DOMAIN}/{p.replace("index.html", "")}</loc><lastmod>{lm.get_file(a.repo, p)}</lastmod></url>\n' for p in paths)
    sm += "</urlset>\n"
    open(os.path.join(a.repo, "sitemap-guides.xml"), "w", encoding="utf-8").write(sm)
    lm.save()
    print(f"guides: {len(guides)} built, {len(live)} in sitemap{' (all draft: index noindex)' if all_draft else ''}")


if __name__ == "__main__":
    main()
