# Public snapshot release process

This repository starts with an independent snapshot of an existing private project. Its first prepared version is `4.5.9-oss.1`; earlier private commits and releases are provenance, not public contribution history.

For a release, update VERSION, CHANGELOG.md and README.md together. Preserve the source provenance for this export. Use compatible patch, feature or major version changes as appropriate; never move an existing published tag.

Before publication:

1. Confirm the owner-approved license and required third-party notices.
2. Review the exact file set for operational state, source observations, private records, credentials and machine-specific configuration.
3. Run the README validation commands against isolated external state, including the synthetic demo. Record the actual interpreter and results.
4. Review the diff and commit only the public software copy.
5. When publication is authorized, create the destination remote, commit, tag and release there. Never point this public copy at the private source repository for pushing.
6. Verify the resulting repository visibility, files and release, and report the actual URL and commit.

Preparing this snapshot does not authorize changes to an installed Skill, a shared Core pointer, a source repository or a production registry. Failed validation blocks publication; a successful synthetic test does not establish external source availability or scientific validity.
