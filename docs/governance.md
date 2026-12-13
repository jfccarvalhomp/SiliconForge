# Repository governance

Proposed baseline: `main` plus short-lived branches, Conventional Commits, pull requests, maintainer review and squash merge. Use Semantic Versioning with tags `vMAJOR.MINOR.PATCH`. `0.1.0` is a target, not a published release. Release only after licensing approval, passing CI, changelog update, version verification and documented limitations. Create a GitHub release from the approved tag.

Recommended repository settings: require PRs and passing CI, disallow force pushes and branch deletion on main, enable private vulnerability reporting. Administrative settings require separate verification and are not asserted to be enabled.

Architecture, implementation languages and EDA tools remain subject to Master approval. English is the proposed canonical repository language.
