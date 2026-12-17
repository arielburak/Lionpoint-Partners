#!/usr/bin/env python3
"""Static firm pages: /about/, /contact/, /privacy/.

Reuses build_seo.py's page template (nav, footer, styles, breadcrumbs) so these pages
stay in step with the generated SEO pages. Rerun after any nav/footer change:
    python3 build_pages.py --repo .
They are listed in sitemap.xml by build_pulse.py (STATIC_PAGES).

Every [CONFIRM: ...] marker is a fact the owner has not confirmed yet. They render as
visible red badges on purpose so they cannot ship unnoticed.
"""
import importlib.util, os, argparse

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("bs", os.path.join(_here, "build_seo.py"))
bs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(bs)
DOMAIN = bs.DOMAIN; M = bs.M; ORG_ID = bs.ORG_ID; ORG_REF = bs.ORG_REF; esc = bs.esc

DISAMBIG = ("Lionpoint Partners is a legal search firm. We are not affiliated with "
            "Lionpoint Group, Alpha Alternatives, or Lion Point Capital.")
ADDRESS_LINE = "199 Water Street, New York, NY"


def confirm(label):
    return f'<span class="pmx-confirm">[CONFIRM: {esc(label)}]</span>'


def head(num, eyebrow, title_html, lede_html="", h1=False):
    tag = "h1" if h1 else "h2"
    lede = f'<p class="section-lede">{lede_html}</p>' if lede_html else ""
    return (f'<div class="section-head"><span class="eyebrow"><span class="eyebrow-num">{num}</span> {eyebrow}</span>'
            f'<{tag} class="section-title">{title_html}</{tag}>{lede}</div>')


def sec(inner, first=False, extra=""):
    pad = "" if first else ' style="padding-top:0"'
    return f'<section class="section{extra}"{pad}>{inner}</section>'


def webpage_ld(kind, url, name, desc):
    return {"@context": "https://schema.org", "@type": kind, "@id": url + "#webpage", "url": url,
            "name": name, "description": desc, "inLanguage": "en-US",
            "isPartOf": {"@id": DOMAIN + "/#website"},
            "about": {"@id": ORG_ID}, "mainEntity": ORG_REF, "publisher": ORG_REF}


SERVICES = [
    ("Partner Recruitment", "Lateral partners with portable business, leadership experience, and practice fit. We manage a discreet process from first call to day one."),
    ("Group and Lateral Teams", "Full practice-group moves. We handle sensitive, multi-party transitions end to end, including conflicts planning and integration."),
    ("Associate Placement", "Associates at every level, from junior to senior, placed at firms where the work, training, and trajectory fit what you want next."),
    ("In-House and GC Searches", "General Counsel, Deputy GC, and senior in-house hires for corporate legal departments."),
]

PRACTICES_SERVED = [  # (label, practice slug on the site)
    ("Mergers and acquisitions", "mergers-acquisitions"), ("Private equity", "private-equity"),
    ("Capital markets", "capital-markets"), ("Banking and finance", "banking-finance"),
    ("Investment funds", "private-investment-funds"), ("Real estate", "real-estate"),
    ("Emerging companies and venture capital", "emerging-companies-venture-capital"),
    ("Litigation", "commercial-litigation"), ("Intellectual property", "intellectual-property"),
    ("Antitrust", "antitrust"), ("Restructuring", "restructuring-bankruptcy"),
    ("Regulatory", "regulatory"), ("Labor and employment", "labor-employment"),
]


def about(repo):
    url = DOMAIN + "/about/"
    title = "About Lionpoint Partners | New York Legal Search Firm"
    desc = ("Lionpoint Partners is a New York legal search firm and NALSC member representing partners, "
            "practice groups, and associates on confidential lateral moves.")
    cards = "".join(f'<article class="service"><div class="service-num">&rarr; 0{i+1}</div><h3>{esc(t)}</h3><p>{esc(p)}</p></article>'
                    for i, (t, p) in enumerate(SERVICES))
    plinks = []
    for label, slug in PRACTICES_SERVED:
        if os.path.exists(os.path.join(repo, "practices", slug, "index.html")):
            plinks.append(f'<a class="rel" href="/practices/{slug}/">{esc(label)}</a>')
        else:
            plinks.append(f'<span class="rel">{esc(label)}</span>')
    body = (
        sec(head("AB", "About", "About Lionpoint <em>Partners.</em>",
                 "Lionpoint Partners is a New York legal search firm and a member of the National Association of Legal Search Consultants (NALSC). "
                 "We specialize exclusively in legal recruitment, representing law firm partners, practice groups, and associates on confidential "
                 "lateral moves with AmLaw 200 firms and leading boutiques nationwide.", h1=True)
            + f'<p class="pmx-note">{esc(DISAMBIG)}</p>', first=True)
        + sec(head("01", "What we do", "Search, <em>handled with care.</em>",
                   "Every engagement is led by a recruiter who understands your practice area, the market for your skill set, and what a genuinely good next step looks like. "
                   "We run retained searches for firms and represent individual partners and groups considering a move.")
              + f'<div class="grid services">{cards}</div>')
        + f'<section class="section" id="confidentiality" style="padding-top:0">'
        + head("02", "Confidentiality", "Discretion, <em>by design.</em>")
        + '<div class="pmx-prose">'
          '<p>Every search is confidential. We bring you a curated list of firms, and you approve every one before we reach out on your behalf. '
          'Nothing goes out without your approval, and we make introductions only with your consent.</p>'
          '<p>The placements we describe publicly are representative. Names and personal details are withheld by design.</p>'
          '<p>We are a NALSC member firm and follow the <a href="https://nalsc.org/code-of-ethics/" target="_blank" rel="noopener">NALSC Code of Ethics</a> on every engagement.</p>'
          '</div></section>'
        + sec(head("03", "How we are paid", "No cost to <em>attorneys.</em>")
              + '<div class="pmx-prose"><p>Our fee is paid by the hiring firm, so there is no cost to the attorneys we represent. '
                'There is zero pressure to take a deal that does not fit.</p></div>')
        + sec(head("04", "Practices", "Practices we <em>serve.</em>",
                   'We cover the full range of practices. Browse <a href="/practices/">recruiting by practice</a> or <a href="/markets/">by market</a>, '
                   'or see our <a href="/associates/">associate searches</a>.')
              + f'<div class="rel-wrap"><div class="rel-grid">{"".join(plinks)}</div></div>')
        + sec(head("05", "Firm facts", "At a <em>glance.</em>")
              + '<dl class="pmx-facts">'
                '<div class="pmx-fact"><dt>Legal name</dt><dd>Lionpoint Partners LLC</dd></div>'
                f'<div class="pmx-fact"><dt>Office</dt><dd>{esc(ADDRESS_LINE)}</dd></div>'
                '<div class="pmx-fact"><dt>Membership</dt><dd>National Association of Legal Search Consultants (NALSC)</dd></div>'
                '</dl>')
    )
    return "about/index.html", bs.page(title, desc, url, [("Home", "/"), ("About", "/about/")], body,
                                       extra_ld=[webpage_ld("AboutPage", url, title, desc)])


