#!/usr/bin/env python3
"""Resolve an official Android release to an immutable commit for CI."""
import json
import os
import re
import subprocess

UPSTREAM = "ducvd89/Bloodborne-Android"


def api(endpoint, paginate=False):
    args = ["gh", "api"]
    if paginate:
        args += ["--paginate", "--slurp"]
    return json.loads(subprocess.check_output([*args, endpoint], text=True))


def latest_release(pages):
    releases = [r for page in pages for r in page
                if not r.get("draft") and not r.get("prerelease")
                and re.fullmatch(r"android-\d+\.\d+\.\d+", r.get("tag_name", ""))]
    return max(releases, key=lambda r: tuple(map(int, r["tag_name"][8:].split("."))),
               default=None)


def main():
    result = {"build": "true", "publish": "false", "tag": "", "sha": ""}
    if os.environ.get("AUTO_UPSTREAM") == "true":
        upstream = latest_release(api(f"repos/{UPSTREAM}/releases?per_page=100", True))
        if not upstream:
            raise SystemExit("No stable Android release found")
        tag = upstream["tag_name"]
        sha = api(f"repos/{UPSTREAM}/commits/{tag}")["sha"]
        if not re.fullmatch(r"[a-f0-9]{40}", sha):
            raise SystemExit("Invalid upstream commit")
        marker = f"<!-- bb-upstream-sha:{sha} -->"
        published = api(f"repos/{os.environ['GITHUB_REPOSITORY']}/releases?per_page=100", True)
        exists = any(not r.get("draft") and marker in (r.get("body") or "")
                     for page in published for r in page)
        # An explicitly requested Armada-only release can reuse the same upstream revision.
        if os.environ.get("FORCE_ARMADA_RELEASE") == "true":
            exists = False
        result = {"build": "false" if exists else "true",
                  "publish": "false" if exists else "true", "tag": tag, "sha": sha}
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        for key, value in result.items():
            print(f"{key}={value}", file=out)
    print("Upstream resolution:", result)


if __name__ == "__main__":
    main()
