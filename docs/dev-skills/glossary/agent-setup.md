# Agent setup

The labels and records a repo keeps so the skills can work in it, the code standard it builds, and the Door call they read. Each entry says what a word means; the rule's steps stay with the skill or doc it names.

## Language

**Repo label**:
A label the repo records in the **Repo labels** table of its `docs/dev-skills/triage-labels.md`, with a one-line "when it applies" (this repo's table is empty). It is not a triage role; builders read none and it routes no work. The doc's **Repo labels** section holds the rule that applies it, which `triage`, `to-spec`, `to-tickets` and `review-rounds` follow; `setup-dev-skills` records the table.
_Avoid_: custom role

**`next-release`**:
The triage label doc's role marking an issue that the next Release planning takes first among the waiting issues, after severe ones and while the size has room. `triage` alone sets it; `release` takes marked issues (a severe one past the size) and clears the mark from each it takes, so no skill parses another skill's records for this (ADR 0012).

**Boundary record**:
A repo's `docs/dev-skills/boundaries.md`, written with the user by `setup-dev-skills`: which irreversible actions agents may take, which actions need the user's approval and the resource budget (the three the user is asked), the check-in interval and the form of a Milestone's membership label (written as defaults, the user edits the file), plus any limits of the repo's own. It is the only record of boundaries (a Milestone issue holds none), and `merging` reads it, as an empty one when there is none, to decide whether a pull request goes to the user (ADR 0004).
_Avoid_: permissions file, policy

**Door**:
How hard a change is to walk back. A **one-way door** is a change that reverting its commits would not fully undo, anything outside git included; a **two-way door** is one a revert does undo. The `pr` skill records the call as `**Door:**`; whether a one-way door is an agent merge is the Boundary record's alone, applied by `merging` (ADR 0004).
_Avoid_: risk level

### Code standard

**Code standard**:
A repo's own page of how its code is written, `CODE_STANDARD.md` at the repo root, which every thread that writes or reviews code follows. Each line is either held by a **Code check** with no exceptions (marked **(check)**) or held in review with its reason. Built in the **Standard walk-through** and the repo's own from then on (ADR 0018).
_Avoid_: coding standards, style guide

**Default code standard**:
The language-neutral template the plugin ships, from which every repo's **Code standard** is built. It names no language and no tool, and each change to it is recorded as a dated note so a repo can tell what is new since its page was built. Owned by `setup-code-standard`.
_Avoid_: base standard

**Code check**:
A program, such as a lint rule, the type checker or a script, that holds a **(check)** line of the **Code standard**: it blocks the merge when the line is broken, and the line has no exceptions. A repo builds its own; the plugin ships none. Named apart from the Build check, the Main check and the Plugin version check.
_Avoid_: lint (too narrow), check (alone)

**Check rules**:
A repo's page of how its **Code checks** are set up and what each must catch, `docs/dev-skills/check-rules.md`, built from the plugin's general part in the **Standard walk-through**. Read by whoever adds or changes a check, not by every thread.

**Count file**:
A file holding how many old breaks of a rule a **Code check** still lets through; the count may only go down, so new and changed code passes the rule and old code is cleaned as it is touched. A count going up loosens the check.
_Avoid_: baseline, allowlist

**Standard walk-through**:
The one process, the same for a repo with or without rules of its own, in which the agent and the user build the repo's **Code standard**, **Check rules** and the starting Skip and Always check lines of its `REVIEW.md` from the plugin's defaults, section by section, with a reason from the repo for each proposal and nothing written before the user approves. A rerun walks only what the default changed since the page's date, plus what the user wants to change. Run by `setup-code-standard`.
_Avoid_: setup interview
