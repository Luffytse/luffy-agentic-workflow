#!/usr/bin/env python3
"""Write the Finder briefs of a review Round, one complete Markdown file per agent, from the skill's own brief files.

Usage:
  review_briefs.py round1 --level quick|standard|deep --base <ref> --out <dir>
                   [--head <ref>] [--repo <dir>] [--spec <file>] [--standards <file>] [--earlier <file>]
                   [--design <file>] [--angle <name>] [--ordered <file>]
  review_briefs.py ticket --base <spec branch> --head <ticket branch> --out <dir> [the same options, no --level]
  review_briefs.py fixed  --level quick|standard|deep --base <fixed point> --out <dir> [the same options as round1]
  review_briefs.py later  --level quick|standard|deep --round 2|3 --base <last Round's head> --out <dir>
                   [--head <ref>] [--repo <dir>] [--spec <file>] [--standards <file>] [--earlier <file>] [--design <file>]
  review_briefs.py verify [--for round1|later|ticket|fixed] [--round 2|3] [--level ...] --base <ref> --out <dir>
                   [--reports <dir>] [--head <ref>] [--repo <dir>] [--spec <file>] [--earlier <file>] [--design <file>]
                   [--standards <file>] [--angle <name>] [--ordered <file>] [--fixes-confirmed]
  review_briefs.py disputes --level quick|standard|deep --round 2|3 --base <last Round's head> --out <dir>
                   --disputes <file> [--head <ref>] [--repo <dir>] [--spec <file>] [--standards <file>]
                   [--earlier <file>] [--design <file>] [--angle <name>] [--ordered <file>]

verify and disputes take every option the Round's own kind takes, so the thread passes the Round's arguments again
unchanged; an option they do not use is accepted and ignored (disputes uses --level, --round, --base, --head, --repo,
--out and --disputes; verify ignores --standards, --angle and --ordered).

One subcommand per kind of Round; --base is the ref the Round's diff starts from. round1 writes the briefs for Round 1
of a review at the level Round 0 picked: the standards and spec Finders at quick; plus the adversarial Finder at
standard; plus the security Finder at deep (the table in SKILL.md). Without --spec there is no spec Finder.

ticket is a Ticket check, one Quick Round (SKILL.md, Ticket checks): it writes finder-ticket.md, the one Ticket-check
Finder built as later builds its Finder (both the standards and spec Finders' inputs and briefs), for the Ticket branch
(--head) diffed against the Spec branch (--base); the brief says Ticket check, and its tier is the one in the SKILL.md
table's Ticket check row. --angle is checked and not used.

fixed is a review since a fixed point, Round 1 only: the round1 briefs for `git diff --merge-base <fixed point>` (the
working tree counts, as agentic-review gives it) and `git log <fixed point>..HEAD`, with the untracked new files
(`git ls-files --others --exclude-standard`) listed in the brief and counted for the files' globs.

later is Round 2 or 3: it writes finder-later.md, the one later-Round Finder doing the standards and spec Finders' work
(FINDERS.md, Later-Round Finder): both Finders' inputs and both briefs (the spec brief only with --spec), the diff of
the pull request's new commits since the last Round's head (the command in SKILL.md's pin step, --base standing for
<last-head>), the commits first-parent only, and the new-commits sentence from FINDERS.md. At deep it also holds the
security brief and the spec (DEEP.md). Its tier is the one in the SKILL.md table (premium at deep). With a non-empty
--earlier, the later and ticket briefs also carry the request to report each earlier open Finding as fixed or still
open (FINDERS.md, Later-Round Finder).

disputes is a Round that is the Verifier alone on disputes (VERIFY.md): it writes verifier.md holding the Verifier
brief, the copy rule, the head, the meaning of Important and the Skip list (from REVIEW.md, as for verify), and the
file given as --disputes (the disputed Findings with their disputes, written by the thread, byte for byte) and nothing
else: no diff, spec, design answers or Always check lines.

verify writes the Verifier's brief (verifier.md) for a Round whose Finders have reported; --for names the Round as the
subcommands above do (default round1; ticket needs no --level; later takes --round and --level, round 2 by default, and
the Round is named in the brief). Each Finder brief names the file its Finder writes its report to, `<out>/reports/<finder>.md`
(the Finder also returns the report as its final message; the Finder briefs and the file rule are in FINDERS.md).
--reports is the directory holding one file per Finder of the Round, named <finder>.md with the Finder as the table in
SKILL.md names it: standards, spec (only with --spec), adversarial (standard and deep), security (deep); for later, one
later.md; for ticket, one ticket.md. It defaults to <out>/reports, so the thread passes it only for reports kept elsewhere. A Finder that could not
write its file said so in its final message, and the thread saves that message there. Then every report is checked
against the Report format (FINDERS.md): it must hold one or more Findings in the Finding format (a heading and every
field line of the format) or a line saying nothing found (its first words "nothing found", "no issues found", "no findings found" or "no
candidates found", any case, optional leading punctuation, then the end of the line or ":", "." or " - " (also an en or
em dash) and a short explanation), and any notes after the last Finding or the nothing-found line under
one "## Notes" heading. Any other heading (a section label, "### (a) ...") is off the format, as are a second "## Notes" and a
Finding after "## Notes". Notes are not Findings: a report whose only content is nothing found plus notes counts as
nothing found. A report of a Finder the arguments leave out (spec.md without --spec, adversarial.md at quick) stops the
script with exit 2 naming it: verify takes the Round's own --level and --spec (and --round, --for). Only a missing or
empty report stops the script (exit 3), with every such Finder named and nothing written; the thread asks that Finder
again. An off-format report does not stop it: every problem of every such report is collected, the report goes into the
Verifier's brief as written, a note at the top of the brief names each such Finder and what is off in its report
(VERIFY.md, Noted reports), and the same warning is printed on stderr. An off-format report counts as a candidate source,
so a Round whose only report is off-format still writes a brief. Every report goes into the brief byte for byte, in a code fence under a heading naming its
Finder. The brief also holds the
Verifier brief, copy rule and Report format (VERIFY.md, FINDERS.md), the Finding format, the Round values, the spec, the design
answers, the earlier open Findings with their disputes (--earlier), the meaning of Important and the Skip list, and
only the Always check lines whose name a candidate's Bug class matches (same words, ignoring case and punctuation, or
one containing the other), with the review-record meaning. When every report is "nothing found" and --earlier is
absent or empty, no Verifier runs: nothing is written, any old verifier.md is removed, and the output says so. For
later and ticket, --fixes-confirmed says the Finder's report gives every earlier open Finding as fixed and none is
disputed: then a Round whose report raises nothing new (no Finding, not off-format) also writes no brief, though
--earlier is given. Without it, a non-empty --earlier still sends the Round to a Verifier; with a new candidate the
brief holds every earlier open Finding from --earlier either way. --fixes-confirmed with round1 or fixed is a usage
error (exit 2): in Round 1 every earlier open Finding goes to a Verifier. The
Verifier's tier (premium at Deep) is in the printed line. The brief names <out>/reports/verifier.md for the Verifier's
report, as each Finder brief names its file.

Inputs the thread passes, all files: --spec (the spec's text), --standards (a list of standards files, one path per
line, relative to --repo), --earlier (the earlier open Findings with their disputes), --design (the design answers),
--angle, a name from the adversarial angle list in FINDERS.md (default: the first, "Bugs and edge cases"), and
--ordered, the Ordered changes list the thread wrote (SKILL.md): the adversarial brief gets it under the Ordered changes
brief of FINDERS.md, on whatever angle, and no other brief does; a blank file means no list, and the
adversarial brief is then the one written without --ordered. It is read only where an adversarial Finder runs (round1 and
fixed at standard and deep) and ignored by every other kind and level.
Round values come from git: the diff command, commit list and head. From the repo it reads, when present, REVIEW.md
(the meaning of Important, the Skip list, the Always check lines, each `- **<Bug class>** (files: `glob`; from ...): ...`, `(files: all)` for every diff),
docs/dev-skills/boundaries.md (the Boundary record), docs/dev-skills/index.md (the docs index) and CODE_STANDARD.md
at the repo root; each absent one falls back to the skill's default. CODE_STANDARD.md is added to the standards brief once,
listed in --standards or not, and the smell baseline is left out where it exists.

Every brief sentence is cut out of the skill's brief files (FINDERS.md, DEEP.md, SKILL.md here; the review-record and
docs-index skills beside this one) when the script runs; none is copied into it. A section it cannot find stops it
with a message naming the section (exit 3) and nothing is written. --out must be outside the work tree; the script
replaces the finder-*.md (verify and disputes: verifier.md) files already there, removes any <finder>.md report left in
<out>/reports (it makes no such directory; a Finder makes it when it writes), and writes nothing else anywhere.
The verify and disputes briefs also name <out>/reports/verifier.md as the file the Verifier writes its report to (it also
returns it); a verify or disputes run removes an old verifier.md report there. It calls only `git`.

Exit 0 written, 2 usage error, 3 a section could not be found or a Finder report is missing or empty (verify; an off-format report exits 0 with a warning). Prints one line per file: file, role, tier.
"""
import argparse
import fnmatch
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
SKILLS = HERE.parent

