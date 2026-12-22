---
search:
  boost: 10.0
---

# Class: Schema 


_Information that is relevant to resource access conditions._



<div data-search-exclude markdown="1">



URI: [governanceduo:class/Schema](https://w3id.org/sage-bionetworks/governance-duo/class/Schema)





```mermaid
 classDiagram
    class Schema
    click Schema href "../../classes/Schema/"
      BaseEntity <|-- Schema
        click BaseEntity href "../../classes/BaseEntity/"
      
      Schema : AccessRequirementKey
        
      Schema : id
        
      Schema : ResourceKey
        
      Schema : schemaUrl
        
      Schema : StudyKey
        
      
```





## Inheritance
* [BaseEntity](../classes/BaseEntity.md)
    * **Schema**


## Class Properties

| Property | Value |
| --- | --- |
| Tree Root | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [ResourceKey](../slots/ResourceKey.md) | * <br/> [String](../types/String.md) | The identifier(s) for the Resource(s) associated with this schema | direct |
| [AccessRequirementKey](../slots/AccessRequirementKey.md) | * <br/> [String](../types/String.md) | The Access Requirement id(s) associated with this object | direct |
| [StudyKey](../slots/StudyKey.md) | * <br/> [String](../types/String.md) | The Study id(s) associated with this object | direct |
| [schemaUrl](../slots/schemaUrl.md) | 0..1 <br/> [String](../types/String.md) | The registered URL associated with the access requirement JSON schema | direct |
| [id](../slots/id.md) | 1 <br/> [String](../types/String.md) | A unique identifier for the schema | [BaseEntity](../classes/BaseEntity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:Schema |
| native | governanceduo:Schema |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Schema
description: Information that is relevant to resource access conditions.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
is_a: BaseEntity
slots:
- ResourceKey
- AccessRequirementKey
- StudyKey
- schemaUrl
slot_usage:
  id:
    name: id
    description: A unique identifier for the schema.
    pattern: ^schema\.[A-Za-z0-9_-]+$
tree_root: true

```
</details>

### Induced

<details>
```yaml
name: Schema
description: Information that is relevant to resource access conditions.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
is_a: BaseEntity
slot_usage:
  id:
    name: id
    description: A unique identifier for the schema.
    pattern: ^schema\.[A-Za-z0-9_-]+$
attributes:
  ResourceKey:
    name: ResourceKey
    annotations:
      foreign_key:
        tag: foreign_key
        value: true
    description: The identifier(s) for the Resource(s) associated with this schema.
      Provide multiple values as a comma-separated list.
    comments:
    - Untyped string, not a typed range. See AccessRequirementKey in props.yaml.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    owner: Schema
    domain_of:
    - Schema
    range: string
    multivalued: true
    pattern: ^resource\.[A-Za-z0-9]+$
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
    owner: Schema
    domain_of:
    - Resource
    - Schema
    - Study
    - IRB
    - ConsentGroup
    range: string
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
    owner: Schema
    domain_of:
    - AccessRequirement
    - Resource
    - Schema
    - IRB
    - ConsentGroup
    range: string
    multivalued: true
    pattern: ^study\.[A-Za-z0-9_-]+$
  schemaUrl:
    name: schemaUrl
    description: The registered URL associated with the access requirement JSON schema.
    comments:
    - dcterms:conformsTo, "An established standard to which the described resource
      conforms" — see resource.yaml's registeredSchemaUrl for the same exact mapping
      and rationale.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    exact_mappings:
    - dcterms:conformsTo
    rank: 1000
    owner: Schema
    domain_of:
    - Schema
    range: string
  id:
    name: id
    description: A unique identifier for the schema.
    from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
    rank: 1000
    slot_uri: dcterms:identifier
    identifier: true
    owner: Schema
    domain_of:
    - BaseEntity
    range: string
    required: true
    pattern: ^schema\.[A-Za-z0-9_-]+$
tree_root: true

```
</details></div>