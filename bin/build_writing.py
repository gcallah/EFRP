#!/usr/bin/env python3
"""Build writing.html ("Other economic writing by the author") from data/writing.json.

Each entry in the JSON array has:
    section   one of the keys in SECTIONS below
    title     as published
    venue     journal, magazine or site
    date      "YYYY", "YYYY-MM" or "YYYY-MM-DD"
    url       link to the piece ("" if none could be found)
    coauthors e.g. "with Robert P. Murphy" ("" if none)

Run:  python3 bin/build_writing.py
"""
import html
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "writing.json"
OUT = ROOT / "writing.html"

# (key, heading, blurb), in page order
SECTIONS = [
    ("books", "Books", ""),
    ("scholarly", "Scholarly articles and chapters", "Journals, edited volumes and working papers."),
    ("reviews", "Scholarly book reviews", ""),
    ("mises", "Mises Institute", "Mises Daily, Mises Wire, <i>The Free Market</i> and other Mises Institute publications."),
    ("fee", "Foundation for Economic Education", "<i>The Freeman</i> and <i>Ideas on Liberty</i>."),
    ("magazines", "Magazines and other sites", "<i>Reason</i>, <i>The American Conservative</i>, <i>Modern Age</i>, <i>National Review</i> and elsewhere."),
]

MONTHS = "January February March April May June July August September October November December".split()

FONTS = ("https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@300;400;500"
         "&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400"
         "&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap")

NAV = [
    ("index.html#praise", "Praise"),
    ("index.html#book", "The book"),
    ("index.html#contents", "Contents"),
    ("https://gcallah.github.io/", "Author"),
    ("index.html#translations", "Translations"),
    ("index.html#reviews", "Reviews"),
    ("author.html", "In the author's words"),
    ("writing.html", "Other writing"),
]


def esc(s):
    return html.escape(s, quote=True)


def nice_date(d):
    parts = d.split("-")
    if len(parts) >= 2 and parts[1].isdigit():
        m = MONTHS[int(parts[1]) - 1]
        return f"{m} {int(parts[2])}, {parts[0]}" if len(parts) == 3 else f"{m} {parts[0]}"
    return parts[0]


def item_html(e):
    title = esc(e["title"])
    title = f'<a href="{esc(e["url"])}">{title}</a>' if e.get("url") else title
    meta = [f'<i>{esc(e["venue"])}</i>'] if e.get("venue") else []
    if e.get("coauthors"):
        meta.append(esc(e["coauthors"]))
    if e.get("date"):
        meta.append(nice_date(e["date"]))
    return f'        <li>{title}\n          <span class="meta">{" &middot; ".join(meta)}</span></li>'


def main():
    entries = json.loads(DATA.read_text())
    by_section = defaultdict(list)
    for e in entries:
        by_section[e["section"]].append(e)

    nav = "\n".join(
        f'    <a href="{href}"{" aria-current=\"page\"" if href == "writing.html" else ""}>{label}</a>'
        for href, label in NAV)
    toc, body = [], []
    for key, heading, blurb in SECTIONS:
        items = sorted(by_section.get(key, []), key=lambda e: e.get("date", ""), reverse=True)
        if not items:
            continue
        toc.append(f'<a href="#{key}">{heading}</a> ({len(items)})')
        body.append(f'''<section id="{key}"{' class="tinted"' if len(body) % 2 else ''}>
  <div class="wrap">
    <h2>{heading}</h2>
{f'    <p class="small">{blurb}</p>' if blurb else ''}
    <ul class="linklist prose">
{chr(10).join(item_html(e) for e in items)}
    </ul>
  </div>
</section>''')

    OUT.write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Other economic writing by Gene Callahan · Economics for Real People</title>
<meta name="description" content="Articles, essays and reviews on economics by Gene Callahan, author of Economics for Real People.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Economics for Real People">
<meta property="og:title" content="Other economic writing by Gene Callahan">
<meta property="og:description" content="Articles, essays and reviews on economics by Gene Callahan, author of Economics for Real People.">
<meta property="og:url" content="https://gcallah.github.io/EFRP/writing.html">
<meta property="og:image" content="https://gcallah.github.io/EFRP/graphics/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Economics for Real People by Gene Callahan: the cover, in ochre, cream and orange bands with three running figures">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="graphics/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<!-- Generated by bin/build_writing.py from data/writing.json. Edit the data, not this file. -->

<nav class="topnav" aria-label="Site">
  <div class="wrap">
    <a class="brand" href="index.html">Economics for Real People</a>
{nav}
  </div>
</nav>

<main>
<section class="tinted">
  <div class="wrap"><div class="prose">
    <h2>Other economic writing by the author</h2>
    <p>Besides <i><a href="index.html">Economics for Real People</a></i>, Gene Callahan has written
    widely on economics and political economy: scholarly articles and reviews, and essays for
    general readers. More of his work is listed on his <a href="https://gcallah.github.io/">home page</a>
    and his <a href="https://scholar.google.com/citations?user=P2dyTvoAAAAJ">Google Scholar profile</a>.</p>
    <p class="small">{" &middot; ".join(toc)}</p>
  </div></div>
</section>

{chr(10).join(body)}
</main>

<footer class="site-footer">
  <div class="wrap">
    <img src="graphics/runners-light.png" alt="">
    <p><i>Economics for Real People</i> &copy; Gene Callahan. Published by the
    <a href="https://mises.org/">Ludwig von Mises Institute</a>.</p>
  </div>
</footer>

</body>
</html>
''')
    print(f"wrote {OUT.name}: {len(entries)} entries")


if __name__ == "__main__":
    main()