# Kinds of changed file that are not code: the smell baseline applies only when a changed file is none of these
# and the repo has no code standard page.
NOT_CODE = {".md", ".markdown", ".txt", ".rst", ".adoc", ".csv", ".json", ".yaml", ".yml", ".toml", ".ini", ".lock",
            ".svg", ".png", ".jpg", ".jpeg", ".gif", ".pdf"}
CODE_STANDARD = "CODE_STANDARD.md"  # at the repo root: read as a standards file, and the smell baseline is left out
LEVELS = ("quick", "standard", "deep")
# Who runs at Round 1, by level: the table in SKILL.md.
ROLES = {
    "quick": ("standards", "spec"),
    "standard": ("standards", "spec", "adversarial"),
    "deep": ("standards", "spec", "adversarial", "security"),
}


class MissingSection(Exception):
    pass


class Usage(Exception):
    pass


class BadReports(Exception):
    pass


# ---- cutting text out of the skill files ----

def read_skill_file(rel):
    path = SKILLS / rel
    try:
        return path.read_text()
    except OSError:
        raise MissingSection("file %s" % rel)


def headings(text):
    """(line index, level, heading line) for each Markdown heading; a line inside a code fence is never one."""
    out, fence = [], False
    for i, line in enumerate(text.splitlines()):
        if line.startswith("```"):
            fence = not fence
            continue
        m = None if fence else re.match(r"^(#+) ", line)
        if m:
            out.append((i, len(m.group(1)), line))
    return out


def section(text, prefix, name):
    """The heading starting with prefix and everything under it, up to the next heading of the same or higher level."""
    lines, hs = text.splitlines(), headings(text)
    for n, (i, level, line) in enumerate(hs):
        if line.startswith(prefix):
            end = len(lines)
            for j, lvl2, _ in hs[n + 1:]:
                if lvl2 <= level:
                    end = j
                    break
            return "\n".join(lines[i:end]).rstrip("\n")
    raise MissingSection(name)


def heading_of(text, prefix, name):
    for _, _, line in headings(text):
        if line.startswith(prefix):
            return line
    raise MissingSection(name)


def quoted(text, label, name):
    """The text after `<label>: "` up to the quote that ends a line, which may run over several lines."""
    m = re.search(r"^" + re.escape(label) + r': "(.*?)"$', text, re.S | re.M)
    if not m or not m.group(1).strip():
        raise MissingSection(name)
    return m.group(1)


def tier(text, prefix, name):
    m = re.search(r"\((cheap|regular|premium)\b", heading_of(text, prefix, name))
    if not m:
        raise MissingSection("tier of the " + name)
    return m.group(1)


