# governanceDUO model

This site documents the governance metadata model of Sage Bionetworks. The model is
written in [LinkML](https://linkml.io). It describes Synapse Access Requirements (ARs)
with Data Use Ontology (DUO) terms.

The LinkML schema in [`src/governance_duo/schema/`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/governance_duo.yaml)
is the single source of truth.

## Classes

| Class | Purpose |
| --- | --- |
| `AccessRequirement` | A Synapse AR, with its DUO conditions and curator provenance |
| `Study` | A grant, publication, data source, or other grouping of resources |
| `Resource` | A file, code, or other resource that is stored in Synapse |
| `Schema` | A registered JSON schema |
| `IRB` | An Institutional Review Board approval record |

The classes use four mixins: `GovernanceMixin`, `ContributionMixin`,
`PolicyFabricMixin`, and `SynapseAccessRequirementMixin`.

## Pages

- [The LinkML model](linkml-model.md): files, mixins, enums, DUO rules, and identifiers.
- [Policy Fabric](policy-fabric.md): the Policy Fabric fields, binding schema, and binding data.
- [Schema reference](reference/index.md): generated pages for every class, slot, and enum.

## Regenerate the reference

Run these commands from the repository root:

```
pip install -r requirements.txt
make docs
make docs-serve
```

The `make docs` command writes the reference pages to `docs/reference/`. The
`make docs-serve` command shows the site on a local server. The `make docs-build`
command builds the site.

The [README](https://github.com/mc2-center/governanceDUO/blob/main/README.md) explains how to register the JSON schemas in Synapse.
