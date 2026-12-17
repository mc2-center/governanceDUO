# Policy Fabric

[Policy Fabric](https://github.com/hasan7n/tmp-policies) is the reference
implementation of "A Technical Policy Blueprint for Trustworthy Decentralized AI". It
has two parts. A Policy Engine runs Rego/OPA policy objects against the Verifiable
Credentials of a requester. An Asset Guardian enforces capability access to a
registered asset. Its `policy_cards/` are written one for each DUO code. Each card
pairs a Reference Values Schema with a set of required Verifiable Credential types and
claims. The owner of the asset sets the values in the Reference Values Schema, for
example `allowedCountries`.

The DUO codes in `DataUseModifierEnum` are the same axis. The model keeps this link
in three places:

- [`policy_fabric.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/policy_fabric.yaml) is the schema
  of one binding.
- [`data/policy_fabric_bindings.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/data/policy_fabric_bindings.yaml) holds the
  binding data.
- `PolicyFabricMixin` in
  [`mixins.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/src/governance_duo/schema/mixins.yaml) adds optional deployment
  fields to `AccessRequirement`.

## Schema and data

- `policy_fabric.yaml` is the schema. It defines `PolicyCardBinding`, which is one
  binding row. It also defines `CredentialRequirement`, `ReferenceValueSource`, and
  `CredentialTypeEnum`. The enum lists the 15 Verifiable Credential types of
  `tmp-policies`. The class `PolicyCardBindingCollection` is the root class of the
  data file. The schema imports `mixins.yaml` for `DataUseModifierEnum`.
- `policy_fabric_bindings.yaml` is data and not schema. It has 21
  `PolicyCardBinding` rows, one for each verified `policy_cards/<name>/` folder. The
  rows validate against `PolicyCardBindingCollection`.

Each row records the DUO code, the card name, the reference value keys, the source
slot for each key, the required credentials, and the capability operation. Two rows:

```yaml
- dataUseModifier: DUO:0000022
  policyCardName: geographical-restriction
  referenceValueKeys:
    - allowedCountries
  referenceValueSources:
    - referenceValueKey: allowedCountries
      sourceSlot: geographicalRestriction
      keyIsMultivalued: true
  requiredCredentials:
    - credentialType: LocationCredential
      requiredClaims: [locatedAt.country]
    - credentialType: publicKeyCredential
      requiredClaims: [key]
  capabilityOperation: do_download

- dataUseModifier: DUO:0000028
  policyCardName: institution-specific-restriction
  referenceValueKeys:
    - allowedInstitutions
  referenceValueSources:
    - referenceValueKey: allowedInstitutions
      sourceSlot: institutionDids
      keyIsMultivalued: true
  requiredCredentials:
    - credentialType: AffiliationCredential
      requiredClaims: [isMemberOf]
    - credentialType: publicKeyCredential
      requiredClaims: [key]
  capabilityOperation: do_download
```

The second row shows why the slot `institutionDids` exists. The policy card expects
organization DIDs. The existing slot `institutionSpecificRestriction` holds ROR ids.
No standard resolution from ROR id to DID exists. Therefore the model keeps the two
slots side by side.

## Gaps in the binding data

- A binding row that has no `referenceValueSources` entry for a key has no slot of the
  right shape in the model. The `notes` field of the row says which slot is missing.
- The row for `DUO:0000021` (ethics approval required) has no reference values. The
  policy card only checks a chain of credentials. This is not a gap.
- The rows for `DUO:0000024` and `DUO:0000025` needed new slots, because the shapes
  of the existing slots differ from the policy data. The `notes` field of each row
  explains the difference.
- Policy Fabric has no formal JSON schema for a Policy Card. The format is a Markdown
  convention. Only `policy_data_schema.json` and `policy.rego` in each card folder are
  machine-readable. The binding rows were verified against these two files.

## PolicyFabricMixin

Only `AccessRequirement` uses `PolicyFabricMixin`. An `AccessRequirement` already has
`entityIdList` (the governed Synapse containers) and `dataUseModifiers` (the DUO codes).
These match the asset and the exposed policy in Policy Fabric. All fields are
optional. A record can exist before deployment into Policy Fabric, or without it.

| Slot | Purpose |
| --- | --- |
| `assetBindings` | A list of `AssetBinding` values. Each value pairs a Synapse entity id (`synapseId`) with a Policy Fabric Asset DID (`assetDid`). |
| `guardianDataSource` | The data path or source of the Guardian of this asset |
| `guardianUrl` | The URL of the deployed Guardian service of this asset |
| `policyContractDid` | The DID of the deployed policy contract pair after the DUO codes are exposed as a policy |
| `trustedIssuerDids` | The DIDs of the Verifiable Credential issuers that the owner trusts. This value changes for each record. |

## Example record

[`examples/access_requirement_policy_fabric.example.yaml`](https://github.com/mc2-center/governanceDUO/blob/main/examples/access_requirement_policy_fabric.example.yaml):

```yaml
id: access_requirement.101
contributorName: Jane Doe
contributionDate: "2026-01-15"
StudyKey:
  - study.mc2-jax-5xfad
entityIdList:
  - syn98765432
dataUseModifiers:
  - DUO:0000022
  - DUO:0000028
geographicalRestriction:
  - US
institutionDids:
  - did:example:best_university
assetBindings:
  - synapseId: syn98765432
    assetDid: did:example:asset123
guardianDataSource: /tmp/asset_data.txt
trustedIssuerDids:
  - did:example:sage_bionetworks_issuer
```

The record has two DUO codes. The binding rows for these codes name the source slots
`geographicalRestriction` and `institutionDids`. A tool can use the rows to find
these values. The values are `US` and `did:example:best_university`. The rows also
list the credentials that the requester must show.

The generated reference pages show the full slot list:
[PolicyCardBinding](reference/classes/PolicyCardBinding.md),
[PolicyFabricMixin](reference/classes/PolicyFabricMixin.md), and the
[schema reference](reference/index.md).
