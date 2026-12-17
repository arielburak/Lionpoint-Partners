#!/usr/bin/env python3
"""Which practice-in-city combo pages stay in Google's index.

seo-keep.json lists the combos to keep (partner and associate). Every other combo
page is still built and linked for visitors, but carries noindex and is left out of
the sitemap, so Google's attention goes to the hubs and the combos that earn search
demand. The list is reviewed monthly by the weekly SEO task.
"""
import json, os

_here = os.path.dirname(os.path.abspath(__file__))

def load(repo=None):
    p = os.path.join(repo or _here, "seo-keep.json")
    if not os.path.exists(p):
        return None  # no list: keep everything (old behaviour)
    d = json.load(open(p))
    return {"partner": set(d.get("partner", [])), "associate": set(d.get("associate", []))}

def kept(keep, kind, practice, city):
    return True if keep is None else f"{practice}/{city}" in keep[kind]