def strip_front_matter(text):
    m = re.match(r"^---\n.*?\n---\n", text, re.S)
    return text[m.end():].strip() if m else text.strip()


class Rules:
    """Everything the briefs say, cut from the skill files at run time."""

    def __init__(self):
        finders = read_skill_file("review-rounds/FINDERS.md")
        deep = read_skill_file("review-rounds/DEEP.md")
        skill = read_skill_file("review-rounds/SKILL.md")
        self.shared = quoted(finders, "Shared brief", "shared brief")
        self.copy_rule = quoted(finders, "Copy rule", "copy rule")
        m = re.search(r'^The standards, spec and later-Round Finders also get .*? with: "(.*)"$', finders, re.M)
        if not m:
            raise MissingSection("earlier-Findings line")
        self.earlier_line = m.group(1)
        m = re.search(r'^When earlier open Findings are passed in, .*? get: "(.*)"$', finders, re.M)
        if not m:
            raise MissingSection("fixed-or-still-open request")
        self.fixed_or_open = m.group(1)
        self.format = section(finders, "## Finding format", "Finding format")
        self.report_format = section(finders, "## Report format", "Report format")
        self.report_file = quoted(finders, "Report file", "report file rule")
        if "<report path>" not in self.report_file:
            raise MissingSection("path place in the report file rule")
        self.smell = section(finders, "### Smell baseline", "Smell baseline")
        self.drift = section(finders, "### Docs index drift", "Docs index drift")
        std = section(finders, "## Standards Finder", "Standards Finder")
        self.standards_brief = quoted(std, "Brief", "Standards Finder brief")
        self.spec_brief = quoted(section(finders, "## Spec Finder", "Spec Finder"), "Brief", "Spec Finder brief")
        adv = section(finders, "## Adversarial Finder", "Adversarial Finder")
        self.adv_brief = quoted(adv, "Brief", "Adversarial Finder brief")
        if "<angle>" not in self.adv_brief:
            raise MissingSection("angle place in the Adversarial Finder brief")
        if "Angles:" not in adv:
            raise MissingSection("Adversarial Finder angle list")
        self.angles = [(m.group(1), m.group(2)) for m in
                       re.finditer(r"^- \*\*(.+?)\*\*: (.*)$", adv.split("Angles:", 1)[1], re.M)]
        if not self.angles:
            raise MissingSection("Adversarial Finder angle list")
        self.ordered_brief = quoted(adv, "Ordered changes brief", "Ordered changes brief")
        self.security_brief = quoted(section(deep, "## Security Finder", "Security Finder"), "Brief",
                                     "Security Finder brief")
        m = re.search(r"Without it, (\*\*Important\*\* means.*)$", skill, re.M)
        if not m:
            raise MissingSection("default meaning of Important")
        self.important_default = m.group(1)
        self.record_terms = section(read_skill_file("review-record/SKILL.md"), "## Terminology",
                                    "review-record Terminology")
        self.index_contract = strip_front_matter(read_skill_file("docs-index/SKILL.md"))
        if not self.index_contract:
            raise MissingSection("docs-index contract")
        verify = read_skill_file("review-rounds/VERIFY.md")
        self.verifier_brief = quoted(verify, "Brief", "Verifier brief")
        self.verifier_report_file = quoted(verify, "Report file", "Verifier report file rule")
        self.noted_reports = quoted(verify, "Noted reports", "Verifier note on off-format reports")
        if "<report path>" not in self.verifier_report_file:
            raise MissingSection("path place in the Verifier report file rule")
        m = re.search(r"on the (cheap|regular|premium) tier \((cheap|regular|premium) at Deep\)", verify)
        if not m:
            raise MissingSection("Verifier tier")
        self.verifier_tiers = m.groups()
        self.format_level = len(re.match(r"#+", re.search(r"^#+ .*$", self.format.split("```", 1)[1], re.M)
                                         .group(0)).group(0)) if "```" in self.format else 0
        self.format_fields = re.findall(r"^- ([^:(]+?)(?: \([^)]*\))?:", self.format, re.M)
        if not self.format_level or not self.format_fields:
            raise MissingSection("Finding format fields")
        m = re.search(r'In Rounds 2 and 3, add: "(.*?)"', finders)
        if not m:
            raise MissingSection("new-commits sentence for Rounds 2 and 3")
        self.later_sentence = m.group(1)
        m = re.search(r"`(git log -p [^`]*<last-head>[^`]*)`", skill)
        if not m:
            raise MissingSection("later-Round diff command")
        self.later_diff = m.group(1)
        section(finders, "## Later-Round Finder", "Later-Round Finder")
        row = re.search(r"^\| Rounds 2 and 3[^\n]*$", skill, re.M)
        m = row and re.search(r"\((cheap|regular|premium); (cheap|regular|premium) at Deep\)", row.group(0))
        if not m:
            raise MissingSection("tier of the later-Round Finder")
        self.later_tiers = m.groups()
        row = re.search(r"^\| Ticket check[^\n]*$", skill, re.M)
        m = row and re.search(r"Finder[^|]*\((cheap|regular|premium)\)", row.group(0))
        if not m:
            raise MissingSection("tier of the Ticket-check Finder")
        self.ticket_tier = m.group(1)
        self.tiers = {
            "standards": tier(finders, "## Standards Finder", "Standards Finder"),
            "spec": tier(finders, "## Spec Finder", "Spec Finder"),
            "adversarial": tier(finders, "## Adversarial Finder", "Adversarial Finder"),
            "security": tier(deep, "## Security Finder", "Security Finder"),
        }


def angle_text(rules, name):
    """The adversarial brief with the named angle written in, as the skill's list names it."""
    for title, _desc in rules.angles:
        if title.lower() == name.lower():
            return rules.adv_brief.replace("<angle>", title.rstrip("."))
    raise Usage("no angle called '%s'; the angles are: %s" % (name, ", ".join(t for t, _ in rules.angles)))


