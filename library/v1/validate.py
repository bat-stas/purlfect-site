#!/usr/bin/env python3
"""Validate the Library feed: schema, duplicates, fixed value lists, and (with --http) that every URL answers 200 to a browser-like request."""
import json, re, sys, collections, urllib.request
TYPES={"blanket","hat","scarf","shawl","toy","bag","home","garment","accessory","baby"}
LEVELS={"beginner","easy","intermediate","advanced"}
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1"
def main(path, http=False):
    feed=json.load(open(path)); errors=[]
    assert feed.get("schemaVersion")==1, "schemaVersion must be 1"
    ids=set(); urls=set(); src=collections.Counter()
    for e in feed["entries"]:
        req=["id","kind","title","author","source","craft","type","level","tags","added"]+(["url"] if e.get("kind")=="web" else ["pattern","free","tested"])
        for f in req:
            if f not in e: errors.append(f"{e.get('id')}: missing {f}")
        if e["id"] in ids: errors.append(f"{e['id']}: duplicate id")
        ids.add(e["id"])
        if e.get("url"):
            if e["url"] in urls: errors.append(f"{e['id']}: duplicate url")
            urls.add(e["url"])
            if not e["url"].startswith("https://"): errors.append(f"{e['id']}: url not https")
        if e["craft"] not in {"crochet","knit"}: errors.append(f"{e['id']}: craft")
        if e["type"] not in TYPES: errors.append(f"{e['id']}: type {e['type']}")
        if e["level"] not in LEVELS: errors.append(f"{e['id']}: level {e['level']}")
        if not (0<=len(e["tags"])<=4) or any(t!=t.lower() or " " in t for t in e["tags"]): errors.append(f"{e['id']}: tags")
        if re.match(r"^free\b", e["title"], re.I): errors.append(f"{e['id']}: title prefix")
        if e.get("image","https://").startswith("http://"): errors.append(f"{e['id']}: image not https")
        src[e["source"]]+=1
    n=len(feed["entries"])
    web=[e for e in feed["entries"] if e["kind"]=="web"]; srcw=collections.Counter(e["source"] for e in web)
    if web and max(srcw.values())/len(web)>0.2: errors.append(f"source share over 20%: {srcw.most_common(1)}")
    if http:
        for e in feed["entries"]:
            if not e.get("url"): continue
            try:
                r=urllib.request.urlopen(urllib.request.Request(e["url"],headers={"User-Agent":UA}),timeout=20)
                if r.status!=200: errors.append(f"{e['id']}: HTTP {r.status}")
            except Exception as ex: errors.append(f"{e['id']}: {ex}")
    print(f"{n} entries, {len(src)} sources, {len(errors)} errors"); [print(" -",x) for x in errors]
    sys.exit(1 if errors else 0)
if __name__=="__main__":
    main(sys.argv[1], http="--http" in sys.argv)
