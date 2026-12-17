#!/usr/bin/env python3
"""Notify IndexNow (Bing, Yandex, and other participating engines) about changed URLs.

NOT wired into any build. Dry run by default: it prints the payload and sends nothing
unless --send is given.

Usage:
  python3 indexnow_ping.py --urls https://lionpointpartners.com/about/ https://lionpointpartners.com/contact/
  python3 indexnow_ping.py --git-range HEAD~1..HEAD          # URLs for .html files changed in that range
  python3 indexnow_ping.py --git-range origin/main..HEAD --send

The key file <KEY>.txt must be live at the site root before the first --send.
Bing Webmaster Tools: site verification is still pending (no msvalidate.01 tag issued yet);
IndexNow itself does not need it, but submissions show up in Bing Webmaster Tools only after
the site is verified there.
"""
import argparse, json, subprocess, sys, urllib.request

HOST = "lionpointpartners.com"
DOMAIN = "https://" + HOST
KEY = "df4a38043bb38b160aa06d15e2783a76"
KEY_LOCATION = f"{DOMAIN}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
MAX_URLS = 10000  # IndexNow per-request limit


def path_to_url(path):
    """Map a repo file path to its public URL (None for non-page files)."""
    path = path.strip()
    if not path.endswith(".html"):
        return None
    if path == "index.html":
        return DOMAIN + "/"
    if path.endswith("/index.html"):
        return f"{DOMAIN}/{path[:-len('index.html')]}"
    return f"{DOMAIN}/{path}"


def urls_from_git(rng, repo="."):
    out = subprocess.run(["git", "-C", repo, "diff", "--name-only", "--diff-filter=AMR", rng],
                         check=True, capture_output=True, text=True).stdout
    return sorted({u for u in map(path_to_url, out.splitlines()) if u})


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--urls", nargs="+", help="absolute URLs on " + HOST)
    g.add_argument("--git-range", help="e.g. HEAD~1..HEAD")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--send", action="store_true", help="actually POST (default: dry run)")
    a = ap.parse_args()
    urls = a.urls if a.urls else urls_from_git(a.git_range, a.repo)
    bad = [u for u in urls if not u.startswith(DOMAIN + "/")]
    if bad:
        sys.exit(f"refusing URLs outside {DOMAIN}: {bad[:3]}")
    if not urls:
        print("no changed pages"); return
    payload = {"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION, "urlList": urls[:MAX_URLS]}
    if not a.send:
        print(json.dumps(payload, indent=2)); print(f"dry run: {len(payload['urlList'])} URLs, nothing sent"); return
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode("utf-8"), method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow response:", r.status)  # 200/202 = accepted


if __name__ == "__main__":
    main()
