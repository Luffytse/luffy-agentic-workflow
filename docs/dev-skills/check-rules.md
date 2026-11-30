A check is a program that holds a **(check)** line of the code standard (`CODE_STANDARD.md`). These rules say how this repo sets its checks up.

## Rules for every check

- **A rule blocks or it is off.** There is no warning level. A warning passes, so an agent merges and the warning stays. A doubtful rule is turned on as blocking in one repo, watched for a Milestone, then kept or turned off.
- **A check that can fail with no change in the pull request runs on a schedule.** A new security notice or a dead outside link is not the change's fault. Such a check runs on its own, for example weekly, and opens an issue when it fails.
- **One check command runs every check**, and it is the same command on the writer's machine and in CI.
- **Every check starts with a count file that may only shrink.** New and changed code must pass; old code is cleaned as it is touched.
- **A failure message names the fix**, with the file and line, one line per failure.
- **A directive that silences a check states its reason on the same line.**
- **A check the repo wrote itself has a planted violation** that proves the check still fails.

## What each check must catch

- **Comments:** any comment in a script that is not one of the three allowed forms or a script's one purpose line. The shebang, the first line of a Python module docstring and a check's one-line `# <name>: <description>` header in `scripts/check-plugin.sh` pass; template scripts are not checked. The message names the fix: rename it, extract a named function, or add a type or a test.
- **Names and types:** a one-letter name other than `_`, a magic number, a Python function whose parameters or return carry no type, and any error of the type checker.
- **Size:** a function or a file over the code standard's size line.
- **Modules:** a test that imports a script, and a script that imports anything but the standard library or imports another script of this repo.
- **Secrets:** a secret in the change.
- **Skill frontmatter:** a `name` off the form the code standard gives, a `description` outside the length the code standard gives, and a frontmatter key not on the code standard's list. A name that differs from its folder and a skill file over the size limit are caught today by `skill-name-matches-folder` and `skill-file-size`.
- **Skill triggers:** no model is run. Each skill has a list of its own phrases, kept beside the check. Each phrase ranks its own skill's description first against every other description, and no two descriptions nearly collide. A skill's list also holds phrases that belong to another, named skill, and that owner ranks first for each of them. The check fails on any phrase that ranks a skill other than its owner first. Until it is built, the `REVIEW.md` line "skill descriptions do not collide" holds the rule.

## Checks around the code

- CI ends in one final job that fails when any check failed or did not run. The merge step reads that one job.
- On a schedule: secrets in old history, and links to outside sites.
