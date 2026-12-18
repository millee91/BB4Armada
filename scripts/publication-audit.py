#!/usr/bin/env python3
"""Check cloned repository histories for selected restricted files and credential patterns.

Reports filenames and blob identifiers, never matching secret values.
This is a heuristic source publication check, not a license/provenance decision.
"""
import pathlib
import re
import subprocess
import sys

BLOCKED_SUFFIXES = {".pkg", ".self", ".sprx", ".key", ".pfx", ".p12", ".iso"}
BLOCKED_NAMES = {"eboot.bin", "libbbaot.so", "license.info", ".env"}
CREDENTIAL = re.compile(rb"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----)")

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])

def inspect(root):
    findings = []
    # Git path history: check removed and renamed files as well as current files.
    names = set(git(root, "log", "--all", "--format=", "--name-only", "-z").split(b"\0"))
    names.update(git(root, "ls-files", "-z").split(b"\0"))
    for raw in sorted(names):
        raw = raw.strip(b"\n")
        if not raw:
            continue
        rel = pathlib.PurePosixPath(raw.decode("utf-8", "surrogateescape"))
        if rel.suffix.lower() in BLOCKED_SUFFIXES or rel.name.lower() in BLOCKED_NAMES:
            findings.append(f"{root.name}/{str(rel)!r}: restricted historical filename")
    ids = git(root, "rev-list", "--objects", "--all", "--no-object-names")
    objects = subprocess.check_output(
        ["git", "-C", str(root), "cat-file", "--batch-check=%(objectname) %(objecttype)"],
        input=ids,
    ).splitlines()
    blobs = sorted({line.split()[0] for line in objects if line.endswith(b" blob")})
    proc = subprocess.Popen(["git", "-C", str(root), "cat-file", "--batch"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        for oid in blobs:
            proc.stdin.write(oid + b"\n")
            proc.stdin.flush()
            header = proc.stdout.readline().split()
            if len(header) != 3 or header[1] != b"blob":
                raise RuntimeError(f"Unable to read blob {oid.decode()}")
            remaining = int(header[2])
            tail = b""
            match = False
            while remaining:
                chunk = proc.stdout.read(min(remaining, 1024 * 1024))
                if not chunk:
                    raise RuntimeError("Unexpected end of git blob")
                remaining -= len(chunk)
                block = tail + chunk
                if CREDENTIAL.search(block):
                    match = True
                tail = block[-256:]
            if proc.stdout.read(1) != b"\n":
                raise RuntimeError("Unexpected git batch delimiter")
            if match:
                findings.append(f"{root.name}: possible credential in blob {oid.decode()}")
    finally:
        proc.stdin.close()
        proc.stdout.close()
        code = proc.wait()
        if code:
            raise RuntimeError(f"git cat-file failed: {code}")
    print(f"Inspected {root.name}: {len(blobs)} reachable blobs across cloned refs.")
    return findings

def main():
    if len(sys.argv) < 2:
        raise SystemExit("Pass at least one cloned git repository")
    findings = []
    for arg in sys.argv[1:]:
        findings.extend(inspect(pathlib.Path(arg)))
    for finding in findings:
        print(finding)
    if findings:
        raise SystemExit(1)
    print("No selected filename or credential patterns found in the cloned histories.")
    print("Submodule histories and redistribution rights require separate review.")

if __name__ == "__main__":
    main()