def drop_items(brief, keep):
    """Drop the lettered items (a), (b)... the skill says to drop; keep is the set of letters to keep.

    The brief's item list is `(a) ...; (b) ...; (c) ...; (d) ... . Sentence after.`; a sentence after the last item
    stays. A brief that no longer has that shape is returned whole.
    """
    parts = re.split(r"(?=\([a-d]\) )", brief)
    prefix, items, tails = parts[0], [], []
    for part in parts[1:]:
        m = re.match(r"\(([a-d])\) (.*?)(;\s*$|\.\s+(?=[A-Z])|\.\s*$)(.*)$", part, re.S)
        if not m:
            return brief
        items.append((m.group(1), m.group(2)))
        tails.append(m.group(4).strip())
    if not items:
        return brief
    kept = ["(%s) %s" % (letter, text) for letter, text in items if letter in keep]
    if not kept:
        return brief
    return prefix + "; ".join(kept) + "." + "".join(" " + t for t in tails if t)


# ---- reading the repository ----

def git(repo, *args):
    try:
        r = subprocess.run(["git", "-C", str(repo), *args], text=True, capture_output=True)
    except OSError:
        raise Usage("git could not be run")
    if r.returncode != 0:
        raise Usage("git %s failed: %s" % (" ".join(args), r.stderr.strip()))
    return r.stdout


def read_text_file(path, what):
    try:
        return pathlib.Path(path).read_text()
    except OSError as e:
        raise Usage("cannot read %s %s: %s" % (what, path, e.strerror))


def review_md_parts(repo):
    """(important, skip, always lines as (text, globs)) from REVIEW.md; each None / empty when absent.

    An Always check line is `- **<Bug class>** (files: `glob`, `glob`; from ...): what to look for`; `(files: all)`
    says it applies to every diff (no globs). A line with no globs and not `all` still applies to every diff, and the
    brief run warns about it (see unscoped)."""
    path = repo / "REVIEW.md"
    if not path.is_file():
        return None, None, []
    secs, name = {}, None
    for line in path.read_text().splitlines():
        if line.startswith("## "):
            name = line[3:].strip()
            secs[name] = []
        elif name is not None:
            secs[name].append(line)
    body = lambda k: ("\n".join(secs[k]).strip() or None) if k in secs else None
    always, cur = [], None
    for line in secs.get("Always check", []):
        if line.startswith("- "):
            cur = [line]
            always.append(cur)
        elif cur is not None and line.strip():
            cur.append(line)
        else:
            cur = None
    lines = []
    for chunk in always:
        text = "\n".join(chunk)
        lines.append((text, re.findall(r"`([^`]+)`", files_scope(text))))
    return body("Important"), body("Skip"), lines


def files_scope(text):
    """The part of a line's `(files: ...)` group before the first `;` ("" when it has no group)."""
    m = re.search(r"\(files: ([^)]*)\)", text)
    return m.group(1).split(";")[0] if m else ""


def unscoped(text):
    """True when an Always check line says neither globs nor `(files: all)`; it still applies to every diff."""
    scope = files_scope(text)
    return not (re.search(r"`[^`]+`", scope) or scope.strip() == "all")


def applies(globs, changed):
    return not globs or any(fnmatch.fnmatch(p, g) for p in changed for g in globs)


def is_code(path):
    return pathlib.PurePosixPath(path).suffix.lower() not in NOT_CODE


# ---- building ----

def fence(text):
    """The text in a code fence longer than any backtick run inside it."""
    ticks = "`" * max(3, max((len(r) for r in re.findall(r"`+", text)), default=0) + 1)
    return "%s\n%s\n%s" % (ticks, text.rstrip("\n"), ticks)


def judging_parts(rules, important, skip):
    """The brief's Meaning of Important and Skip list parts, from REVIEW.md's two sections (defaults when absent)."""
    return ("## Meaning of Important\n\n%s" % (
        important + "\n\n" + rules.important_default if important and "default" in important.lower()
        else important or rules.important_default),
            "## Skip list\n\n%s" % (skip or "None."))


