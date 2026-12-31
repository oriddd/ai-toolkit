# Claude Code Setup

Claude Code applies a skill only when it loads it. The marketplace therefore ships routing hooks that tell the model which
skills to load before it writes code, and a definition of done (`completion-gate`) that it must prove before saying a task is
finished.

## Install

```
/plugin marketplace add oriddd/ai-toolkit
/plugin install ai-toolkit-java@ai-toolkit             # or ai-toolkit-python / ai-toolkit-react-native
/reload-plugins
```

Installing a language's plugin also installs `ai-toolkit-general` through plugin dependencies. Task agents and the routing hook
are part of the language plugin.

A language's routing table is injected only when the project is that language (`pom.xml` / `build.gradle(.kts)` / `settings.gradle(.kts)`,
`pyproject.toml` / `requirements*.txt` / `setup.py` / `setup.cfg` / `Pipfile`, or a `package.json` that contains `react-native`).
Detection looks at the project root and one workspace level down (`*/`, `apps/*`, `packages/*`, `services/*`), so
monorepos are routed too. The Java table is also injected in an empty project folder (only README/LICENSE/`.git`), so the
"new service from scratch" route is visible before any build file exists.

## For a whole team

Register the marketplace once in the repository so everyone is prompted to install it:

```
claude plugin marketplace add oriddd/ai-toolkit --scope project     # writes .claude/settings.json — commit it
claude plugin install ai-toolkit-java@ai-toolkit --scope project
```

The settings keys behind this are `extraKnownMarketplaces` and `enabledPlugins`. Each contributor still runs the
install command once (or accepts the trust prompt) — plugins from an external source are not installed from settings alone.

## Update and remove

```
claude plugin marketplace update ai-toolkit          # refresh the catalogue
claude plugin update ai-toolkit-java@ai-toolkit
claude plugin uninstall ai-toolkit-java@ai-toolkit
```

In a session use `/plugin` (Marketplaces / Installed tabs), then `/reload-plugins`. Auto-update is off by default for
third-party marketplaces; enable it per marketplace in `/plugin`.

Plugins are cached by their `version`. A change that does not bump `version` in the plugin's `plugin.json` is **not**
delivered to installed users — CI (`tools/check-versions.sh`) enforces the bump.

## Old copies in `~/.claude` (important)

If you previously copied these skills or agents into `~/.claude/skills` or `~/.claude/agents` (for example by copying them by hand), those copies are **not** updated by the marketplace and they win name lookups:
user-level agents outrank plugin agents, and a bare `Skill("code-structure")` can load the stale copy instead of
`ai-toolkit-java:java-develop` → `references/code-structure.md`. They also double the context cost.

`ai-toolkit-general` warns at session start when it finds such copies. To clean them up safely (dry run first; with
`--apply` they are moved to a timestamped backup folder, nothing is deleted). Each match is marked `[copy]` when it carries
the toolkit's own frontmatter/header, or `[custom?]` when it only shares a name — `--apply` moves only `[copy]` items;
add `--all` to move the others too:

```
S="$(ls -d ~/.claude/plugins/cache/ai-toolkit/ai-toolkit-general/*/ | sort -V | tail -1)scripts/remove-old-copies.sh"
bash "$S"            # list
bash "$S" --apply    # move [copy] items to ~/.claude/ai-toolkit-old-copies-backup-<timestamp>/
```

Only move copies you did not customise: an old copy you edited yourself is still marked `[copy]`.

## Context budget

Every installed skill and agent adds its description to the session's skill listing, which Claude Code caps at about 1 % of the
context window. There are only ten skills, but agents count too, so still **install only the languages you use**.

Skill *bodies* are not part of this budget: `SKILL.md` loads when the skill is invoked, and a topic in `references/` loads only
when it is read.

## Windows

The hooks are bash scripts. Use Git for Windows (Git Bash) or WSL, keep `python3` (3.8 or newer recommended; the commit guard's parser needs 3.7+) on `PATH` — not the
Microsoft Store alias — and let the repo's `.gitattributes` keep LF line endings (`git config core.autocrlf input` if you
cloned with CRLF). Without bash the hooks fail non-blocking and the commit guard is silently off. Verify with
`bash tools/test-hooks.sh` from a clone of this repository.

