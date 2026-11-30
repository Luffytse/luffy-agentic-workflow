# Review rules

## Important

Important stays at the default meaning in `review-rounds`.

## Skip

- Anything the repo's check command enforces.
- A naming, structure or style preference that no line of the code standard states.
- A request to add a comment or a doc.
- A risk that needs a future change to matter.

## Always check

- **A description left stale** (files: all; from the default review lines): a changed behaviour whose doc, README or `EXTERNAL:` comment still says the old thing.
- **A test that cannot fail** (files: all; from the default review lines): a test that still passes when the behaviour in its name is broken. The reviewer shows it by breaking the behaviour and running the test.
- **A change that loosens a check** (files: all; from the default review lines): an edit to a check's settings, a count file going up, or a new silencing directive, unless the Ticket asks for it.