class RoundValues:
    """What a Round's briefs share: the diff command, commits and head from git, and the repo's REVIEW.md, Boundary
    record and docs index when present. args.kind says which Round: round1, ticket (a Ticket branch against its Spec
    branch), fixed (since a fixed point, the working tree counting) or later (Rounds 2 and 3, since the last head)."""

    def __init__(self, rules, a):
        self.repo = repo = pathlib.Path(a.repo).resolve()
        self.out = out_dir(repo, a.out)
        self.kind, self.round = a.kind, a.round
        self.head = head = git(repo, "rev-parse", a.head).strip()
        self.base = base = a.base
        git(repo, "rev-parse", "--verify", base + "^{commit}")
        level = a.level.capitalize()
        untracked = []
        if self.kind == "fixed":  # as agentic-review gives it: the working tree counts, untracked new files too
            diff_cmd = "git -C %s diff --merge-base %s" % (repo, base)
            commits = git(repo, "log", "--oneline", "%s..%s" % (base, head)).strip() or "(none)"
            untracked = [p for p in git(repo, "ls-files", "--others", "--exclude-standard", "-z").split("\0") if p]
            self.changed = [p for p in git(repo, "diff", "--name-only", "-z", "--merge-base", base).split("\0") if p]
            self.changed += [p for p in untracked if p not in self.changed]
            self.label = "Review since a fixed point (Round 1 only), level %s. Head: `%s`. Fixed point: `%s`." % (
                level, head, base)
        elif self.kind == "later":  # the pin step of SKILL.md: only the pull request's new commits
            diff_cmd = rules.later_diff.replace("<last-head>", base).replace("HEAD", head)
            diff_cmd = diff_cmd.replace("git ", "git -C %s " % repo, 1)
            commits = git(repo, "log", "--oneline", "--first-parent", "%s..%s" % (base, head)).strip() or "(none)"
            names = git(repo, "log", "--first-parent", "--remerge-diff", "--name-only", "--format=", "-z",
                        "%s..%s" % (base, head))
            self.changed = sorted({p for p in re.split(r"[\0\n]", names) if p})
            self.label = "Round %d of the review, level %s. Head: `%s`. Last Round's head (base): `%s`." % (
                self.round, level, head, base)
        else:
            diff_cmd = "git -C %s diff %s...%s" % (repo, base, head)
            commits = git(repo, "log", "--oneline", "%s..%s" % (base, head)).strip() or "(none)"
            self.changed = [p for p in git(repo, "diff", "--name-only", "-z", "%s...%s" % (base, head)).split("\0") if p]
            if self.kind == "ticket":
                self.label = ("Ticket check (one Quick Round on a Ticket branch against its Spec branch). "
                              "Head: `%s`. Spec branch (base): `%s`." % (head, base))
            else:
                self.label = "Round 1 of the review, level %s. Head: `%s`. Base: `%s`." % (level, head, base)
        self.important, self.skip, self.always = review_md_parts(repo)
        for text, _globs in self.always:
            if unscoped(text):
                print("Always check line has no file scope; write (files: `glob`) or (files: all): %s"
                      % text[:60].replace("\n", " "), file=sys.stderr)
        boundary_path = repo / "docs/dev-skills/boundaries.md"
        self.boundary = boundary_path.read_text().strip() if boundary_path.is_file() else None
        self.has_index = (repo / "docs/dev-skills/index.md").is_file()
        self.diff_part = "Diff command:\n\n%s\n\nCommits:\n\n%s" % (fence(diff_cmd), fence(commits))
        if self.kind == "fixed":
            self.diff_part += "\n\nUntracked new files:\n\n%s" % fence("\n".join(untracked) or "(none)")
        if self.kind == "later":
            self.diff_part += "\n\n" + rules.later_sentence
        self.important_part, self.skip_part = judging_parts(rules, self.important, self.skip)


def out_dir(repo, out):
    toplevel = pathlib.Path(git(repo, "rev-parse", "--show-toplevel").strip()).resolve()
    out = pathlib.Path(out).resolve()
    if out == toplevel or toplevel in out.parents:
        raise Usage("--out must be outside the work tree (%s)" % toplevel)
    return out


def build_round1(rules, a):
    """The briefs of Round 1, a Ticket check or a fixed point (args.kind), or the one later-Round Finder's."""
    rv = RoundValues(rules, a)
    repo, out, changed = rv.repo, rv.out, rv.changed
    spec = read_text_file(a.spec, "spec") if a.spec else None
    earlier = read_text_file(a.earlier, "earlier Findings file") if a.earlier else None
    design = read_text_file(a.design, "design answers file") if a.design else None
    standards = []
    if a.standards:
        for rel in read_text_file(a.standards, "standards list").splitlines():
            rel = rel.strip()
            if rel:
                standards.append((rel, read_text_file(repo / rel, "standards file")))
    page = repo / CODE_STANDARD  # the repo's code standard page: a standards file, once, and no smell baseline
    has_page = page.is_file()
    if has_page and not any((repo / rel).resolve() == page.resolve() for rel, _t in standards):
        standards.append((CODE_STANDARD, read_text_file(page, "code standard page")))
    angle = angle_text(rules, a.angle)  # validated at every level, written in only where an adversarial Finder runs
    ordered = read_text_file(a.ordered, "Ordered changes list") if getattr(a, "ordered", None) else None
    ordered = ordered.strip() if ordered and ordered.strip() else None  # a blank file is no list
    ordered_part = ("## Ordered changes\n\n%s\n\n%s" % (rules.ordered_brief, ordered)) if ordered else None

    boundary, has_index, always = rv.boundary, rv.has_index, rv.always
    has_code = any(is_code(p) for p in changed)
    lines = [text for text, globs in always if applies(globs, changed)]

    round_part = "\n\n".join([
        "## This Round\n\n" + rv.label,
        rv.diff_part,
        rv.important_part,
        rv.skip_part,
        "## Boundary record\n\n%s" % (boundary or "None: the project has no Boundary record."),
    ])
    common = "\n\n".join([
        "## Shared brief\n\n" + rules.shared,
        "## Copy rule\n\n" + rules.copy_rule,
        rules.format,
        rules.report_format,
    ])
    spec_part = "\n\n".join([
        "## The spec, the earlier Findings and the design answers",
        "The spec:\n\n%s" % (fence(spec) if spec else "None available."),
        "Earlier Findings:\n\n%s" % (earlier.strip() if earlier else "None."),
        "Design answers:\n\n%s" % (design.strip() if design else "None."),
        rules.earlier_line,
    ])

    def brief(title, text, *parts, finder):
        path = out / "reports" / ("%s.md" % finder)
        report_file = "## Report file\n\n" + rules.report_file.replace("<report path>", str(path))
        return "\n\n".join(["# %s" % title, text, round_part, *parts, common, report_file]) + "\n"

    keep = {"a"} | ({"b"} if has_code and not has_page else set()) | ({"c"} if lines else set()) | ({"d"} if has_index else set())
    std_parts = [
        "## Standards files\n\n" + ("\n\n".join("`%s`:\n\n%s" % (r, fence(t)) for r, t in standards)
                                    if standards else "None."),
        "## Always check lines for the files this diff touches\n\n" + ("\n".join(lines) if lines else "None.")
        + ("\n\n" + rules.record_terms if lines else ""),
    ]
    if has_code and not has_page:
        std_parts.append(rules.smell)
    if has_index:
        std_parts.append(rules.drift + "\n\n## Docs index contract\n\n" + rules.index_contract)
    std_parts.append(spec_part)

    files = {}
    if rv.kind in ("later", "ticket"):
        # One Finder does the standards and spec Finders' work: both inputs and both briefs, (a) to (d) of each.
        text = "Do the work of both briefs below on this Round's diff.\n\n## Standards Finder brief\n\n" \
               + drop_items(rules.standards_brief, keep)
        if spec is not None:
            text += "\n\n## Spec Finder brief\n\n" + rules.spec_brief
        parts = list(std_parts)
        if a.level == "deep":
            text += "\n\n## Security Finder brief\n\n" + rules.security_brief
        if earlier and earlier.strip():
            text += "\n\n## Earlier open Findings: fixed or still open\n\n" + rules.fixed_or_open
        title = "Later-Round Finder brief" if rv.kind == "later" else "Ticket-check Finder brief"
        files["finder-%s.md" % rv.kind] = (rv.kind, brief(title, text, *parts, finder=rv.kind))
        return out, files, rv
    roles = ROLES[a.level]
    if "standards" in roles:
        files["finder-standards.md"] = ("standards", brief("Standards Finder brief",
                                                           drop_items(rules.standards_brief, keep), *std_parts,
                                                           finder="standards"))
    if "spec" in roles and spec is not None:
        files["finder-spec.md"] = ("spec", brief("Spec Finder brief", rules.spec_brief, spec_part,
                                                  finder="spec"))
    if "adversarial" in roles:
        files["finder-adversarial.md"] = ("adversarial", brief("Adversarial Finder brief", angle,
                                                                   *([ordered_part] if ordered_part else []),
                                                                   finder="adversarial"))
    if "security" in roles:
        sec = "The spec:\n\n%s" % (fence(spec) if spec else "None available.")
        files["finder-security.md"] = ("security", brief("Security Finder brief", rules.security_brief,
                                                         "## The spec\n\n" + sec, finder="security"))
    return out, files, rv


