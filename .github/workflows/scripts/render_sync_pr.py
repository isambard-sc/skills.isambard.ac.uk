#!/usr/bin/env python3
"""Write the body of a docs sync PR, pairing each docs change with the skill
lines that follow it.

The review of a sync PR is one question: do the skill changes say what the
docs changes say? The docs are the source of truth. So for each change the
body shows the docs hunk (from docs_changes.py --hunks) above the skill lines
it led to, with a link to those lines in the PR's Files changed tab.

The sync agent only says which docs hunk goes with which skill lines (its
final answer, a JSON object; see docs_sync.sh). Both diffs are drawn here from
trusted sources, so the agent can't misquote either side, and anything its
answer leaves out is listed under "Not covered", so nothing is hidden by a
bad answer. If the answer can't be read at all, every change ends up there.

Usage (in the sync worktree, after the agent's edits are committed):
  render_sync_pr.py --hunks HUNKS.json --agent-output OUT --base SHA
      --repo-url URL [--pr N] --from SHA --to SHA --checks FILE [--checks-failed]
      [--report REPORT.md] [--agent-link MD] [--routing FILE]
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys

DOCS_SITE = "https://docs.isambard.ac.uk"
DOCS_REPO = "https://github.com/isambard-sc/docs.isambard.ac.uk"
# GitHub caps a PR body at 65,536 characters.
BUDGET = 60_000
GITHUB_LIMIT = 65_000  # a little under the 65,536 GitHub allows
MAX_BLOCK_LINES = 60  # lines of one diff block shown before cutting it short


def fence_for(text):
    """A code fence longer than any backtick run in text, so a ``` line in
    the diff (indented one space by the diff) can't close it early."""
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    return "`" * max(3, longest + 1)


def clean(text, limit):
    """Agent-written text, made safe for one line of the public PR body: no
    HTML, no @-mentions (they would notify people), no line breaks."""
    text = " ".join(str(text or "").split())[:limit]
    return text.replace("<", "&lt;").replace(">", "&gt;").replace("@", "&#64;")


def skill_hunks(base):
    """The -U0 hunks of the skill changes since base: (path, start, end,
    lines), where start..end are new-file lines (a pure deletion covers the
    line before it and the one after)."""
    out = subprocess.run(
        ["git", "diff", "-U0", "--no-color", base, "HEAD", "--", "site", "README.md"],
        capture_output=True, text=True, check=True,
    ).stdout
    hunks, path = [], None
    for line in out.splitlines(keepends=True):
        if line.startswith("+++ "):
            path = line[6:].rstrip("\n") if line.startswith("+++ b/") else None
        elif line.startswith(("--- ", "diff ", "index ", "new file", "deleted file", "similarity", "rename ")):
            continue
        elif line.startswith("@@"):
            m = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", line)
            start, length = int(m.group(1)), int(m.group(2) or 1)
            end = start + length - 1 if length else start + 1
            hunks.append({"path": path, "start": start, "end": end, "lines": [], "next": start})
        elif hunks and line[:1] in "+-":
            h = hunks[-1]
            # Each line with its new-file number (None for a removed line), so
            # a section can show just the added lines it cites.
            num = None
            if line[0] == "+":
                num, h["next"] = h["next"], h["next"] + 1
            h["lines"].append((num, line if line.endswith("\n") else line + "\n"))
    return [h for h in hunks if h["path"]]


def changed_paths(base):
    """Every file changed since base, from -z output (never quoted), so a file
    the hunk parser missed (an odd name, a binary file, a mode change) can be
    listed rather than left out of the review."""
    out = subprocess.run(
        ["git", "diff", "--name-only", "-z", "--no-renames", base, "HEAD", "--", "site", "README.md"],
        capture_output=True, text=True, check=True,
    ).stdout
    return [p for p in out.split("\0") if p]


