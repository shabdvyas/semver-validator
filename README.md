# Semantic Version Validator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Validate Semantic Versioning (SemVer 2.0.0) strings and compare two versions.

## Features

- Validates versions against the Semantic Versioning 2.0.0 spec
- Parses MAJOR, MINOR, PATCH, pre-release, and build metadata
- `--compare` flag compares two versions (`<`, `>`, or `=`)
- Rejects leading zeroes and other spec violations

## How to Run

```bash
python3 semver_validator.py
```

Or pass a value directly as an argument, for example:

```bash
python3 semver_validator.py 1.2.3
```

No extra packages are needed — Python's standard library only.

## Example Output

```
$ python3 semver_validator.py 1.2.3-alpha.1+build.5
1.2.3-alpha.1+build.5 -> VALID | Major: 1 Minor: 2 Patch: 3 | Pre-release: alpha.1 | Build: build.5 | Valid Semantic Version.

$ python3 semver_validator.py --compare 1.2.3 2.0.0
1.2.3 < 2.0.0
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