def contact(repo):
    url = DOMAIN + "/contact/"
    title = "Contact Lionpoint Partners | Confidential Legal Search"
    desc = ("Contact Lionpoint Partners, a New York legal search firm, for a confidential conversation "
            "about a lateral move or a retained search.")
    body = (
        sec(head("CT", "Contact", "Contact <em>Lionpoint.</em>",
                 "Whether you are quietly considering your next move, or building a practice, a thirty-minute call costs nothing and usually clarifies a lot.",
                 h1=True), first=True)
        + sec(head("01", "Reach us", "Email and <em>office.</em>")
              + '<dl class="pmx-facts">'
                f'<div class="pmx-fact"><dt>Email</dt><dd><a href="mailto:{M}">{M}</a></dd></div>'
                f'<div class="pmx-fact"><dt>Office</dt><dd>{esc(ADDRESS_LINE)}</dd></div>'
                '</dl>')
        + sec(head("02", "Confidentially", "How to reach us <em>confidentially.</em>")
              + '<div class="pmx-prose">'
                '<p>Email us and tell us as much or as little as you like. Every conversation is confidential, and nothing goes out without your approval: '
                'you approve every firm before we reach out on your behalf.</p>'
                '<p>Our fee is paid by the hiring firm, so there is no cost to the attorneys we represent. Law firms can also reach us at the same address to retain a search.</p>'
                '<p>Read more about <a href="/about/#confidentiality">how we handle confidentiality</a>.</p>'
                '</div>')
    )
    return "contact/index.html", bs.page(title, desc, url, [("Home", "/"), ("Contact", "/contact/")], body,
                                         extra_ld=[webpage_ld("ContactPage", url, title, desc)])


def privacy(repo):
    url = DOMAIN + "/privacy/"
    title = "Privacy | Lionpoint Partners"
    desc = "How Lionpoint Partners handles information on this website and in email you send us."
    body = (
        sec(head("PR", "Privacy", "Privacy <em>notice.</em>",
                 "This is a plain description of what happens to your information when you visit this site or contact us.", h1=True)
            + '<p class="pmx-note">Last updated: December 17, 2026</p>', first=True)
        + sec('<div class="pmx-prose">'
              '<h2>This website</h2>'
              '<p>This is a static website. It has no forms, no accounts, and no analytics or advertising scripts, and we do not set cookies.</p>'
              '<p>The site is hosted on GitHub Pages. Like most hosts, GitHub may log technical data such as IP addresses when pages are requested; '
              'see the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">GitHub Privacy Statement</a>.</p>'
              '<p>Our pages load fonts from Google Fonts, so your browser sends a request, including your IP address, to Google when a page loads; '
              'see the <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google Privacy Policy</a>.</p>'
              '<h2>When you email us</h2>'
              '<p>If you email us, we receive your email address and whatever you choose to send, such as a resume or details about your practice. '
              'We use it to respond to you and to run the search you ask us to run.</p>'
              '<p>We do not share your information with a law firm or anyone else without your approval. Introductions are made only with your consent.</p>'
              '<h2>Your choices</h2>'
              f'<p>You can ask us what information we hold about you, or ask us to correct or delete it, by emailing <a href="mailto:{M}">{M}</a>.</p>'
              '<h2>Links to other sites</h2>'
              '<p>This site links to other websites, such as the NALSC and LinkedIn. Their own privacy policies apply when you visit them.</p>'
              '<h2>Changes</h2>'
              '<p>If this notice changes, we will update it on this page and change the date above.</p>'
              '</div>')
    )
    return "privacy/index.html", bs.page(title, desc, url, [("Home", "/"), ("Privacy", "/privacy/")], body, cta=False,
                                         extra_ld=[webpage_ld("WebPage", url, title, desc)])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--repo", required=True)
    a = ap.parse_args()
    for fn in (about, contact, privacy):
        path, h = fn(a.repo)
        full = os.path.join(a.repo, path); os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8").write(h)
        print("wrote", path)


if __name__ == "__main__":
    main()
