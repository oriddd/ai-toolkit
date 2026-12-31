#!/usr/bin/env python3
"""Generate the `claude plugin eval` suites under evals/<plugin>/ from tools/eval_cases/.

Usage:  python3 tools/build-evals.py           # (re)write every case
        python3 tools/build-evals.py --check   # exit 1 when evals/ is out of date
"""
import filecmp
import glob
import json
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from eval_cases.agents import (  # noqa: E402
    AGENT_OUTPUT, AGENT_RULE, AGENT_SKILLS, AGENTS, FIXTURES, NO_DELEGATE, UNNAMED, UNRELATED_AGENT_PROMPT)
from eval_cases.behaviour import BEHAVIOUR  # noqa: E402
from eval_cases.triggers import NEAR_MISS, OTHER_STACK, TRIGGERS, UNRELATED  # noqa: E402

LANGS = ("react-native", "react-web", "python", "java")


with open(os.path.join(ROOT, "tools", "catalogue.json"), encoding="utf-8") as _h:
    TOPICS = json.load(_h)


def closure(plugin):
    seen, todo = [], [plugin]
    while todo:
        p = todo.pop(0)
        if p in seen:
            continue
        seen.append(p)
        with open(os.path.join(ROOT, "plugins", p, ".claude-plugin", "plugin.json"), encoding="utf-8") as h:
            todo += json.load(h).get("dependencies", [])
    return seen


def plugins_line(plugin):
    return "plugins: [" + ", ".join(f'"../../../plugins/{p}"' for p in closure(plugin)) + "]\n"


def skill_re(names):
    return '"skill"\\s*:\\s*"(?:[\\w-]+:)?(' + "|".join(sorted(names)) + ')"'


def topic_file_re(topic):
    """Matches the path of a topic's file as it appears in a Read call."""
    return TOPICS[topic]["skill"] + "/references/" + topic + "\\.md"


def topic_graders(topic):
    """The skill must load and, unless the topic is the SKILL.md itself, its reference file must be read."""
    out = {"skill-loaded": f"---\ntype: tool_used\ntool: Skill\ninput_match: '{skill_re([TOPICS[topic]['skill']])}'\n---\n"}
    if not TOPICS[topic]["core"]:
        out["topic-read"] = f"---\ntype: tool_used\ntool: Read\ninput_match: '{topic_file_re(topic)}'\n---\n"
    return out


def agent_re(names):
    return '"subagent_type"\\s*:\\s*"(?:[\\w-]+:)?(' + "|".join(sorted(names)) + ')"'


def in_subagent(core):
    sub = '"parent_tool_use_id":"[^"]+"'
    return sub + "[^\\n]*" + core + "|" + core + "[^\\n]*" + sub


def output_grader(agent):
    kind, path = AGENT_OUTPUT[agent]
    if kind == "report":
        return "---\ntype: regex\ntarget: trace\npattern: '" + ('"type":"tool_result"[^\\n]*Subagent hand-back[^\\n]*' + path).replace("'", "''") + "'\n---\n"
    else:
        core = "(?:File created successfully at: [^\\x22]*" + path + "|The file [^\\x22]*" + path + " has been updated)"
    return "---\ntype: regex\ntarget: trace\npattern: '" + in_subagent(core).replace("'", "''") + "'\n---\n"


def rule_grader(agent):
    path = AGENT_OUTPUT[agent][1]
    core = ('"name":"(?:Write|Edit)","input":\\{"file_path":"[^"]*' + path + '[^"]*",[^\\n]{0,80}?"(?:content|new_string)":"'
            + '(?:[^"\\\\]|\\\\.)*' + AGENT_RULE[agent])
    return "---\ntype: regex\ntarget: trace\npattern: '" + in_subagent(core).replace("'", "''") + "'\n---\n"


def subagent_topic_re(topic):
    t = TOPICS[topic]
    core = '"skill":"(?:[\\w-]+:)?(' + t["skill"] + ')"' if t["core"] else '"file_path":"[^"]*' + topic_file_re(topic) + '"'
    return in_subagent(core)


