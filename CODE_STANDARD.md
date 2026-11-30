# Code standard

Every thread that writes or reviews a script or a skill file in this repo follows this page. **Scripts** (the sections from "Code explains itself" to "Changes"): mostly this repo's CI tooling under `scripts/` and its tests, plus the few scripts a skill ships (`review_briefs.py`, `snapshot.py`, and the template scripts of `wizard` and `diagnosing-bugs`, which other projects fill in). **Skill files**: every Markdown file under a skill folder.

A line marked **(check)** is held by a program, not a person: a lint rule, the type checker or a script. The project's one check command runs them all, on the writer's machine and in CI, and a failure blocks the merge. Such a line has no exceptions. Every other line is held in review and gives its reason.

Setup wrote this page from a default, and it is this repo's own from then on. A rule this repo adds or changes is written in the section it fits, and a number it changes is changed in the line itself.

Built from the default of 2026-11-30.

The check command: not set yet. CI runs `scripts/check-plugin.sh`, `scripts/run-tests.sh` and `claude plugin validate .` today; none of them holds a **(check)** line of the scripts part. The first checks Ticket writes the one command here. Until then a reviewer holds every **(check)** line as it holds every other line, except the two of "Skill files" that `scripts/check-plugin.sh` holds today: the name equals its folder, and the skill file size.

## Code explains itself

- A reader can tell what a function does from its name, its parameter names and its types, without opening its body. When the name is not enough, every reader must open the body at each place the function is used, and that costs time or tokens every time.
- A name says what the thing is or does. No one-letter names **(check)**; `_` for a value that is not used passes. No name that would fit anything, such as `data` or `tmp`.
- A number with a meaning has a name: no magic numbers. **(check)**
- A pattern, such as a regular expression, has a name that says what it matches, and a test that lists strings it must and must not match.
- A Python function states the types of its parameters and its return, and no value escapes the type checker. **(check)**
- A function is at most 50 lines and a file at most 500, tests included. **(check)**

## Comments

- Code carries no comments. **(check)** Fix unclear code with a better name, an extracted function, a type or a test.
- Three forms are allowed:
  - A tool directive, with its reason on the same line. The shebang is a tool directive and needs no reason.
  - A contract line on what a module exports, stating a promise the types cannot. It is allowed, never required. Each check in `scripts/check-plugin.sh` has one: its `# <name>: <description>` header, on one line.
  - A line starting `EXTERNAL:` that names a constraint from outside this repo, with a link where one exists.
- A runnable script may carry one purpose line at the top. In Python it is the first line of the module docstring, which the script's `--help` prints.
- A docstring is a comment: past a module's purpose line, a function's docstring is allowed only as a contract line.
- A template script, which a person in another project fills in, may carry comments that tell that reader what to write. They are held in review against the skill that ships the template.
- Tests follow the same rule. A test's name says what it tests.

## Modules

- A script's public surface is its command line. Its tests run it through its interpreter in a subprocess and import nothing from it. **(check)**
- A script imports only the standard library, and no other script of this repo. **(check)**

## Errors and exceptions

These lines cover every way the language reports a failure: an exception, an error value or an exit code.

- Fail where it fails, with a message that names what failed. A failure reported far from its cause costs a search.
- Handle a failure only where you can do something about it; otherwise let it pass up. A failed read is reported as failed, never as empty or zero, because an empty result looks like a real answer.
- Check input where it enters the system. Add no handling for a case that cannot happen: it hides the real path and is never run.
- Outside input reaches a query, a shell, a file path or a page only through the safe interface for it, never by building a string.
- A script prints its result to stdout and every failure to stderr, and exits non-zero when anything failed.

## One home per fact

- Each limit or setting is defined once. Two definitions drift apart.
- Code is the truth for what the system does. A doc holds only what code cannot say, and each fact has one home.
- No secret is committed. Config reads it from the environment. **(check)**

## Tests

- A test fails when the behaviour in its name breaks. A test that cannot fail proves nothing.
- A test reaches a module through its public surface, so it survives a restructuring.
- The expected value comes from the requirement, not from the code under test.
- A test gives the same result every run: no retry, no sleep, and no real clock or network unless the test is about them.
- Every script except a template has a `test*` file under `scripts/`, which `scripts/run-tests.sh` runs; no test file sits inside a skill folder.

## Changes

- Restructuring and behaviour change travel in separate pull requests, so each can be reviewed and reverted alone.
- Search for an existing helper before writing a new one.

## Skill files

- A skill is a folder under `plugins/dev-skills/skills/` holding a `SKILL.md`. Its `name` is 1 to 64 lowercase letters, digits and hyphens, with no leading, trailing or double hyphen, and equals the folder name. **(check)**
- Its `description` is 1 to 1,024 characters **(check)**: what the skill does, in the imperative, then "Use when" and its triggers, one per branch as `writing-for-agents` says. It names the outcome, not the steps: an agent that reads a list of steps in the description follows the list and does not read the skill.
- Frontmatter holds only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`, and Claude Code's `disable-model-invocation`, `user-invocable` and `argument-hint`. **(check)**
- A skill file stays within the skill file size of the Boundary record (`docs/dev-skills/boundaries.md`). **(check)**
- Detail moves to a reference file one level below `SKILL.md`, which links it with a line saying when to read it.
- A rule gives its reason when the agent must judge a case the rule does not name; a plain step gives none.
- No MUST, NEVER or ALWAYS in capitals: a hard rule names its check or gives its reason in a few words.
- How to write a skill is `writing-for-agents`. This repo's rules on skill text live in `CLAUDE.md`, `REVIEW.md` and the checks of `scripts/check-plugin.sh`, and how two skills share one rule in `docs/dev-skills/shared-skill-rules.md`; this section points to them and copies none.
- A script inside a skill follows the scripts part. The skill says whether the agent runs the script or reads it, and a script is run through its interpreter.
