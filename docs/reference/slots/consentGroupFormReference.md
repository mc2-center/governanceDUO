---
search:
  boost: 5.0
---

# Slot: consentGroupFormReference 


_A reference to the consent form. Provide a Synapse id (synNNN) or a URL._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/consentGroupFormReference](https://w3id.org/sage-bionetworks/governance-duo/slot/consentGroupFormReference)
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
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^(syn\d+|https?://\S+)$` |










## Comments

* NCIT:C16468 "Consent Form" — the term is the consent form document. This slot holds a reference to that document, so the mapping is close, not exact. Verified live and non-obsolete via the OLS4 API.

## See Also

* [https://hl7.org/fhir/R5/consent-definitions.html#Consent.sourceReference](https://hl7.org/fhir/R5/consent-definitions.html#Consent.sourceReference)
* [https://hl7.org/fhir/R5/consent-definitions.html#Consent.policyText](https://hl7.org/fhir/R5/consent-definitions.html#Consent.policyText)



## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:consentGroupFormReference |
| native | governanceduo:consentGroupFormReference |
| close | NCIT:C16468 |




## LinkML Source

<details>
```yaml
name: consentGroupFormReference
description: A reference to the consent form. Provide a Synapse id (synNNN) or a URL.
comments:
- NCIT:C16468 "Consent Form" — the term is the consent form document. This slot holds
  a reference to that document, so the mapping is close, not exact. Verified live
  and non-obsolete via the OLS4 API.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
see_also:
- https://hl7.org/fhir/R5/consent-definitions.html#Consent.sourceReference
- https://hl7.org/fhir/R5/consent-definitions.html#Consent.policyText
close_mappings:
- NCIT:C16468
rank: 1000
domain_of:
- ConsentGroup
range: string
pattern: ^(syn\d+|https?://\S+)$

```
</details></div>