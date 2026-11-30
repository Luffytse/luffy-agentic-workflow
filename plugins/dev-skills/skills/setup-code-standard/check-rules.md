A check is a program that holds a **(check)** line of the code standard. These rules say how a repo sets its checks up.

## Rules for every check

- **A rule blocks or it is off.** There is no warning level. A warning passes, so an agent merges and the warning stays. A doubtful rule is turned on as blocking in one repo, watched for a Milestone, then kept or turned off.
- **A check that can fail with no change in the pull request runs on a schedule.** A new security notice or a dead outside link is not the change's fault. Such a check runs on its own, for example weekly, and opens an issue when it fails.
- **One check command runs every check**, and it is the same command on the writer's machine and in CI.
- **Every check starts with a count file that may only shrink.** New and changed code must pass; old code is cleaned as it is touched.
- **A failure message names the fix**, with the file and line, one line per failure.
- **A directive that silences a check states its reason on the same line.**
- **A check the repo wrote itself has a planted violation** that proves the check still fails.

## What each check must catch

- **Comments:** any comment that is not one of the three allowed forms or a script's one purpose line. The message names the fix: rename it, extract a named function, or add a type or a test.
- **Names and types:** a one-letter name, a magic number, a value that escapes the type checker, and an export with no stated types.
- **Size:** a function over 50 lines and a file over 500, or the repo's own numbers.
- **Modules:** an import that reaches past a module's public surface, and a dependency loop.
- **Secrets:** a secret in the change.

## Checks around the code

- The lockfile matches the dependency list.
- CI ends in one final job that fails when any check failed or did not run. The merge step reads that one job.
- On a schedule: known security notices for dependencies, secrets in old history, and links to outside sites.
