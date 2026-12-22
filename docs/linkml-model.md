# The LinkML model

The entry point of the model is
[`governance_duo.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/governance_duo.yaml). It imports
every other file and declares all prefixes. To use only a part of the model, import
one file instead.

## Import graph

No leaf file imports an entity file, so there are no import cycles.

```mermaid
graph LR
    types[linkml:types]
    base[base_entity.yaml]
    props[props.yaml]
    enums[enums.yaml]
    mixins[mixins.yaml]
    pf[policy_fabric.yaml]
    ar[access_requirement.yaml]
    res[resource.yaml]
    study[study.yaml]
    irb[irb.yaml]
    cg[consent_group.yaml]
    schema[schema.yaml]
    umbrella[governance_duo.yaml]

    base --> types
    props --> types
    enums --> types
    mixins --> types
    mixins --> props
    mixins --> enums
    pf --> types
    pf --> mixins
    ar --> base
    ar --> mixins
    ar --> props
    res --> base
    res --> mixins
    res --> props
    study --> base
    study --> mixins
    study --> props
    irb --> base
    irb --> mixins
    irb --> props
    cg --> base
    cg --> mixins
    cg --> props
    schema --> base
    schema --> props

    umbrella --> base
    umbrella --> props
    umbrella --> enums
    umbrella --> mixins
    umbrella --> pf
    umbrella --> ar
    umbrella --> res
    umbrella --> study
    umbrella --> irb
    umbrella --> cg
    umbrella --> schema
```

## Files

| File | Role | Key classes, slots, and enums |
| --- | --- | --- |
| [`base_entity.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/base_entity.yaml) | Shared abstract root | `BaseEntity`. It has one `id` slot with `slot_uri: dcterms:identifier`. Each class narrows the slot with `slot_usage`. |
| [`props.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/props.yaml) | Slots and enums that two or more classes use | `AccessRequirementKey`, `StudyKey`, `IRBKey`, `GeographicalRegionEnum` (ISO 3166-1 alpha-2), `DeidentificationTypeEnum` |
| [`enums.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/enums.yaml) | Shared vocabularies | `Permission`, `AccessRequirementType`, `DataTier` |
| [`mixins.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/mixins.yaml) | Shared slots, the DUO vocabulary, and the conditional rules | `GovernanceMixin`, `ContributionMixin`, `PolicyFabricMixin`, `AssetBinding`, `SynapseAccessRequirementMixin`, `DataUseModifierEnum`, `DataPermissionEnum`, `LicenseEnum` |
| [`access_requirement.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/access_requirement.yaml) | `AccessRequirement` | `is_a BaseEntity` and all four mixins. The id pattern is `^access_requirement\.\d+$`. |
| [`resource.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/resource.yaml) | `Resource` | `is_a BaseEntity` and `GovernanceMixin` |
| [`study.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/study.yaml) | `Study` | `is_a BaseEntity` and `GovernanceMixin`. Several slots carry caDSR `cde_id` annotations. |
| [`irb.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/irb.yaml) | `IRB`: an IRB approval record with protocol number, name, status, and the `AccessRequirement` and `Study` it covers | `is_a BaseEntity` and `ContributionMixin`; `IRBApprovalStatusEnum` |
| [`consent_group.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/consent_group.yaml) | `ConsentGroup`: a cohort that consented into a study under the same terms, with the `AccessRequirement` and `Study` it links to | `is_a BaseEntity`, `GovernanceMixin`, and `ContributionMixin`; `ConsentStatusEnum`, `ConsentRegulatoryBasisEnum`, `ConsentGroupSexEnum` |
| [`schema.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/schema.yaml) | `Schema`: a registered JSON schema | `is_a BaseEntity` |
| [`policy_fabric.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/policy_fabric.yaml) | The Policy Fabric binding schema. See [Policy Fabric](policy-fabric.md). | `PolicyCardBinding`, `PolicyCardBindingCollection`, `CredentialRequirement`, `ReferenceValueSource`, `CredentialTypeEnum` |

The [schema reference](reference/index.md) has the full detail for each class, slot,
and enum.

## Mixins

- `GovernanceMixin` holds the DUO data use modifiers (`dataUseModifiers`), the detail
  slots for each modifier, and the conditional rules.
- `ContributionMixin` holds `contributorName` and `contributionDate`. Both are required.
- `PolicyFabricMixin` holds optional Policy Fabric deployment fields. See
  [Policy Fabric](policy-fabric.md).
- `SynapseAccessRequirementMixin` holds the native Synapse fields of an access
  requirement, such as `accessType`, `concreteType`, and `isTwoFaRequired`.

## Enums

