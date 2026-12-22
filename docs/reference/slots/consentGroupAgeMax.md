---
search:
  boost: 5.0
---

# Slot: consentGroupAgeMax 


_The highest age of the participants in the consent group, in years._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupAgeMax](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupAgeMax)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ConsentGroup](../classes/ConsentGroup.md) | A cohort of individuals who consented into a study under the same consent ter... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](../types/Float.md) |
| Domain Of | [ConsentGroup](../classes/ConsentGroup.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |
### Value Constraints

| Property | Value |
| --- | --- |
| Minimum Value | 0 |










## Comments

* NCIT:C200032 "Actual Maximum Age of Subject" — the term covers subjects in a clinical trial and has no unit. This slot covers a consent group and uses years, so the mapping is close, not exact. Verified live and non-obsolete via the OLS4 API.

## See Also

* [https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic](https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupAgeMax |
| native | governanceduo:consentGroupAgeMax |
| close | NCIT:C200032 |




## LinkML Source

<details>
```yaml
name: consentGroupAgeMax
description: The highest age of the participants in the consent group, in years.
comments:
- NCIT:C200032 "Actual Maximum Age of Subject" — the term covers subjects in a clinical
  trial and has no unit. This slot covers a consent group and uses years, so the mapping
  is close, not exact. Verified live and non-obsolete via the OLS4 API.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic
close_mappings:
- NCIT:C200032
rank: 1000
domain_of:
- ConsentGroup
range: float
minimum_value: 0

```
</details></div>