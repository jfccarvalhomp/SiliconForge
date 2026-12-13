# Repository governance

The project owner retains final authority over licensing, architecture, official releases and merge authorization. Master coordinates strategic decisions; GitHub implements and audits approved repository changes. Branding and architecture modules provide proposals for owner review.

Development version: `0.1.0-dev`; target release: `0.1.0`. Use Semantic Versioning, Conventional Commits, short-lived branches and PRs into `main`. Prefer squash merge after authorization, passing CI and resolved feedback. Never bypass administrative restrictions. See [branch protection procedure](branch-protection.md) and [decision log](decisions.md).

SF-MASTER-OS-003 approves technical pre-homologation only. Before final integration, verify active branch protection, private vulnerability reporting, formal license approval and application, final-head CI, review resolution and explicit owner merge authorization. Follow the [integration runbook](integration-runbook.md); do not weaken security controls.

Release only after licensing approval, passing CI, changelog and version verification, documented limitations and explicit authorization. Official release tags use `vMAJOR.MINOR.PATCH`. No release or tag is authorized by SF-MASTER-OS-002 or SF-MASTER-OS-003.

English is the proposed canonical repository language. Architecture, implementation languages and EDA tools remain subject to Master approval.
