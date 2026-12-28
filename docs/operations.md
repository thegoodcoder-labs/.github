# Operations and catalog governance

The owner approves project admission, changes to automation and publication. A maintainer checks public visibility while signed out, a usable README, license, working example, version support and actual stack before assigning the `thegoodcoder-labs` topic. That topic is the editorial opt-in. Remove it to withdraw a project. [Maintenance calendar](maintenance.md) · [Starter kits](kits.md).

The daily 21:00 UTC (18:00 Brasília) job and manual dispatch on main query the public API without credentials. Only public, nonempty `tgc-*` projects owned by this organization with a recognized SPDX identifier and the editorial topic qualify. Disabled, archived and forked repositories are excluded. No descriptions or arbitrary URLs are imported. An HTTP or pagination failure stops generation; inspect the run and retry, never replace a failed fetch with an empty list.

Only the catalog job requests contents write, never on PRs. It proposes both profiles on a deterministic `catalog/` branch when the list changes. A maintainer opens the comparison from the run summary, checks additions and removals, opens a PR, verifies quality and security, then merges after review and deletes the branch. Check the shared daily PR budget before opening a PR. An existing catalog branch pauses new proposals. Review or close stale proposals, remove their branches after review and rerun. Do not merge stale proposals. Add manually reviewed context outside the markers. For urgent removal, request an immediate run and review. Revert a bad merge by PR and correct eligibility before retrying.

From a clean checkout with Python 3.10+:

```sh
python3 -B -m unittest discover -s scripts -v
python3 scripts/verify.py quality
python3 scripts/verify.py security
```

Run `python3 scripts/catalog.py` separately for a network refresh and inspect `git diff -- profile`. The offline checks inspect tracked text, links, artwork, workflow references and selected credential patterns; they are not full secret scanning or CodeQL. Review changes to checks themselves independently. Update pinned actions by reviewing upstream releases and verifying commit IDs first. No workflow publishes packages.