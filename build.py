"""Build the static DAVIAN website into _site/.

    python build.py                          # for https://davian.kaist.ac.kr
    python build.py --base /davian-web-v2    # for https://<org>.github.io/davian-web-v2
    python build.py --relative               # open _site/index.html directly, no server
"""
import argparse
import posixpath
import re
import shutil
import sys
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, Undefined

import site_utils as u

ROOT = Path(__file__).parent
OUT = ROOT / "_site"

# Defaults for fields that may be left out of the YAML files.
FIELDS = {
    "publications": dict(
        uid=None, title=None, authors=None, year=None, url="", venue="", venue_fullname="",
        details="", details2="", acceptance_rate=0.0, image=None, project_url="", arxiv_url="",
        code_url="", video_url="", award="", abstract="", summary="", research_theme="",
        citation_count=0, citations_updated="", citation_count_gs=None, citation_count_gs_updated=""),
    "people": dict(
        name=None, degree=None, semester_of_entry="", semester_of_graduation="", interests="",
        email="", phone_number="", personal_url="", linkedin_url="", github_url="", note="", image=None),
    "news": dict(title=None, date=None, content="", image=None),
    "gallery": dict(title=None, date=None, image=None),
}
REQUIRED = {
    "publications": ["uid", "title", "authors", "year"],
    "people": ["name", "degree"],
    "news": ["title", "date"],
    "gallery": ["title", "date", "image"],
}
IMAGE_DIR = {"publications": "publications", "people": "profiles", "news": "articles", "gallery": "gallery"}
DEGREES = {"Professor", "PostDoc", "PhD", "MS", "Staff", "Alumni"}


class Item:
    def __init__(self, values):
        self.__dict__.update(values)


def load(kind, errors):
    """Read data/<kind>.yaml, check it, and return items in the order they were added."""
    rows = yaml.safe_load((ROOT / "data" / f"{kind}.yaml").read_text(encoding="utf-8")) or []
    next_id = max((r.get("id", 0) for r in rows), default=0) + 1
    items, seen = [], set()
    for row in reversed(rows):                      # files are newest first
        label = f"{kind}.yaml: {row.get('uid') or row.get('name') or row.get('title')}"
        unknown = set(row) - set(FIELDS[kind]) - {"id"}
        if unknown:
            errors.append(f"{label}: unknown field {', '.join(sorted(unknown))}")
        for field in REQUIRED[kind]:
            if row.get(field) in (None, ""):
                errors.append(f"{label}: '{field}' is missing")
        values = {**FIELDS[kind], **{k: v for k, v in row.items() if v is not None}}
        for key in ("date", "semester_of_entry", "semester_of_graduation"):
            if key in values:
                values[key] = str(values[key])
        if "id" not in row:
            values["id"], next_id = next_id, next_id + 1
        if values["id"] in seen:
            errors.append(f"{label}: id {values['id']} is used twice")
        seen.add(values["id"])
        image = ROOT / "static/image_db" / IMAGE_DIR[kind] / (values["image"] or "")
        if values["image"] and not (image.is_file() and image.stat().st_size):
            errors.append(f"{label}: image missing or empty: static/image_db/{IMAGE_DIR[kind]}/{values['image']}")
        if kind == "publications" and not re.fullmatch(r"[A-Z]\d+", str(values["uid"])):
            errors.append(f"{label}: uid must look like C216 or J37")
        if kind == "people":
            if values["degree"] not in DEGREES:
                errors.append(f"{label}: degree must be one of {', '.join(sorted(DEGREES))}")
            for key in ("semester_of_entry", "semester_of_graduation"):
                if values[key] and not re.fullmatch(r"\d{4}-[12]", values[key]):
                    errors.append(f"{label}: {key} must look like 2026-2")
        if kind in ("news", "gallery") and not re.fullmatch(r"\d{4}-\d\d-\d\d", values["date"]):
            errors.append(f"{label}: date must look like 2026-09-07")
        values["pid"], values["img_filename"] = values.pop("id"), values.pop("image")
        items.append(Item(values))
    items.sort(key=lambda x: x.pid)
    if kind == "publications":
        uids = [p.uid for p in items]
        errors += [f"publications.yaml: uid {x} is used twice" for x in sorted({x for x in uids if uids.count(x) > 1})]
    return items


