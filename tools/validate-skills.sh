#!/usr/bin/env bash
# Structural validator for the skills catalogue.
# Exits non-zero on the first failure (CI-friendly).
#
# Usage:   bash validate-skills.sh
# Or:      ./validate-skills.sh   (after chmod +x)
#
# Optional: place a newline-separated list of forbidden substrings at
# `.publication-blocklist` (at the repo root) to enable the
# publication-safety check. When the file is absent, that check is
# skipped. The file itself should not be committed if its terms are
# sensitive.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# 0. Generated docs (REGISTRY.md, BACKEND_GUILD.md adoption matrix) must be in sync.
docs_stale=0
python3 "$ROOT/tools/build-indexes.py" --check || docs_stale=1

DOCS_STALE="$docs_stale" python3 - "$ROOT" <<'PY'
import os, re, sys, glob

root = os.path.normpath(sys.argv[1])
errors = []
warnings = []

def err(msg):  errors.append(msg)
def warn(msg): warnings.append(msg)

def read(path):
    with open(path, encoding="utf-8") as h:
        return h.read()

if os.environ.get("DOCS_STALE") == "1":
    err("generated docs are out of date — run: python3 tools/build-indexes.py")

# 1. Discover every SKILL.md under <name>/SKILL.md (skills are direct children)
all_skills = sorted(glob.glob(os.path.join(root, "plugins", "*", "skills", "*", "SKILL.md")))
if not all_skills:
    err("no skills found under */SKILL.md")

# 2. Per-skill frontmatter checks
FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)
skill_meta = {}

for path in all_skills:
    rel       = os.path.relpath(path, root)
    folder    = os.path.basename(os.path.dirname(path))
    txt       = read(path)
    m         = FM_RE.match(txt)
    if not m:
        err(f"{rel}: missing YAML frontmatter (must start with `---` on line 1)")
        continue
    fm = m.group(1)
    name_m = re.search(r"^name:\s*(.+?)\s*$",   fm, re.M)
    desc_m = re.search(r"^description:\s*(.+)", fm, re.M)
    if not name_m: err(f"{rel}: frontmatter missing required `name:`")
    if not desc_m: err(f"{rel}: frontmatter missing required `description:`")
    name = name_m.group(1) if name_m else folder
    # only the description value: up to the next top-level key, so a later key cannot satisfy the check
    desc_block = re.split(r"\n(?=[A-Za-z_]+:)", fm[desc_m.start():], maxsplit=1)[0] if desc_m else ""
    if desc_m and not re.search(r"\b(use|apply)\s+(this skill\s+)?(when|whenever|before|during|only|as|for)\b|\bto apply\b", desc_block, re.I):
        err(f"{rel}: description must say WHEN to use the skill (`Use when …` / `Apply when …`) so agents route to it")
    if name != folder:
        err(f"{rel}: frontmatter name `{name}` does not match folder `{folder}`")
    skill_meta[folder] = {"name": name, "path": rel, "text": txt}

# 3. Catalogue: every topic has its file, every file under references/ and assets/ belongs to a topic
import importlib.util
_spec = importlib.util.spec_from_file_location("build_indexes", os.path.join(root, "tools", "build-indexes.py"))
_bi = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_bi)
topics = {t["_folder"]: t for t in _bi.collect()}
for name, t in topics.items():
    if not os.path.exists(t["_path"]):
        err(f"tools/catalogue.json: topic `{name}` has no file {os.path.relpath(t['_path'], root)}")
for path in all_skills:
    sdir, skill = os.path.dirname(path), os.path.basename(os.path.dirname(path))
    own = {n for n, t in topics.items() if t["skill"] == skill}
    if not own:
        err(f"{os.path.relpath(path, root)}: skill has no topics in tools/catalogue.json")
    core_refs = {n + ".md" for n in own if not topics[n]["core"]}
    for ref in sorted(glob.glob(os.path.join(sdir, "references", "*"))):
        base = os.path.basename(ref)
        if os.path.isdir(ref):
            if base not in own: err(f"{os.path.relpath(ref, root)}: no topic of that name in this skill")
        elif base not in core_refs and f"references/{base})" not in read(path):
            err(f"{os.path.relpath(ref, root)}: not a catalogue topic and not linked from SKILL.md")
    for sub in sorted(glob.glob(os.path.join(sdir, "references", "*", "*.md"))):
        topic = os.path.basename(os.path.dirname(sub))
        if topic in own and f"{topic}/{os.path.basename(sub)}" not in read(topics[topic]["_path"]):
            err(f"{os.path.relpath(sub, root)}: not linked from references/{topic}.md")
    for asset in sorted(glob.glob(os.path.join(sdir, "assets", "*"))):
        if os.path.basename(asset) not in own:
            err(f"{os.path.relpath(asset, root)}: no topic of that name in this skill")
        elif not any(os.scandir(asset)):
            warn(f"{os.path.relpath(asset, root)}: directory exists but is empty")

