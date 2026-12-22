---
search:
  boost: 2.0
---


# Enum: ConsentGroupSexEnum 




_The sex of the participants in a consent group._



<div data-search-exclude markdown="1">

URI: [governanceduo:enum/ConsentGroupSexEnum](https://w3id.org/sage-bionetworks/governance-duo/enum/ConsentGroupSexEnum)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| Female | NCIT:C16576 | An individual who belongs to the sex that normally produces ova |
| Male | NCIT:C20197 | An individual who belongs to the sex that normally produces sperm |
| Intersex | NCIT:C45908 | An individual who was born with sex characteristics that are not clearly fema... |
| Unknown | NCIT:C17998 | The sex is not known, not observed, or not recorded |




## Slots

| Name | Description |
| ---  | --- |
| [consentGroupSex](../slots/consentGroupSex.md) | The sex of the participants in the consent group |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo






## LinkML Source

<details>
```yaml
name: ConsentGroupSexEnum
description: The sex of the participants in a consent group.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
rank: 1000
permissible_values:
  Female:
    text: Female
    description: An individual who belongs to the sex that normally produces ova.
    meaning: NCIT:C16576
  Male:
    text: Male
    description: An individual who belongs to the sex that normally produces sperm.
    meaning: NCIT:C20197
  Intersex:
    text: Intersex
    description: An individual who was born with sex characteristics that are not
      clearly female or male.
    meaning: NCIT:C45908
  Unknown:
    text: Unknown
    description: The sex is not known, not observed, or not recorded.
    meaning: NCIT:C17998

```
</details>

</div>