"""
validate_examples.py

Runs LinkML validation (the same JSON Schema check `linkml-validate` runs) over
every example instance and the Policy Fabric binding data. This is the place
where the schema's DUO conditional `rules:` are enforced, so a rule-violating
example fails here.

Each file maps to one target class (FILES below). A file in examples/ that is
not in the map fails the check instead of being skipped.

Usage:
    python scripts/validate_examples.py [--schema src/governance_duo/schema/governance_duo.yaml]

author: orion.banks
"""

import argparse
import sys
from pathlib import Path

import yaml
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin

EXAMPLES = Path("examples")
# Keep this list in sync with EXAMPLE_MAP in scripts/prepare_doc_examples.py.
FILES = {
    "examples/access_requirement.example.yaml": "AccessRequirement",
    "examples/access_requirement_two_irbs.example.yaml": "AccessRequirement",
    "examples/access_requirement_policy_fabric.example.yaml": "AccessRequirement",
    "examples/irb.example.yaml": "IRB",
    "examples/consent_group.example.yaml": "ConsentGroup",
    "examples/study.example.yaml": "Study",
    "data/policy_fabric_bindings.yaml": "PolicyCardBindingCollection",
}


def main():
    parser = argparse.ArgumentParser(description="linkml-validate every example and the Policy Fabric binding data.")
    parser.add_argument("--schema", default="src/governance_duo/schema/governance_duo.yaml")
    args = parser.parse_args()

    validator = Validator(args.schema, validation_plugins=[JsonschemaValidationPlugin(closed=True)])
    failures = []
    for path in sorted(EXAMPLES.rglob("*.yaml")):
        if path.as_posix() not in FILES:
            failures.append(f"{path}: no target class mapped (add it to FILES)")
    for name, class_name in FILES.items():
        path = Path(name)
        if not path.is_file():
            failures.append(f"{path}: file not found")
            continue
        for result in validator.validate(yaml.safe_load(path.read_text()), class_name).results:
            failures.append(f"{path} ({class_name}): {result.message}")

    if failures:
        print(f"FAIL  {len(failures)} example validation error(s):")
        for failure in failures:
            print(f"        - {failure}")
        sys.exit(1)
    print(f"linkml-validate: all {len(FILES)} files conform (including the DUO rules).")


if __name__ == "__main__":
    main()
