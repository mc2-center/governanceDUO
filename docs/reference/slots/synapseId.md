---
search:
  boost: 5.0
---

# Slot: synapseId 


_A Synapse entity id. Used by AssetBinding to register one specific Synapse entity as a Policy Fabric Asset._



<div data-search-exclude markdown="1">



URI: [governanceduo:slot/synapseId](https://w3id.org/sage-bionetworks/governance-duo/slot/synapseId)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AssetBinding](../classes/AssetBinding.md) | One (Synapse entity id -> Policy Fabric Asset DID) pairing |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](../types/String.md) |
| Domain Of | [AssetBinding](../classes/AssetBinding.md) |

### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^syn\d+$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | governanceduo:synapseId |
| native | governanceduo:synapseId |




## LinkML Source

<details>
```yaml
name: synapseId
description: A Synapse entity id. Used by AssetBinding to register one specific Synapse
  entity as a Policy Fabric Asset.
from_schema: https://w3id.org/sage-bionetworks/governance-duo/governance_duo
rank: 1000
domain_of:
- AssetBinding
range: string
required: true
pattern: ^syn\d+$

```
</details></div>