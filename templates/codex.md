# Codex · single-project handoff

Inputs from maintainer: approved existing target, division, task, permitted paths, immutable standards commit and test commands. Ask for missing inputs; work only inside that target. Local AGENTS.md and explicit limitations apply. Do not install hooks, change automation, create repositories, push, deploy or change permissions.

1. Inspect the existing stack, license, README, CI and tests. Record the baseline and unrelated changes. Use only the requested division's acceptance criteria.
2. Compare the project against the pinned standards. Propose a minimal diff; preserve authorship. Never overwrite an existing guide or enable a workflow without explicit scope.
3. Run the project's actual tests and the division acceptance scenario with synthetic data. Verify links and remove secrets from examples. Leave unverified claims out of public copy.
4. Return changed paths, commands, results, skipped checks with reasons, migration risks and rollback steps. Stop at human review. Catalog admission is a separate maintainer decision.