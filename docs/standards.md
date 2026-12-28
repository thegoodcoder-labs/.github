# Project standards

New project slug: `^tgc-[a-z0-9]+(-[a-z0-9]+)*$`. Use an English capability, not a team, version or maturity label. Check organization and registry collisions before approval. Do not rename existing work. The institutional repository is exempt.

Description: English verb + object + audience or constraint. Example only: “Validate local configuration files before deployment.” Topics: `thegoodcoder-labs`, one [division slug](divisions.md), then relevant language, protocol and use case actually supported. No aspirational keywords.

Start with the [project template](../templates/project.md). Include a tested command and expected output. Keep docs versioned alongside code. Attribute the project to The Good Coder Labs, name consenting maintainers and preserve individual Git authors, co-authors and upstream notices. Select and approve a LICENSE per project; follow [brand permissions](../TRADEMARKS.md).

For versioned software use `vMAJOR.MINOR.PATCH`, optional `-rc.1`. After 1.0 bump major for incompatible API changes, minor for compatible features and patch for fixes. State pre-1.0 stability explicitly. Review changes, repeat clean install and tests, verify assets and checksums, obtain human authorization, sign the tag and publish [notes](../templates/release.md). Never replace a published tag. Withdraw unsafe artifacts with notice and issue a corrected version.
