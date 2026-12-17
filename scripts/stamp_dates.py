#!/usr/bin/env python3
"""
Stamp an `edited_at:` field into the frontmatter of Markdown files, using the
time of the last real git commit that touched each file.

Also removes the old Zendesk `edited_at:` line inside the `x-zendesk:` block
of a file that is being stamped, because that old date is no longer true once
the article has been updated. Files that are not updated keep it.

Loop protection (the workflow pushes its own commits, and ReadMe's sync may
echo commits back after it ingests them):
  1. Commits whose message contains BOT_MARKER are ignored when looking for
     the last edit, so our own stamp commits never count as edits.
  2. With --base <sha>, a file is skipped unless its content really changed
     since that commit. "Really changed" ignores the `edited_at:` line, the
     order of frontmatter lines and whitespace at the edges, so a sync that
     only re-saves or re-orders a file cannot trigger a new stamp.

Usage (from the repo root):
    python3 scripts/stamp_dates.py [--base SHA] docs/path/a.md [more.md ...]
"""
import argparse
import re
import subprocess
from datetime import datetime, timezone

FIELD = "edited_at"
BOT_MARKER = "date-stamp-bot"  # must match the commit message in the workflow
FRONTMATTER = re.compile(
    r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL
)


def git(*args, check=True):
    return subprocess.run(
        ["git", *args], capture_output=True, encoding="utf-8", check=check
    )


def last_real_edit(path):
    """UTC timestamp of the last commit touching `path`, ignoring bot commits."""
    out = git(
        "log", "-1", "--format=%ct", "--first-parent",
        "--invert-grep", f"--grep={BOT_MARKER}",
        "--", path,
    ).stdout.strip()
    if not out:
        return None
    return datetime.fromtimestamp(int(out), tz=timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )


def fingerprint(text):
    """Content of a file with the `edited_at:` line and cosmetic differences removed."""
    text = text.replace("\r\n", "\n")
    m = FRONTMATTER.match(text)
    if not m:
        return ((), text.strip())
    lines = tuple(sorted(
        ln.strip()
        for ln in m.group(1).split("\n")
        if ln.strip() and not ln.startswith(f"{FIELD}:")
    ))
    return (lines, text[m.end():].strip())


def really_changed(path, base):
    """True if the file's real content differs from its version at `base`."""
    old = git("show", f"{base}:{path}", check=False)
    if old.returncode != 0:
        return True  # file is new, moved or renamed
    with open(path, encoding="utf-8", newline="") as f:
        new = f.read()
    return fingerprint(old.stdout) != fingerprint(new)


def drop_zendesk_edited_at(body):
    """Remove the old Zendesk edited_at line inside the x-zendesk block."""
    out, in_block = [], False
    for ln in body.split("\n"):
        if re.match(r"""^["']?x-zendesk["']?:[ \t\r]*$""", ln):
            in_block = True
        elif in_block and ln.strip() and not ln[0].isspace():
            in_block = False
        if in_block and re.match(r"^[ \t]+edited_at:", ln):
            continue
        out.append(ln)
    return "\n".join(out)


def stamp(path, ts):
    """Add or update the field. Returns True if the file changed."""
    # newline="" keeps the file's existing line endings untouched
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()

    nl = "\r\n" if "\r\n" in text else "\n"
    line = f'{FIELD}: "{ts}"'
    m = FRONTMATTER.match(text)

    if m:
        body = m.group(1)
        existing = re.compile(rf"^{FIELD}:[^\r\n]*", re.MULTILINE)
        if existing.search(body):
            new_body = existing.sub(line, body, count=1)
        else:
            new_body = body + nl + line
        new_body = drop_zendesk_edited_at(new_body)
        new_text = text[: m.start(1)] + new_body + text[m.end(1):]
    elif text.startswith("---"):
        print(f"skipped {path}: frontmatter not recognised")
        return False
    else:
        new_text = f"---{nl}{line}{nl}---{nl}{nl}{text}"

    if new_text == text:
        return False
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(new_text)
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", help="commit to compare against (loop guard)")
    parser.add_argument("paths", nargs="*")
    args = parser.parse_args()

    changed = 0
    for path in args.paths:
        if not path.endswith(".md"):
            continue
        if args.base and not really_changed(path, args.base):
            print(f"unchanged apart from date/formatting, skipped: {path}")
            continue
        ts = last_real_edit(path)
        if ts is None:
            continue
        if stamp(path, ts):
            print(f"stamped {path}: {ts}")
            changed += 1
    print(f"{changed} file(s) changed")


if __name__ == "__main__":
    main()
