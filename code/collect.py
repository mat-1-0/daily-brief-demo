#!/usr/bin/env python3
"""Daily digest collector for Mat: AI, tech, markets and science.

Reads the newsletters and news feeds in sources.json, keeps what was published in the
last --hours (default 30), splits newsletter issues into their individual stories, and
groups stories that point at the same link or share a headline across sources. A story
that several newsletters picked independently is the strongest signal of importance.

Writes runs/YYYY-MM-DD/candidates.json and candidates.md, which the writing step
(a Claude session) turns into the issue in issues/YYYY-MM-DD.md.
Standard library only. Usage: python3 collect.py [--hours 30] [--today YYYY-MM-DD]
"""
import argparse, concurrent.futures as cf, datetime as dt, email.utils, html, json, re
import urllib.parse, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "Mozilla/5.0 (personal daily digest reader)"}
NS = {"atom": "http://www.w3.org/2005/Atom", "content": "http://purl.org/rss/1.0/modules/content/",
      "dc": "http://purl.org/dc/elements/1.1/"}

# Links that are never stories: social, sharing, sponsors' trackers, the newsletters' own furniture.
SKIP_HOST = re.compile(r"(twitter|x|facebook|linkedin|instagram|youtube|youtu|tiktok|threads|bsky|reddit"
                       r"|substack|beehiiv|mailchimp|list-manage|gumroad|patreon|apple|spotify|google)\.(com|app|be)$"
                       r"|^(t\.co|bit\.ly|buff\.ly|dub\.sh|lnkd\.in)$")
SKIP_TEXT = re.compile(r"sponsor|advertis|subscribe|sign up|unsubscribe|read online|view in browser|share|"
                       r"refer|partner with|job board|trending .*tools|everything else|highlights|roundtable|"
                       r"feedback|podcast|apply here|learn more|click here|^here$|^link$|^\W*$", re.I)
# The newsletters' own sites, community pages and form tools: never a story in another issue.
SELF_HOST = re.compile(r"(^|\.)(therundown\.ai|tldr\.tech|bensbites\.com|typeform\.com|tally\.so|"
                       r"lastweekin\.ai|jack-clark\.net|morningbrew\.com|exponentialview\.co)$")
STOP = set("""a an the and or of to in on for with by at from as is are was were be been it its this that
these those new how why what who when your you we our their his her they them not no yes over into
about after before more most than up down out just now says said will can could may might should
first one two three year years day week today vs via amid per off all any some""".split())


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def text(s):
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s or "", flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def norm_url(u):
    try:
        p = urllib.parse.urlparse(html.unescape(u).strip())
    except ValueError:
        return None
    if p.scheme not in ("http", "https") or not p.hostname:
        return None
    host = p.hostname.lower().removeprefix("www.").removeprefix("m.")
    path = re.sub(r"/+$", "", p.path) or "/"
    if path in ("/", "") and not p.query:
        return None  # a home page is not a story
    return host + path


def parse_date(t):
    if not t:
        return None
    t = t.strip()
    try:
        d = email.utils.parsedate_to_datetime(t)
    except (TypeError, ValueError):
        try:
            d = dt.datetime.fromisoformat(t.replace("Z", "+00:00"))
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def feed_items(xml_bytes):
    root = ET.fromstring(xml_bytes)
    out = []
    for it in root.iter("item"):
        g = lambda tag: (it.findtext(tag, default="", namespaces=NS) or "")
        out.append({"title": text(g("title")), "link": g("link").strip(),
                    "date": parse_date(g("pubDate") or g("dc:date") or g("atom:published")),
                    "summary": g("description"), "content": g("content:encoded")})
    for it in root.iter("{http://www.w3.org/2005/Atom}entry"):
        g = lambda tag: (it.findtext(tag, default="", namespaces=NS) or "")
        link = ""
        for l in it.findall("atom:link", NS):
            if l.get("rel", "alternate") == "alternate":
                link = l.get("href", ""); break
        out.append({"title": text(g("atom:title")), "link": link,
                    "date": parse_date(g("atom:published") or g("atom:updated")),
                    "summary": g("atom:summary"), "content": g("atom:content")})
    return out


LINK = re.compile(r"<a\b[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", re.S | re.I)


def stories_in(html_body, own_host):
    """Outbound links in an issue, each with its anchor text and the text around it."""
    found, seen = [], set()
    own_base = ".".join(own_host.split(".")[-2:])
    for m in LINK.finditer(html_body or ""):
        url, anchor = m.group(1), text(m.group(2))
        key = norm_url(url)
        if not key or key in seen:
            continue
        host = key.split("/")[0]
        if (host == own_host or host.endswith("." + own_base) or host == own_base or SELF_HOST.search(host)
                or SKIP_HOST.search(host) or SKIP_TEXT.search(anchor) or len(anchor) < 12):
            continue
        seen.add(key)
        after = text(html_body[m.end():m.end() + 1500])[:350]
        found.append({"key": key, "url": html.unescape(url).split("?utm")[0], "headline": anchor[:200], "blurb": after})
    return found


