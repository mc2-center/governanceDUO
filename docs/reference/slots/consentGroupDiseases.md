---
search:
  boost: 5.0
---

# Slot: consentGroupDiseases 


_The diseases or conditions that the participants in the consent group have. Provide the MONDO ID in format MONDO:id. Provide multiple values as a comma-separated list. To record the disease research that the consent allows, use diseaseSpecificResearch._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupDiseases](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupDiseases)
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
| Multivalued | Yes |
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^MONDO:\d{7}$` |










## See Also

* [https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic](https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupDiseases |
| native | governanceduo:consentGroupDiseases |




## LinkML Source

<details>
```yaml
name: consentGroupDiseases
description: The diseases or conditions that the participants in the consent group
  have. Provide the MONDO ID in format MONDO:id. Provide multiple values as a comma-separated
  list. To record the disease research that the consent allows, use diseaseSpecificResearch.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic
rank: 1000
domain_of:
- ConsentGroup
range: string
multivalued: true
pattern: ^MONDO:\d{7}$

```
</details></div>