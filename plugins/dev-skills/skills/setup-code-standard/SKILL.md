---
name: setup-code-standard
description: "Build a repo's code standard, check rules and starting review lines from the plugin's defaults, in a walk-through with the user. Use when the user wants a code standard for a repo, `setup-dev-skills` offers it, or the defaults changed and a repo's pages need a rerun."
---

# Set up the code standard

Build three files in a repo from the templates beside this file. Each becomes the repo's own: after the walk-through the repo adds a rule in the section it fits and changes a number in the line itself.

| Template | Becomes | Read by |
| --- | --- | --- |
| [code-standard.md](code-standard.md), the Default code standard | `CODE_STANDARD.md` at the repo root, beside `REVIEW.md`, where a reader who does not use these skills looks for it | every thread that writes or reviews code |
| [check-rules.md](check-rules.md), the check rules (general part) | `docs/dev-skills/check-rules.md`, in the skill docs folder | whoever adds or changes a check |
| [review.md](review.md), the default review lines | `REVIEW.md` at the repo root: Important at its default meaning, four Skip lines, three Always check lines for every diff | the review |

The skill runs alone, or as the last step of `setup-dev-skills`. It is one walk-through for every repo, with or without rules of its own. The templates name no language and no tool; the repo picks its own.

This is a prompt-driven skill: explore, propose, let the user decide, then write. **Nothing is written until the user approves the drafts (step 4).**

## Process

### 1. Read the repo

Read whatever exists; assume nothing:

- **What it is**: its languages, what it builds, and the checks it runs today (lint and type settings, test commands, CI jobs, hooks), with any command that runs them all.
- **Existing code standard**: `CODE_STANDARD.md`, and any other file or section that states how code is written here (a standards, style or contributing file, a section of the root agent file). Note each path.
- **`REVIEW.md`** at the repo root: each line of its Important, Skip and Always check sections.
- **`docs/dev-skills/check-rules.md`**: does it exist?
- **The root agent file**: the file holding the `## Agent skills` block (`setup-dev-skills` picks it). Does its agent read imports? Does it already import or name the code standard page?
- **`docs/dev-skills/index.md`**: does it exist, and which of these files does it list?
- **Facts the walk will cite**: what a line's reason needs, read from the code (for example the longest functions and files against the size line, how many comments the code carries, whether a dependency loop exists).

Done when each item is a fact or "none".

### 2. Pick what to walk

- **First run**: `CODE_STANDARD.md` is missing, or has no date line (`Built from the default of <date>.`). Walk every line of all three templates.
- **Rerun**: read the date line of the repo's `CODE_STANDARD.md`, then [template-notes.md](template-notes.md). Walk only the lines that the notes dated after that date name, plus what the user wants to change, with the repo's files as they are now as the base. A file of the three that the repo lacks is walked whole. With no newer note and nothing the user wants to change, report "no change" for the three files and go to step 6.

Done when the list of lines to walk is fixed.

### 3. Walk section by section

Take the code standard first, one section at a time: the opening paragraphs, then each `##` section. For each template line in the list, propose **keep**, **change**, **drop** or **add**, each with a reason taken from the repo: a file, a setting, a count from step 1. A number is changed in the line itself.

**Existing rules are one more input.** A rule of the repo's own that the template lacks is proposed as an add in the section it fits. Where a rule of the repo's own and a template line disagree, show both and the user decides.

The user answers per section. Record each answer, then go to the next section. The check command line takes the repo's one command when it has one that runs every check; otherwise it keeps "not set yet".

Then walk the check rules page and the review file the same way, section by section:

- **Check rules**: each item of "What each check must catch" follows the code standard as walked: a **(check)** line dropped drops its item, and a number changed (the size line) is changed here too. The repo's existing checks are input.
- **`REVIEW.md`**: with none in the repo, propose the template. With one, draft a combined file: every line of the repo's own is kept as it is unless the user drops it, each default line is proposed beside the repo's lines, and the repo's Important stays (the template's Important only where the repo has none). Each Skip line and Always check line keeps the form the template gives it.

The three files agree when every **(check)** line has its item on the check rules page, and each Skip line and Always check line names only what the code standard and the check rules state.

Done when every walked line has the user's answer and the three files agree.

### 4. Draft and approve

Show each file as a draft: whole for a new file, as a diff against the repo's file otherwise. Show with them every other change step 5 makes: the old code standard file to remove, the agent file change and the docs index lines. Let the user edit. **Write nothing before the user approves.**

Done when the user has approved the drafts, or approved "no change".

### 5. Write

Write only what the user approved:

- **`CODE_STANDARD.md`** at the repo root. Its date line is the date line of [code-standard.md](code-standard.md), which names the newest note; on a rerun this updates the page's date.
- **`docs/dev-skills/check-rules.md`**.
- **`REVIEW.md`** at the repo root.
- **A code standard that lived elsewhere** is combined into `CODE_STANDARD.md` in the walk. Remove the old file only when the user approved its removal, and re-point every link to it (the docs index, the root agent file).
- **Loading**: in the root agent file, after the `## Agent skills` block, add a `## Code standard` section that imports `CODE_STANDARD.md` in that file's import form, so every thread holds the page. Where the file has no import mechanism, the section holds this line instead: "Read `CODE_STANDARD.md` before writing or reviewing code." Leave a section an earlier run wrote as it is.
- **The docs index**: load `docs-index` and apply its contract. `CODE_STANDARD.md` gets a line that says "read when writing or reviewing code", and `docs/dev-skills/check-rules.md` a line that says "read when adding or changing a check". `REVIEW.md` gets its line if the index lacks one.

Done when every approved file is written and the index lists the new pages.

### 6. Offer the first checks Ticket

When the check command line of `CODE_STANDARD.md` still reads "not set yet", search the tracker (the tracker doc's **List issues** operation) for an open issue titled "Build the code checks". With none, offer to file it as the first Ticket that builds the checks, drafted from the repo's check rules page: the one check command, a check for each item of "What each check must catch" the page keeps, each starting from a count file, a planted violation for each check the repo writes, the checks around the code, and writing the command into the code standard's check command line. Show the draft, and publish it with the tracker doc's **Create an issue** operation only on the user's yes. A repo with no tracker doc gets the draft to file by hand.

**Until that Ticket is built, the (check) lines are held in review.** The Skip list skips only what the check command enforces, so with no command a reviewer holds every **(check)** line as it holds every other line. Tell the user so.

Done when the Ticket is filed, declined, or found already open.

### 7. Report

Tell the user which files changed, whether the old code standard file was removed, the agent file change, and the checks Ticket. Then, when `setup-dev-skills` started this skill, go back to its last step.

## Changing a template

The templates and [template-notes.md](template-notes.md) are one record. A change to any of the three templates adds a dated note to `template-notes.md` naming each line added, changed or dropped, and sets the date line of `code-standard.md` to the note's date, so a rerun in every repo finds what is new.