def read_answer(path):
    """The agent's JSON answer: the last {...} object in its output."""
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return None, "the agent's answer is missing"
    for start in [m.start() for m in re.finditer(r"\{", text)]:
        try:
            data, _ = json.JSONDecoder().raw_decode(text[start:])
        except ValueError:
            continue
        if isinstance(data, dict) and "changes" in data:
            return data, None
    return None, "the agent's answer has no JSON object with a \"changes\" list"


class Body:
    def __init__(self, args):
        self.args = args
        self.out = []
        self.budget = BUDGET
        self.cut = 0

    def line(self, text=""):
        self.out.append(text)
        self.budget -= len(text) + 1

    def diff_block(self, lines):
        lines = [l[1] if isinstance(l, tuple) else l for l in lines]
        shown = lines[:MAX_BLOCK_LINES]
        if sum(len(l) for l in shown) > self.budget - 5_000:
            self.cut += 1
            self.line("*Not shown, to keep this description under GitHub's size limit.*")
            return
        text = "".join(shown).rstrip("\n")
        fence = fence_for(text)
        self.line(f"{fence}diff")
        for l in text.split("\n"):
            self.line(l)
        self.line(fence)
        if len(lines) > len(shown):
            self.line(f"*{len(lines) - len(shown)} more lines not shown.*")

    def skill_link(self, path, start, end):
        h = hashlib.sha256(path.encode()).hexdigest()
        pr = self.args.pr or "PR"
        anchor = f"R{start}" if start == end else f"R{start}-R{end}"
        where = f"line {start}" if start == end else f"lines {start}–{end}"
        return f"[{show_path(path.split('/skills/', 1)[-1])} {where}]({self.args.repo_url}/pull/{pr}/files#diff-{h}{anchor})"


def show_path(path):
    """A file path for link text: in code if it's a plain name (docs_sync.sh
    allows no others), otherwise escaped so it can't add Markdown or HTML."""
    if re.fullmatch(r"[A-Za-z0-9._/-]+", path):
        return f"`{path}`"
    return re.sub(r"([\\`*_\[\]()<>@!#|~])", r"\\\1", clean(path, 200))


def page_link(h):
    """One link per docs page (or included file), without a section anchor."""
    links = [f"[{url[len(DOCS_SITE):].strip('/')}]({url})" for url in h["urls"]]
    prefix = "" if h["is_page"] else f"`{h['path'].rsplit('/', 1)[-1]}`, included in "
    return prefix + ", ".join(links)


def docs_by_page(b, hunks):
    """Docs hunks grouped by page: one link per page, then each hunk's diff,
    labelled with its section heading only when the heading changes."""
    pages = {}
    for h in hunks:
        pages.setdefault((h["path"], tuple(h["urls"])), []).append(h)
    for group in pages.values():
        b.line(f"**Docs** · {page_link(group[0])}")
        last = None
        for h in group:
            title = clean(h["section"][0], 120) if h.get("section") else None
            if title and title != last:
                b.line(f"*› {title}*")
            last = title
            b.diff_block(h["lines"])


def cell(text):
    """Text safe inside a Markdown table cell."""
    return text.replace("|", "\\|").replace("\n", " ")


def docs_cell(hunks):
    """Docs pages for a table cell: one link per page, its changed sections in
    brackets."""
    pages = {}
    for h in hunks:
        sec = clean(h["section"][0], 80) if h.get("section") else None
        names = pages.setdefault((h["path"], tuple(h["urls"])), (h, []))[1]
        if sec and sec not in names:
            names.append(sec)
    out = []
    for h, names in pages.values():
        out.append(page_link(h) + (f" ({'; '.join(names)})" if names else ""))
    return cell("<br>".join(out)) or "no docs change given"


