"""Check Git objects without printing credential values."""
import re
import subprocess as sp
import sys
from collections import Counter

pattern = re.compile(
    rb"[0-9]{6,12}:[A-Za-z0-9_-]{32,}"
    rb"|gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{70,}"
    rb"|(?<![A-Za-z0-9_-])sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{32,}"
    rb"|(?:AKIA|ASIA)[0-9A-Z]{16}|AIza[\w-]{35}"
    rb"|-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"
    rb"|(?i:(?:api_key|password|bot_token|client_secret)\s*[:=]\s*['\"][\w+/=-]{16,}['\"])"
)

def git(*args):
    return sp.check_output(["git", *args])

if sys.argv[1:] == ["--index"]:
    objects = {line.split()[1] for line in git("ls-files", "-s", "-z").split(b"\0") if line}
elif not sys.argv[1:]:
    objects = set(git("rev-list", "--all", "--objects", "--no-object-names").splitlines())
else:
    raise SystemExit("Expected --index or no arguments")

counts = Counter()
hits = 0
with sp.Popen(["git", "cat-file", "--batch"], stdin=sp.PIPE, stdout=sp.PIPE) as proc:
    for oid in sorted(objects):
        proc.stdin.write(oid + b"\n")
        proc.stdin.flush()
        _, kind, size = proc.stdout.readline().split()
        data = proc.stdout.read(int(size))
        if len(data) != int(size) or proc.stdout.read(1) != b"\n":
            raise RuntimeError("Incomplete Git object")
        counts[kind.decode()] += 1
        if kind != b"tree" and pattern.search(data):
            print("Review object", oid.decode()[:12])
            hits += 1
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("Git read failed")
print(dict(counts), "flagged objects:", hits)
if not objects or hits:
    raise SystemExit(1)
