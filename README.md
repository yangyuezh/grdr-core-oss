# GRDR Core OSS

A Python toolkit for evidence-linked research data discovery, structural and semantic mapping, and source-specific retrieval.

Version `4.5.9-oss.1` is the first public-snapshot preparation of an existing private GRDR Core project. It preserves the reusable engine from upstream `4.5.9`; it does not import that repository's Git history or claim public adoption. See [provenance](SOURCE_PROVENANCE.json) and [changes](CHANGELOG.md).

## What is included

- A CLI and JSON Schemas for sources, datasets, variables, evidence and research indicators.
- A Plan → Execute → Storage workflow with explicit boundaries, checkpoints and validation.
- Semantic matching, a rebuildable SQLite discovery index, and source-runtime routing.
- Six optional agent Skills, documentation, empty registry templates and synthetic fixtures.

The repository ships no populated data catalog, private research project, upstream observations, credentials or configured data connector. A real deployment requires separately curated source records, authorized access and source-specific runtimes. Empty search results describe the configured registry only. Tests and synthetic examples do not establish real-source coverage or scientific validity.

## Install

Use Python 3.10 or newer with SQLite support. Python 3.12 is configured for CI. Work from this repository's root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-validation.txt
```

The required third-party dependency is `jsonschema`; its dependencies and license information are listed in [third-party notices](THIRD_PARTY_NOTICES.md). Git and the GitHub CLI are needed only for workflows that deliberately publish or materialize GitHub-hosted source snapshots.

## Run a self-contained offline example

```sh
.venv/bin/python examples/offline_demo.py
```

The example creates a temporary external state directory, confirms an empty registry and a rebuildable index, and plans and audits a synthetic sensor source. It prints a JSON summary and removes its temporary state on completion. It does not configure installed Skills, use a production registry, download a database or publish anything.

## Use the CLI with your own isolated state

Choose an absolute state directory outside this checkout. A new empty directory is recommended when evaluating this snapshot alongside another GRDR installation.

```sh
export GRDR_ROOT="$(pwd)"
export GRDR_STATE_ROOT="$(mktemp -d)"
export GRDR_SNAPSHOT_CACHE_ROOT="$GRDR_STATE_ROOT/cache"
.venv/bin/python scripts/grdr.py stats
.venv/bin/python scripts/grdr.py list-database-route-modules
.venv/bin/python scripts/grdr.py plan-database-deep-map \
  examples/intakes/sensor_stream.json --output "$GRDR_STATE_ROOT/sensor-plan.json"
.venv/bin/python scripts/grdr.py audit-database-deep-map-plan \
  "$GRDR_STATE_ROOT/sensor-plan.json"
```

Retain the directory you choose for real work. Without `GRDR_STATE_ROOT`, this public copy defaults to `~/.grdr-oss`, separate from the private upstream default. Existing explicit `GRDR_*` environment settings still take precedence; choose fresh values when evaluating the project. Registry records, research projects, indexes and caches belong in that external state, never in this checkout. All supplied `example.org` addresses are synthetic labels.

## Agent Skills

The optional Skills are in `skill/`. You can read their `SKILL.md` files directly, or install a selected directory using your agent's normal Skill installation mechanism. Set `GRDR_ROOT` and `GRDR_STATE_ROOT` explicitly before invoking an installed launcher. The `configure_core.py` command writes the separate `grdr-core-oss-root` pointer by default; it does not replace the upstream `grdr-core-root` pointer. It is unnecessary for the isolated setup above.

The bundled Skill names match upstream. When another GRDR installation is present, use a separate agent profile or configuration directory for these Skills so installation does not replace that project's Skill files.

| Skill | Purpose |
|---|---|
| `grdr` | Coordinate source discovery and registry work |
| `grdr-plan-database-deep-map` | Define a bounded source mapping plan |
| `grdr-execute-database-deep-map` | Build evidence-linked structural and semantic records |
| `grdr-store-database-deep-map` | Validate and package authorized source snapshots |
| `grdr-indicator-builder` | Build research indicators from supplied evidence |
| `grdr-resolve-research-semantics` | Match indicators to mapped variables and routes |

Publishing a source snapshot is an explicit workflow with external side effects. The inherited storage policy keeps source repositories private; making this software public does not publish any source data.

## Validation

Use an isolated external state as above, then run:

```sh
.venv/bin/python scripts/validate_registry.py
.venv/bin/python scripts/build_catalog.py --check
.venv/bin/python scripts/check_release.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python examples/offline_demo.py
```

The suite covers schema and topology checks, state isolation, planning, synthetic storage and runtime behavior, semantic matching and Skill portability. External database availability, real-world data fitness and third-party service permissions require separate validation.

## Included catalog

The Core catalog contains empty templates. Source records belong in separate operational state.

<!-- GRDR_SOURCE_CATALOG_START -->
当前注册表共收录 **0** 个数据库/数据平台。每个数据库均有独立六层详情页；“待验证候选”仅表示已经登记，不表示其覆盖与使用条件已经核验。

| 数据库 | 发布/维护机构 | 主要领域 | 拆解范围 | 拆解阶段 | 严格完成度 | 验证状态 | 六层详情 |
|---|---|---|---|---|---:|---|---|

完整的人机双读索引见 [GRDR数据库目录](catalog/README.md)。
<!-- GRDR_SOURCE_CATALOG_END -->

## Further documentation

- [Architecture and project boundaries](docs/NORTH_STAR.md)
- [Ontology](docs/ONTOLOGY.md)
- [Database mapping workflow](docs/DATABASE_DEEP_MAP_WORKFLOW.md)
- [Access architecture](docs/ACCESS_ARCHITECTURE.md)
- [Agent protocol](docs/AGENT_PROTOCOL.md)
- [Contribution guidance](CONTRIBUTING.md)

## License

Original project code is available under the [MIT License](LICENSE), copyright 2026 Yang Yue. Third-party dependencies retain their own licenses; see [third-party notices](THIRD_PARTY_NOTICES.md). This license does not grant access to, or redistribution rights for, external research data.
