---
search:
  boost: 5.0
---

# Slot: consentGroupFormVersion 


_The version of the consent form that the group signed._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupFormVersion](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupFormVersion)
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








## See Also

* [https://hl7.org/fhir/R5/consent-definitions.html#Consent.sourceReference](https://hl7.org/fhir/R5/consent-definitions.html#Consent.sourceReference)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupFormVersion |
| native | governanceduo:consentGroupFormVersion |




## LinkML Source

<details>
```yaml
name: consentGroupFormVersion
description: The version of the consent form that the group signed.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/consent-definitions.html#Consent.sourceReference
rank: 1000
domain_of:
- ConsentGroup
range: string

```
</details></div>