#!/usr/bin/env python3
"""Regenerate the topic tables in every SKILL.md, REGISTRY.md and the BACKEND_GUILD.md adoption matrix from
tools/catalogue.json (one entry per topic).
Usage:
    python3 tools/build-indexes.py             # rewrite files in place
    python3 tools/build-indexes.py --check     # exit 1 if files would change (CI)
"""
import os, re, sys, glob, json, argparse, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)
BLOCK_SCALAR = re.compile(r"^([>|])([+-]?)([1-9]?)([+-]?)$")   # >, >-, >+, |, |-, |+, >2-, …
def _unquote(v):
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
        return v[1:-1]
    return v
def parse_fm(text):
    """Small YAML-subset parser for skill frontmatter (no PyYAML dependency, so output is identical everywhere).

    Supports: `key: value`, quoted values, `[a, b]` flow lists, `- item` block lists, true/false,
    block scalars with chomping/indent indicators (`>`, `>-`, `|+`, …) and multi-line plain scalars.
    """
    m = FM_RE.match(text)
    if not m:
        return {}
    fm = m.group(1)
    out = {}
    lines = fm.splitlines()
    indented = lambda ln: ln.startswith((" ", "\t")) or ln.strip() == ""
    i = 0
    while i < len(lines):
        line = lines[i]
        mm = re.match(r"^([a-zA-Z_]+):\s*(.*)$", line)
        if not mm:
            i += 1
            continue
        k, v = mm.group(1), mm.group(2).strip()
        # Block scalars: ">" (folded) and "|" (literal), with optional chomping/indent indicators
        bs = BLOCK_SCALAR.match(v)
        if bs:
            parts = []
            i += 1
            while i < len(lines) and indented(lines[i]):
                parts.append(lines[i].strip())
                i += 1
            while parts and parts[-1] == "":
                parts.pop()
            if bs.group(1) == ">":   # folded: lines join with a space, a blank line is a paragraph break
                paras, cur = [], []
                for p in parts:
                    if p:
                        cur.append(p)
                    else:
                        paras.append(" ".join(cur))
                        cur = []
                paras.append(" ".join(cur))
                text_ = "\n".join(paras)
            else:
                text_ = "\n".join(parts)
            out[k] = text_
            continue
        if v == "":
            # either a block list (`- item` lines) or an empty value
            items, j = [], i + 1
            while j < len(lines) and re.match(r"^\s*-\s+", lines[j]):
                items.append(_unquote(re.sub(r"^\s*-\s+", "", lines[j]).strip()))
                j += 1
            if items:
                out[k] = items
                i = j
                continue
        # multi-line plain/quoted scalar: following indented lines continue the value
        j = i + 1
        while j < len(lines) and lines[j].startswith((" ", "\t")) and lines[j].strip() and not re.match(r"^\s*-\s", lines[j]):
            v += " " + lines[j].strip()
            j += 1
        if j > i + 1:
            out[k] = _unquote(v)
            i = j
            continue
        if v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            out[k] = [_unquote(x.strip()) for x in inner.split(",") if x.strip()] if inner else []
        elif v in ("true", "false"):
            out[k] = (v == "true")
        else:
            out[k] = _unquote(v)
        i += 1
    return out
def load_catalogue():
    with open(os.path.join(ROOT, "tools", "catalogue.json"), encoding="utf-8") as h:
        return json.load(h)
def skill_dir(meta):
    return os.path.join(ROOT, "plugins", meta["plugin"], "skills", meta["skill"])
def topic_path(name, meta):
    """The file that holds a topic: references/<topic>.md, or SKILL.md for the core topic of a skill."""
    return os.path.join(skill_dir(meta), "SKILL.md") if meta["core"] else os.path.join(skill_dir(meta), "references", name + ".md")
def collect():
    """One entry per topic, in catalogue order."""
    out = []
    for name, meta in load_catalogue().items():
        out.append(dict(meta, _folder=name, _plugin=meta["plugin"], _path=topic_path(name, meta),
                        ships_templates=os.path.isdir(os.path.join(skill_dir(meta), "assets", name)),
                        description=meta["summary"] + " " + meta["when"]))
    return out
def doc_link(s):
    return "../" + os.path.relpath(s["_path"], ROOT).replace(os.sep, "/")
