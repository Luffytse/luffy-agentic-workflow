# The no-comments rule of the Default code standard is on trial

The **Default code standard** says code carries no comments, except three allowed forms (a tool directive with its reason on the same line, a contract line on what a module exports, and an `EXTERNAL:` line naming a constraint from outside the repo) and one purpose line at the top of a runnable script. Unclear code is fixed with a better name, an extracted function, a type or a test. The rule is stricter than the published practice of every source read, all of which allow a comment that says why; that strictness is what the trial tests. It is judged after one or two Milestones of real use in the user's projects, with no fixed count. Decided with the user in [#268](https://github.com/Luffytse/luffy-agentic-workflow/issues/268)'s settled proposal (2026-11-28), planned in Spec [#270](https://github.com/Luffytse/luffy-agentic-workflow/issues/270).

This is its own record, apart from [ADR 0018](0018-each-repo-builds-its-own-code-standard-from-a-language-neutral-default.md), so that the trial's outcome replaces one small record.

## Considered options

- **A fourth comment form for a security reason:** a security rule in the repo's own code is held by a test, and a security fact about an outside system uses `EXTERNAL:`.
- **A fourth comment form for a regular expression:** the user chose a name and a test for a pattern instead.
