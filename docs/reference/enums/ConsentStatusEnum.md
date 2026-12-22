---
search:
  boost: 2.0
---


# Enum: ConsentStatusEnum 




_The state of a consent. The values are the codes of the FHIR consent-state-codes code system._



<div data-search-exclude markdown="1">

URI: [governanceduo:enum/ConsentStatusEnum](https://w3id.org/sage-bionetworks/governance-duo/enum/ConsentStatusEnum)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| draft | consentstate:draft | Pending |
| active | consentstate:active | Active |
| inactive | consentstate:inactive | Inactive |
| not-done | consentstate:not-done | Abandoned |
| entered-in-error | consentstate:entered-in-error | Entered in Error |
| unknown | consentstate:unknown | Unknown |




## Slots

| Name | Description |
| ---  | --- |
| [consentGroupStatus](../slots/consentGroupStatus.md) | The status of the consent for this group |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo






## LinkML Source

<details>
```yaml
name: ConsentStatusEnum
description: The state of a consent. The values are the codes of the FHIR consent-state-codes
  code system.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
rank: 1000
permissible_values:
  draft:
    text: draft
    description: Pending. The consent is in development or awaiting use. It is not
      yet intended to be acted upon.
    meaning: consentstate:draft
  active:
    text: active
    description: Active. The consent is to be followed and enforced.
    meaning: consentstate:active
  inactive:
    text: inactive
    description: Inactive. The consent is terminated or replaced.
    meaning: consentstate:inactive
  not-done:
    text: not-done
    description: Abandoned. The consent development ended before it was complete.
    meaning: consentstate:not-done
  entered-in-error:
    text: entered-in-error
    description: Entered in Error. The consent was created wrongly (for example, for
      the wrong patient). Ignore it.
    meaning: consentstate:entered-in-error
  unknown:
    text: unknown
    description: Unknown. The consent is in an indeterminate state.
    meaning: consentstate:unknown

```
</details>

</div>