def write_finders(rules, args):
    out, files, _rv = build_round1(rules, args)
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("finder-*.md"):
        old.unlink()
    for old in (out / "reports").glob("*.md"):  # a report left from an earlier Round must not pass for this one's
        if old.stem in FINDERS_ALL:
            old.unlink()
    for name, (_role, text) in files.items():
        (out / name).write_text(text)
    for name, (role, _text) in files.items():
        if role == "later":
            tier_name = rules.later_tiers[1 if args.level == "deep" else 0]
            print("%s\tlater-Round Finder\t%s tier" % (out / name, tier_name))
        elif role == "ticket":
            print("%s\tTicket-check Finder\t%s tier" % (out / name, rules.ticket_tier))
        else:
            print("%s\t%s Finder\t%s tier" % (out / name, role, rules.tiers[role]))


def round1(args):
    args.kind, args.round = "round1", 1
    write_finders(Rules(), args)


def ticket(args):
    args.kind, args.round, args.level = "ticket", 1, "quick"
    write_finders(Rules(), args)


def fixed(args):
    args.kind, args.round = "fixed", 1
    write_finders(Rules(), args)


def later(args):
    args.kind = "later"
    write_finders(Rules(), args)


# ---- the Verifier brief ----

FINDERS_ALL = ("standards", "spec", "adversarial", "security", "later", "ticket")
NOTES = re.compile(r"^## Notes\s*$")
NOTES_RULE = ("the Report format (FINDERS.md): Findings only, each under its own Finding heading, and any notes after "
              "the last Finding under one '## Notes' heading, with no other heading")
NOTHING = re.compile(r"^\W*(?:nothing|no\s+(?:findings|issues|candidates))\s+found\b(?:\W*$|\s*[:.].*|\s+[-\u2013\u2014]\s.*)",
                     re.I)


def has_findings(rules, text):
    return any(level == rules.format_level for _i, level, _l in headings(text))


def report_problems(rules, text):
    """Every way a non-empty Finder report is neither Findings in the Report format nor "nothing found"; [] when it is
    one. Every problem is listed, not only the first."""
    problems = []
    lines = text.splitlines()
    hs = headings(text)
    notes = [i for i, _l, line in hs if NOTES.match(line)]
    for i, level, line in hs:
        if level != rules.format_level and not NOTES.match(line):
            problems.append("heading '%s' is neither a Finding nor '## Notes'" % line.strip())
    if len(notes) > 1:
        problems.append("it has %d '## Notes' headings" % len(notes))
    found = [(i, line) for i, level, line in hs if level == rules.format_level]
    if notes:
        for i, line in found:
            if i > notes[0]:
                problems.append("Finding '%s' comes after '## Notes'" % line.lstrip("# ").strip())
    if not found:
        if not any(NOTHING.match(line) for line in lines[:notes[0] if notes else len(lines)]):
            problems.append("it has no Finding heading and has no line starting with \"nothing found\" (optionally "
                            "followed by ':', '.' or ' - ' and a short explanation)")
    ends = sorted(i for i, _l, _line in hs)
    for i, line in found:
        block = lines[i + 1:next((j for j in ends if j > i), len(lines))]
        for f in rules.format_fields:
            if not any(re.match(r"^- %s(?: \([^)]*\))?:" % re.escape(f), b) for b in block):
                problems.append("Finding '%s' has no '%s' line" % (line.lstrip("# ").strip(), f))
    return problems


def words(s):
    return " ".join(re.findall(r"\w+", s.lower()))


def named_by(always_text, classes):
    """True when a candidate's Bug class names the Always check line (the bold name starting the line)."""
    m = re.match(r"- \*\*(.+?)\*\*", always_text)
    name = words(m.group(1)) if m else ""
    return bool(name) and any(c and (name in c or c in name) for c in map(words, classes))


def read_report(path):
    try:
        return pathlib.Path(path).read_bytes().decode("utf-8", "surrogateescape")
    except OSError:
        return None


def raw_fence(text):
    """The text unchanged in a code fence longer than any backtick run inside it."""
    ticks = "`" * max(3, max((len(r) for r in re.findall(r"`+", text)), default=0) + 1)
    return "%s\n%s%s%s" % (ticks, text, "" if text.endswith("\n") else "\n", ticks)