# 4. Every skill and topic indexed in README.md and in REGISTRY.md
index_readme = os.path.join(root, "docs", "README.md")
if not os.path.exists(index_readme):
    err("README.md (skills index) is missing")
else:
    body = read(index_readme)
    for folder in list(skill_meta) + [n for n, t in topics.items() if not t["core"]]:
        if folder not in body:
            err(f"README.md: missing entry for skill `{folder}`")

registry = os.path.join(root, "docs", "REGISTRY.md")
if os.path.exists(registry):
    reg_body = read(registry)
    for folder in list(skill_meta) + list(topics):
        if folder not in reg_body:
            err(f"REGISTRY.md: missing entry for skill `{folder}`")
else:
    warn("REGISTRY.md is missing (see AUTHORING.md)")

# 5. Forbidden placeholder syntaxes in assets/ files
FORBIDDEN = [
    (r"<basePackage(?:Path)?>",    "use {{basePackagePath}} / {{basePackage}} instead of <…>"),
    (r"__basePackage(?:Path)?__",  "use {{basePackagePath}} / {{basePackage}} instead of __…__"),
]
for tpl_path in glob.glob(os.path.join(root, "plugins", "*", "skills", "*", "assets", "**", "*"), recursive=True):
    if not os.path.isfile(tpl_path):
        continue
    try:
        body = read(tpl_path)
    except UnicodeDecodeError:
        continue
    rel = os.path.relpath(tpl_path, root)
    for pat, msg in FORBIDDEN:
        if re.search(pat, body):
            warn(f"{rel}: forbidden placeholder syntax — {msg}")

# 6. Publication safety — load blocklist from optional file next to the skills
blocklist_path = os.path.join(root, ".publication-blocklist")
blocklist = []
if os.path.exists(blocklist_path):
    for line in read(blocklist_path).splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            blocklist.append(line)

if blocklist:
    # every text file (templates, scripts, JSON/YAML too), case-insensitive — same rule as prepare-for-publish.sh
    lowered = [(t, t.lower()) for t in blocklist]
    scan = [p for p in glob.glob(os.path.join(root, "docs", "**", "*"), recursive=True) + glob.glob(os.path.join(root, "plugins", "**", "*"), recursive=True)
            + [os.path.join(root, "README.md")] + glob.glob(os.path.join(root, ".claude-plugin", "*")) + glob.glob(os.path.join(root, "setup", "**", "*"), recursive=True)
            if os.path.isfile(p)]
    for path in scan:
        rel = os.path.relpath(path, root)
        try:
            lines = read(path).split("\n")
        except (UnicodeDecodeError, OSError):
            continue
        for i, line in enumerate(lines, 1):
            low = line.lower()
            for term, lterm in lowered:
                if lterm in low:
                    err(f"{rel}:{i}: publication-safety: blocklisted term {term!r} -> {line.strip()[:120]}")

# 6b. Marketplace integrity: manifests, plugin membership, no cross-plugin links
import json
mp_path = os.path.join(root, ".claude-plugin", "marketplace.json")
if not os.path.exists(mp_path):
    err(".claude-plugin/marketplace.json is missing")
