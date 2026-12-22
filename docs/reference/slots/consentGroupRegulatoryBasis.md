---
search:
  boost: 5.0
---

# Slot: consentGroupRegulatoryBasis 


_The regulation or policy that is the legal basis of the consent. Provide multiple values as a comma-separated list._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupRegulatoryBasis](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupRegulatoryBasis)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ConsentGroup](../classes/ConsentGroup.md) | A cohort of individuals who consented into a study under the same consent ter... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ConsentRegulatoryBasisEnum](../enums/ConsentRegulatoryBasisEnum.md) |
| Domain Of | [ConsentGroup](../classes/ConsentGroup.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |








## See Also

* [https://hl7.org/fhir/R5/consent-definitions.html#Consent.regulatoryBasis](https://hl7.org/fhir/R5/consent-definitions.html#Consent.regulatoryBasis)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupRegulatoryBasis |
| native | governanceduo:consentGroupRegulatoryBasis |




## LinkML Source

<details>
```yaml
name: consentGroupRegulatoryBasis
description: The regulation or policy that is the legal basis of the consent. Provide
  multiple values as a comma-separated list.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/consent-definitions.html#Consent.regulatoryBasis
rank: 1000
domain_of:
- ConsentGroup
range: ConsentRegulatoryBasisEnum
multivalued: true

```
</details></div>