def verifier_report_part(rules, out):
    return "## Report file\n\n" + rules.verifier_report_file.replace("<report path>", str(out / "reports" / "verifier.md"))


def drop_stale_verifier_report(out):
    (out / "reports" / "verifier.md").unlink(missing_ok=True)  # an earlier Round's report must not pass for this one's


def build_verify(rules, a):
    rv = RoundValues(rules, a)
    spec = read_text_file(a.spec, "spec") if a.spec else None
    earlier = read_text_file(a.earlier, "earlier Findings file") if a.earlier else None
    design = read_text_file(a.design, "design answers file") if a.design else None
    rdir = pathlib.Path(a.reports) if a.reports else rv.out / "reports"
    if not rdir.is_dir():
        raise Usage("the reports directory %s does not exist; the Finders write their reports there (or pass "
                    "--reports)" % rdir)
    finders = [a.kind] if a.kind in ("later", "ticket") else [r for r in ROLES[a.level] if r != "spec" or spec is not None]
    extra = sorted(f for f in FINDERS_ALL
                   if f not in finders and (rdir / (f + ".md")).exists())
    if extra:
        raise Usage("--reports holds %s, but this Round's arguments list no such Finder; repeat the Round's own "
                    "--level and --spec (and --round, --for) here" % ", ".join(f + ".md" for f in extra))
    reports, missing, noted = {}, [], {}
    for f in finders:
        text = read_report(rdir / (f + ".md"))
        if text is None:
            missing.append("%s Finder: there is no report file %s.md" % (f, f))
        elif not text.strip():
            missing.append("%s Finder: its report is empty" % f)
        else:
            reports[f] = text
            problems = report_problems(rules, text)
            if problems:
                noted[f] = problems
    if missing:
        raise BadReports("; ".join(missing))
    # an off-format report is passed on as written, so it counts as raising candidates: the Verifier reads it
    raised = [t for f, t in reports.items() if f in noted or has_findings(rules, t)]
    still_open = bool(earlier and earlier.strip()) and not a.fixes_confirmed
    if not raised and not still_open:
        return rv.out, None, noted
    classes = [m.group(1) for t in raised for m in re.finditer(r"^- Bug class:[ \t]*(.*)$", t, re.M)]
    lines = [text for text, _globs in rv.always if named_by(text, classes)]
    note = []
    if noted:
        note = ["## Reports off the Report format\n\n" + rules.noted_reports + "\n\n" + "\n".join(
            "- %s Finder: %s" % (f, "; ".join(ps)) for f, ps in noted.items())]
    parts = [
        "# Verifier brief", *note, rules.verifier_brief,
        "## This Round\n\n" + rv.label,
        rv.diff_part, rv.important_part, rv.skip_part,
        "## The spec, the earlier open Findings and the design answers",
        "The spec:\n\n%s" % (fence(spec) if spec else "None available."),
        "Earlier open Findings and their disputes:\n\n%s" % (earlier.strip() if earlier and earlier.strip() else "None."),
        "Design answers:\n\n%s" % (design.strip() if design else "None."),
        "## Always check lines the candidates were raised from\n\n" + ("\n".join(lines) + "\n\n" + rules.record_terms
                                                                    if lines else "None."),
        "## Copy rule\n\n" + rules.copy_rule,
        rules.format,
        rules.report_format,
        verifier_report_part(rules, rv.out),
        "## Candidates, tagged with their Finder",
    ]
    for f in finders:
        parts.append("### Report of the %s Finder\n\n%s" % (f, raw_fence(reports[f])))
    return rv.out, "\n\n".join(parts) + "\n", noted


def verify(args):
    args.kind = {"round1": "round1", "later": "later", "ticket": "ticket", "fixed": "fixed"}[args.for_]
    if args.kind == "ticket":
        if args.level not in (None, "quick"):
            raise Usage("a Ticket check is one Quick Round; --level %s does not fit" % args.level)
        args.level = "quick"
    elif args.level is None:
        raise Usage("--level is required")
    args.round = args.round if args.kind == "later" else 1
    if args.fixes_confirmed and args.kind not in ("later", "ticket"):
        raise Usage("--fixes-confirmed is for --for later or ticket only: in Round 1 every earlier open Finding goes "
                    "to a Verifier")
    rules = Rules()
    out, text, noted = build_verify(rules, args)
    out.mkdir(parents=True, exist_ok=True)
    (out / "verifier.md").unlink(missing_ok=True)
    drop_stale_verifier_report(out)
    if noted:
        print("review_briefs.py: warning, off the Report format, passed to the Verifier as written with a note (%s): %s"
              % (NOTES_RULE, "; ".join("%s Finder: %s" % (f, "; ".join(ps)) for f, ps in noted.items())),
              file=sys.stderr)
    if text is None:
        if args.fixes_confirmed and args.earlier:
            print("no Verifier runs: the Finder found nothing new and confirmed every earlier open Finding fixed, "
                  "none disputed; nothing written")
        else:
            print("no Verifier runs: every Finder reported nothing found and no earlier Finding is open; nothing written")
        return
    (out / "verifier.md").write_bytes(text.encode("utf-8", "surrogateescape"))
    print("%s\tVerifier\t%s tier" % (out / "verifier.md", rules.verifier_tiers[1 if args.level == "deep" else 0]))


