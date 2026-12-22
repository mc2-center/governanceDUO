---
search:
  boost: 5.0
---

# Slot: consentGroupPeriodStart 


_The date on which the consent starts. Use the format YYYY-MM-DD._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupPeriodStart](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupPeriodStart)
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

* [https://hl7.org/fhir/R5/consent-definitions.html#Consent.period](https://hl7.org/fhir/R5/consent-definitions.html#Consent.period)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupPeriodStart |
| native | governanceduo:consentGroupPeriodStart |




## LinkML Source

<details>
```yaml
name: consentGroupPeriodStart
description: The date on which the consent starts. Use the format YYYY-MM-DD.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/consent-definitions.html#Consent.period
rank: 1000
domain_of:
- ConsentGroup
range: string

```
</details></div>