"""Semantic Version Validator — validate and compare SemVer version strings.

Checks versions against the Semantic Versioning 2.0.0 spec
(MAJOR.MINOR.PATCH with optional pre-release and build metadata),
parses the parts, and can compare two versions with --compare.
"""

import re
import sys

SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)


def validate(version: str) -> dict:
    raw = version.strip()
    if not raw:
        return {"valid": False, "reason": "Empty input."}
    match = SEMVER_RE.match(raw)
    if not match:
        return {"valid": False, "reason": "Not valid SemVer (expected MAJOR.MINOR.PATCH, e.g. 1.2.3)."}
    major, minor, patch, prerelease, build = match.groups()
    return {"valid": True, "major": int(major), "minor": int(minor),
            "patch": int(patch), "prerelease": prerelease, "build": build,
            "reason": "Valid Semantic Version."}


def compare(a: str, b: str) -> str:
    """Compare two valid SemVer strings; return '<', '>', or '='."""
    va, vb = validate(a), validate(b)
    if not va["valid"] or not vb["valid"]:
        raise ValueError("Both versions must be valid SemVer to compare.")
    ka = (va["major"], va["minor"], va["patch"])
    kb = (vb["major"], vb["minor"], vb["patch"])
    if ka != kb:
        return "<" if ka < kb else ">"
    # A version without a pre-release outranks one with it.
    if va["prerelease"] is None and vb["prerelease"] is not None:
        return ">"
    if va["prerelease"] is not None and vb["prerelease"] is None:
        return "<"
    if va["prerelease"] == vb["prerelease"]:
        return "="
    return "<" if va["prerelease"] < vb["prerelease"] else ">"


def main() -> None:
    args = sys.argv[1:]
    if len(args) >= 3 and args[0] == "--compare":
        try:
            print(f"{args[1]} {compare(args[1], args[2])} {args[2]}")
        except ValueError as exc:
            print(f"Error: {exc}")
        return
    if not args:
        print("SemVer Validator — enter a version like 1.2.3 (or 'q' to quit).")
        try:
            entry = input("Version: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if entry.lower() in ("q", "quit", "exit"):
            return
        args = [entry]
    for version in args:
        result = validate(version)
        status = "VALID" if result["valid"] else "INVALID"
        extra = ""
        if result["valid"]:
            extra = (f" | Major: {result['major']} Minor: {result['minor']} "
                     f"Patch: {result['patch']}")
            if result["prerelease"]:
                extra += f" | Pre-release: {result['prerelease']}"
            if result["build"]:
                extra += f" | Build: {result['build']}"
        print(f"{version} -> {status}{extra} | {result['reason']}")


if __name__ == "__main__":
    main()
