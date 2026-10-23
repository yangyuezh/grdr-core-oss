# Working on GRDR Core OSS

Read README.md before running commands. Keep this reusable Core separate from all operational state.

- Set `GRDR_ROOT` to this checkout and `GRDR_STATE_ROOT` to an explicit external scratch directory for tests and demonstrations. Do not use an existing production registry or cache.
- Do not invoke `configure_core.py` against an existing shared Skill pointer during development.
- Keep canonical registry templates empty. Commit only reusable source, schemas, documentation, tests and synthetic examples.
- Never commit credentials, personal research records, source snapshots, observations, runtime caches or machine-specific configuration.
- Use offline fixtures for local validation. Network access, source-specific acquisition and publication require a concrete user-authorized task.
- Do not claim real-world data coverage, scientific validity, public users or completed publication from tests or README descriptions.
- Follow docs/RELEASE_PROCESS.md for public snapshot versioning. Creating commits, tags, remotes or releases belongs to the separately authorized publication step.