else:
    mp = json.loads(read(mp_path))
    listed = {}
    for pl in mp.get("plugins", []):
        listed[pl["name"]] = os.path.normpath(os.path.join(root, pl["source"]))
    for pname, pdir in listed.items():
        manifest = os.path.join(pdir, ".claude-plugin", "plugin.json")
        if not os.path.exists(manifest):
            err(f"{pname}: missing .claude-plugin/plugin.json"); continue
        pj = json.loads(read(manifest))
        if pj.get("name") != pname:
            err(f"{pname}: plugin.json name `{pj.get('name')}` does not match marketplace entry")
        for key in ("description", "version"):
            if not pj.get(key): err(f"{pname}: plugin.json missing `{key}`")
        mp_desc = next(p.get("description") for p in mp["plugins"] if p["name"] == pname)
        if mp_desc != pj.get("description"):
            err(f"{pname}: marketplace.json description differs from plugin.json — keep them identical")
        if re.match(r"ai-toolkit-(python|react-native)", pname) and not pj.get("description", "").startswith("Experimental — "):
            err(f"{pname}: experimental language plugins must start their description with `Experimental — `")
    on_disk = {d for d in os.listdir(os.path.join(root, "plugins")) if os.path.isdir(os.path.join(root, "plugins", d))}
    for d in sorted(on_disk - {os.path.basename(x) for x in listed.values()}):
        err(f"plugins/{d}: not listed in marketplace.json")

    # Copilot manifests mirror the Claude Code ones (docs/AUTHORING.md §1)
    cp_path = os.path.join(root, ".github", "plugin", "marketplace.json")
    cp = json.loads(read(cp_path)) if os.path.exists(cp_path) else {}
    if not cp: err(".github/plugin/marketplace.json is missing")
    if {(p["name"], p["name"], p["description"]) for p in mp["plugins"]} != {(p["name"], p["source"], p["description"]) for p in cp.get("plugins", [])}:
        err(".github/plugin/marketplace.json: plugins differ from .claude-plugin/marketplace.json")
    if cp.get("metadata", {}).get("version") != mp.get("metadata", {}).get("version"):
        err(".github/plugin/marketplace.json: metadata.version differs from .claude-plugin/marketplace.json")
    for pname, pdir in listed.items():
        a, b = os.path.join(pdir, ".claude-plugin", "plugin.json"), os.path.join(pdir, ".github", "plugin", "plugin.json")
        if not os.path.exists(b):
            err(f"{pname}: missing .github/plugin/plugin.json"); continue
        a, b = json.loads(read(a)), json.loads(read(b))
        for key in ("name", "description", "version"):
            if a.get(key) != b.get(key): err(f"{pname}: `{key}` differs between .claude-plugin/plugin.json and .github/plugin/plugin.json")
        want = sorted("./skills/" + os.path.basename(os.path.dirname(s)) for s in glob.glob(os.path.join(pdir, "skills", "*", "SKILL.md")))
        if sorted(b.get("skills", [])) != want:
            err(f"{pname}: .github/plugin/plugin.json `skills` must list {want}")

    # Language contract: every language provides the required topics, a develop and an operate skill, and a routing hook
    REQUIRED = ("code-structure", "input-validation", "unit-tests", "static-analysis", "ci")
    for lang in ("java", "python", "react-native"):
        pname = f"ai-toolkit-{lang}"
        if pname not in listed: err(f"language `{lang}`: missing plugin {pname}"); continue
        slug = "" if lang == "java" else lang + "-"
        have = {n for n, t in topics.items() if t["_plugin"] == pname}
        for need in REQUIRED:
            if slug + need not in have:
                err(f"language `{lang}`: must provide topic `{slug}{need}` (docs/LANGUAGE_CONTRACT.md)")
        if not ({slug + "error-handling", slug + "exception-handling"} & have):
            err(f"language `{lang}`: must provide topic `{slug}error-handling` (or `exception-handling` for Java)")
        for sk in (f"{lang}-develop", f"{lang}-operate"):
            if sk not in skill_meta: err(f"language `{lang}`: missing skill `{sk}`")
        if not os.access(os.path.join(listed[pname], "hooks", "detect-and-route.sh"), os.X_OK):
            err(f"language `{lang}`: plugin needs an executable hooks/detect-and-route.sh")
    seen = {}
    for path in all_skills:
        pname = path.split(os.sep)[-4]; skill = path.split(os.sep)[-2]
        if skill in seen: err(f"skill `{skill}` exists in both {seen[skill]} and {pname}")
        seen[skill] = pname
    for path in all_skills:
        pname = path.split(os.sep)[-4]
        for m in re.finditer(r"\]\(\.\./([a-z0-9-]+)/SKILL\.md", read(path)):
            if seen.get(m.group(1)) != pname:
                err(f"{os.path.relpath(path, root)}: link to `{m.group(1)}` crosses plugin boundary — reference it by name instead")
    # Plugin dependencies: every cross-plugin `depends_on` must be covered by a (transitive) plugin dependency; no cycles
    pdeps = {}
    for pname, pdir in listed.items():
        mf = os.path.join(pdir, ".claude-plugin", "plugin.json")
        pdeps[pname] = json.loads(read(mf)).get("dependencies", []) if os.path.exists(mf) else []
        for d in pdeps[pname]:
            if d not in listed: err(f"{pname}: dependency `{d}` is not a plugin in this marketplace")
    def _closure(p, acc=None):
        acc = set() if acc is None else acc
        for d in pdeps.get(p, []):
            if d not in acc:
                acc.add(d); _closure(d, acc)
        return acc
    for p in pdeps:
        if p in _closure(p): err(f"{p}: plugin dependencies form a cycle")
    for name, t in topics.items():
        for dep in t["depends_on"]:
            if dep not in topics:
                err(f"tools/catalogue.json: `{name}` depends_on unknown topic `{dep}`")
            elif topics[dep]["_plugin"] != t["_plugin"] and topics[dep]["_plugin"] not in _closure(t["_plugin"]):
                err(f"tools/catalogue.json: `{name}` depends_on `{dep}` in {topics[dep]['_plugin']}, which {t['_plugin']} does not depend on (add it to plugin.json dependencies)")
    # Qualified references (`ai-toolkit-x:skill`) must name a shipped skill or agent, and a `references/…` file that exists.
    # A skill reference must stay within the plugin's dependencies; agents are optional and exempt.
    _qref = re.compile(r"`(ai-toolkit-[a-z-]+):([a-z0-9-]+)`(?: → `(references/[a-z0-9/.-]+)`)?")
    _agents_by_plugin = {(a.split(os.sep)[-3], os.path.basename(a)[:-3]) for a in glob.glob(os.path.join(root, "plugins", "*", "agents", "*.md"))}
    for f in (glob.glob(os.path.join(root, "plugins", "**", "*.md"), recursive=True) + glob.glob(os.path.join(root, "plugins", "**", "*.sh"), recursive=True)
              + [p for p in glob.glob(os.path.join(root, "docs", "**", "*.md"), recursive=True) if not p.endswith(("CHANGELOG.md", "MIGRATION-3.0.md"))] + [os.path.join(root, "README.md")]):
        rel = os.path.relpath(f, root)
        pname = rel.split(os.sep)[1] if rel.startswith("plugins" + os.sep) else None
        for target, item, ref in sorted(set(_qref.findall(read(f)))):
            if (target, item) in _agents_by_plugin:
                continue
            if seen.get(item) != target:
                err(f"{rel}: `{target}:{item}` is not a shipped skill or agent"); continue
            if ref and not os.path.exists(os.path.join(root, "plugins", target, "skills", item, ref)):
                err(f"{rel}: `{target}:{item}` has no {ref}")
            if pname and target != pname and target not in _closure(pname):
                err(f"{rel}: cites a skill in {target}, which {pname} does not depend on (add it to plugin.json dependencies)")
    agent_names = {os.path.basename(a)[:-3] for a in glob.glob(os.path.join(root, "plugins", "*", "agents", "*.md"))}
    for agent in glob.glob(os.path.join(root, "plugins", "*", "agents", "*.md")):
        rel = os.path.relpath(agent, root)
        body = read(agent)
        fmm = FM_RE.match(body)
        if fmm and re.search(r"^description:\s*(\S+)\s*$", fmm.group(1), re.M) and re.search(r"^description:\s*" + re.escape(os.path.basename(agent)[:-3]) + r"\s*$", fmm.group(1), re.M):
            err(f"{rel}: description just repeats the agent name — say what it does and when to use it")
        if not re.search(r"(^|-)(code-review|update-context|test-writer)$", os.path.basename(agent)[:-3]) and "completion-gate" not in body:
            err(f"{rel}: code-writing agent must run the `completion-gate` skill and must not commit")
        for sub in re.findall(r"`((?:[a-z-]+-)?(?:test-writer|code-review)|update-context)`", body):
            if sub not in agent_names: err(f"{rel}: delegates to unknown agent `{sub}`")
        for sk in re.findall(r"`(parallel-delegation)`", body):
            if sk not in topics: err(f"{rel}: references unknown topic `{sk}`")
    for agent in glob.glob(os.path.join(root, "plugins", "*", "agents", "*.md")):
        fm = FM_RE.match(read(agent))
        rel = os.path.relpath(agent, root)
        if not fm or "name:" not in fm.group(1) or "description:" not in fm.group(1):
            err(f"{rel}: agent needs `name:` and `description:` frontmatter")
        for m in re.finditer(r"\]\(\.\./skills/", read(agent)):
            err(f"{rel}: relative link into skills/ breaks when plugins install separately — reference skills by name")
            break