def render_topics(skill, topics):
    """The 'when to read' table of one SKILL.md, plus where to find the topics of the other skills it can cite."""
    mine = [s for s in topics if s["skill"] == skill and not s["core"]]
    plugin = next(s["_plugin"] for s in topics if s["skill"] == skill)
    lines = ["## Topics — when to read each file", ""]
    order = ["Design", "Build", "Test and static analysis"]
    groups = sorted(dict.fromkeys(s["group"] for s in mine), key=lambda g: order.index(g) if g in order else len(order))
    for g in groups:
        if len(groups) > 1:
            lines += [f"### {g}", ""]
        lines += ["| Read | When |", "| --- | --- |"]
        lines += [f"| [`{s['_folder']}`](./references/{s['_folder']}.md) | {s['when'].replace('|', chr(92) + '|')} |" for s in mine if s["group"] == g]
        lines.append("")
    others = {}
    for s in topics:
        if s["skill"] != skill and s["_plugin"] in (plugin, "ai-toolkit-general") and s["_folder"] != s["skill"] and not s["core"]:
            others.setdefault(s["skill"], []).append(s["_folder"])
    lines += ["## Topics in other skills", "",
              "These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.", ""]
    lines += [f"- `{sk}`: " + ", ".join(f"`{n}`" for n in names) for sk, names in others.items()]
    return "\n".join(lines)
def summary(desc, limit):
    """First sentence of a description, cut at a word boundary. A '.' only ends a sentence when followed by
    whitespace or the end, so version numbers ("Python 3.12", "SQLAlchemy 2.0") stay intact."""
    desc = " ".join(desc.split())
    m = re.match(r"(.+?[.!?])(?=\s|$)", desc)
    first = (m.group(1) if m else desc).rstrip(".")
    if len(first) <= limit:
        return first + "."
    cut = first[:limit].rsplit(" ", 1)[0].rstrip(",;:—–- ")
    return cut + " …"
def render_registry(skills):
    out  = ["# Skills Registry\n"]
    out += ["<!-- AUTO-GENERATED by build-indexes.py — DO NOT EDIT BY HAND. -->",
            "<!-- Re-run: python3 tools/build-indexes.py -->\n",
            "Index of every topic in this catalogue and the skill that holds it, generated from `tools/catalogue.json`.\n",
            "## Totals\n",
            f"| Tier | Count |", f"| --- | --- |",
            *[f"| {t} | {n} |" for t in ("MUST", "SHOULD", "MAY", "FOUNDATIONAL")
              if (n := sum(1 for s in skills if s.get("tier", "?").upper() == t))],
            f"| **Total** | **{len(skills)}** |\n",
            "## Topics\n",
            "Legend — **T** = ships templates; **HITL** = human-in-the-loop;",
            "**Tier** = MUST / SHOULD / MAY adoption tier.\n",
            "| Topic | Skill | Tier | T | HITL | Applies to | Depends on | One-line summary |",
            "| --- | --- | :-: | :-: | :-: | --- | --- | --- |"]
    for s in skills:
        f = s["_folder"]
        tier = s.get("tier","?").upper()
        t   = "✓" if s.get("ships_templates") else ""
        h   = "✓" if s.get("hitl") else ""
        apps = ", ".join(s.get("applies_to",[])) or "—"
        deps = ", ".join(f"`{d}`" for d in s.get("depends_on",[])) or "—"
        desc = summary(s.get("description", ""), 140).replace("|", "\\|")
        out.append(f"| [`{f}`]({doc_link(s)}) | `{s['_plugin']}:{s['skill']}` | {tier} | {t} | {h} | {apps} | {deps} | {desc} |")
    out.append("")
    return "\n".join(out) + "\n"
def render_matrix(skills):
    """Render the MUST/SHOULD/MAY adoption matrix snippet for BACKEND_GUILD.md (the Java golden path).

    Python and React Native skills have their own golden paths, so they are left out here."""
    by_tier = {"must":[], "should":[], "foundational":[], "may":[]}
    for s in skills:
        if s["_plugin"].startswith(("ai-toolkit-python", "ai-toolkit-react-native")):
            continue
        by_tier.setdefault(s.get("tier","may"), []).append(s)
    lines = []
    titles = {"must":"MUST — Java baseline (alternatives and conditional skills are noted under the table)",
              "should":"SHOULD — when the service has the feature",
              "foundational":"FOUNDATIONAL — patterns other skills build on",
              "may":"MAY — useful but optional"}
    for tier in ("must","should","foundational","may"):
        bucket = by_tier[tier]
        lines.append(f"### {titles[tier]} ({len(bucket)})\n")
        lines.append("| Topic | One-line summary |")
        lines.append("| --- | --- |")
        for s in bucket:
            f = s["_folder"]
            desc = summary(s.get("description", ""), 160).replace("|", "\\|")
            lines.append(f"| [`{f}`]({doc_link(s)}) | {desc} |")
        lines.append("")
        names = {s["_folder"] for s in bucket}
        if tier == "must":
            notes = []
            if {"ci", "github-actions-ci"} <= names:
                notes.append("**Alternatives:** `ci` (Jenkins) and `github-actions-ci` — pick one per repo.")
            if names & {"create-repo", "project-types"}:
                notes.append("**Once per repo:** " + ", ".join(f"`{n}`" for n in sorted(names & {"create-repo", "project-types"}))
                             + " apply when the repo is created.")
            if "data-privacy" in names:
                notes.append("**Conditional:** `data-privacy` applies when the service processes personal data.")
            notes.append("**Other languages:** Python and React Native skills are not listed here — see their "
                         "routing tables and [`LANGUAGE_CONTRACT.md`](./LANGUAGE_CONTRACT.md).")
            lines.extend("> " + n + "\n>" for n in notes)
            lines[-1] = lines[-1][:-2] + "\n"
    return "\n".join(lines)
