"""Removes typed credentials from a results folder before it is packaged (scripts/encrypt_results.sh).

The agents type passwords: the shared test accounts' (from the TEST_LOGINS secret, passed in the
LOGINS environment variable) and the throwaway ones a brief tells them to make up (Nector's brief:
"NectorQA!" and 4 digits). Their typing is recorded in actions.tsv and trace.params.json, and a
password typed into the wrong field can also show in that screen's accessibility tree (NN.xml).
Every text file under the folder is rewritten with each such password replaced by <redacted>.
Screenshots and videos are images: they can't be redacted here.

Usage: python3 scripts/redact_credentials.py <results dir>   (prints counts, never a password)
"""
import json
import os
import re
import sys

TEXT_SUFFIXES = (".tsv", ".json", ".md", ".xml", ".txt", ".log", ".csv")
# Throwaway passwords the Nector brief asks for, with the shell escaping adb input may add before "!"
PATTERNS = [re.compile(r"NectorQA\\?!\d{4}")]
REDACTED = "<redacted>"


def shared_passwords(logins: str) -> list[str]:
    """Passwords in lines like '- A (...): someone@example.com / the-password'."""
    found = []
    for m in re.finditer(r"[^\s@/]+@[^\s/]+\s*/\s*(\S+)", logins):
        pw = m.group(1).strip("`")
        if len(pw) >= 6:
            found.append(pw)
    return found


def variants(secret: str) -> set[str]:
    """The secret as typed, as adb escapes it, and as JSON escapes it."""
    out = {secret, secret.replace("!", "\\!"), json.dumps(secret)[1:-1]}
    return {v for v in out if v}


def main() -> int:
    root = sys.argv[1] if len(sys.argv) > 1 else "results"
    secrets = set()
    for pw in shared_passwords(os.environ.get("LOGINS", "")):
        secrets |= variants(pw)
    files = changed = hits = 0
    for folder, _dirs, names in os.walk(root):
        for name in names:
            if not name.endswith(TEXT_SUFFIXES):
                continue
            path = os.path.join(folder, name)
            files += 1
            try:
                with open(path, encoding="utf-8") as f:
                    text = f.read()
            except (UnicodeDecodeError, OSError):
                continue
            new = text
            for s in sorted(secrets, key=len, reverse=True):
                if s in new:
                    hits += new.count(s)
                    new = new.replace(s, REDACTED)
            for p in PATTERNS:
                new, n = p.subn(REDACTED, new)
                hits += n
            if new != text:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new)
                changed += 1
    print(f"Redacted {hits} typed credential(s) in {changed} of {files} text files under {root}"
          f" ({len(secrets) and len(shared_passwords(os.environ.get('LOGINS', '')))} shared password(s) known)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
