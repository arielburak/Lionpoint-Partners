#!/usr/bin/env python3
"""Content-based <lastmod> for the sitemaps.

Why: the generators rebuild every page daily, so stamping the build date as lastmod
tells crawlers every URL changed every day, which makes the signal useless. This keeps a
small store (sitemap-lastmod.json at the repo root) of {path: [sha256, date]} and only
moves a page's lastmod when the HTML actually written for it changed.

Usage from a generator:
    lm = Lastmod(repo)
    date = lm.get("practices/index.html", html_text)
    lm.save()
"""
import os, json, hashlib, datetime

STORE = "sitemap-lastmod.json"


class Lastmod:
    def __init__(self, repo, today=None):
        self.path = os.path.join(repo, STORE)
        self.today = today or datetime.date.today().isoformat()
        self.data = {}
        self.touched = {}
        if os.path.exists(self.path):
            try:
                self.data = json.load(open(self.path, encoding="utf-8"))
            except Exception:
                self.data = {}

    def get(self, relpath, content):
        h = hashlib.sha256(content.encode("utf-8")).hexdigest()[:16]
        prev = self.data.get(relpath)
        if prev and prev[0] == h:
            self.touched[relpath] = prev
            return prev[1]
        self.data[relpath] = self.touched[relpath] = [h, self.today]
        return self.today

    def get_file(self, repo, relpath):
        """lastmod for a file already on disk (falls back to today if missing)."""
        full = os.path.join(repo, relpath)
        if not os.path.exists(full):
            return self.today
        return self.get(relpath, open(full, encoding="utf-8").read())

    def save(self):
        # re-read so two generators in one pipeline do not clobber each other's entries
        cur = {}
        if os.path.exists(self.path):
            try:
                cur = json.load(open(self.path, encoding="utf-8"))
            except Exception:
                cur = {}
        cur.update(self.touched)
        lines = [f"{json.dumps(k)}: {json.dumps(cur[k])}" for k in sorted(cur)]
        with open(self.path, "w", encoding="utf-8") as f:  # one entry per line: readable diffs
            f.write("{\n" + ",\n".join(lines) + "\n}\n")
