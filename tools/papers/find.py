#!/usr/bin/env python3
"""Look for new papers by our faculty; write one _data/papers/*.yml for each.

  python3 tools/papers/find.py               find papers, write files
  python3 tools/papers/find.py --body FILES  print a pull request description

Source: OpenAlex, by the `openalex:` author id in _data/people/*.yml.
Only published versions count (no preprints, datasets, or replication kits).
Everything ever proposed goes in _data/seen.yml, so a paper whose file is
deleted in review does not come back. No packages needed. OPENALEX_KEY (free,
openalex.org/settings/api) is optional by hand, wanted in the cron job.
"""
import glob, html, json, os, re, sys, time, unicodedata
import urllib.error, urllib.parse, urllib.request

SINCE = "2026-01-01"
KINDS = {"article", "conference-paper", "book-chapter"}
SEEN = "_data/seen.yml"
# phrase in the proceedings' name -> what people call it; first match wins
VENUES = [
    ("Future of Software Engineering", "ICSE FoSE"),
    ("AI Foundation Models", "FORGE"),
    ("Program Comprehension", "ICPC"),
    ("Mining Software Repositories", "MSR"),
    ("Automation of Software Test", "AST"),
    ("Foundations of Software Engineering", "FSE"),
    ("Software Maintenance and Evolution", "ICSME"),
    ("Automated Software Engineering Conf", "ASE"),
    ("CHI Conference", "CHI"),
    ("Designing Interactive Systems", "DIS"),
    ("Innovation and Technology in Computer Science Education", "ITiCSE"),
    ("Technical Symposium on Computer Science Education", "SIGCSE"),
    ("Virtual Global Computing Education", "SIGCSE Virtual"),
    ("Koli Calling", "Koli Calling"),
    ("ASEE Annual", "ASEE"),
    ("Conference on Software Engineering", "ICSE"),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "paper-check/1.0"})
    for wait in (5, 20, None):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except (urllib.error.URLError, TimeoutError) as e:
            if wait is None or getattr(e, "code", 500) in (400, 401, 403, 404):
                raise SystemExit(f"failed: {url.split('api_key')[0]} {e}")
            time.sleep(wait)


def field(text, key):
    m = re.search(rf"^{key}: *(.*)$", text, re.M)
    return m[1].strip().strip('"') if m else ""


def listed(text, key):
    return [x.strip() for x in field(text, key).strip("[]").split(",") if x.strip()]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def plain(s):
    """Text from outside: no markup, one line, nothing YAML or Liquid minds."""
    s = re.sub(r"<[^>]*>", "", html.unescape(s or ""))
    return " ".join(re.sub(r"[{}<>\\]", "", s).replace('"', "'").split())


def words(s):
    s = unicodedata.normalize("NFD", s.lower().replace("'", "").replace("’", ""))
    return re.findall(r"[a-z0-9]+", "".join(c for c in s if not unicodedata.combining(c)))


def overlap(a, b):
    """Share of the shorter title's longer words found in the other: 0..1."""
    a, b = ({w for w in words(t) if len(w) > 3} for t in (a, b))
    return len(a & b) / (min(len(a), len(b)) or 1)


def doi(url):
    m = re.search(r"doi\.org/(10\..+)$", url or "", re.I)
    return m[1].lower() if m else ""


def venue(work):
    loc = work["primary_location"]
    src = loc.get("source") or {}
    name = plain(loc.get("raw_source_name") or src.get("display_name"))
    year = work["publication_year"]
    m = re.match(r"10\.4230/lipics\.([a-z]+)\.", doi(work["doi"]))
    if m:  # Dagstuhl's archive; the conference is only in the DOI
        return f"{m[1].upper()} {year}"
    if not name or name.startswith("Lecture Notes"):
        # OpenAlex only knows the series; Crossref knows the book
        got = get("https://api.crossref.org/works/" + urllib.parse.quote(doi(work["doi"])))
        books = [plain(t) for t in got["message"].get("container-title", [])]
        name = next((b for b in books if not b.startswith("Lecture Notes")), name)
    if src.get("type") != "journal":
        for phrase, short in VENUES:
            if phrase.lower() in name.lower():
                return f"{short} {year}"
        m = re.search(r"\(([A-Z][\w/-]+)(?: 20\d\d)?\)", name)
        if m:
            return f"{m[1]} {year}"
    return f"{name}, {year}" if name else ""


