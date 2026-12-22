"""
build_json_schemas.py

Generates one Synapse-compatible JSON Schema for each curation class
(AccessRequirement, Study, Resource, Schema, IRB, ConsentGroup) from the LinkML schema, using
LinkML's JsonSchemaGenerator. The DUO conditional rules compile into allOf/if/then
blocks. Property names are the camelCase slot names.

Usage:
    python scripts/build_json_schemas.py [--schema src/governance_duo/schema/governance_duo.yaml] [--out-dir json_schemas]
"""

import argparse
import json
from pathlib import Path

from linkml.generators.jsonschemagen import JsonSchemaGenerator

SCHEMA = "src/governance_duo/schema/governance_duo.yaml"
# Record-layer classes filled through curation. PolicyCardBindingCollection is
# reference data, so it is not listed.
CURATOR_CLASSES = ["AccessRequirement", "Study", "Resource", "Schema", "IRB", "ConsentGroup"]


def _drop_boolean_additional_properties(node):
    """Remove every boolean `additionalProperties`. Synapse rejects a boolean value there."""
    if isinstance(node, dict):
        if isinstance(node.get("additionalProperties"), bool):
            del node["additionalProperties"]
        for value in node.values():
            _drop_boolean_additional_properties(value)
    elif isinstance(node, list):
        for item in node:
            _drop_boolean_additional_properties(item)


def _dereference(schema: dict) -> dict:
    """Replace every $ref with its target. Synapse rejects $defs. Local keys on the
    referencing node win over the target's keys."""
    defs = schema.get("$defs", {})

    def resolve(node, seen: frozenset):
        if isinstance(node, dict):
            ref = node.get("$ref")
            if isinstance(ref, str) and ref.startswith("#/$defs/"):
                def_name = ref[len("#/$defs/"):]
                if def_name in seen:
                    raise ValueError(
                        f"Circular $ref while flattening for Synapse: {' -> '.join(seen)} -> {def_name}"
                    )
                target = resolve(defs[def_name], seen | {def_name})
                # Drop the def's title. Synapse uses a property's title as its column
                # name, so a type title (e.g. "Permission") must not replace it.
                target = {k: v for k, v in target.items() if k != "title"}
                return {**target, **{k: resolve(v, seen) for k, v in node.items() if k != "$ref"}}
            return {k: resolve(v, seen) for k, v in node.items()}
        if isinstance(node, list):
            return [resolve(item, seen) for item in node]
        return node

    return {k: resolve(v, frozenset()) for k, v in schema.items() if k != "$defs"}


# Synapse rejects LinkML root metadata (metamodel_version, version). Keep only
# these root keys.
_SYNAPSE_SUPPORTED_ROOT_KEYS = {
    "$schema", "$id", "type", "properties", "title", "description", "allOf", "required",
}


# Synapse accepts only the draft-07 $schema dialect. LinkML emits 2019-09.
# draft-07 supports allOf/if/then, so the DUO conditionals still work.
_SYNAPSE_SCHEMA_DIALECT = "http://json-schema.org/draft-07/schema#"


def build(schema_path: str, class_name: str) -> dict:
    gen = JsonSchemaGenerator(schema_path, top_class=class_name, include_null=False, inline=True)
    # include_null=False: Synapse rejects nullable-type arrays.
    schema = json.loads(gen.serialize())
    schema = _dereference(schema)
    _drop_boolean_additional_properties(schema)
    schema = {k: v for k, v in schema.items() if k in _SYNAPSE_SUPPORTED_ROOT_KEYS}
    schema["$schema"] = _SYNAPSE_SCHEMA_DIALECT
    return schema


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--schema", default=SCHEMA)
    parser.add_argument("--out-dir", default="json_schemas")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for class_name in CURATOR_CLASSES:
        schema = build(args.schema, class_name)
        out_path = out_dir / f"{class_name}.json"
        out_path.write_text(json.dumps(schema, indent=2) + "\n")
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
