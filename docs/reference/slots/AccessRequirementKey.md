---
search:
  boost: 5.0
---

# Slot: AccessRequirementKey 


_The Access Requirement id(s) associated with this object. Provide multiple values as a comma-separated list._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/AccessRequirementKey](https://w3id.org/sage-bionetworks/governance-duo/slot/AccessRequirementKey)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Resource](../classes/Resource.md) | Information that is relevant to resource access conditions |  no  |
| [Schema](../classes/Schema.md) | Information that is relevant to resource access conditions |  no  |
| [Study](../classes/Study.md) | Studies associated with a grant |  no  |
| [IRB](../classes/IRB.md) | An Institutional Review Board (or equivalent Ethics Review Board) approval re... |  no  |
| [ConsentGroup](../classes/ConsentGroup.md) | A cohort of individuals who consented into a study under the same consent ter... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](../types/String.md) |
| Domain Of | [Resource](../classes/Resource.md), [Schema](../classes/Schema.md), [Study](../classes/Study.md), [IRB](../classes/IRB.md), [ConsentGroup](../classes/ConsentGroup.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^access_requirement\.\d+$` |










## Comments

* An untyped string with a pattern, not a typed range: this leaf file cannot import entity files without an import cycle.



## Identifier and Mapping Information



### Annotations

| property | value |
| --- | --- |
| foreign_key | True |




### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:AccessRequirementKey |
| native | governanceduo:AccessRequirementKey |




## LinkML Source

<details>
```yaml
name: AccessRequirementKey
annotations:
  foreign_key:
    tag: foreign_key
    value: true
description: The Access Requirement id(s) associated with this object. Provide multiple
  values as a comma-separated list.
comments:
- 'An untyped string with a pattern, not a typed range: this leaf file cannot import
  entity files without an import cycle.'
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
rank: 1000
domain_of:
- Resource
- Schema
- Study
- IRB
- ConsentGroup
range: string
multivalued: true
pattern: ^access_requirement\.\d+$

```
</details></div>