# Final integration runbook — PR #1

Authority: SF-MASTER-OS-003. Preparation only; no merge, release or tag authorized.

## Before merge

- Confirm active rules for main: PR required, both actual matrix checks required, conversation resolution, linear history, force pushes and deletion blocked. Verify private vulnerability reporting through owner settings. Do not bypass rules.
- Record explicit owner licensing approval, apply the approved licenses and audit scope and notices. Run CI again after any change.
- Verify PR #1 remains open, targets main, has no conflicts or unresolved blocking reviews, and all required checks pass on the exact final head. If the base moves, update safely and revalidate.
- Obtain explicit owner authorization for the final head SHA. Do not merge if any gate is unmet.

## Squash merge (only after authorization)

Use PR #1 > Squash and merge. Proposed title: `chore: establish SiliconForge repository foundation`. Include SF-MASTER-OS-002 and SF-MASTER-OS-003, the PR number and audit references in the commit body. Preserve PR history; do not force-push. If using an authorized API, provide the expected final head SHA and squash method. Record the resulting main commit SHA. Do not create tags or releases.

## After merge

- Verify PR merged state, main head, version 0.1.0-dev, expected tree and licensing files; confirm protections remain active.
- Verify push-triggered CI on the resulting main commit, both matrix jobs successful; inspect failures without weakening controls.
- Record commit SHA, run ID, check results and any deviations in the final report. If a defect is found, use a reviewed corrective or revert PR rather than rewriting main.
- Keep official release and tag creation out of scope.
