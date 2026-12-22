# governanceDUO model

This repository holds the governance metadata model of Sage Bionetworks. The model
is written in [LinkML](https://linkml.io). It describes Synapse Access Requirements
(ARs) with Data Use Ontology (DUO) terms.

The LinkML schema in `src/governance_duo/schema/` is the single source of truth.
The repository also holds example records, Synapse JSON schemas generated from the
model, and the documentation site.

Documentation: <https://mc2-center.github.io/governanceDUO/>

## What the model describes

The Data Use Ontology (DUO) lets users tag datasets with conditions for use. Sage
extends DUO with seven local terms (see [DUOPlus1-7](#the-duoplus1-7-extension)).
Synapse can use these terms as derived annotations. Synapse then assigns ARs to
entities based on those annotations.

The model has six classes:

| Class | Purpose |
| --- | --- |
| `AccessRequirement` | A Synapse AR, with its DUO conditions and curator provenance |
| `Study` | A grant, publication, data source, or other grouping of resources |
| `Resource` | A file, code, or other resource that is stored in Synapse |
| `Schema` | A registered JSON schema |
| `IRB` | An Institutional Review Board approval record |
| `ConsentGroup` | A cohort of individuals who consented into a study under the same consent terms |

All six classes extend the abstract class `BaseEntity`. The classes use four mixins:

| Mixin | Purpose |
| --- | --- |
| `GovernanceMixin` | The DUO data use modifiers, their detail slots, and the conditional rules |
| `ContributionMixin` | The curator name and the contribution date |
| `PolicyFabricMixin` | Optional fields for deployment into Policy Fabric |
| `SynapseAccessRequirementMixin` | The native Synapse access requirement fields |

The model also defines these enums:
`DataUseModifierEnum`, `DataPermissionEnum`, `LicenseEnum`, `Permission`,
`AccessRequirementType`, `DataTier`, `GeographicalRegionEnum`,
`DeidentificationTypeEnum`, `IRBApprovalStatusEnum`, `StudyIndexDateEnum`,
`ConsentStatusEnum`, `ConsentRegulatoryBasisEnum`, `ConsentGroupSexEnum`, and
`CredentialTypeEnum`.

Policy Fabric is part of the model. Read [Policy Fabric](docs/policy-fabric.md)
for the details.

## Repository layout

| Path | Contents |
| --- | --- |
| [`src/governance_duo/schema/`](src/governance_duo/schema/governance_duo.yaml) | The LinkML schema. `governance_duo.yaml` is the entry point. |
| [`examples/`](examples/) | Example records that the schema validates |
| [`data/policy_fabric_bindings.yaml`](data/policy_fabric_bindings.yaml) | Policy Fabric binding data (`PolicyCardBindingCollection`) |
| `json_schemas/` | Generated Synapse JSON schemas, one for each curated class |
| `scripts/` | Scripts that build the JSON schemas and validate the examples |
| `docs/` | Source of the documentation site |
| [`archive/`](archive/) | Legacy `schematic` CSV model, JSON schemas, and scripts. Nothing builds from these legacy schematic files. |

The page [The LinkML model](docs/linkml-model.md#files) describes each file in
`src/governance_duo/schema/`.

## Working with the model

Install the tools:

```
pip install -r requirements.txt
```

Run the targets from the repository root:

| Command | Action |
| --- | --- |
| `make test` | Run `lint`, `validate-examples`, and `json-schemas-check`. This is the default target. |
| `make lint` | Lint the LinkML schema |
| `make validate-examples` | Validate every file in `examples/` and the Policy Fabric binding data |
| `make json-schemas` | Write `json_schemas/<Class>.json` for `AccessRequirement`, `Study`, `Resource`, `Schema`, `IRB`, and `ConsentGroup` |
| `make json-schemas-check` | Check that `json_schemas/` matches a fresh build |
| `make docs` | Generate the schema reference pages in `docs/reference/` |
| `make docs-build` | Build the documentation site |
| `make docs-serve` | Serve the documentation site locally |
| `make clean` | Remove generated files |

The workflow `.github/workflows/validate.yml` runs `make test` on every change. The
workflow `.github/workflows/docs.yml` publishes the documentation site.

## Ontology mappings

The model reuses real DUO terms by IRI (`meaning: DUO:0000007`). It does not mint
them again. Some slots also carry `exact_mappings` or `close_mappings` to other
ontology terms. An exact mapping means the concepts match. A close mapping means the
shape differs. For example, a slot holds a literal value and the term is an object
property.

| Slot | Mapping | Term |
| --- | --- | --- |
| `ContributionMixin.contributorName` | close | `prov:wasAttributedTo` |
| `ContributionMixin.contributionDate` | close | `prov:generatedAtTime` |
| `GovernanceMixin.collaborationRequired` | exact | `NCIT:C221739` |
| `GovernanceMixin.dataTier` | exact | `NCIT:C175887` "Open or Controlled Data Access Indicator" |
| `GovernanceMixin.deidentificationType`, `Study.studyDeidentificationType` | close | `T4FS:0000414` "de-identification" |
| `GovernanceMixin.attribution` | close | `ebiswo:9000006` "Attribution clause" |
| `Study.studyInvestigator` | close | `NCIT:C19924` "Principal Investigator" |
| `Study.studyDbgapAccessionId` | exact | `NCIT:C173940` "dbGaP Accession Number" |
| `Study.grantNumber` | exact | `EVORAO:grantNumber` |
| `Resource.registeredSchemaUrl`, `Schema.schemaUrl` | exact | `dcterms:conformsTo` |
| `ConsentGroup.consentGroupName` | close | `NCIT:C207544` "Study Cohort Name" |
| `ConsentGroup.consentGroupDescription` | close | `NCIT:C207542` "Study Cohort Description" |
| `ConsentGroup.consentGroupAgeMin` | close | `NCIT:C200031` "Actual Minimum Age of Subject" |
| `ConsentGroup.consentGroupAgeMax` | close | `NCIT:C200032` "Actual Maximum Age of Subject" |
| `ConsentGroup.consentGroupSex` | close | `NCIT:C28421` "Sex" |
| `ConsentGroup.consentGroupFormReference` | close | `NCIT:C16468` "Consent Form" |

The `ebiswo:` prefix is `http://www.ebi.ac.uk/swo/SWO_`. The name `SWO:` is not used.
That name is the canonical OBO Foundry Software Ontology namespace, which is a
different namespace.

## The DUOPlus1-7 extension

Sage extends the DUO data use modifiers with seven local terms, `DUOPlus1` to
`DUOPlus7`. Each term makes one detail slot required. The value `Pending Annotation`
is a curation state. It marks a record that a curator has not annotated yet. The
table of terms and the required slots is in
[The DUOPlus1-7 extension](docs/linkml-model.md#the-duoplus1-7-extension).

## JSON schemas

`make json-schemas` writes one Synapse-compatible JSON schema for each curated class
to `json_schemas/`. The script `scripts/build_json_schemas.py` uses the LinkML
`JsonSchemaGenerator` and then applies fixes for Synapse compatibility. The DUO
conditional rules become `if/then` conditions in the JSON schema.

### Register and bind a schema

Use `utils/synapse_json_schema_bind.py` from the
[mc2-center-dcc](https://github.com/mc2-center/mc2-center-dcc) repository. This
repository does not contain the script. The script registers a JSON schema in a
Synapse organization. It can then bind the schema to a Synapse entity.

| Argument | Meaning |
| --- | --- |
| `-p` | Path to the JSON schema file |
| `-l` | URL of the JSON schema |
| `-n` | Name of the Synapse organization. The default is `Example Organization`. |
| `-v` | Version number to apply to the registered schema |
| `-t` | Synapse ID of the entity to bind the schema to |
| `--no_bind` | Register the schema and do not bind it |
| `-ar` | Mark that the schema includes Access Requirement information. The script then enables derived annotations. |

Give either `-p` or `-l`. If you give no `-t`, the script only registers the schema.
The script enables derived annotations for any schema with the file name component
`AccessRequirement`. It also enables them when you give `-ar`.

The script reads the schema name and version from the file name when you give no
`-v`. The function `get_schema_from_url` in the script documents the file name
conventions.

For `Study`, `Resource`, `Schema`, `IRB`, and `ConsentGroup`, use the file in `json_schemas/` as it
is. Always give `-v`. The value must start with `v`, for example `v1.0.0`.

For `AccessRequirement`, do these steps:

1. Copy `json_schemas/AccessRequirement.json` to a file with the name
   `<PREFIX>.AccessRequirement-v<version>-schema.json`. The `<PREFIX>` must not
   contain `.` or `-`. For example, use `GOV.AccessRequirement-v1.0.0-schema.json`.
2. Pass the copy with `-p`.
3. Do not give `-v`. If you give `-v`, the script reads `<PREFIX>` as the schema name.

The script enables derived annotations for this file automatically. In the example
below, the registered schema name is `AccessRequirement` and the version is `1.0.0`.

Example: register the `AccessRequirement` schema and bind it to a folder.

```
cp json_schemas/AccessRequirement.json /tmp/GOV.AccessRequirement-v1.0.0-schema.json
python utils/synapse_json_schema_bind.py \
  -p /tmp/GOV.AccessRequirement-v1.0.0-schema.json -n "Example Organization" -t syn12345678
```

Example: register the `Study` schema and bind it to a folder.

```
python utils/synapse_json_schema_bind.py \
  -p json_schemas/Study.json -n "Example Organization" -v v1.0.0 -t syn12345678
```

Example: register the schema and do not bind it.

```
python utils/synapse_json_schema_bind.py \
  -p json_schemas/Study.json -n "Example Organization" -v v1.0.0 --no_bind
```

## Using schemas to record governance metadata

Curator Record Sets are the way to record governance metadata. Use one Record Set for
each class. Make separate Record Sets and curation tasks in each Synapse Project.

1. Bind the JSON schema (for example `Study.json`) to the folder for the Record Set.
2. Create a Record Set and a record-based curation task. Use the schema URI or a
   path to a local copy of the JSON schema.
3. Select the curation task on the `Metadata` tab.
4. Add one record in each row. In the Study example, add one Study in each row.
5. Select `Apply Changes` to store the entries.

You can also fill the grid from a CSV file. Use the `Upload` button.

### What is a Study?

A Study is any grant, publication, data source, or other grouping that applies to
resources stored in a Synapse Project. If your program already defined Studies
(for example in a data landscape review), reuse the same groupings.

- Project A holds data from labs 1, 2, and 3. One grant supports all labs. Each lab
  is at a different institution. Make one Study for each lab.
- Projects B, C, and D hold data from labs 4, 5, and 6. Make one Study Record Set in
  each Project with one Study.
- Project E holds data from labs 7 and 8. Project F holds data from labs 8 and 9. The
  two Projects hold different kinds of data. Make one Study Record Set in each
  Project. Record lab 8 as a separate Study in both Projects.

## Resources

- [GA4GH Products](https://www.ga4gh.org/product/data-use-ontology-duo/)
- [EBISPOT DUO](https://github.com/EBISPOT/DUO/blob/master/README.md)
- [Extension of Data Access Management](https://sagebionetworks.jira.com/wiki/spaces/PLFM/pages/2597617665/API+Changes+to+support+Extension+of+Data+Access+Management+to+Users+outside+of+Sage+ACT)

## Related Publications

- The Data Use Ontology to streamline responsible access to human biomedical datasets. Lawson, Jonathan et al., Cell Genomics, Volume 1, Issue 2, 100028, doi: https://doi.org/10.1016/j.xgen.2021.100028
- Aligning NIH's existing data use restrictions to the GA4GH DUO standard. Lawson, Jonathan et al., Cell Genomics, Volume 3, Issue 9, 100381, doi: https://doi.org/10.1016/j.xgen.2023.100381
- Enhancing Data Use Ontology (DUO) for health-data sharing by extending it with ODRL and DPV. Pandit HJ, Esteves B., Semantic Web. 2024;15(4):1473-1498, doi: https://doi.org/10.3233/SW-243583
- Getting your DUCs in a row - standardising the representation of Digital Use Conditions. Jeanson, F., Gibson, S.J., Alper, P. et al., Sci Data 11, 464 (2024), doi: https://doi.org/10.1038/s41597-024-03280-6
