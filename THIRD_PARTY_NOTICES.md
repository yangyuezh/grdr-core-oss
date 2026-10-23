# Third-party dependencies and attribution

The repository does not vendor the Python packages below. Install them through `requirements-validation.txt`; their original license files remain in their installed distributions.

The dependency set inspected during preparation on 2026-10-23 was:

| Package | Version inspected | Declared license | Project |
|---|---|---|---|
| jsonschema | 4.26.0 | MIT | https://github.com/python-jsonschema/jsonschema |
| attrs | 26.1.0 | MIT | https://github.com/python-attrs/attrs |
| jsonschema-specifications | 2025.9.1 | MIT | https://github.com/python-jsonschema/jsonschema-specifications |
| referencing | 0.37.0 | MIT | https://github.com/python-jsonschema/referencing |
| rpds-py | 2026.9.1 | MIT | https://github.com/crate-py/rpds |

These declarations were read from the installed distribution metadata and accompanying license files. Future dependency resolution may select different versions; retain and review their notices when redistributing packages. Python and its standard library are separately licensed by their respective copyright holders. GitHub Actions used in CI are fetched from `actions/checkout` and `actions/setup-python`, not bundled here.

The source export is identified in SOURCE_PROVENANCE.json. Existing schemas, generic rules and synthetic fixtures are retained from that project. This software's license does not grant rights to external databases, publications or data obtained through a deployment. Source-specific access and reuse terms must be recorded separately.