The slots `accessType`, `concreteType`, and `dataTier` use the enums `Permission`,
`AccessRequirementType`, and `DataTier` from `enums.yaml`. `DataUseModifierEnum` lists
the DUO codes and the DUOPlus terms. `DataPermissionEnum` and `LicenseEnum` list the
permission and license values.

## DUO term reuse and other ontology mappings

The model reuses real DUO terms by IRI. The permissible values of
`DataUseModifierEnum` carry `meaning: DUO:0000007` and similar values. These point to
the real `obo:DUO_<n>` IRI.

Some slots carry `exact_mappings` or `close_mappings` to other ontology terms. The
[README](https://github.com/mc2-center/governanceDUO/blob/main/README.md#ontology-mappings)
explains the difference and lists the mappings. The slots in `study.yaml` also carry
`annotations.cde_id`. This annotation links a slot to an NCI caDSR Common Data
Element.

## The DUOPlus1-7 extension

Sage extends the DUO data use modifiers with seven local terms, `DUOPlus1` to
`DUOPlus7`. DUO has no term for these concepts. The terms are values of
`DataUseModifierEnum` in `mixins.yaml`.

Each term has the annotation `sage_extension: true`. Each term has a `meaning` in the
`sagegov:` namespace (`https://sagebionetworks.org/governance/`). Real DUO terms use
`obo:DUO_` IRIs instead.

Each term means that one detail slot is relevant to governance decisions. A
conditional rule in `GovernanceMixin` makes that slot required when the term is
present.

| Term | Meaning | Required slot |
| --- | --- | --- |
| `DUOPlus1` | Source geography is relevant | `sourceGeography` |
| `DUOPlus2` | Study population is relevant | `populationType` |
| `DUOPlus3` | Data deidentification is relevant | `deidentificationType` |
| `DUOPlus4` | A data permission designation applies | `dataPermission` |
| `DUOPlus5` | A data tier designation applies | `dataTier` |
| `DUOPlus6` | A license applies | `license` |
| `DUOPlus7` | Attribution conditions apply | `attribution` |

The value `Pending Annotation` is also a value of `DataUseModifierEnum`. It marks a
record that a curator has not annotated yet. It is not a data use condition and it
has no `meaning`.

## Identifiers

Each class sets a regex `pattern` for its `id` slot in `slot_usage`:

| Class | Pattern |
| --- | --- |
| `AccessRequirement` | `^access_requirement\.\d+$` |
| `Resource` | `^resource\.[A-Za-z0-9]+$` |
| `Study` | `^study\.[A-Za-z0-9_-]+$` |
| `IRB` | `^irb\.[A-Za-z0-9_-]+$` |
| `Schema` | `^schema\.[A-Za-z0-9_-]+$` |
| `ConsentGroup` | `^consent_group\.[A-Za-z0-9_-]+$` |

The `id` slot on `BaseEntity` has `identifier: true` and `slot_uri: dcterms:identifier`.
The ids are dotted strings without a colon. This follows the convention of
[SageCommonDataModel](https://github.com/Sage-Bionetworks/SageCommonDataModel).

## The conditional rules of GovernanceMixin

`GovernanceMixin` has about 36 `rules` entries. Each rule makes a detail slot required
when a specific DUO code is in `dataUseModifiers`. The code `DUO:0000021` (Ethics
Approval Required) requires the `IRBKey` slot. The `IRB` class holds the matching
record. Example:

```yaml
rules:
  - preconditions:
      slot_conditions:
        dataUseModifiers:
          equals_string: DUO:0000022
    postconditions:
      slot_conditions:
        geographicalRestriction:
          required: true
```

This rule means: if `dataUseModifiers` contains `DUO:0000022` (Geographical
Restriction), then `geographicalRestriction` is required. `linkml-validate` and the
`if/then` conditions in the generated JSON schemas enforce these rules.

## An example record

[`examples/study.example.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/examples/study.example.yaml):

```yaml
id: study.mc2-jax-5xfad
grantNumber:
  - U54AG079754
studyName: MC2 Center Pilot Study
studyDescription: >-
  Pilot investigation into tumor microenvironment signaling in a genetically
  engineered mouse model cohort.
studyInvestigator: Jane Doe
studyParticipantNumber: 25
studySampleNumber: 40
studyDeidentificationType:
  - SafeHarbor
studyDbgapAccessionId: phs000123
dataUseModifiers:
  - DUOPlus1
sourceGeography:
  - US
```

The list `dataUseModifiers` contains `DUOPlus1`. The rule for `DUOPlus1` requires
`sourceGeography`. The record has `sourceGeography` with the value `US`. The
[schema reference for Study](reference/classes/Study.md) shows this record as an
embedded example.
