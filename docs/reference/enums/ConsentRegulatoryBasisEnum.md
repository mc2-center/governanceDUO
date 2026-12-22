---
search:
  boost: 2.0
---


# Enum: ConsentRegulatoryBasisEnum 




_The regulation or policy that is the legal basis of a consent. The values are codes of the FHIR consentpolicycodes code system that relate to research._



<div data-search-exclude markdown="1">

URI: [governanceduo:enum/ConsentRegulatoryBasisEnum](https://w3id.org/sage-bionetworks/governance-duo/enum/ConsentRegulatoryBasisEnum)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| hipaa-auth | consentpolicy:hipaa-auth | HIPAA Authorization |
| hipaa-research | consentpolicy:hipaa-research | HIPAA Research Authorization |
| nih-hipaa | consentpolicy:nih-hipaa | HHS NIH HIPAA Research Authorization |
| nci | consentpolicy:nci | NCI Cancer Clinical Trial consent |
| nih-grdr | consentpolicy:nih-grdr | NIH Global Rare Disease Patient Registry and Data Repository consent |
| nih-527 | consentpolicy:nih-527 | NIH Authorization for the Release of Medical Information |
| ga4gh | consentpolicy:ga4gh | Population origins and ancestry research consent |
| cric | consentpolicy:cric | Common Rule Informed Consent |




## Slots

| Name | Description |
| ---  | --- |
| [consentGroupRegulatoryBasis](../slots/consentGroupRegulatoryBasis.md) | The regulation or policy that is the legal basis of the consent |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo






## LinkML Source

<details>
```yaml
name: ConsentRegulatoryBasisEnum
description: The regulation or policy that is the legal basis of a consent. The values
  are codes of the FHIR consentpolicycodes code system that relate to research.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
rank: 1000
permissible_values:
  hipaa-auth:
    text: hipaa-auth
    description: HIPAA Authorization.
    meaning: consentpolicy:hipaa-auth
  hipaa-research:
    text: hipaa-research
    description: HIPAA Research Authorization.
    meaning: consentpolicy:hipaa-research
  nih-hipaa:
    text: nih-hipaa
    description: HHS NIH HIPAA Research Authorization.
    meaning: consentpolicy:nih-hipaa
  nci:
    text: nci
    description: NCI Cancer Clinical Trial consent.
    meaning: consentpolicy:nci
  nih-grdr:
    text: nih-grdr
    description: NIH Global Rare Disease Patient Registry and Data Repository consent.
    meaning: consentpolicy:nih-grdr
  nih-527:
    text: nih-527
    description: NIH Authorization for the Release of Medical Information.
    meaning: consentpolicy:nih-527
  ga4gh:
    text: ga4gh
    description: Population origins and ancestry research consent.
    meaning: consentpolicy:ga4gh
  cric:
    text: cric
    description: Common Rule Informed Consent.
    meaning: consentpolicy:cric

```
</details>

</div>