def render_pages(pubs, people, news, gallery):
    """Yield (path, html) for every page. Mirrors the routes of the old Flask app."""
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=True, undefined=Undefined)

    def page(template, **ctx):
        return env.get_template(template).render(enumerate=enumerate, **ctx)

    news = sorted(news, key=lambda a: a.date, reverse=True)
    gallery = sorted(gallery, key=lambda g: g.date, reverse=True)
    stats, topics = u.build_publication_stats(pubs), u.build_research_topics(pubs)

    yield "index.html", page("index.html", recent_news=news[:5], pub_stats=stats, topics=topics)
    yield "404.html", page("404.html")
    yield "research/index.html", page("research/index.html", topics=topics)
    yield "joinus/index.html", page("joinus/index.html")
    yield "news/index.html", page("news/list.html", art_items=news, contents=[a.content for a in news])
    yield "gallery/index.html", page("gallery/list.html", gal_items=gallery)

    by_year, years = u.build_publication_dict(pubs)
    yield "publication/index.html", page(
        "publication/list.html", pubdict_by_year=by_year, year_list=years,
        venues=sorted({p.venue for p in pubs if p.venue}), pub_stats=stats,
        venue_category=u.venue_category, theme_tags=u.theme_tags, topics_for_filter=u.topics_for_filter,
        topic_options=u.publication_topic_options(pubs), clean_authors=u.clean_authors)

    by_degree = {d: [p for p in people if p.degree == d] for d in DEGREES}
    ctx = {}
    for key in ("PostDoc", "PhD", "MS"):
        ctx[f"prfdict_{key.lower()}"], ctx[f"semlist_{key.lower()}"] = u.build_profile_dict(by_degree[key])
    yield "people/index.html", page(
        "people/index.html", prof_item=by_degree["Professor"][0],
        staff_items=sorted(by_degree["Staff"], key=lambda x: x.name),
        alumni_sections=u.build_alumni_dict(by_degree["Alumni"]),
        alumni_stats=u.build_alumni_stats(by_degree["Alumni"]), **ctx)

    for t in u.RESEARCH_THEMES:
        theme = u.get_research_theme(pubs, t["slug"])
        if theme:
            yield f"research/{t['slug']}/index.html", page(
                "research/theme.html", theme=theme, venue_category=u.venue_category)
    yield "sitemap.xml", page("sitemap.xml")


# Root-relative links ("/img/x.png") in HTML attributes and CSS url(...).
LINK = re.compile(r"""((?:\b(?:href|src|poster|content)=|url\()\s*["']?)/(?!/)([^"'\s)>]*)""")


def rewrite(text, page, base, relative):
    """Point root-relative links at the base path, or make them relative to the page."""
    if not base and not relative:
        return text

    def sub(m):
        head, target = m.groups()
        if not relative:
            return f"{head}{base}/{target}"
        path, frag = re.match(r"([^?#]*)(.*)", target, re.S).groups()
        if not posixpath.splitext(path)[1]:
            path = posixpath.join(path, "index.html")
        return head + posixpath.relpath(path, posixpath.dirname(page) or ".") + frag

    return LINK.sub(sub, text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", default="", help="path prefix, e.g. /davian-web-v2")
    ap.add_argument("--relative", action="store_true", help="relative links, for opening files directly")
    args = ap.parse_args()
    base = args.base.rstrip("/")

    errors = []
    data = [load(kind, errors) for kind in ("publications", "people", "news", "gallery")]
    if errors:
        sys.exit("Fix these entries first:\n  " + "\n  ".join(errors))

    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / "static", OUT)
    for path, html in render_pages(*data):
        dest = OUT / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html if path == "sitemap.xml" else rewrite(html, path, base, args.relative), encoding="utf-8")
    for css in OUT.rglob("*.css"):
        css.write_text(rewrite(css.read_text(encoding="utf-8"), css.relative_to(OUT).as_posix(), base, args.relative),
                       encoding="utf-8")
    print(f"Built {len(list(OUT.rglob('*.html')))} pages in {OUT}")


if __name__ == "__main__":
    main()
