---
search:
  boost: 10.0
---

# Class: SynapseAccessRequirementMixin 


_The Synapse-native ACCESS_REQUIREMENT row fields. They apply to AccessRequirement alongside GovernanceMixin (the DUO characterization of an AR's conditions) and ContributionMixin (this repo's own curator-provenance fields, distinct from Synapse's own createdBy/createdOn)._



<div data-search-exclude markdown="1">



URI: [governanceduo:class/SynapseAccessRequirementMixin](https://w3id.org/sage-bionetworks/governance-duo/class/SynapseAccessRequirementMixin)





```mermaid
 classDiagram
    class SynapseAccessRequirementMixin
    click SynapseAccessRequirementMixin href "../../classes/SynapseAccessRequirementMixin/"
      SynapseAccessRequirementMixin <|-- AccessRequirement
        click AccessRequirement href "../../classes/AccessRequirement/"
      
      SynapseAccessRequirementMixin : accessType
        
          
    
        
        
        SynapseAccessRequirementMixin --> "0..1" Permission : accessType
        click Permission href "../../enums/Permission/"
    

        
      SynapseAccessRequirementMixin : concreteType
        
          
    
        
        
        SynapseAccessRequirementMixin --> "0..1" AccessRequirementType : concreteType
        click AccessRequirementType href "../../enums/AccessRequirementType/"
    

        
      SynapseAccessRequirementMixin : createdBy
        
      SynapseAccessRequirementMixin : createdOn
        
      SynapseAccessRequirementMixin : currentRevNum
        
      SynapseAccessRequirementMixin : etag
        
      SynapseAccessRequirementMixin : isTwoFaRequired
        
      SynapseAccessRequirementMixin : name
        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Mixin | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [name](../slots/name.md) | 0..1 <br/> [String](../types/String.md) | A Synapse-native display name (ACCESS_REQUIREMENT | direct |
| [etag](../slots/etag.md) | 0..1 <br/> [String](../types/String.md) | Entity tag for optimistic concurrency control (a 36-character UUID) (ACCESS_R... | direct |
| [currentRevNum](../slots/currentRevNum.md) | 0..1 <br/> [Integer](../types/Integer.md) | The current revision number of the record (ACCESS_REQUIREMENT | direct |
| [accessType](../slots/accessType.md) | 0..1 <br/> [Permission](../enums/Permission.md) | The kind of access this Access Requirement governs (ACCESS_REQUIREMENT | direct |
| [concreteType](../slots/concreteType.md) | 0..1 <br/> [AccessRequirementType](../enums/AccessRequirementType.md) | Which kind of Access Requirement this is (ACCESS_REQUIREMENT | direct |
| [isTwoFaRequired](../slots/isTwoFaRequired.md) | 0..1 <br/> [Boolean](../types/Boolean.md) | Whether two-factor authentication is required (ACCESS_REQUIREMENT | direct |
| [createdBy](../slots/createdBy.md) | 0..1 <br/> [Integer](../types/Integer.md) | Synapse numeric user id of the record's creator | direct |
| [createdOn](../slots/createdOn.md) | 0..1 <br/> [Integer](../types/Integer.md) | When the record was created (epoch milliseconds in the source Synapse tables) | direct |



## Mixin Usage

| mixed into | description |
| --- | --- |
| [AccessRequirement](../classes/AccessRequirement.md) | Representation of a Synapse Access Requirement and its relationships to entit... |














## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:SynapseAccessRequirementMixin |
| native | governanceduo:SynapseAccessRequirementMixin |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SynapseAccessRequirementMixin
description: The Synapse-native ACCESS_REQUIREMENT row fields. They apply to AccessRequirement
  alongside GovernanceMixin (the DUO characterization of an AR's conditions) and ContributionMixin
  (this repo's own curator-provenance fields, distinct from Synapse's own createdBy/createdOn).
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
mixin: true
slots:
- name
- etag
- currentRevNum
- accessType
- concreteType
- isTwoFaRequired
- createdBy
- createdOn

```
</details>

### Induced

<details>
```yaml
name: SynapseAccessRequirementMixin
description: The Synapse-native ACCESS_REQUIREMENT row fields. They apply to AccessRequirement
  alongside GovernanceMixin (the DUO characterization of an AR's conditions) and ContributionMixin
  (this repo's own curator-provenance fields, distinct from Synapse's own createdBy/createdOn).
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
mixin: true
attributes:
  name:
    name: name
    description: A Synapse-native display name (ACCESS_REQUIREMENT.NAME).
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: SynapseAccessRequirementMixin
    domain_of:
    - SynapseAccessRequirementMixin
    range: string
  etag:
    name: etag
    description: Entity tag for optimistic concurrency control (a 36-character UUID)
      (ACCESS_REQUIREMENT.ETAG).
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: SynapseAccessRequirementMixin
    domain_of:
    - SynapseAccessRequirementMixin
    range: string
  currentRevNum:
    name: currentRevNum
    description: The current revision number of the record (ACCESS_REQUIREMENT.CURRENT_REV_NUM).
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: SynapseAccessRequirementMixin
    domain_of:
    - SynapseAccessRequirementMixin
    range: integer
  accessType:
    name: accessType
    description: The kind of access this Access Requirement governs (ACCESS_REQUIREMENT.ACCESS_TYPE).
      Range is the Permission enum (enums.yaml).
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: SynapseAccessRequirementMixin
    domain_of:
    - SynapseAccessRequirementMixin
    range: Permission
  concreteType:
    name: concreteType
    description: Which kind of Access Requirement this is (ACCESS_REQUIREMENT.CONCRETE_TYPE).
      The real Synapse column stores the full Java class name (e.g. "org.sagebionetworks.repo.model.ManagedACTAccessRequirement");
      this vocabulary uses the short class name for readability. Range is the AccessRequirementType
      enum (enums.yaml).
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: SynapseAccessRequirementMixin
    domain_of:
    - SynapseAccessRequirementMixin
    range: AccessRequirementType
  isTwoFaRequired:
    name: isTwoFaRequired
    description: Whether two-factor authentication is required (ACCESS_REQUIREMENT.IS_TWO_FA_REQUIRED).
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: SynapseAccessRequirementMixin
    domain_of:
    - SynapseAccessRequirementMixin
    range: boolean
  createdBy:
    name: createdBy
    description: Synapse numeric user id of the record's creator. Distinct from ContributionMixin's
      contributorName, which is this repo's own free-text curator-provenance field,
      not Synapse's own numeric CREATED_BY column — both coexist on AccessRequirement
      without collision.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    exact_mappings:
    - dcterms:creator
    rank: 1000
    owner: SynapseAccessRequirementMixin
    domain_of:
    - SynapseAccessRequirementMixin
    range: integer
  createdOn:
    name: createdOn
    description: When the record was created (epoch milliseconds in the source Synapse
      tables). Distinct from ContributionMixin's contributionDate for the same reason
      as createdBy above.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    exact_mappings:
    - dcterms:created
    rank: 1000
    owner: SynapseAccessRequirementMixin
    domain_of:
    - SynapseAccessRequirementMixin
    range: integer

```
</details></div>