def generate(out):
    def write(path, text, mode=None):
        path = os.path.join(out, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as h:
            h.write(text)
        if mode:
            os.chmod(path, mode)

    plugins, plugin_skills = {}, {}
    for topic, t in TOPICS.items():
        plugins.setdefault(t["plugin"], []).append(topic)
        plugin_skills.setdefault(t["plugin"], set()).add(t["skill"])
    missing = sorted(s for ss in plugins.values() for s in ss if s not in TRIGGERS)
    if missing:
        sys.exit(f"tools/eval_cases/triggers.py has no trigger prompt for: {', '.join(missing)}")

    for plugin, skills in plugins.items():
        for s in skills:
            write(f"{plugin}/trigger-{s}/prompt.md",
                  f"---\ndescription: \"`{s}` is read for a typical request (skill description, routing hook and the topic table)\"\n"
                  f"tags: [trigger]\n{plugins_line(plugin)}max_turns: 8\nallowed_tools: [Skill, Read, Glob, Grep]\n---\n\n{TRIGGERS[s]}\n")
            for name, body in topic_graders(s).items():
                write(f"{plugin}/trigger-{s}/graders/{name}.md", body)
        negatives = [("no-trigger-unrelated", UNRELATED, "an unrelated question")]
        lang = next((l for l in LANGS if plugin == f"ai-toolkit-{l}"), None)
        if lang:
            negatives.append(("no-trigger-other-stack", OTHER_STACK[lang], "a request for a different language stack"))
        for case, prompt in NEAR_MISS.get(plugin, {}).items():
            negatives.append((f"no-trigger-near-miss-{case}", prompt, "a nearby request its skills do not cover"))
        for name, prompt, what in negatives:
            write(f"{plugin}/{name}/prompt.md",
                  f"---\ndescription: none of this plugin's skills load for {what}\n"
                  f"tags: [negative]\n{plugins_line(plugin)}max_turns: 4\nallowed_tools: [Skill, Read, Glob, Grep]\n---\n\n{prompt}\n")
            write(f"{plugin}/{name}/graders/no-plugin-skill.md",
                  f"---\ntype: tool_used\ntool: Skill\ninput_match: '{skill_re(plugin_skills[plugin])}'\nmin: 0\nmax: 0\narm: both\n---\n")
        for s, (prompt, checks) in BEHAVIOUR.get(plugin, {}).items():
            base = s.split("--")[0]
            write(f"{plugin}/behaviour-{s}/prompt.md",
                  f"---\ndescription: \"applying `{base}` changes the answer — compare the with/without-plugin scores\"\n"
                  f"tags: [behaviour]\n{plugins_line(plugin)}max_turns: 12\ntimeout_seconds: 600\nallowed_tools: [Skill, Read, Glob, Grep]\n---\n\n{prompt}\n")
            for name, pattern, *match in checks:
                quoted = pattern.replace("'", "''")
                mode = f"match: {match[0]}\n" if match else ""
                write(f"{plugin}/behaviour-{s}/graders/{name}.md", f"---\ntype: regex\npattern: '{quoted}'\n{mode}---\n")
            for name, body in topic_graders(base).items():
                write(f"{plugin}/behaviour-{s}/graders/{name}.md", body)

    def agent_case(plugin, case, fixture, prompt, description, graders, writes=False):
        write(f"{plugin}/{case}/case.yaml", f'schema_version: "1.1"\nname: {case}\ncontext:\n  scaffold_script: fixture.sh\n')
        write(f"{plugin}/{case}/fixture.sh", FIXTURES[fixture], 0o755)
        write(f"{plugin}/{case}/prompt.md",
              f'---\ndescription: "{description}"\ntags: [agent]\n{plugins_line(plugin)}max_turns: {40 if writes else 8}\n'
              f"timeout_seconds: {2400 if writes else 600}\n"
              f"allowed_tools: [Agent, Skill, Read, Glob, Grep{', Write, Edit' if writes else ''}]\n---\n\n{prompt}\n")
        for name, body in graders.items():
            write(f"{plugin}/{case}/graders/{name}.md", body)

    for plugin, (fixture, agents) in AGENTS.items():
        for agent, prompt in agents.items():
            agent_case(plugin, f"delegate-{agent}", fixture, prompt,
                       f"the main session delegates to `{agent}` for a matching task in a {fixture} project", {
                           "agent-delegated": f"---\ntype: tool_used\ntool: Agent\ninput_match: '{agent_re([agent])}'\n---\n",
                           **{f"agent-loads-{sk}": f"---\ntype: regex\ntarget: trace\npattern: '{subagent_topic_re(sk)}'\n---\n"
                              for sk in AGENT_SKILLS[agent]},
                           "agent-output": output_grader(agent),
                           **({"agent-rule": rule_grader(agent)} if agent in AGENT_RULE else {}),
                       }, writes=True)
        for case, fx, agent, prompt in UNNAMED.get(plugin, []):
            agent_case(plugin, case, fx, prompt,
                       f"the main session picks `{agent}` for a matching task without being told its name", {
                           "agent-delegated": f"---\ntype: tool_used\ntool: Agent\ninput_match: '{agent_re([agent])}'\n---\n",
                           "agent-output": output_grader(agent),
                           **({"agent-rule": rule_grader(agent)} if agent in AGENT_RULE else {}),
                       }, writes=True)
        if plugin != "ai-toolkit-general":
            agent_case(plugin, "no-delegate-unrelated", fixture, UNRELATED_AGENT_PROMPT,
                       "no agent of this plugin is started for an unrelated question", {
                           "no-plugin-agent": f"---\ntype: tool_used\ntool: Agent\ninput_match: '{agent_re(agents)}'\nmin: 0\nmax: 0\narm: both\n---\n",
                       })
        for case, fx, agent, prompt, why in NO_DELEGATE.get(plugin, []):
            agent_case(plugin, case, fx, prompt, why, {
                "not-delegated": f"---\ntype: tool_used\ntool: Agent\ninput_match: '{agent_re([agent])}'\nmin: 0\nmax: 0\narm: both\n---\n",
            })


def same_tree(a, b):
    cmp = filecmp.dircmp(a, b, ignore=["results"])
    if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
        return False
    return all(same_tree(os.path.join(a, d), os.path.join(b, d)) for d in cmp.common_dirs)


def main():
    evals = os.path.join(ROOT, "evals")
    with tempfile.TemporaryDirectory() as tmp:
        generate(tmp)
        if "--check" in sys.argv:
            if not os.path.isdir(evals) or not same_tree(tmp, evals):
                print("evals/ is out of date — run: python3 tools/build-evals.py")
                sys.exit(1)
            print("Eval suites are up to date.")
            return
        kept = os.path.join(tmp, ".kept-results")
        for d in glob.glob(os.path.join(evals, "*", "results")):
            os.makedirs(os.path.join(kept, os.path.basename(os.path.dirname(d))), exist_ok=True)
            shutil.move(d, os.path.join(kept, os.path.basename(os.path.dirname(d)), "results"))
        for d in glob.glob(os.path.join(evals, "*")):
            if os.path.basename(d) != "results":
                shutil.rmtree(d)
        shutil.copytree(tmp, evals, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".kept-results"))
        for d in glob.glob(os.path.join(kept, "*", "results")):
            shutil.move(d, os.path.join(evals, os.path.basename(os.path.dirname(d)), "results"))
    print("Eval suites written to evals/.")


if __name__ == "__main__":
    main()