def find():
    faculty = {}  # openalex id -> slug
    for f in glob.glob("_data/people/*.yml"):
        for i in listed(read(f), "openalex"):
            faculty[i] = os.path.basename(f)[:-4]
    if not faculty:
        raise SystemExit("no openalex ids in _data/people")
    have = [read(f) for f in glob.glob("_data/papers/*.yml")]
    seen = set(re.findall(r"^- (\S+)", read(SEEN), re.M)) if os.path.exists(SEEN) else set()
    known = seen | {doi(field(t, "url")) for t in have}
    titles = {"".join(words(field(t, "title"))) for t in have}
    ours = [(set(listed(t, "people")), field(t, "title")) for t in have]

    works, key = {}, os.environ.get("OPENALEX_KEY", "")
    for i in sorted(faculty):
        cursor = "*"
        while cursor:
            q = {"filter": f"author.id:{i},from_publication_date:{SINCE}",
                 "select": "title,type,doi,publication_year,primary_location,authorships",
                 "per-page": 100, "cursor": cursor}
            if key:
                q["api_key"] = key
            page = get("https://api.openalex.org/works?" + urllib.parse.urlencode(q))
            for w in page["results"]:
                if w["doi"]:
                    works[doi(w["doi"])] = w
            cursor = page["meta"].get("next_cursor") if page["results"] else None

    new = 0
    for d, w in sorted(works.items()):
        title = plain(w["title"]).rstrip(".")
        flat = "".join(words(title))
        if (d in known or w["type"] not in KINDS or not flat or flat in titles
                or (w["primary_location"] or {}).get("version") != "publishedVersion"):
            continue
        ids = [a["author"]["id"].split("/")[-1] for a in w["authorships"] if a["author"].get("id")]
        people = list(dict.fromkeys(faculty[i] for i in ids if i in faculty))
        # same people, (nearly) same words: a paper we have, retitled a little
        if not people or any(set(people) & p and overlap(title, t) >= 0.9 for p, t in ours):
            continue
        name = f"{w['publication_year']}-{people[0].split('-')[-1]}-{'-'.join(words(title)[:5])}"
        path, n = f"_data/papers/{name}.yml", 2
        while os.path.exists(path):
            path, n = f"_data/papers/{name}-{n}.yml", n + 1
        v = venue(w)
        with open(path, "w", encoding="utf-8") as f:
            f.write(f'title: "{title}"\npeople: [{", ".join(people)}]\n'
                    + (f'venue: "{v}"\n' if v else "")
                    + f"year: {w['publication_year']}\nurl: https://doi.org/{d}\n")
        titles.add(flat)
        ours.append((set(people), title))
        seen.add(d)
        new += 1
        print(path)
    if new:
        with open(SEEN, "w", encoding="utf-8") as f:
            f.write("# Every paper tools/papers/find.py has proposed, kept or not. Written by\n"
                    "# the script. To have a rejected paper proposed again, delete its line.\n"
                    + "".join(f"- {d}\n" for d in sorted(seen)))
    print(f"{new} new", file=sys.stderr)


def body(files):
    files = [f for f in files if f.startswith("_data/papers/") and os.path.exists(f)]
    old = [(f, read(f)) for f in glob.glob("_data/papers/*.yml") if f not in files]
    who, alike = {}, []
    for f in sorted(files):
        t = read(f)
        for p in listed(t, "people"):
            who.setdefault(p, []).append(
                f"[{field(t, 'title')}]({field(t, 'url')}), {field(t, 'venue') or field(t, 'year')}")
        for g, o in old:
            if (set(listed(t, "people")) & set(listed(o, "people"))
                    and overlap(field(t, "title"), field(o, "title")) >= 0.6):
                alike.append(f"- `{f}`\n  looks like `{g}`")
    print(f"{len(files)} new paper(s), found on OpenAlex.\n\n"
          "- **Wrong or unwanted?** Delete its file in this branch. It will not be proposed again.\n"
          "- **Want it on the News & Publications page?** Add `favorite: true`.\n"
          "- **Award?** Add `award: \"...\"`.\n"
          "- Then merge. Closing without merging means the same papers come back next week.\n")
    if alike:
        print("### Possibly the same paper twice\n\n" + "\n".join(alike) + "\n")
    print("### Who this is about\n")
    for p in sorted(who):
        t = read(f"_data/people/{p}.yml")
        mail = field(t, "email")
        print(f"**{field(t, 'name')}** ({f'`{mail}`' if mail else 'no email'})\n")
        print("\n".join(f"- {x}" for x in who[p]) + "\n")
    print("### Note to paste into an email\n\n```\n"
          "We are about to list new papers of yours on ncsu.software (titles below).\n"
          "If one is not yours, or a detail is wrong, please reply this week.\n```")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--body"]:
        body(sys.argv[2:])
    else:
        find()