def render_dep_graph(skills):
    """Mermaid graph of inter-skill dependencies, snippet for BACKEND_GUILD.md."""
    lines = ["```mermaid", "graph LR"]
    for s in skills:
        f = s["_folder"]
        for d in s.get("depends_on", []):
            lines.append(f"  {d.replace('-','_')} --> {f.replace('-','_')}")
    lines.append("```")
    return "\n".join(lines)
def splice(path, marker, payload):
    """Replace the region between <!-- BEGIN AUTO:<marker> --> and <!-- END AUTO:<marker> -->."""
    body = open(path, encoding="utf-8").read()
    begin = f"<!-- BEGIN AUTO:{marker} -->"
    end   = f"<!-- END AUTO:{marker} -->"
    pat = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    block = f"{begin}\n{payload}\n{end}"
    if pat.search(body):
        new = pat.sub(lambda _: block, body)   # a function, so "\\d" or "\\1" in the payload is not a template
    else:
        new = body.rstrip() + "\n\n" + block + "\n"
    return new

GENERATED_NOTE = ("<!-- AUTO-GENERATED by tools/build-indexes.py from {src} — DO NOT EDIT BY HAND. "
                  "Edit the source document and re-run: python3 tools/build-indexes.py -->")
def section(text, start_prefix):
    """Return the '## ' section whose heading starts with start_prefix (up to the next '## ')."""
    m = re.search(r"^## " + re.escape(start_prefix) + r".*?(?=^## |\Z)", text, re.S | re.M)
    return m.group(0).rstrip() + "\n" if m else ""
