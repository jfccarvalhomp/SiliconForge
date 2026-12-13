# Administrative setup — owner procedure

The audit found `main` unprotected and no rulesets. The integration received HTTP 403 for the administrative protection endpoint; do not bypass this limitation.

1. As repository owner, open Settings > Rules > Rulesets (or Settings > Branches for classic protection). Create an active branch ruleset targeting `main` only.
2. Require a pull request before merging, resolved conversations, and successful status checks. Select both actual matrix checks from a successful run (Python 3.10 and 3.12); verify their displayed names first. Require the branch to be up to date if practical.
3. Block force pushes and deletion; require linear history. Prefer squash merging in Settings > General. Do not enable auto-merge initially.
4. Avoid bypass actors where practical. With a single maintainer, use zero mandatory independent approvals until another reviewer is available; retain explicit owner authorization as a documented process. Do not lock out the sole owner.
5. Save and verify the active rule and its target; record evidence in the PR. Do not test by force-pushing or deleting main.
6. In Settings > Security (or Code security and analysis), enable private vulnerability reporting if available, then verify the Security tab reporting route.

No administrative setting is asserted to have been applied. Do not merge PR #1 until Master/owner authorization.
