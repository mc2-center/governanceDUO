---
search:
  boost: 10.0
---

# Class: ConsentGroup 


_A cohort of individuals who consented into a study under the same consent terms. The record describes the cohort, its consent, and the access requirements that apply to it. The DUO codes in dataUseModifiers record what the cohort consented to._



<div data-search-exclude markdown="1">



URI: [governanceduo:class/ConsentGroup](https://w3id.org/sage-bionetworks/governance-duo/class/ConsentGroup)





```mermaid
 classDiagram
    class ConsentGroup
    click ConsentGroup href "../../classes/ConsentGroup/"
      GovernanceMixin <|-- ConsentGroup
        click GovernanceMixin href "../../classes/GovernanceMixin/"
      ContributionMixin <|-- ConsentGroup
        click ContributionMixin href "../../classes/ContributionMixin/"
      BaseEntity <|-- ConsentGroup
        click BaseEntity href "../../classes/BaseEntity/"
      
      ConsentGroup : AccessRequirementKey
        
      ConsentGroup : allowedAccountTypes
        
      ConsentGroup : allowedPurposes
        
      ConsentGroup : approvedProjects
        
      ConsentGroup : approvedUsers
        
      ConsentGroup : attribution
        
      ConsentGroup : collaborationRequired
        
      ConsentGroup : consentGroupAgeMax
        
      ConsentGroup : consentGroupAgeMin
        
      ConsentGroup : consentGroupDescription
        
      ConsentGroup : consentGroupDiseases
        
      ConsentGroup : consentGroupFormReference
        
      ConsentGroup : consentGroupFormVersion
        
      ConsentGroup : consentGroupName
        
      ConsentGroup : consentGroupParticipantCount
        
      ConsentGroup : consentGroupPeriodEnd
        
      ConsentGroup : consentGroupPeriodStart
        
      ConsentGroup : consentGroupRegulatoryBasis
        
          
    
        
        
        ConsentGroup --> "*" ConsentRegulatoryBasisEnum : consentGroupRegulatoryBasis
        click ConsentRegulatoryBasisEnum href "../../enums/ConsentRegulatoryBasisEnum/"
    

        
      ConsentGroup : consentGroupSex
        
          
    
        
        
        ConsentGroup --> "*" ConsentGroupSexEnum : consentGroupSex
        click ConsentGroupSexEnum href "../../enums/ConsentGroupSexEnum/"
    

        
      ConsentGroup : consentGroupStatus
        
          
    
        
        
        ConsentGroup --> "0..1" ConsentStatusEnum : consentGroupStatus
        click ConsentStatusEnum href "../../enums/ConsentStatusEnum/"
    

        
      ConsentGroup : contributionDate
        
      ConsentGroup : contributorName
        
      ConsentGroup : dataPermission
        
          
    
        
        
        ConsentGroup --> "*" DataPermissionEnum : dataPermission
        click DataPermissionEnum href "../../enums/DataPermissionEnum/"
    

        
      ConsentGroup : dataTier
        
          
    
        
        
        ConsentGroup --> "*" DataTier : dataTier
        click DataTier href "../../enums/DataTier/"
    

        
      ConsentGroup : dataUseModifiers
        
          
    
        
        
        ConsentGroup --> "*" DataUseModifierEnum : dataUseModifiers
        click DataUseModifierEnum href "../../enums/DataUseModifierEnum/"
    

        
      ConsentGroup : deidentificationType
        
          
    
        
        
        ConsentGroup --> "*" DeidentificationTypeEnum : deidentificationType
        click DeidentificationTypeEnum href "../../enums/DeidentificationTypeEnum/"
    

        
      ConsentGroup : diseaseSpecificResearch
        
      ConsentGroup : geographicalRestriction
        
          
    
        
        
        ConsentGroup --> "*" GeographicalRegionEnum : geographicalRestriction
        click GeographicalRegionEnum href "../../enums/GeographicalRegionEnum/"
    

        
      ConsentGroup : id
        
      ConsentGroup : institutionDids
        
      ConsentGroup : institutionSpecificRestriction
        
      ConsentGroup : IRBKey
        
      ConsentGroup : license
        
          
    
        
        
        ConsentGroup --> "*" LicenseEnum : license
        click LicenseEnum href "../../enums/LicenseEnum/"
    

        
      ConsentGroup : nonprofitLegalForms
        
      ConsentGroup : notAfter
        
      ConsentGroup : populationType
        
      ConsentGroup : prohibitedPurposes
        
      ConsentGroup : publicationMoratorium
        
      ConsentGroup : requiredAgreementDocumentId
        
      ConsentGroup : requiredProfileStatuses
        
      ConsentGroup : researchSpecificRestrictions
        
      ConsentGroup : sourceGeography
        
          
    
        
        
        ConsentGroup --> "*" GeographicalRegionEnum : sourceGeography
        click GeographicalRegionEnum href "../../enums/GeographicalRegionEnum/"
    

        
      ConsentGroup : StudyKey
        
      ConsentGroup : timeLimitOnUse
        
      ConsentGroup : userSpecificRestriction
        
      
```





## Inheritance
* [BaseEntity](../classes/BaseEntity.md)
    * **ConsentGroup** [ [GovernanceMixin](../classes/GovernanceMixin.md) [ContributionMixin](../classes/ContributionMixin.md)]


## Class Properties

| Property | Value |
| --- | --- |
| Tree Root | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [AccessRequirementKey](../slots/AccessRequirementKey.md) | 1..* <br/> [String](../types/String.md) | The Access Requirement id(s) associated with this object | direct |
| [StudyKey](../slots/StudyKey.md) | 1..* <br/> [String](../types/String.md) | The Study id(s) associated with this object | direct |
| [consentGroupName](../slots/consentGroupName.md) | 1 <br/> [String](../types/String.md) | The name of the consent group | direct |
| [consentGroupDescription](../slots/consentGroupDescription.md) | 1 <br/> [String](../types/String.md) | A description of the consent group | direct |
| [consentGroupParticipantCount](../slots/consentGroupParticipantCount.md) | 0..1 <br/> [Integer](../types/Integer.md) | The number of participants in the consent group | direct |
| [consentGroupDiseases](../slots/consentGroupDiseases.md) | * <br/> [String](../types/String.md) | The diseases of the participants in the consent group | direct |
| [consentGroupAgeMin](../slots/consentGroupAgeMin.md) | 0..1 <br/> [Float](../types/Float.md) | The lowest age of the participants in the consent group, in years | direct |
| [consentGroupAgeMax](../slots/consentGroupAgeMax.md) | 0..1 <br/> [Float](../types/Float.md) | The highest age of the participants in the consent group, in years | direct |
| [consentGroupSex](../slots/consentGroupSex.md) | * <br/> [ConsentGroupSexEnum](../enums/ConsentGroupSexEnum.md) | The sex of the participants in the consent group | direct |
| [consentGroupStatus](../slots/consentGroupStatus.md) | 0..1 <br/> [ConsentStatusEnum](../enums/ConsentStatusEnum.md) | The status of the consent for this group | direct |
| [consentGroupPeriodStart](../slots/consentGroupPeriodStart.md) | 0..1 <br/> [String](../types/String.md) | The date on which the consent starts | direct |
| [consentGroupPeriodEnd](../slots/consentGroupPeriodEnd.md) | 0..1 <br/> [String](../types/String.md) | The date on which the consent ends | direct |
| [consentGroupFormVersion](../slots/consentGroupFormVersion.md) | 0..1 <br/> [String](../types/String.md) | The version of the consent form that the group signed | direct |
| [consentGroupFormReference](../slots/consentGroupFormReference.md) | 0..1 <br/> [String](../types/String.md) | A reference to the consent form | direct |
| [consentGroupRegulatoryBasis](../slots/consentGroupRegulatoryBasis.md) | * <br/> [ConsentRegulatoryBasisEnum](../enums/ConsentRegulatoryBasisEnum.md) | The regulation or policy that is the legal basis of the consent | direct |
| [dataUseModifiers](../slots/dataUseModifiers.md) | * <br/> [DataUseModifierEnum](../enums/DataUseModifierEnum.md) | A list of data use modifiers that apply to the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [collaborationRequired](../slots/collaborationRequired.md) | 0..1 <br/> [String](../types/String.md) | If collaboration is required for the access requirement, provide the PI email... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [diseaseSpecificResearch](../slots/diseaseSpecificResearch.md) | * <br/> [String](../types/String.md) | The type(s) of disease research allowed by this access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [geographicalRestriction](../slots/geographicalRestriction.md) | * <br/> [GeographicalRegionEnum](../enums/GeographicalRegionEnum.md) | The specific geographic region(s) to which use is limited by the access requi... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [institutionSpecificRestriction](../slots/institutionSpecificRestriction.md) | * <br/> [String](../types/String.md) | Institutions with specific restrictions associated with the access requiremen... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [institutionDids](../slots/institutionDids.md) | * <br/> [String](../types/String.md) | Institutions with specific restrictions associated with the access requiremen... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [publicationMoratorium](../slots/publicationMoratorium.md) | 0..1 <br/> [String](../types/String.md) | End date of the publication moratorium associated with the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [researchSpecificRestrictions](../slots/researchSpecificRestrictions.md) | 0..1 <br/> [String](../types/String.md) | Research-specific restrictions associated with the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [timeLimitOnUse](../slots/timeLimitOnUse.md) | 0..1 <br/> [Float](../types/Float.md) | Time limit on the use of the data associated with the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [userSpecificRestriction](../slots/userSpecificRestriction.md) | 0..1 <br/> [String](../types/String.md) | The user-specific restrictions associated with the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [sourceGeography](../slots/sourceGeography.md) | * <br/> [GeographicalRegionEnum](../enums/GeographicalRegionEnum.md) | The geographical source of the data associated with the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [populationType](../slots/populationType.md) | 0..1 <br/> [String](../types/String.md) | The population studied in the research associated with the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [deidentificationType](../slots/deidentificationType.md) | * <br/> [DeidentificationTypeEnum](../enums/DeidentificationTypeEnum.md) | The type of de-identification applied to the data associated with the access ... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [dataPermission](../slots/dataPermission.md) | * <br/> [DataPermissionEnum](../enums/DataPermissionEnum.md) | The permissions associated with the data under the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [dataTier](../slots/dataTier.md) | * <br/> [DataTier](../enums/DataTier.md) | The tier of data access associated with the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [license](../slots/license.md) | * <br/> [LicenseEnum](../enums/LicenseEnum.md) | The license under which the data associated with the access requirement is sh... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [attribution](../slots/attribution.md) | 0..1 <br/> [String](../types/String.md) | The attribution statement for the data associated with the access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [requiredAgreementDocumentId](../slots/requiredAgreementDocumentId.md) | 0..1 <br/> [String](../types/String.md) | DID of the terms/agreement document the requester must accept before this acc... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [notAfter](../slots/notAfter.md) | 0..1 <br/> [String](../types/String.md) | ISO-8601 datetime after which use is no longer permitted | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [allowedPurposes](../slots/allowedPurposes.md) | * <br/> [String](../types/String.md) | Research purpose term(s) for which use is allowed | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [prohibitedPurposes](../slots/prohibitedPurposes.md) | * <br/> [String](../types/String.md) | Research purpose term(s) for which use is explicitly disallowed | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [nonprofitLegalForms](../slots/nonprofitLegalForms.md) | * <br/> [String](../types/String.md) | Legal entity form(s) qualifying as not-for-profit, coded per ISO 20275:2017 (... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [approvedProjects](../slots/approvedProjects.md) | * <br/> [String](../types/String.md) | DID(s) of project(s) approved to use the data under this access requirement | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [approvedUsers](../slots/approvedUsers.md) | * <br/> [String](../types/String.md) | Identifier(s) of specifically approved users | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [allowedAccountTypes](../slots/allowedAccountTypes.md) | * <br/> [String](../types/String.md) | Account type(s) permitted to access the data (checked against UserPlatformCre... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [requiredProfileStatuses](../slots/requiredProfileStatuses.md) | * <br/> [String](../types/String.md) | Profile status value(s) a requester's account must have (checked against User... | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [IRBKey](../slots/IRBKey.md) | * <br/> [String](../types/String.md) | The IRB record id(s) associated with this object | [GovernanceMixin](../classes/GovernanceMixin.md) |
| [contributorName](../slots/contributorName.md) | 1 <br/> [String](../types/String.md) | The name of the person who added this access requirement | [ContributionMixin](../classes/ContributionMixin.md) |
| [contributionDate](../slots/contributionDate.md) | 1 <br/> [String](../types/String.md) | The date on which the access requirement was added | [ContributionMixin](../classes/ContributionMixin.md) |
| [id](../slots/id.md) | 1 <br/> [String](../types/String.md) | A unique identifier for the consent group record | [BaseEntity](../classes/BaseEntity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:ConsentGroup |
| native | governanceduo:ConsentGroup |
| related | fhir:Consent |
| close | fhir:Group |




## Examples
### Example: ConsentGroup-001

```yaml
id: consent_group.mc2-jax-5xfad-v2
contributorName: Jane Doe
contributionDate: "2026-12-21"
AccessRequirementKey: [access_requirement.201]
StudyKey: [study.mc2-jax-5xfad]
consentGroupName: MC2 Pilot Cohort, Consent Version 2
consentGroupDescription: >-
  Adult participants who signed version 2 of the consent form. The consent
  allows research on Alzheimer disease only.
consentGroupParticipantCount: 25
consentGroupDiseases:
  - MONDO:0004975
consentGroupAgeMin: 18
consentGroupAgeMax: 90
consentGroupSex:
  - Female
  - Male
consentGroupStatus: active
consentGroupPeriodStart: "2025-01-01"
consentGroupPeriodEnd: "2030-12-31"
consentGroupFormVersion: "2.0"
consentGroupFormReference: syn12345678
consentGroupRegulatoryBasis:
  - hipaa-research
  - cric
dataUseModifiers:
  - DUO:0000007
diseaseSpecificResearch:
  - MONDO:0004975

```



## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ConsentGroup
description: A cohort of individuals who consented into a study under the same consent
  terms. The record describes the cohort, its consent, and the access requirements
  that apply to it. The DUO codes in dataUseModifiers record what the cohort consented
  to.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
close_mappings:
- fhir:Group
related_mappings:
- fhir:Consent
is_a: BaseEntity
mixins:
- GovernanceMixin
- ContributionMixin
slots:
- AccessRequirementKey
- StudyKey
- consentGroupName
- consentGroupDescription
- consentGroupParticipantCount
- consentGroupDiseases
- consentGroupAgeMin
- consentGroupAgeMax
- consentGroupSex
- consentGroupStatus
- consentGroupPeriodStart
- consentGroupPeriodEnd
- consentGroupFormVersion
- consentGroupFormReference
- consentGroupRegulatoryBasis
slot_usage:
  id:
    name: id
    description: A unique identifier for the consent group record.
    examples:
    - value: consent_group.mc2-jax-5xfad-v2
    pattern: ^consent_group\.[A-Za-z0-9_-]+$
  AccessRequirementKey:
    name: AccessRequirementKey
    required: true
  StudyKey:
    name: StudyKey
    required: true
tree_root: true

```
</details>

### Induced

<details>
```yaml
name: ConsentGroup
description: A cohort of individuals who consented into a study under the same consent
  terms. The record describes the cohort, its consent, and the access requirements
  that apply to it. The DUO codes in dataUseModifiers record what the cohort consented
  to.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
close_mappings:
- fhir:Group
related_mappings:
- fhir:Consent
is_a: BaseEntity
mixins:
- GovernanceMixin
- ContributionMixin
slot_usage:
  id:
    name: id
    description: A unique identifier for the consent group record.
    examples:
    - value: consent_group.mc2-jax-5xfad-v2
    pattern: ^consent_group\.[A-Za-z0-9_-]+$
  AccessRequirementKey:
    name: AccessRequirementKey
    required: true
  StudyKey:
    name: StudyKey
    required: true
attributes:
  AccessRequirementKey:
    name: AccessRequirementKey
    annotations:
      foreign_key:
        tag: foreign_key
        value: true
    description: The Access Requirement id(s) associated with this object. Provide
      multiple values as a comma-separated list.
    comments:
    - 'An untyped string with a pattern, not a typed range: this leaf file cannot
      import entity files without an import cycle.'
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - Resource
    - Schema
    - Study
    - IRB
    - ConsentGroup
    range: string
    required: true
    multivalued: true
    pattern: ^access_requirement\.\d+$
  StudyKey:
    name: StudyKey
    annotations:
      foreign_key:
        tag: foreign_key
        value: true
    description: The Study id(s) associated with this object. Provide multiple values
      as a comma-separated list.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - AccessRequirement
    - Resource
    - Schema
    - IRB
    - ConsentGroup
    range: string
    required: true
    multivalued: true
    pattern: ^study\.[A-Za-z0-9_-]+$
  consentGroupName:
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
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: string
    required: true
  consentGroupDescription:
    name: consentGroupDescription
    description: A description of the consent group. Include how the group is defined
      and what its consent covers.
    comments:
    - NCIT:C207542 "Study Cohort Description" — a narrative of a study cohort. A consent
      group also describes its consent, so the mapping is close, not exact. Verified
      live and non-obsolete via the OLS4 API.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/group-definitions.html#Group.description
    close_mappings:
    - NCIT:C207542
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: string
    required: true
  consentGroupParticipantCount:
    name: consentGroupParticipantCount
    description: The number of participants in the consent group.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/group-definitions.html#Group.quantity
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: integer
    minimum_value: 0
  consentGroupDiseases:
    name: consentGroupDiseases
    description: The diseases of the participants in the consent group. Provide the
      MONDO ID in format MONDO:id. Provide multiple values as a comma-separated list.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: string
    multivalued: true
    pattern: ^MONDO:\d{7}$
  consentGroupAgeMin:
    name: consentGroupAgeMin
    description: The lowest age of the participants in the consent group, in years.
    comments:
    - NCIT:C200031 "Actual Minimum Age of Subject" — the term covers subjects in a
      clinical trial and has no unit. This slot covers a consent group and uses years,
      so the mapping is close, not exact. Verified live and non-obsolete via the OLS4
      API.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic
    close_mappings:
    - NCIT:C200031
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: float
    minimum_value: 0
  consentGroupAgeMax:
    name: consentGroupAgeMax
    description: The highest age of the participants in the consent group, in years.
    comments:
    - NCIT:C200032 "Actual Maximum Age of Subject" — the term covers subjects in a
      clinical trial and has no unit. This slot covers a consent group and uses years,
      so the mapping is close, not exact. Verified live and non-obsolete via the OLS4
      API.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic
    close_mappings:
    - NCIT:C200032
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: float
    minimum_value: 0
  consentGroupSex:
    name: consentGroupSex
    description: The sex of the participants in the consent group. Provide multiple
      values as a comma-separated list.
    comments:
    - NCIT:C28421 "Sex" — the term is the sex of one individual. This slot lists the
      sexes of a group, so the mapping is close, not exact. Verified live and non-obsolete
      via the OLS4 API.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/group-definitions.html#Group.characteristic
    close_mappings:
    - NCIT:C28421
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: ConsentGroupSexEnum
    multivalued: true
  consentGroupStatus:
    name: consentGroupStatus
    description: The status of the consent for this group.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/consent-definitions.html#Consent.status
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: ConsentStatusEnum
  consentGroupPeriodStart:
    name: consentGroupPeriodStart
    description: The date on which the consent starts. Use the format YYYY-MM-DD.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/consent-definitions.html#Consent.period
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: string
  consentGroupPeriodEnd:
    name: consentGroupPeriodEnd
    description: The date on which the consent ends. Use the format YYYY-MM-DD.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/consent-definitions.html#Consent.period
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: string
  consentGroupFormVersion:
    name: consentGroupFormVersion
    description: The version of the consent form that the group signed.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/consent-definitions.html#Consent.sourceReference
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: string
  consentGroupFormReference:
    name: consentGroupFormReference
    description: A reference to the consent form. Provide a Synapse id (synNNN) or
      a URL.
    comments:
    - NCIT:C16468 "Consent Form" — the term is the consent form document. This slot
      holds a reference to that document, so the mapping is close, not exact. Verified
      live and non-obsolete via the OLS4 API.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/consent-definitions.html#Consent.sourceReference
    - https://hl7.org/fhir/R5/consent-definitions.html#Consent.policyText
    close_mappings:
    - NCIT:C16468
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: string
    pattern: ^(syn\d+|https?://\S+)$
  consentGroupRegulatoryBasis:
    name: consentGroupRegulatoryBasis
    description: The regulation or policy that is the legal basis of the consent.
      Provide multiple values as a comma-separated list.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    see_also:
    - https://hl7.org/fhir/R5/consent-definitions.html#Consent.regulatoryBasis
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ConsentGroup
    range: ConsentRegulatoryBasisEnum
    multivalued: true
  dataUseModifiers:
    name: dataUseModifiers
    description: A list of data use modifiers that apply to the access requirement.
      Includes real Data Use Ontology (DUO) terms plus Sage-local DUOPlus1-7 extensions
      (see README) and the literal value "Pending Annotation".
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: DataUseModifierEnum
    multivalued: true
  collaborationRequired:
    name: collaborationRequired
    description: If collaboration is required for the access requirement, provide
      the PI email address. Provide multiple as a comma-separated list.
    comments:
    - Required when dataUseModifiers contains DUO:0000020 — see GovernanceMixin rules.
    - NCIT:C221739 "Consent for Use Requires Collaboration Agreement" carries the
      synonyms "COL"/"Collaboration required", the same shorthand this repo already
      uses for DUO:0000020 — verified live and non-obsolete via the OLS4 API.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    exact_mappings:
    - NCIT:C221739
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
  diseaseSpecificResearch:
    name: diseaseSpecificResearch
    description: 'The type(s) of disease research allowed by this access requirement.
      Provide the MONDO ID in format MONDO:id. Provide multiple values as a comma-separated
      list. MONDO terms can be found here: https://ols.monarchinitiative.org/ontologies/mondo'
    comments:
    - Required when dataUseModifiers contains DUO:0000007 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
    pattern: MONDO:\d{7}
  geographicalRestriction:
    name: geographicalRestriction
    description: The specific geographic region(s) to which use is limited by the
      access requirement.
    comments:
    - Required when dataUseModifiers contains DUO:0000022 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: GeographicalRegionEnum
    multivalued: true
  institutionSpecificRestriction:
    name: institutionSpecificRestriction
    description: 'Institutions with specific restrictions associated with the access
      requirement. Provide the institution ROR ID in format ROR:id. Provide multiple
      entries as a comma-separated list. ROR IDs can be found here: https://ror.org/search'
    comments:
    - Required when dataUseModifiers contains DUO:0000028 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
    pattern: ROR:[a-z0-9]{9}
  institutionDids:
    name: institutionDids
    description: Institutions with specific restrictions associated with the access
      requirement, as decentralized identifiers (DIDs) rather than ROR ids. Policy
      Fabric (https://github.com/hasan7n/tmp-policies)'s institution-specific-restriction
      policy_card expects its allowedInstitutions reference values, and the AffiliationCredential.isMemberOf
      claim it checks against them, to both be organization DIDs — not ROR ids. No
      standard ROR-to-DID resolution exists yet, so this is a separate, companion
      slot rather than a reinterpretation of institutionSpecificRestriction's existing
      pattern.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
    pattern: ^did:[a-z0-9]+:.+$
  publicationMoratorium:
    name: publicationMoratorium
    description: End date of the publication moratorium associated with the access
      requirement.
    comments:
    - Required when dataUseModifiers contains DUO:0000024 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
  researchSpecificRestrictions:
    name: researchSpecificRestrictions
    description: Research-specific restrictions associated with the access requirement.
    comments:
    - Required when dataUseModifiers contains DUO:0000012 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
  timeLimitOnUse:
    name: timeLimitOnUse
    description: Time limit on the use of the data associated with the access requirement.
    comments:
    - Required when dataUseModifiers contains DUO:0000025 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: float
  userSpecificRestriction:
    name: userSpecificRestriction
    description: The user-specific restrictions associated with the access requirement.
    comments:
    - Required when dataUseModifiers contains DUO:0000026 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
  sourceGeography:
    name: sourceGeography
    description: The geographical source of the data associated with the access requirement.
      Equivalent to DUOPlus1.
    comments:
    - Required when dataUseModifiers contains DUOPlus1 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: GeographicalRegionEnum
    multivalued: true
  populationType:
    name: populationType
    description: The population studied in the research associated with the access
      requirement. Equivalent to DUOPlus2.
    comments:
    - Required when dataUseModifiers contains DUOPlus2 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
  deidentificationType:
    name: deidentificationType
    description: The type of de-identification applied to the data associated with
      the access requirement. Equivalent to DUOPlus3.
    comments:
    - Required when dataUseModifiers contains DUOPlus3 — see GovernanceMixin rules.
    - T4FS:0000414 "de-identification" (Terminology for Food Safety, but the term
      itself is a generic privacy concept) is a close, not exact, match — this slot
      names one of a specific set of methods (HIPPA_LDS/SafeHarbor/etc.), the OLS
      term describes the general technique.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    close_mappings:
    - T4FS:0000414
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: DeidentificationTypeEnum
    multivalued: true
  dataPermission:
    name: dataPermission
    description: The permissions associated with the data under the access requirement.
      Equivalent to DUOPlus4.
    comments:
    - Required when dataUseModifiers contains DUOPlus4 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: DataPermissionEnum
    multivalued: true
  dataTier:
    name: dataTier
    description: The tier of data access associated with the access requirement. Equivalent
      to DUOPlus5. Range is the DataTier enum (enums.yaml).
    comments:
    - Required when dataUseModifiers contains DUOPlus5 — see GovernanceMixin rules.
    - 'NCIT:C175887 "Open or Controlled Data Access Indicator" (synonym: "Data Access
      Level") is defined as "Specifies whether the data in a repository is open access
      or controlled access" — a direct match for this slot''s Anonymous/Open/Controlled/Private
      tiers.'
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    exact_mappings:
    - NCIT:C175887
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: DataTier
    multivalued: true
  license:
    name: license
    description: The license under which the data associated with the access requirement
      is shared. Equivalent to DUOPlus6.
    comments:
    - Required when dataUseModifiers contains DUOPlus6 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: LicenseEnum
    multivalued: true
  attribution:
    name: attribution
    description: The attribution statement for the data associated with the access
      requirement. Equivalent to DUOPlus7.
    comments:
    - Required when dataUseModifiers contains DUOPlus7 — see GovernanceMixin rules.
    - SWO:9000006 "Attribution clause" (Software Ontology term, reused via the mcro
      ontology) — a license-clause-shaped close mapping; this slot instead holds the
      free-text statement itself, not the clause concept.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    close_mappings:
    - ebiswo:9000006
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
  requiredAgreementDocumentId:
    name: requiredAgreementDocumentId
    description: 'DID of the terms/agreement document the requester must accept before
      this access requirement''s data use modifiers are satisfied. Added to close
      a Policy Fabric (https://github.com/hasan7n/tmp-policies) gap: its general-research-use,
      publication-moratorium, return-to-database-or-resource, and time-limit-on-use
      policy_cards all key their Reference Values Schema on a single requiredDocumentID,
      which no existing slot held — publicationMoratorium and timeLimitOnUse hold
      a date/duration, not a document identifier, so this is a new, distinct slot
      rather than a reinterpretation of either.'
    comments:
    - Required when dataUseModifiers contains DUO:0000042, DUO:0000024, DUO:0000029,
      or DUO:0000025 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    pattern: ^did:[a-z0-9]+:.+$
  notAfter:
    name: notAfter
    description: 'ISO-8601 datetime after which use is no longer permitted. Added
      to close a Policy Fabric gap: time-limit-on-use''s Reference Values Schema key
      notAfter is an absolute datetime, whereas the existing timeLimitOnUse slot holds
      a number of months — a different shape entirely, so this is a new, distinct
      slot.'
    comments:
    - Required when dataUseModifiers contains DUO:0000025 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
  allowedPurposes:
    name: allowedPurposes
    description: 'Research purpose term(s) for which use is allowed. Added to close
      a Policy Fabric gap: genetic-studies-only, health-or-medical-or-biomedical-research,
      population-origins-or-ancestry-research-only, and research-specific-restrictions
      all key their Reference Values Schema on a multivalued allowedPurposes list;
      the existing researchSpecificRestrictions slot is free text and not multivalued,
      so this is a new, distinct slot rather than a reinterpretation of it (the two
      can coexist — one is a human-readable narrative, this one is the structured,
      machine-checkable list Policy Fabric''s Rego logic actually reads).'
    comments:
    - Required when dataUseModifiers contains DUO:0000016, DUO:0000006, DUO:0000011,
      or DUO:0000012 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
  prohibitedPurposes:
    name: prohibitedPurposes
    description: 'Research purpose term(s) for which use is explicitly disallowed.
      Added to close a Policy Fabric gap: health-or-medical-or-biomedical-research,
      no-general-methods-research, non-commercial-use-only, not-for-profit-non-commercial-use-only,
      and population-origins-or-ancestry-research-prohibited all key their Reference
      Values Schema on a multivalued prohibitedPurposes list, which no existing slot
      held.'
    comments:
    - Required when dataUseModifiers contains DUO:0000006, DUO:0000015, DUO:0000046,
      DUO:0000018, or DUO:0000044 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
  nonprofitLegalForms:
    name: nonprofitLegalForms
    description: 'Legal entity form(s) qualifying as not-for-profit, coded per ISO
      20275:2017 (Entity Legal Form Code List). Added to close a Policy Fabric gap:
      not-for-profit-organisation-use-only and not-for-profit-non-commercial-use-only
      both key their Reference Values Schema on a multivalued nonprofitLegalForms
      list, which no existing slot held.'
    comments:
    - Required when dataUseModifiers contains DUO:0000045 or DUO:0000018 — see GovernanceMixin
      rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
  approvedProjects:
    name: approvedProjects
    description: 'DID(s) of project(s) approved to use the data under this access
      requirement. Added to close a Policy Fabric gap: project-specific-restriction
      keys its Reference Values Schema on a multivalued approvedProjects list of DIDs,
      which no existing slot held.'
    comments:
    - Required when dataUseModifiers contains DUO:0000027 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
    pattern: ^did:[a-z0-9]+:.+$
  approvedUsers:
    name: approvedUsers
    description: 'Identifier(s) of specifically approved users. Added to close a Policy
      Fabric gap: user-specific-restriction keys part of its Reference Values Schema
      on a multivalued approvedUsers list, checked against UserPlatformCredential.userId
      — the existing userSpecificRestriction slot is free text describing the restriction,
      not a structured list of identifiers, so this is a new, distinct slot (userSpecificRestriction,
      allowedAccountTypes, and requiredProfileStatuses together cover the three separate
      keys this one policy_card''s Reference Values Schema defines).'
    comments:
    - Required when dataUseModifiers contains DUO:0000026 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
  allowedAccountTypes:
    name: allowedAccountTypes
    description: Account type(s) permitted to access the data (checked against UserPlatformCredential.accountType).
      Added to close the same user-specific-restriction gap as approvedUsers.
    comments:
    - Required when dataUseModifiers contains DUO:0000026 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
  requiredProfileStatuses:
    name: requiredProfileStatuses
    description: Profile status value(s) a requester's account must have (checked
      against UserPlatformCredential.profileStatus). Added to close the same user-specific-restriction
      gap as approvedUsers.
    comments:
    - Required when dataUseModifiers contains DUO:0000026 — see GovernanceMixin rules.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
  IRBKey:
    name: IRBKey
    annotations:
      foreign_key:
        tag: foreign_key
        value: true
    description: The IRB record id(s) associated with this object. Provide multiple
      values as a comma-separated list.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - GovernanceMixin
    range: string
    multivalued: true
    pattern: ^irb\.[A-Za-z0-9_-]+$
  contributorName:
    name: contributorName
    description: The name of the person who added this access requirement.
    comments:
    - prov:wasAttributedTo relates a prov:Entity to a prov:Agent; this slot holds
      a literal name rather than an Agent reference, so the mapping is close, not
      exact.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    close_mappings:
    - prov:wasAttributedTo
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ContributionMixin
    range: string
    required: true
  contributionDate:
    name: contributionDate
    description: The date on which the access requirement was added.
    comments:
    - prov:generatedAtTime ("The time at which an entity was completely created and
      is available for use") matches this slot's semantics closely, treating the AccessRequirement
      record itself as the generated prov:Entity.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    close_mappings:
    - prov:generatedAtTime
    rank: 1000
    owner: ConsentGroup
    domain_of:
    - ContributionMixin
    range: string
    required: true
  id:
    name: id
    description: A unique identifier for the consent group record.
    examples:
    - value: consent_group.mc2-jax-5xfad-v2
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    slot_uri: dcterms:identifier
    identifier: true
    owner: ConsentGroup
    domain_of:
    - BaseEntity
    range: string
    required: true
    pattern: ^consent_group\.[A-Za-z0-9_-]+$
tree_root: true

```
</details></div>