def tldr_page(url):
    """TLDR's feed carries only the issue title; the stories are on the issue page."""
    page = fetch(url).decode("utf-8", "replace")
    out = []
    for art in re.findall(r"<article.*?</article>", page, re.S):
        m = LINK.search(art)
        if not m:
            continue
        head = text(m.group(2))
        if "(Sponsor)" in head or "TLDR" in head:
            continue
        key = norm_url(m.group(1))
        if key:
            body = re.search(r'newsletter-html">(.*?)</div>', art, re.S)
            out.append({"key": key, "url": html.unescape(m.group(1)).split("?utm")[0],
                        "headline": re.sub(r"\s*\(\d+ minute read\)", "", head),
                        "blurb": text(body.group(1) if body else "")[:350]})
    return out


def collect_source(src, since):
    try:
        items = feed_items(fetch(src["url"]))
    except Exception as e:  # one bad feed never stops the run
        return src, [], f"{type(e).__name__}: {e}"[:120]
    own = (urllib.parse.urlparse(items[0]["link"]).hostname or "").removeprefix("www.") if items else ""
    stories = []
    for it in items:
        if not it["date"] or it["date"] < since:
            continue
        mode = src.get("mode", "post")
        if mode == "tldr":
            try:
                found = tldr_page(it["link"])
            except Exception:
                found = []
        elif mode == "issue":
            found = stories_in(it["content"] or it["summary"], own)
        else:
            found = []
        if mode == "post" or not found:
            # The item itself is the story: a blog post, an essay, a news headline.
            key = norm_url(it["link"]) or it["link"]
            body = text(it["content"] or it["summary"])
            outbound = [s["key"] for s in stories_in(it["content"] or it["summary"], own)][:15]
            stories.append({"key": key, "url": it["link"], "headline": it["title"], "blurb": body[:500],
                            "also_links": outbound})
        else:
            for f in found:
                f["issue"] = it["title"]
            stories.extend(found)
    for s in stories:
        s.update(source=src["name"], area=src["area"])
    return src, stories, None


def words(s):
    return {w for w in re.findall(r"[a-z0-9][a-z0-9.\-]+", s.lower()) if w not in STOP and len(w) > 2}


def cluster(stories):
    """Group stories by shared link first, then by headline overlap."""
    groups = []
    by_key = {}
    for s in stories:
        keys = {s["key"], *s.get("also_links", [])}
        hit = next((by_key[k] for k in keys if k in by_key), None)
        if hit is None:
            ws = words(s["headline"])
            for g in groups:
                inter = len(ws & g["words"])
                if inter >= 3 and inter / max(1, min(len(ws), len(g["words"]))) >= 0.5:
                    hit = g; break
        if hit is None:
            hit = {"stories": [], "words": set(), "keys": set()}
            groups.append(hit)
        hit["stories"].append(s)
        hit["words"] |= words(s["headline"])
        hit["keys"].add(s["key"])
        by_key.setdefault(s["key"], hit)
    out = []
    for g in groups:
        sources = sorted({s["source"] for s in g["stories"]})
        areas = sorted({s["area"] for s in g["stories"]})
        lead = max(g["stories"], key=lambda s: len(s["blurb"]))
        out.append({"headline": lead["headline"], "url": lead["url"], "sources": sources, "areas": areas,
                    "mentions": len(sources),
                    "items": [{k: s.get(k) for k in ("source", "headline", "url", "blurb")} for s in g["stories"]]})
    out.sort(key=lambda c: (-c["mentions"], c["areas"], c["headline"]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=30)
    ap.add_argument("--today", default=dt.date.today().isoformat())
    a = ap.parse_args()
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=a.hours)
    sources = [s for s in json.loads((HERE / "sources.json").read_text(encoding="utf-8")) if s.get("on", True)]
    stories, health = [], []
    with cf.ThreadPoolExecutor(12) as ex:
        for src, found, err in ex.map(lambda s: collect_source(s, since), sources):
            health.append({"source": src["name"], "area": src["area"], "stories": len(found), "error": err})
            stories.extend(found)
    clusters = cluster(stories)
    run = HERE / "runs" / a.today
    run.mkdir(parents=True, exist_ok=True)
    (run / "candidates.json").write_text(json.dumps({"since": since.isoformat(), "health": health,
                                                     "clusters": clusters}, indent=1, ensure_ascii=False), encoding="utf-8")
    lines = [f"# Candidates {a.today} (since {since:%Y-%m-%d %H:%M} UTC)", "",
             f"{len(stories)} stories from {sum(1 for h in health if h['stories'])} sources, {len(clusters)} groups.", ""]
    for area in ("ai", "agents", "tech", "markets", "science"):
        cs = [c for c in clusters if c["areas"][0] == area or area in c["areas"]]
        lines += [f"## {area}", ""]
        for c in cs[:40]:
            lines.append(f"- [{c['mentions']}x] **{c['headline']}** ({', '.join(c['sources'])}) {c['url']}")
            lines.append(f"  {c['items'][0]['blurb'][:260]}")
        lines.append("")
    lines += ["## Source health", ""] + [f"- {h['source']}: {h['stories']} stories" + (f" — ERROR {h['error']}" if h["error"] else "")
                                         for h in health]
    (run / "candidates.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(stories)} stories, {len(clusters)} groups, repeated: {sum(1 for c in clusters if c['mentions'] > 1)}")
    print(f"wrote {run}/candidates.md")


if __name__ == "__main__":
    main()
