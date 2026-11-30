# Each repo builds its own code standard from a language-neutral default

The plugin ships a **Default code standard**, the general part of the **Check rules** and default review lines, all naming no language and no tool. Each repo builds its own **Code standard** page from them in a **Standard walk-through** with the user, and the page is the repo's own from then on. The page is `CODE_STANDARD.md` at the repo root, the second exception, after `REVIEW.md`, to [ADR 0011](0011-skill-files-live-in-docs-dev-skills.md)'s rule that the files the skills require live in `docs/dev-skills/`. A line marked **(check)** is held by a **Code check** and has no exceptions; every other line is held in review and gives its reason. A language section of the check rules arrives later, by an issue from a project that has used its own set for several Milestones. Decided with the user in [#268](https://github.com/Luffytse/luffy-agentic-workflow/issues/268)'s settled proposal (2026-11-28) and planned in Spec [#270](https://github.com/Luffytse/luffy-agentic-workflow/issues/270) (2026-11-29); built by Ticket [#271](https://github.com/Luffytse/luffy-agentic-workflow/issues/271).

## Why

- **Reviewers repeated the same comments** from pull request to pull request, at a token cost each time, and rules a program could hold were held by a reviewer. The builder had no written rule of how code is written, and the reviewer had twelve judgement-call smells.
- **A page per repo, not a standard only in the plugin.** In a real repo some lines apply, some do not, and some rules are added; a repo's own page holds that, and a wrong default is cheap to change in one repo.
- **Language-neutral.** The skill set serves projects in any language; each project picks its tools and writes its checks.
- **At the repo root.** The user's reason (2026-11-29): "just in case anyone else that doesn't use my skill, right? They will also understand what is our coding standard here." The check rules page stays in `docs/dev-skills/`, since only someone building a check reads it.
- **A rule with no exceptions belongs in a check**, and a rule with exceptions is a guideline with its reason: that is the split between the **(check)** lines and the others.

## Considered options

- **The standard only in the plugin:** one text for every repo, with no room for a repo's own rules or numbers.
- **The page in `docs/dev-skills/`:** it follows ADR 0011, but a reader who does not use these skills would not find it.
- **A copy of the default kept in each repo, or no record, for a rerun:** the user chose a date line on the page and dated notes kept beside the templates, so a rerun walks only what changed since (2026-11-29).

## Consequences

- `setup-dev-skills` no longer writes `REVIEW.md`; `setup-code-standard` owns the review template and may draft a combined file, writing only what the user approves.
- The plugin ships rules and never a check script; each repo's first checks Ticket builds them, and until then review holds the **(check)** lines.
- The comment rule of the default is on trial, recorded apart in [ADR 0019](0019-the-no-comments-rule-is-on-trial.md).