## What the commit guard does and does not do

`ai-toolkit-general` registers a `PreToolUse` hook that asks for confirmation, in Claude's Bash tool, before:

- **commits and history rewrites:** `git commit|push|tag|rebase|merge|cherry-pick|am|revert`, `git reset --hard|--merge|--keep|--soft`
  (and a reset to a commit such as `HEAD~1`), `git pull --rebase`, `git branch -f`, `git checkout -B`, `git switch -C`,
  `git commit-tree|update-ref|filter-branch|filter-repo|fast-import|send-email`, `git subtree add|merge|pull|push`,
  `git svn dcommit`, `git submodule foreach <risky command>`;
- **stashing:** `git stash` / `push` / `save` / `pop` / `apply` / `drop` / `clear` (`list` and `show` are fine);
- **GitHub writes:** `gh pr create|merge|review|ready|close|reopen|comment|edit`, `gh release create|upload|edit|delete`,
  `gh repo create|delete|edit|rename|archive|sync|fork`, `gh workflow run|enable|disable`, issue/secret/variable writes,
  and `gh api` calls that write;
- **publishing:** `npm|yarn|pnpm|bun publish|version` (also with `--prefix`/`-r`), `yarn npm publish`, `mvn`/`mvnw(.cmd)`
  `release:*|deploy`, Gradle `publish*` tasks (not `publishToMavenLocal`), `twine upload` (also `python -m twine upload`, `uv run|uvx|pipx run|poetry run twine upload`), `poetry|cargo|uv|hatch|flit publish`;
- **launchers:** the command after `find|fd -exec|-execdir|-ok|-x` is checked like a top-level command (`find . -exec git commit …`).

- **destructive housekeeping and config:** `git reflog expire|delete`, `git gc --prune`, `git worktree remove|prune`,
  `git remote add|remove|rename|set-url|prune`, and `git config` writes (reads such as `--get`, `--list` or a single key are fine);
- **`--continue`:** `git rebase|cherry-pick|merge|revert --continue` creates the commit, so it asks.

A flag such as `--abort`, `--skip`, `-h` or `--dry-run` makes a command safe only when it really is that flag (not an option
value like `git commit -m "--abort"`). The parser handles multi-line commands, quoted paths, comments, heredocs, `bash -c`,
`| sh`, wrappers like `sudo`/`env`/`watch`, and git aliases. It is a **best-effort safety net, not a security boundary**: it
cannot see variable indirection, scripts that commit internally, other tools, or anything outside Claude's Bash tool, and it
needs `python3` 3.7+ — otherwise a smaller pure-bash parser applies (no heredoc, alias or `$(…)` handling). Known residual gaps:
shell variable indirection (`x=commit; git $x`, `git ${CMD:-commit}`), `$(which git) commit` when `python3` is missing, and
scripts or Makefile targets that commit or publish internally are not caught. Two over-asks are accepted on purpose:
`git tag -d` asks (it rewrites tags) and `npm publish --dry-run` asks (only `--help` is exempt). The real controls
are branch protection, server-side rules and a pre-push/commit-msg git hook. It never blocks on its own failure: a bug in the
hook exits 0. Short options are read per subcommand (`-s` takes a value only for merge, rebase and pull, so `git tag -s v1` asks).

**Known residual gaps** (not guarded): `git branch -d`/`-m` renames, `git checkout <branch>` over uncommitted changes, `git update-index`,
`git lfs push`, `git notes` writes, `git replace`, `git submodule update --init`, `git remote update`, editing `.git/` files directly, and
everything done through scripts, Makefiles or IDE tooling.

**Headless runs (`claude -p`).** "Ask" needs someone to answer. In a headless run there is nobody, so a guarded command is
refused even when your prompt asked for it. Run the commit or push yourself afterwards, run the session interactively, or
pass `--permission-prompt-tool <mcp-tool>` so your own tool answers the prompt.

## Tuning the routing

Each language's routing table is `plugins/ai-toolkit-<lang>/hooks/routing.md` (neutral rules:
`plugins/ai-toolkit-general/hooks/routing.md`); keep each under ~400 words, they are injected every session. If a topic is
still skipped, tighten its `when` in `tools/catalogue.json`, which generates the table in `SKILL.md`.