# 6c. Plugin integrity: agent names, links that escape a plugin, hooks, routing tables, skill folders
agents_all = glob.glob(os.path.join(root, "plugins", "*", "agents", "*.md"))
for agent in agents_all:
    fmm = FM_RE.match(read(agent))
    if fmm:
        nm = re.search(r"^name:\s*(\S+)\s*$", fmm.group(1), re.M)
        if nm and nm.group(1) != os.path.basename(agent)[:-3]:
            err(f"{os.path.relpath(agent, root)}: agent name `{nm.group(1)}` does not match file name")

for skill_dir in glob.glob(os.path.join(root, "plugins", "*", "skills", "*")):
    if os.path.isdir(skill_dir) and not os.path.exists(os.path.join(skill_dir, "SKILL.md")):
        err(f"{os.path.relpath(skill_dir, root)}: skill folder without SKILL.md")

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\((\.{1,2}/[^)\s#]*)")
for md in glob.glob(os.path.join(root, "plugins", "**", "*.md"), recursive=True):
    plugin_dir = os.path.join(root, "plugins", os.path.relpath(md, os.path.join(root, "plugins")).split(os.sep)[0])
    in_code = False
    for n, line in enumerate(read(md).split("\n"), 1):
        if line.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
        if in_code:
            continue
        for target in LINK_RE.findall(line):
            resolved = os.path.normpath(os.path.join(os.path.dirname(md), target))
            if not resolved.startswith(plugin_dir + os.sep):
                err(f"{os.path.relpath(md, root)}:{n}: relative link `{target}` leaves its plugin — plugins install separately; reference by name")

known_names = set(seen) | set(topics) | {os.path.basename(a)[:-3] for a in agents_all}
for hooks_dir in glob.glob(os.path.join(root, "plugins", "*", "hooks")):
    rel = os.path.relpath(hooks_dir, root)
    for script in glob.glob(os.path.join(hooks_dir, "*.sh")) + glob.glob(os.path.join(hooks_dir, "*.py")):
        if not os.access(script, os.X_OK):
            err(f"{os.path.relpath(script, root)}: hook script must be executable")
    hj = os.path.join(hooks_dir, "hooks.json")
    if not os.path.exists(hj):
        err(f"{rel}: hooks/ without hooks.json"); continue
    try:
        cfg = json.loads(read(hj))
    except ValueError as e:
        err(f"{os.path.relpath(hj, root)}: invalid JSON ({e})"); continue
    for event, groups in cfg.get("hooks", {}).items():
        for grp in groups:
            for h in grp.get("hooks", []):
                cmd = h.get("command", "")
                m = re.search(r"\$\{CLAUDE_PLUGIN_ROOT\}/(hooks/[A-Za-z0-9_.-]+)", cmd)
                if m and not os.path.exists(os.path.join(hooks_dir, "..", m.group(1))):
                    err(f"{os.path.relpath(hj, root)}: {event} hook runs missing file {m.group(1)}")
    routing = os.path.join(hooks_dir, "routing.md")
    if os.path.exists(routing):
        text = read(routing)
        if len(text.split()) > 400:
            err(f"{os.path.relpath(routing, root)}: routing table is {len(text.split())} words (limit 400) — it is injected every session")
        for line in text.split("\n"):
            if line.startswith(("| Task", "| Situation", "| ---")) or not line.startswith(("|", "**`ai-toolkit-")):
                continue
            last = line.strip().strip("|").split("|")[-1]
            for pref, tok in re.findall(r"`(?:(ai-toolkit-[a-z-]+):)?([a-z][a-z0-9-]*)`", last):
                if tok not in known_names:
                    err(f"{os.path.relpath(routing, root)}: routes to unknown skill or topic `{tok}`")
                elif pref and seen.get(tok) != pref:
                    err(f"{os.path.relpath(routing, root)}: `{pref}:{tok}` — `{tok}` lives in {seen.get(tok)}")
routed = "\n".join(read(p) for p in glob.glob(os.path.join(root, "plugins", "*", "hooks", "routing.md")))
for name in sorted(topics):
    if not topics[name]["core"] and f"`{name}`" not in routed:
        err(f"topic `{name}` is in no routing table (plugins/*/hooks/routing.md)")

# 6d. Catalogue quality: depends_on, tiers, description size/markers, reachability, agent coverage, contract details
topic_fm = {n: (t["_path"], t) for n, t in topics.items()}
skill_fm = {}
for path in all_skills:
    skill_fm[path.split(os.sep)[-2]] = (path, _bi.parse_fm(read(path)))
agent_fm = {}
for agent in agents_all:
    agent_fm[os.path.basename(agent)[:-3]] = (agent, _bi.parse_fm(read(agent)))
BUILTIN_NAMES = {"init", "review", "security-review", "simplify", "loop", "schedule", "run", "fewer-permission-prompts",
                 "update-config", "keybindings-help", "claude-api", "dataviz", "code-review", "statusline-setup", "explore",
                 "plan", "general-purpose", "claude-code-guide", "fork", "claude", "help", "clear", "compact", "config",
                 "permissions", "doctor", "memory", "model", "login", "logout", "agents", "mcp", "hooks", "cost", "status"}
# `permissions` is an original skill name; plugin skills are namespaced (plugin:skill), so the built-in /permissions is not shadowed.
BUILTIN_OVERLAP_OK = {"permissions"}
VALID_TIERS = {"must", "should", "may", "foundational"}
LANG_MARKER = {"python": ("python",), "react-native": ("react native",), "java": ("java", "spring", "maven")}
for name, t in topics.items():
    if t.get("tier") not in VALID_TIERS:
        err(f"tools/catalogue.json: `{name}` tier `{t.get('tier')}` must be one of {sorted(VALID_TIERS)}")
    if not t["when"].strip() or not t["summary"].strip():
        err(f"tools/catalogue.json: `{name}` needs a `summary` and a `when`")
    if not t["core"] and read(t["_path"]).startswith("---\n"):
        err(f"{os.path.relpath(t['_path'], root)}: topic files have no frontmatter — its metadata lives in tools/catalogue.json")
    if re.match(r"ai-toolkit-(python|react-native)", t["_plugin"]) and "> ⚠️ **Experimental.**" not in read(t["_path"])[:2000]:
        err(f"{os.path.relpath(t['_path'], root)}: experimental language topic needs the Experimental banner at the top (docs/AUTHORING.md §7)")
MAX_DESCRIPTION = 600
for name, (path, fm) in sorted(skill_fm.items()):
    rel = os.path.relpath(path, root)
    pdir = path.split(os.sep)[-4]
    extra = set(fm) - {"name", "description"}
    if extra:
        err(f"{rel}: frontmatter may only hold name and description, so the skill stays portable (found {sorted(extra)})")
    desc = fm.get("description", "")
    if len(desc) > MAX_DESCRIPTION:
        err(f"{rel}: description is {len(desc)} chars (limit {MAX_DESCRIPTION}) — the skill listing is budgeted, long descriptions get truncated")
    if name.lower() in BUILTIN_NAMES and name not in BUILTIN_OVERLAP_OK:
        err(f"{rel}: skill name `{name}` collides with a Claude Code built-in")
    for lang, markers in LANG_MARKER.items():
        in_lang_plugin = pdir == "ai-toolkit-" + lang
        if in_lang_plugin and not any(m in desc.lower() for m in markers):
            err(f"{rel}: description of a {lang} skill must name its language ({'/'.join(markers)}) so it does not mis-route in other stacks")
    if re.match(r"ai-toolkit-(python|react-native)", pdir) and "> ⚠️ **Experimental.**" not in read(path)[:2000]:
        err(f"{rel}: experimental language skill needs the Experimental banner after the frontmatter (docs/AUTHORING.md §7)")

# freshness: every topic is re-reviewed within the window (docs/AUTHORING.md §9)
import datetime
FRESH_MAX_DAYS = int(os.environ.get("FRESHNESS_MAX_DAYS", "180"))
FRESH_WARN_DAYS = FRESH_MAX_DAYS - 30
today = datetime.date.today()
for name, (path, fm) in sorted(topic_fm.items()):
    rel = os.path.relpath(path, root)
    try:
        reviewed = datetime.date.fromisoformat(str(fm.get("last_reviewed", "")).strip())
    except ValueError:
        err(f"{rel}: `last_reviewed` must be an ISO date (YYYY-MM-DD)"); continue
    age = (today - reviewed).days
    if age < 0:
        err(f"{rel}: `last_reviewed` {reviewed} is in the future")
    elif age > FRESH_MAX_DAYS:
        err(f"{rel}: last reviewed {age} days ago (limit {FRESH_MAX_DAYS}) — re-review it per docs/AUTHORING.md §9 and bump `last_reviewed` in tools/catalogue.json")
    elif age > FRESH_WARN_DAYS:
        warn(f"{rel}: last reviewed {age} days ago — due for review within {FRESH_MAX_DAYS - age} days")

# evals: every topic has a trigger case that loads its skill, reads its file and loads the plugin's dependencies (docs/AUTHORING.md §10)
for name, (path, fm) in sorted(topic_fm.items()):
    pdir, skill = fm["_plugin"], fm["skill"]
    case = os.path.join(root, "evals", pdir, f"trigger-{name}")
    prompt = os.path.join(case, "prompt.md")
    if not os.path.exists(prompt):
        err(f"topic `{name}`: no trigger eval — add it to tools/eval_cases/triggers.py (docs/AUTHORING.md §10)")
        continue
    if f"plugins/{pdir}\"" not in read(prompt):
        err(f"{os.path.relpath(prompt, root)}: `plugins:` must load ../../../plugins/{pdir} and its dependencies")
    for grader, want in [("skill-loaded.md", f"({skill})")] + ([] if fm["core"] else [("topic-read.md", f"/{name}")]):
        g = os.path.join(case, "graders", grader)
        if not os.path.exists(g) or want not in read(g):
            err(f"{os.path.relpath(g, root)}: grader is missing or does not match `{want}`")
for agent in agents_all:
    name, pdir = os.path.basename(agent)[:-3], agent.split(os.sep)[-3]
    cases = [os.path.join(root, "evals", pdir, c, "graders") for c in (f"delegate-{name}", f"no-delegate-{name}")]
    if not any(os.path.isdir(c) for c in cases):
        err(f"{os.path.relpath(agent, root)}: no agent eval — add evals/{pdir}/delegate-{name}/ (docs/AUTHORING.md §10)")
for d in sorted(glob.glob(os.path.join(root, "evals", "*", ""))):
    if os.path.basename(os.path.dirname(d)) not in ("results",) and not os.path.isdir(os.path.join(root, "plugins", os.path.basename(os.path.dirname(d)))):
        err(f"evals/{os.path.basename(os.path.dirname(d))}: no plugin of that name")
for name, (path, fm) in sorted(agent_fm.items()):
    if name.lower() in BUILTIN_NAMES and not name.startswith(("ai-toolkit",)):
        pass  # bare agent names are plugin-namespaced at runtime; collisions are documented, not an error
agent_names_list = [os.path.basename(a)[:-3] for a in agents_all]
for n in {x for x in agent_names_list if agent_names_list.count(x) > 1}:
    err(f"agent name `{n}` exists in more than one plugin")

# size: a skill body is loaded in full on every invocation — deep dives belong in references/ (docs/AUTHORING.md §3b)
MAX_SKILL_BYTES = 16 * 1024
for path in sorted(set(all_skills) | {t["_path"] for t in topics.values()}):
    size = len(read(path).encode("utf-8"))
    if size > MAX_SKILL_BYTES:
        err(f"{os.path.relpath(path, root)}: file is {size} bytes (limit {MAX_SKILL_BYTES}) — move deep-dive sections to references/")

# agents: reviewers are read-only by construction; implementers deliberately inherit all tools (they edit files and run builds)
for name, (path, fm) in sorted(agent_fm.items()):
    if name.endswith("code-review") or name.endswith("-review"):
        tools = str(fm.get("tools", ""))
        rel = os.path.relpath(path, root)
        if not tools:
            err(f"{rel}: review agents must declare `tools` (read-only) instead of inheriting every tool")
        elif re.search(r"\b(Write|Edit|NotebookEdit)\b", tools):
            err(f"{rel}: review agents must not have write tools (found: {tools})")

# citations: `skill` §N must resolve to a heading in that skill's SKILL.md or references/
_heads = {}
for name, (path, fm) in topic_fm.items():
    hs = []
    for f in [path] + sorted(glob.glob(os.path.join(os.path.dirname(path), "references", "*.md") if fm["core"] else os.path.join(path[:-3], "*.md"))):
        fence = False
        for line in read(f).split("\n"):
            if line.lstrip().startswith(("```", "~~~")):
                fence = not fence
            if not fence and re.match(r"#{2,4} ", line):
                hs.append(line)
    _heads[name] = hs
def _doc_heads(path):
    hs, fence = [], False
    for line in read(path).split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and re.match(r"#{2,4} ", line):
            hs.append(line)
    return hs
def _has_sec(hs, sec):
    return any(re.match(r"#{2,4} (?:§\s?)?" + re.escape(sec) + r"(?![0-9a-z])", h) for h in hs)
_cite = re.compile(r"`([a-z][a-z0-9-]+)`\s*(?:skill\s*)?§\s?([0-9]+[a-z]?)")
# looser forms, reported as warnings: un-backticked `name §N` and `FILE.md §N`. A bare `§N` is not checked:
# in practice it often means "§N of the skill named earlier in the sentence" ("its §0").
_cite_plain = re.compile(r"(?<![`\w-])([a-z][a-z0-9]*(?:-[a-z0-9]+)+)\s+(?:skill\s+)?§\s?([0-9]+[a-z]?)")
_cite_doc = re.compile(r"\b([A-Z][A-Z_]+\.md)`?\s*§\s?([0-9]+[a-z]?)")
_docs_by_name = {os.path.basename(p): p for p in glob.glob(os.path.join(root, "docs", "**", "*.md"), recursive=True)}
for f in (glob.glob(os.path.join(root, "docs", "**", "*.md"), recursive=True)
          + glob.glob(os.path.join(root, "plugins", "*", "agents", "*.md"))
          + glob.glob(os.path.join(root, "plugins", "*", "skills", "*", "**", "*.md"), recursive=True)):
    rel_f = os.path.relpath(f, root)
    fence = False
    for n, line in enumerate(read(f).split("\n"), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if fence:
            continue
        for target, sec in _cite.findall(line):
            if target in _heads and not _has_sec(_heads[target], sec):
                err(f"{rel_f}:{n}: cites `{target}` §{sec}, which has no such heading")
        for target, sec in _cite_plain.findall(line):
            if target in _heads and not _has_sec(_heads[target], sec):
                warn(f"{rel_f}:{n}: cites {target} §{sec}, which has no such heading")
        for doc, sec in _cite_doc.findall(line):
            if doc in _docs_by_name and not _has_sec(_doc_heads(_docs_by_name[doc]), sec):
                warn(f"{rel_f}:{n}: cites {doc} §{sec}, which has no such heading")

# leftovers of the restructure / renames (warnings). Same-plugin skill links are allowed (docs/AUTHORING.md §1).
for md in glob.glob(os.path.join(root, "plugins", "**", "*.md"), recursive=True):
    fence = False
    for n, line in enumerate(read(md).split("\n"), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if fence:
            continue
        if re.search(r"\(public\)|public/skills/|copilot/public", line):
            warn(f"{os.path.relpath(md, root)}:{n}: leftover from the original layout: {line.strip()[:100]}")
        if re.match(r"#{1,4} this [A-Z]", line):
            warn(f"{os.path.relpath(md, root)}:{n}: heading looks like a rename leftover: {line.strip()[:100]}")

# docs coverage (word-boundary, not substring): skill in docs/INDEX_BY_USE_CASE.md; every agent in docs/agents/README.md
idx = os.path.join(root, "docs", "INDEX_BY_USE_CASE.md")
if os.path.exists(idx):
    idx_text = read(idx)
    for name in sorted(set(skill_fm) | {n for n, t in topics.items() if not t["core"]}):
        if not re.search(r"`" + re.escape(name) + r"`", idx_text):
            err(f"docs/INDEX_BY_USE_CASE.md: no entry for skill `{name}`")
ag_readme = os.path.join(root, "docs", "agents", "README.md")
if os.path.exists(ag_readme):
    ag_text = read(ag_readme)
    for name in sorted(agent_fm):
        if not re.search(r"`" + re.escape(name) + r"`", ag_text) and not re.search(re.escape(name) + r"\.md", ag_text):
            err(f"docs/agents/README.md: no entry for agent `{name}`")
if os.path.exists(os.path.join(root, "docs", "README.md")):
    rd = read(os.path.join(root, "docs", "README.md"))
    for name in sorted(set(skill_fm) | {n for n, t in topics.items() if not t["core"]}):
        if not re.search(r"`" + re.escape(name) + r"`", rd):
            err(f"docs/README.md: no entry for skill `{name}` (word-boundary check)")

# language contract extras: agents plugin needs code-review + test-writer; completion-gate has a row per language
gate = os.path.join(root, "plugins", "ai-toolkit-general", "skills", "completion-gate", "SKILL.md")
for lang, label in (("java", "Java"), ("python", "Python"), ("react-native", "React Native")):
    pname = f"ai-toolkit-{lang}"
    if os.path.isdir(os.path.join(root, "plugins", pname)):
        slug = "" if lang == "java" else lang + "-"
        for need in (slug + "code-review", slug + "test-writer"):
            if need not in agent_fm:
                err(f"{pname}: language contract requires agent `{need}`")
    if os.path.exists(gate) and ("| " + label) not in read(gate):
        err(f"completion-gate/SKILL.md: missing a command row for {label} (docs/LANGUAGE_CONTRACT.md)")

# manifests: semver version, no version duplicated in the marketplace entry
for pl in mp.get("plugins", []):
    if "version" in pl:
        err(f"marketplace.json: entry `{pl['name']}` must not set `version` (plugin.json owns it)")
import re as _re
_cl = os.path.join(root, "docs", "CHANGELOG.md")
if os.path.exists(_cl):
    _released = _re.search(r"^## \[(\d+\.\d+\.\d+)\]", read(_cl), _re.M)
    _mpv = mp.get("metadata", {}).get("version")
    if _released and _mpv and _released.group(1) != _mpv:
        err(f"marketplace.json metadata.version {_mpv} != latest released CHANGELOG section {_released.group(1)} — cut a CHANGELOG release section when the marketplace version is bumped")
for pname, pdir in listed.items():
    try:
        pj = json.loads(read(os.path.join(pdir, ".claude-plugin", "plugin.json")))
    except (OSError, ValueError):
        continue
    if not re.match(r"^\d+\.\d+\.\d+$", str(pj.get("version", ""))):
        err(f"{pname}: plugin.json version `{pj.get('version')}` is not MAJOR.MINOR.PATCH")
    for dep in pj.get("dependencies", []):
        dn = dep if isinstance(dep, str) else dep.get("name")
        if dn not in listed:
            err(f"{pname}: dependency `{dn}` is not a plugin of this marketplace")

# 6e. Strict YAML: frontmatter must parse with a strict parser (tolerant readers hide bugs such as an unquoted ': ')
try:
    import yaml as _yaml
except ImportError:
    _yaml = None
    warn("PyYAML not installed — strict frontmatter parsing skipped (pip install pyyaml; CI enforces it)")
if _yaml:
    for _p in list(all_skills) + list(agents_all):
        _m = FM_RE.match(read(_p))
        if not _m:
            continue
        try:
            _yaml.safe_load(_m.group(1))
        except Exception as _e:
            err(f"{os.path.relpath(_p, root)}: frontmatter is not valid YAML ({str(_e).splitlines()[0][:90]})")

# 6f. Single source of truth for the per-language verify commands: wherever they are quoted they must be identical
CANON_RN = "tsc --noEmit && eslint . --max-warnings 0 && prettier --check . && jest --ci --coverage"
CANON_PY = 'uv run ruff check . && uv run ruff format --check . && uv run mypy && uv run lint-imports && uv run pytest -m "not integration"'
for p in glob.glob(os.path.join(root, "plugins", "**", "*.md"), recursive=True) + glob.glob(os.path.join(root, "docs", "**", "*.md"), recursive=True):
    t = read(p)
    if "tsc --noEmit &&" in t and CANON_RN not in t:
        err(f"{os.path.relpath(p, root)}: quotes a React Native verify script that differs from the canonical `{CANON_RN}`")
for rel in ("plugins/ai-toolkit-python/skills/python-operate/references/python-ci.md", "plugins/ai-toolkit-python/skills/python-develop/references/python-static-analysis.md",
            "plugins/ai-toolkit-general/skills/completion-gate/SKILL.md"):
    pth = os.path.join(root, rel)
    if os.path.exists(pth) and CANON_PY not in read(pth):
        err(f"{rel}: must contain the canonical Python verify sequence `{CANON_PY}`")

# 7. Report
print(f"Validated {len(all_skills)} skill(s) with {len(topics)} topic(s).")
for w in warnings: print(f"  WARN  {w}")
for e in errors:   print(f"  ERR   {e}")

if errors:
    print(f"\nFAILED with {len(errors)} error(s), {len(warnings)} warning(s)."); sys.exit(1)
else:
    print(f"\nOK ({len(warnings)} warning(s))."); sys.exit(0)
PY

