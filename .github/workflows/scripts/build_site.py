#!/usr/bin/env python3
"""Build site/index.html from README.md, so the site and the README can't
drift apart. They did: the site's install commands named a plugin that
doesn't exist while the README's worked.

README.md marks the parts the site shows with HTML comments, which GitHub
doesn't render:

    <!-- site:about -->   ... <!-- /site:about -->    the "What are skills?" text
    <!-- site:skills -->  ... <!-- /site:skills -->   the skills table
    <!-- site:install --> ... <!-- /site:install -->  the install instructions

The skills table becomes a grid of cards, sorted by name; the other
regions are rendered as Markdown. Everything else on the page (header, styles, footer) lives in
site_template.html next to this script.

Run from the repo root:

    pip install markdown
    python3 .github/workflows/scripts/build_site.py

static.yml runs this before deploying, and validate.yml runs it on every
pull request. site/index.html is gitignored: edit README.md or the
template, never the output.
"""

import html
import os
import re
import sys

import markdown

README = "README.md"
TEMPLATE = os.path.join(os.path.dirname(__file__), "site_template.html")
OUTPUT = "site/index.html"
REPO_BLOB = "https://github.com/isambard-sc/skills.isambard.ac.uk/blob/main/"
REGIONS = ("about", "skills", "install")

# | [Name](site/plugins/<plugin>/skills/<name>/SKILL.md) | Description | `URL` |
SKILL_ROW = re.compile(r"^\|\s*\[([^\]]+)\]\(site/([^)]+)\)\s*\|\s*(.+?)\s*\|")


def extract_region(readme, name):
    match = re.search(
        rf"<!-- site:{name} -->\n(.*?)<!-- /site:{name} -->", readme, re.DOTALL
    )
    if not match:
        sys.exit(f"FAIL README.md has no <!-- site:{name} --> ... <!-- /site:{name} --> region")
    return match.group(1)


def fix_links(rendered):
    """README links are relative to the repo root. On the site, links into
    site/ become site-relative and other repo files point at GitHub."""

    def rewrite(match):
        href = match.group(1)
        if re.match(r"^(https?:|mailto:|#|/)", href):
            return match.group(0)
        if href.startswith("site/"):
            return f'href="{href[len("site/"):]}"'
        return f'href="{REPO_BLOB}{href}"'

    return re.sub(r'href="([^"]*)"', rewrite, rendered)


def render_markdown(text):
    return fix_links(markdown.markdown(text, extensions=["extra"]))


def render_skill_cards(table):
    rows = []
    for line in table.splitlines():
        match = SKILL_ROW.match(line)
        if not match:
            continue
        rows.append(match.groups())
    if not rows:
        sys.exit("FAIL found no skill rows in README.md's site:skills region")

    cards = []
    for name, href, description in sorted(rows, key=lambda row: row[0].lower()):
        cards.append(
            '      <div class="skill-card">\n'
            f"        <h3>{html.escape(name)}</h3>\n"
            f"        <p>{html.escape(description)}</p>\n"
            f'        <a href="{html.escape(href)}">View skill file &rarr;</a>\n'
            "      </div>"
        )
    return "\n".join(cards)


def main():
    with open(README, encoding="utf-8") as f:
        readme = f.read()
    with open(TEMPLATE, encoding="utf-8") as f:
        page = f.read()

    regions = {name: extract_region(readme, name) for name in REGIONS}
    content = {
        "about": render_markdown(regions["about"]),
        "skills": render_skill_cards(regions["skills"]),
        "install": render_markdown(regions["install"]),
    }
    for name, value in content.items():
        placeholder = "{{ " + name + " }}"
        if placeholder not in page:
            sys.exit(f"FAIL {TEMPLATE} has no {placeholder} placeholder")
        page = page.replace(placeholder, value)

    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"OK — wrote {OUTPUT} from {README}")


if __name__ == "__main__":
    main()
