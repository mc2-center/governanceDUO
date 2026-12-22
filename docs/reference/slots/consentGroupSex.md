---
search:
  boost: 5.0
---

# Slot: consentGroupSex 


_The sex of the participants in the consent group. Provide multiple values as a comma-separated list._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupSex](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupSex)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ConsentGroup](../classes/ConsentGroup.md) | A cohort of individuals who consented into a study under the same consent ter... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ConsentGroupSexEnum](../enums/ConsentGroupSexEnum.md) |
| Domain Of | [ConsentGroup](../classes/ConsentGroup.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |








## Comments

* NCIT:C28421 "Sex" — the term is the sex of one individual. This slot lists the sexes of a group, so the mapping is close, not exact. Verified live and non-obsolete via the OLS4 API.

## See Also

* [https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic](https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupSex |
| native | governanceduo:consentGroupSex |
| close | NCIT:C28421 |




## LinkML Source

<details>
```yaml
name: consentGroupSex
description: The sex of the participants in the consent group. Provide multiple values
  as a comma-separated list.
comments:
- NCIT:C28421 "Sex" — the term is the sex of one individual. This slot lists the sexes
  of a group, so the mapping is close, not exact. Verified live and non-obsolete via
  the OLS4 API.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic
close_mappings:
- NCIT:C28421
rank: 1000
domain_of:
- ConsentGroup
range: ConsentGroupSexEnum
multivalued: true

```
</details></div>