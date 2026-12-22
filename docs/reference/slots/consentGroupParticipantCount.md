---
search:
  boost: 5.0
---

# Slot: consentGroupParticipantCount 


_The number of participants in the consent group._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupParticipantCount](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupParticipantCount)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ConsentGroup](../classes/ConsentGroup.md) | A cohort of individuals who consented into a study under the same consent ter... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Integer](../types/Integer.md) |
| Domain Of | [ConsentGroup](../classes/ConsentGroup.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |
### Value Constraints

| Property | Value |
| --- | --- |
| Minimum Value | 0 |










## See Also

* [https://hl7.org/fhir/R5/group-definitions.html#Group.quantity](https://hl7.org/fhir/R5/group-definitions.html#Group.quantity)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupParticipantCount |
| native | governanceduo:consentGroupParticipantCount |




## LinkML Source

<details>
```yaml
name: consentGroupParticipantCount
description: The number of participants in the consent group.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/group-definitions.html#Group.quantity
rank: 1000
domain_of:
- ConsentGroup
range: integer
minimum_value: 0

```
</details></div>