def overlaps(hunk, start, end):
    return hunk["start"] <= end + 1 and start <= hunk["end"] + 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--hunks", required=True)
    ap.add_argument("--agent-output", required=True)
    ap.add_argument("--base", required=True, help="skills commit the sync branched from")
    ap.add_argument("--repo-url", required=True)
    ap.add_argument("--pr", default="", help="PR number, for links to its lines (default: a placeholder)")
    ap.add_argument("--from", dest="docs_from", required=True)
    ap.add_argument("--to", dest="docs_to", required=True)
    ap.add_argument("--checks", required=True, help="validator output")
    ap.add_argument("--checks-failed", action="store_true")
    ap.add_argument("--report", help="docs_changes.py report, for cited URLs with no docs page")
    ap.add_argument("--agent-link", default="")
    ap.add_argument("--routing", help="routing_inputs_changed.py output: why routing could change")
    args = ap.parse_args()

    docs = {h["id"]: h for h in json.load(open(args.hunks, encoding="utf-8"))}
    skill = skill_hunks(args.base)
    answer, problem = read_answer(args.agent_output)
    answer = answer or {"changes": [], "unpaired": [], "warnings": []}
    skill_paths = {h["path"] for h in skill}

    dropped = []

    def refs(items):
        """The agent's (path, start, end) references that point at changed lines."""
        good = []
        for r in items or []:
            try:
                path, (a, b) = str(r["file"]), (int(r["lines"][0]), int(r["lines"][-1]))
            except (KeyError, TypeError, ValueError, IndexError):
                dropped.append(1)
                continue
            a, b = min(a, b), max(a, b)
            if path in skill_paths and any(h["path"] == path and overlaps(h, a, b) for h in skill):
                good.append((path, a, b))
            else:
                dropped.append(1)
        return good

    def docs_ids(ids):
        good = [i for i in ids or [] if i in docs]
        dropped.extend([1] * (len(ids or []) - len(good)))
        return good

    used_docs, used_skill = set(), set()
    b = Body(args)
    b.line("**To review:** the docs are the source of truth. For each change, check that the "
           "skill lines say what the docs say: nothing missing, nothing extra. Skill links open "
           f"**Files changed**; the docs diffs are collapsed below. Docs [`{args.docs_from[:12]}`.."
           f"`{args.docs_to[:12]}`]({DOCS_REPO}/compare/{args.docs_from}...{args.docs_to}); "
           f"merging records `{args.docs_to[:12]}` as synced.")
    b.line()

    # Sections first, so references dropped while building them can be
    # reported in the alerts above them.
    head, b = b, Body(args)
    b.budget = head.budget - 2_000
    alerts = []

    def flush_alerts():
        if dropped:
            alerts.append(f"{len(dropped)} of the agent's references pointed at no changed "
                          "skill lines or no docs hunk and were left out; the changes they "
                          "meant are under Not covered.")
        if alerts:
            head.line("> [!WARNING]")
            for a in alerts:
                head.line(f"> - {a}")
            head.line()
        head.out += b.out

    unparsed = sorted(set(changed_paths(args.base)) - {h["path"] for h in skill})
    if unparsed:
        alerts.append(f"{len(unparsed)} changed file(s) have no text diff to show (binary, a "
                      "mode change or an unusual name): see Not covered.")
    if args.checks_failed:
        alerts.append("The skill validators failed: see Validation below.")
    routing = []
    if args.routing:
        with open(args.routing, encoding="utf-8") as f:
            routing = [clean(line, 200) for line in f if line.strip()]
    if routing:
        alerts.append("This sync could change which skill an agent picks ("
                      + "; ".join(routing[:10])
                      + "). Run the Skill routing workflow on this branch before merging.")
    if problem:
        alerts.append(f"Couldn't read the agent's pairing ({problem}), so every change is "
                      "under Not covered.")
    alerts += [clean(w, 300) for w in answer.get("warnings") or [] if str(w).strip()]

    rows, notes, diffs = [], [], []
    for change in answer.get("changes") or []:
        ids = docs_ids(change.get("docs"))
        srefs = refs(change.get("skill"))
        if not ids and not srefs:
            continue
        n = len(rows) + 1
        title = cell(clean(change.get("title"), 120) or "Change")
        used_docs.update(ids)
        for path, start, end in srefs:
            used_skill.update(k for k, h in enumerate(skill)
                              if h["path"] == path and overlaps(h, start, end))
        rows.append(f"| {n} | {title} | {docs_cell([docs[i] for i in ids])} | "
                    f"{', '.join(b.skill_link(*r) for r in srefs) or 'no change'} |")
        note = clean(change.get("note"), 400)
        if note:
            notes.append(f"- **{n}.** {note}")
        if ids:
            diffs.append((f"{n}. {title}", [docs[i] for i in ids]))
    if rows:
        b.line("| # | Change | Docs | Skill lines |")
        b.line("|--:|---|---|---|")
        for r in rows:
            b.line(r)
        b.line()
    for note in notes:
        b.line(note)
    if notes:
        b.line()

    unpaired = []
    for item in answer.get("unpaired") or []:
        for path, start, end in refs([item]):
            for k, h in enumerate(skill):
                if h["path"] == path and overlaps(h, start, end):
                    used_skill.add(k)
            unpaired.append(f"- {b.skill_link(path, start, end)}: {clean(item.get('why'), 300)}")
    if unpaired:
        b.line("### Not paired with a docs change")
        b.line()
        for u in unpaired:
            b.line(u)
        b.line()

    left_docs = [i for i in docs if i not in used_docs]
    left_skill = [h for k, h in enumerate(skill) if k not in used_skill]
    if left_docs or left_skill or unparsed:
        b.line("### Not covered")
        b.line()
        b.line("The agent's answer didn't account for these. Check them against the docs as well.")
        b.line()
        if left_docs:
            b.line(f"- **Docs:** {docs_cell([docs[i] for i in left_docs])} (diffs below)")
            diffs.append(("Not covered", [docs[i] for i in left_docs]))
        for h in left_skill:
            b.line(f"- **Skill:** {b.skill_link(h['path'], h['start'], h['end'])}")
        for path in unparsed:
            b.line(f"- **Skill:** {show_path(path)}: changed, but no text diff to show here. "
                   "Check it in **Files changed**.")
        b.line()

    if args.report:
        report = open(args.report, encoding="utf-8").read()
        m = re.search(r"^### Cited URLs with no docs page\n.*", report, re.M | re.S)
        if m:
            b.line(m.group(0).rstrip())
            b.line()

    if diffs:
        d = Body(args)
        d.budget = b.budget - 4_000  # what's left after the validation section
        d.line("<details><summary>Docs diffs</summary>")
        d.line()
        for heading, hunks in diffs:
            d.line(f"#### {heading}")
            d.line()
            docs_by_page(d, hunks)
            d.line()
        d.line("</details>")
        d.line()
        if d.cut:
            b.cut += d.cut
        b.out += d.out
        b.budget = d.budget

    checks = open(args.checks, encoding="utf-8").read().rstrip()
    b.line(f"<details{' open' if args.checks_failed else ''}><summary>Validation: "
           f"{'failed' if args.checks_failed else 'passed'}</summary>")
    b.line()
    b.line("```")
    b.line(checks.replace("```", "'''"))
    b.line("```")
    b.line()
    b.line("</details>")
    b.line()
    b.line("---")
    b.line("Opened by `.github/workflows/scripts/docs_sync.sh`.")
    if args.agent_link:
        b.line(f"🤖 Generated with {args.agent_link}")
    flush_alerts()
    text = "\n".join(head.out) + "\n"
    # The budget only steers diff blocks, so check the whole body against
    # GitHub's hard limit and, if needed, drop the collapsed docs diffs (the
    # compare link in the intro still shows them).
    if len(text) > GITHUB_LIMIT:
        text = re.sub(r"<details><summary>Docs diffs</summary>.*?</details>\n",
                      "*Docs diffs left out to fit GitHub's size limit: use the docs compare "
                      "link above.*\n", text, flags=re.S)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
