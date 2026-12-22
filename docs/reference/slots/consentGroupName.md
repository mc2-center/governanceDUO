---
search:
  boost: 5.0
---

# Slot: consentGroupName 


_The name of the consent group._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupName](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupName)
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








## Comments

* NCIT:C207544 "Study Cohort Name" — a cohort name, but a consent group is a consent-defined cohort and not always a study cohort, so the mapping is close, not exact. Verified live and non-obsolete via the OLS4 API.

## See Also

* [https://hl7.org/fhir/R5/group-definitions.html#Group.name](https://hl7.org/fhir/R5/group-definitions.html#Group.name)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupName |
| native | governanceduo:consentGroupName |
| close | NCIT:C207544 |




## LinkML Source

<details>
```yaml
name: consentGroupName
description: The name of the consent group.
comments:
- NCIT:C207544 "Study Cohort Name" — a cohort name, but a consent group is a consent-defined
  cohort and not always a study cohort, so the mapping is close, not exact. Verified
  live and non-obsolete via the OLS4 API.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/group-definitions.html#Group.name
close_mappings:
- NCIT:C207544
rank: 1000
domain_of:
- ConsentGroup
range: string
required: true

```
</details></div>