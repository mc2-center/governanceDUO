---
search:
  boost: 5.0
---

# Slot: createdBy 


_Synapse numeric user id of the record's creator. Distinct from ContributionMixin's contributorName, which is this repo's own free-text curator-provenance field, not Synapse's own numeric CREATED_BY column — both coexist on AccessRequirement without collision._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/createdBy](https://w3id.org/sage-bionetworks/governance-duo/slot/createdBy)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SynapseAccessRequirementMixin](../classes/SynapseAccessRequirementMixin.md) | The Synapse-native ACCESS_REQUIREMENT row fields |  no  |
| [AccessRequirement](../classes/AccessRequirement.md) | Representation of a Synapse Access Requirement and its relationships to entit... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Integer](../types/Integer.md) |
| Domain Of | [SynapseAccessRequirementMixin](../classes/SynapseAccessRequirementMixin.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:createdBy |
| native | governanceduo:createdBy |
| exact | dcterms:creator |




## LinkML Source

<details>
```yaml
name: createdBy
description: Synapse numeric user id of the record's creator. Distinct from ContributionMixin's
  contributorName, which is this repo's own free-text curator-provenance field, not
  Synapse's own numeric CREATED_BY column — both coexist on AccessRequirement without
  collision.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
exact_mappings:
- dcterms:creator
rank: 1000
domain_of:
- SynapseAccessRequirementMixin
range: integer

```
</details></div>