def disputes(args):
    """The Verifier alone on disputes (SKILL.md, Not clean): the disputed Findings and their disputes, with the meaning of
    Important and the Skip list its calls use."""
    rules = Rules()
    repo = pathlib.Path(args.repo).resolve()
    out = out_dir(repo, args.out)
    head = git(repo, "rev-parse", args.head).strip()
    text = read_text_file(args.disputes, "disputes file")
    if not text.strip():
        raise Usage("--disputes %s is empty: a Verifier-alone Round needs a disputed Finding" % args.disputes)
    base = git(repo, "rev-parse", "--verify", args.base + "^{commit}").strip()
    important_part, skip_part = judging_parts(rules, *review_md_parts(repo)[:2])
    body = "\n\n".join([
        "# Verifier brief", rules.verifier_brief,
        "## This Round\n\nRound %d of the review, the Verifier alone on disputes, level %s. Head: `%s`. "
        "Last Round's head: `%s`. Repository: `%s`." % (args.round, args.level.capitalize(), head, base, repo),
        important_part, skip_part,
        "## Copy rule\n\n" + rules.copy_rule,
        verifier_report_part(rules, out),
        "## Disputed Findings and their disputes\n\n" + raw_fence(text),
    ]) + "\n"
    out.mkdir(parents=True, exist_ok=True)
    drop_stale_verifier_report(out)
    (out / "verifier.md").write_text(body)
    print("%s\tVerifier\t%s tier" % (out / "verifier.md", rules.verifier_tiers[1 if args.level == "deep" else 0]))


def common(sp, level=True, base_help=None):
    if level:
        sp.add_argument("--level", required=True, type=str.lower, choices=LEVELS, help="the review level Round 0 picked")
    sp.add_argument("--base", required=True, help=base_help)
    sp.add_argument("--head", default="HEAD", help="the ref the Round reviews (default HEAD)")
    sp.add_argument("--repo", default=".", help="the repository directory (default .)")
    sp.add_argument("--out", required=True, help="the directory the briefs are written to, outside the work tree")


def finder_inputs(sp):
    sp.add_argument("--spec", help="the spec file; without it there is no spec Finder")
    sp.add_argument("--standards", help="a file listing standards file paths, one per line")
    sp.add_argument("--earlier", help="a file of the earlier open Findings with their disputes")
    sp.add_argument("--design", help="a file of the design answers")
    sp.add_argument("--angle", default=None, help="the adversarial angle's name; the valid names are in the skill's angle list")
    sp.add_argument("--ordered", help="a file of the Ordered changes list, one line per change; goes into the adversarial brief only")


def main(argv):
    p = argparse.ArgumentParser(prog="review_briefs.py", description=__doc__.split("\n\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    r1 = sub.add_parser("round1", help="Round 1 Finder briefs")
    common(r1, base_help="the pull request's base")
    finder_inputs(r1)
    r1.set_defaults(run=round1)
    tk = sub.add_parser("ticket", help="Ticket-check Finder briefs: one Quick Round, --head the Ticket branch")
    common(tk, level=False, base_help="the Spec branch")
    finder_inputs(tk)
    tk.set_defaults(run=ticket)
    fx = sub.add_parser("fixed", help="Round 1 Finder briefs for the changes since a fixed point")
    common(fx, base_help="the fixed point: a commit, branch, tag or merge-base")
    finder_inputs(fx)
    fx.set_defaults(run=fixed)
    lt = sub.add_parser("later", help="the later-Round Finder brief of Round 2 or 3")
    common(lt, base_help="the last Round's head")
    lt.add_argument("--round", type=int, choices=(2, 3), default=2, help="the Round number")
    finder_inputs(lt)
    lt.set_defaults(run=later)
    vf = sub.add_parser("verify", help="the Verifier brief from the Finders' reports")
    common(vf, level=False, base_help="as for the Round's own subcommand")
    vf.add_argument("--level", type=str.lower, choices=LEVELS, default=None, help="the Round's own --level (not for ticket)")
    vf.add_argument("--for", dest="for_", choices=("round1", "later", "ticket", "fixed"), default="round1",
                    help="the kind of Round the reports are for (default round1)")
    vf.add_argument("--round", type=int, choices=(2, 3), default=2, help="the Round number, for --for later")
    vf.add_argument("--reports", default=None, help="a directory with one <finder>.md per Finder of the Round "
                    "(default <out>/reports, where the Finder briefs say to write them)")
    vf.add_argument("--spec", help="the Round's own --spec file; pass it when the Round had a spec Finder")
    vf.add_argument("--earlier", help="a file of the earlier open Findings with their disputes")
    vf.add_argument("--design", help="a file of the design answers")
    vf.add_argument("--fixes-confirmed", action="store_true",
                    help="later and ticket only: the Finder's report gives every earlier open Finding as fixed and none "
                         "is disputed; with no new candidate, no Verifier runs")
    vf.add_argument("--standards", help="accepted and ignored: the Round's own option, so the Round's arguments repeat unchanged")
    vf.add_argument("--angle", help="accepted and ignored: the Round's own option, so the Round's arguments repeat unchanged")
    vf.add_argument("--ordered", help="accepted and ignored: the Round's own option, so the Round's arguments repeat unchanged")
    vf.set_defaults(run=verify)
    dp = sub.add_parser("disputes", help="the Verifier-alone Round: a Verifier brief of the disputes, the meaning of Important and the Skip list")
    common(dp, base_help="the last Round's head")
    dp.add_argument("--round", type=int, choices=(2, 3), default=2, help="the Round number")
    dp.add_argument("--disputes", required=True, help="a file of the disputed Findings and their disputes")
    for opt in ("--spec", "--standards", "--earlier", "--design", "--angle", "--ordered"):
        dp.add_argument(opt, help="accepted and ignored: the Round's own option, so the Round's arguments repeat unchanged")
    dp.set_defaults(run=disputes)
    args = p.parse_args(argv)
    try:
        if getattr(args, "angle", 0) is None:
            args.angle = Rules().angles[0][0]
        args.run(args)
    except Usage as e:
        print("review_briefs.py: %s" % e, file=sys.stderr)
        return 2
    except BadReports as e:
        print("review_briefs.py: ask these Finders again (a missing or empty report), nothing was written: %s" % e,
              file=sys.stderr)
        return 3
    except MissingSection as e:
        print("review_briefs.py: could not find %s in the skill files; nothing was written" % e, file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