PATTERN_SELECTION_REFERENCES = [
    ("refactoring-path-and-examples.md", "Red flags, refactoring path and examples",
     ["Red Flags", "The Refactoring Path", "Examples from Real World"],
     "judging whether a design is over-engineered, planning a refactor, or looking for worked examples"),
    ("anti-patterns.md", "Anti-patterns to avoid", ["Anti-Patterns to Avoid"], "reviewing a design for anti-patterns"),
]
def split_sections(text):
    """Split markdown into (preamble, ['## ' sections]) — headings inside code fences are ignored."""
    pre, secs, fence = [], [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            secs.append([line])
        elif secs:
            secs[-1].append(line)
        else:
            pre.append(line)
    return "\n".join(pre), ["\n".join(s) for s in secs]
def render_generated_skills():
    """Ship repo-level standards documents inside the plugins so installed agents can load them."""
    out = {}
    bg = os.path.join(DOCS, "BACKEND_GUILD.md")
    if os.path.exists(bg):
        t = open(bg, encoding="utf-8").read()
        rules = section(t, "4. Guild non-negotiables")
        body = section(t, "2. Adoption sequence") + "\n" + rules
        n_rules = len(re.findall(r"^\d+\. \*\*", rules, re.M))   # numbered, bold-led items in §4
        meta = load_catalogue()["golden-path"]
        if f"{n_rules} non-negotiables" not in meta["when"]:
            sys.exit(f"tools/catalogue.json: golden-path must say `{n_rules} non-negotiables` (docs/BACKEND_GUILD.md §4 has {n_rules})")
        out[topic_path("golden-path", meta)] = (
            "# Golden Path\n\n" + GENERATED_NOTE.format(src="docs/BACKEND_GUILD.md §2 and §4") + "\n\n" + body)
    ps = os.path.join(DOCS, "PATTERN_SELECTION_GUIDE.md")
    if os.path.exists(ps):
        t = open(ps, encoding="utf-8").read()
        target = topic_path("pattern-selection", load_catalogue()["pattern-selection"])
        ref_dir = os.path.join(os.path.dirname(target), "pattern-selection")
        pre, secs = split_sections(t)
        moved = {}
        for fname, title, prefixes, when in PATTERN_SELECTION_REFERENCES:
            picked = [s for s in secs if any(s.startswith("## " + p) for p in prefixes)]
            moved[fname] = picked
            out[os.path.join(ref_dir, fname)] = (
                "# Pattern Selection — " + title + "\n\nPart of the [`pattern-selection`](../pattern-selection.md) topic. "
                + GENERATED_NOTE.format(src="docs/PATTERN_SELECTION_GUIDE.md") + "\n\n"
                + "\n\n".join(s.rstrip() for s in picked) + "\n")
        moved_blocks = {id(s) for picked in moved.values() for s in picked}
        rows = "".join("| " + ", ".join(p for p in prefixes) + " | " + when + " | [`" + fname + "`](./pattern-selection/" + fname + ") |\n"
                       for fname, _, prefixes, when in PATTERN_SELECTION_REFERENCES)
        ref_map = ("## Reference map — load only the part you are working on\n\n"
                   "These sections live in `references/pattern-selection/` so this file stays small. Read only the file you need.\n\n"
                   "| Sections | Load when | File |\n| --- | --- | --- |\n" + rows)
        kept, placed = [], False
        for s in secs:
            if id(s) in moved_blocks:
                if not placed:
                    kept.append(ref_map)
                    placed = True
            else:
                kept.append(s.rstrip() + "\n")
        out[target] = (
            GENERATED_NOTE.format(src="docs/PATTERN_SELECTION_GUIDE.md") + "\n\n" + pre.rstrip() + "\n\n" + "\n".join(kept))
    return out

def render_shipped_names():
    """Names of every shipped skill and agent, plus every topic (topics were skills before 3.0, so old copies carry their names).
    Used by the stale-copy warning and remove-old-copies.sh."""
    lines = []
    for name, meta in load_catalogue().items():
        lines += ["skill:" + name, "skill:" + meta["skill"]]
    for p in sorted(glob.glob(os.path.join(ROOT, "plugins", "*", "agents", "*.md"))):
        lines.append("agent:" + os.path.basename(p)[:-3])
    return "\n".join(sorted(set(lines))) + "\n"
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="Exit non-zero if any file would change.")
    args = ap.parse_args()
    generated = render_generated_skills()
    changed = []
    for path, content in generated.items():
        existing = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if existing != content:
            changed.append(os.path.relpath(path, ROOT))
            if not args.check:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                open(path, "w", encoding="utf-8").write(content)
    skills = collect()
    targets = {
        os.path.join(ROOT, "plugins", "ai-toolkit-general", "hooks", "shipped-names.txt"): render_shipped_names(),
        os.path.join(DOCS, "REGISTRY.md"): render_registry(skills),
    }
    for sk in sorted({s["skill"] for s in skills}):
        path = os.path.join(skill_dir(next(s for s in skills if s["skill"] == sk)), "SKILL.md")
        targets[path] = splice(path, "topics", render_topics(sk, skills))
    # Splice into BACKEND_GUILD.md
    bg = os.path.join(DOCS, "BACKEND_GUILD.md")
    if os.path.exists(bg):
        new_bg = splice(bg, "matrix", render_matrix(skills))
        new_bg = splice_text(new_bg, "graph", render_dep_graph(skills))
        targets[bg] = new_bg
    for path, content in targets.items():
        existing = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if existing != content:
            changed.append(os.path.relpath(path))
            if not args.check:
                open(path, "w", encoding="utf-8").write(content)
    if args.check:
        if changed:
            print("Generated docs are out of date:", *changed, sep="\n  ")
            print("\nRun: python3 tools/build-indexes.py")
            sys.exit(1)
        print("Generated docs are up to date.")
    else:
        if changed:
            print("Regenerated:", *changed, sep="\n  ")
        else:
            print("No changes — already up to date.")
def splice_text(body, marker, payload):
    """Same as splice() but operates on a string (not a file path)."""
    begin = f"<!-- BEGIN AUTO:{marker} -->"
    end   = f"<!-- END AUTO:{marker} -->"
    pat = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    block = f"{begin}\n{payload}\n{end}"
    if pat.search(body):
        return pat.sub(lambda _: block, body)
    return body.rstrip() + "\n\n" + block + "\n"
if __name__ == "__main__":
    main()
