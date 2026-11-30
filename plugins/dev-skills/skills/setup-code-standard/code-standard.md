# Code standard

Every thread that writes or reviews code in this repo follows this page.

A line marked **(check)** is held by a program, not a person: a lint rule, the type checker or a script. The project's one check command runs them all, on the writer's machine and in CI, and a failure blocks the merge. Such a line has no exceptions. Every other line is held in review and gives its reason.

Setup wrote this page from a default, and it is this repo's own from then on. A rule this repo adds or changes is written in the section it fits, and a number it changes is changed in the line itself.

Built from the default of 2026-11-30.

The check command: not set yet. This repo writes it here when it has one.

## Code explains itself

- A reader can tell what a function does from its name, its parameter names and its types, without opening its body. When the name is not enough, every reader must open the body at each place the function is used, and that costs time or tokens every time.
- A name says what the thing is or does. No one-letter names **(check)**, and no name that would fit anything, such as `data` or `tmp`.
- A number with a meaning has a name: no magic numbers. **(check)**
- A pattern, such as a regular expression, has a name that says what it matches, and a test that lists strings it must and must not match.
- Where the language has types, no value escapes the type checker, and what a module exports states its types. **(check)**
- A function is at most 50 lines and a file at most 500. **(check)**

## Comments

- Code carries no comments. **(check)** Fix unclear code with a better name, an extracted function, a type or a test.
- Three forms are allowed:
  - A tool directive, with its reason on the same line.
  - A contract line on what a module exports, stating a promise the types cannot. It is allowed, never required.
  - A line starting `EXTERNAL:` that names a constraint from outside this repo, with a link where one exists.
- A runnable script may carry one purpose line at the top.
- Tests follow the same rule. A test's name says what it tests.

## Modules

- A module has a small, explicit public surface. Code outside the module, tests included, uses only that. **(check)**
- Dependencies run one way, with no loops. **(check)**

## Errors and exceptions

These lines cover every way the language reports a failure: an exception, an error value or an exit code.

- Fail where it fails, with a message that names what failed. A failure reported far from its cause costs a search.
- Handle a failure only where you can do something about it; otherwise let it pass up. A failed read is reported as failed, never as empty or zero, because an empty result looks like a real answer.
- Check input where it enters the system. Add no handling for a case that cannot happen: it hides the real path and is never run.
- Outside input reaches a query, a shell, a file path or a page only through the safe interface for it, never by building a string.

## One home per fact

- Each limit or setting is defined once. Two definitions drift apart.
- Code is the truth for what the system does. A doc holds only what code cannot say, and each fact has one home.
- No secret is committed. Config reads it from the environment. **(check)**

## Tests

- A test fails when the behaviour in its name breaks. A test that cannot fail proves nothing.
- A test reaches a module through its public surface, so it survives a restructuring.
- The expected value comes from the requirement, not from the code under test.
- A test gives the same result every run: no retry, no sleep, and no real clock or network unless the test is about them.

## Changes

- Restructuring and behaviour change travel in separate pull requests, so each can be reviewed and reverted alone.
- Search for an existing helper before writing a new one.
