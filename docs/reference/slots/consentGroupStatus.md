---
search:
  boost: 5.0
---

# Slot: consentGroupStatus 


_The status of the consent for this group._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupStatus](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupStatus)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ConsentGroup](../classes/ConsentGroup.md) | A cohort of individuals who consented into a study under the same consent ter... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ConsentStatusEnum](../enums/ConsentStatusEnum.md) |
| Domain Of | [ConsentGroup](../classes/ConsentGroup.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |








## See Also

* [https://hl7.org/fhir/R5/consent-definitions.html#Consent.status](https://hl7.org/fhir/R5/consent-definitions.html#Consent.status)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupStatus |
| native | governanceduo:consentGroupStatus |




## LinkML Source

<details>
```yaml
name: consentGroupStatus
description: The status of the consent for this group.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/consent-definitions.html#Consent.status
rank: 1000
domain_of:
- ConsentGroup
range: ConsentStatusEnum

```
</details></div>