# Contributing

Discuss significant changes in an issue before implementation. Licensing is pending; obtain explicit contribution terms from the owner before submitting third-party code.

1. Start from `main` (or the designated integration branch for an existing PR).
2. Use a short-lived `feat/`, `fix/`, `docs/`, `chore/`, `ci/` or `test/` branch.
3. Use Conventional Commits, e.g. `docs: clarify design flow`.
4. Run `python3 -m unittest discover -s tests -v` locally.
5. Open a pull request describing rationale, tests, licensing impact and limitations.
6. Resolve review feedback and obtain maintainer authorization before merge. Passing CI is necessary but not sufficient.

Never include credentials, restricted PDKs or proprietary IP. Do not create official tags or releases without owner authorization.
