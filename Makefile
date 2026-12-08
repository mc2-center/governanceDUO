# `make` with no target runs what CI runs.
.DEFAULT_GOAL := test

LINKML_SCHEMA := src/governance_duo/schema/governance_duo.yaml

.PHONY: test lint validate-examples json-schemas json-schemas-check docs-examples docs docs-build docs-serve clean

test: lint validate-examples json-schemas-check

# --ignore-warnings: this schema deliberately keeps the schematic CSV's camelCase
# attribute names (e.g. dataUseModifiers, StudyKey) instead of linkml-lint's preferred
# snake_case, since those names are also live Synapse annotation keys.
lint:
	linkml-lint --ignore-warnings $(LINKML_SCHEMA)

validate-examples:
	python3 scripts/validate_examples.py

json-schemas:
	python3 scripts/build_json_schemas.py --schema $(LINKML_SCHEMA) --out-dir json_schemas

# Rebuild into build/ and compare with the committed json_schemas/.
json-schemas-check:
	rm -rf build/json_schemas
	python3 scripts/build_json_schemas.py --schema $(LINKML_SCHEMA) --out-dir build/json_schemas
	diff -r build/json_schemas json_schemas || (echo "json_schemas/ is out of date: run 'make json-schemas' and commit the result." && exit 1)

docs-examples:
	python3 scripts/prepare_doc_examples.py --examples-dir examples --out-dir docs/example_instances

docs: docs-examples
	gen-doc $(LINKML_SCHEMA) -d docs/reference --render-imports --example-directory docs/example_instances --subfolder-type-separation

# `docs-build` always regenerates docs/reference/ first (via the `docs` target) so the
# preview cannot go stale relative to the schema. `site/` is gitignored build output.
docs-build: docs
	mkdocs build --strict

docs-serve: docs
	mkdocs serve

clean:
	rm -rf build site docs/example_instances
