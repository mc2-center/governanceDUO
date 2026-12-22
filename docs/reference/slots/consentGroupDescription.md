---
search:
  boost: 5.0
---

# Slot: consentGroupDescription 


_A description of the consent group. Include how the group is defined and what its consent covers._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupDescription](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupDescription)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ConsentGroup](../classes/ConsentGroup.md) | A cohort of individuals who consented into a study under the same consent ter... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](../types/String.md) |
| Domain Of | [ConsentGroup](../classes/ConsentGroup.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |








## See Also

* [https://hl7.org/fhir/R5/group-definitions.html#Group.description](https://hl7.org/fhir/R5/group-definitions.html#Group.description)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupDescription |
| native | governanceduo:consentGroupDescription |




## LinkML Source

<details>
```yaml
name: consentGroupDescription
description: A description of the consent group. Include how the group is defined
  and what its consent covers.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/group-definitions.html#Group.description
rank: 1000
domain_of:
- ConsentGroup
range: string
required: true

```
</details></div>