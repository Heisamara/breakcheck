# Changelog

## 2027-01-01

### Initial project

- Published the Apache 2.0 license, README quick start and contribution guide.
- Added the Python response replay CLI and strict user decoder. Five shared JSON cases cover the baseline, an extra field, an ID type change, a missing name and an unknown status. The fixture runner checks each decoder result.

### CLI regression coverage

- Added process-level checks for valid responses, client rejection, malformed JSON and missing files. The tests use temporary paths containing spaces and check standard output and standard error separately.
- Run `python3 -m unittest -v` from the repository root. To run only the CLI checks, use `python3 -m unittest -v test_cli`. No extra packages are required.

| Input | Exit code | Expected output |
| --- | --- | --- |
| Accepted response | 0 | PASS on stdout |
| Missing name | 1 | FAIL expected string name on stdout |
| Malformed JSON or missing file | 2 | Diagnostic on stderr only |

The CLI behavior is unchanged.

### User ID validation

- [@nikexiaobai](https://github.com/nikexiaobai) added two cases in [PR #3](https://github.com/Heisamara/breakcheck/pull/3), bringing the shared suite to seven. Both `null` and `true` must produce `expected integer id`. The boolean case guards against accidentally accepting `true` as an integer in Python.
