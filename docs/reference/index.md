# governance_duo

LinkML representation of the Sage Bionetworks governanceDUO data model. The model has four main classes: AccessRequirement, Resource, Schema, and Study. It also has an IRB class, a ConsentGroup class, and the Policy Fabric fields in policy_fabric.yaml. The layout follows SageCommonDataModel (https://github.com/Sage-Bionetworks/SageCommonDataModel): one file for each entity, a shared BaseEntity with mixins, slot_usage narrowing, and prefix/URI discipline. The model reuses real Data Use Ontology (DUO) terms by IRI through `meaning:` CURIEs. It does not mint them again. The `sagebrain` and `biolink` prefixes match the namespaces of sagebrain-model (https://github.com/Sage-Bionetworks/sagebrain-model). This file is the single entry point. Import this file to get the whole model. Import one file below for partial use.

URI: https://w3id.org/sage-bionetworks/governance-duo/governance_duo

Name: governance_duo



## Classes

| Class | Description |
| --- | --- |
| [AssetBinding](classes/AssetBinding.md) | One (Synapse entity id -> Policy Fabric Asset DID) pairing |
| [BaseEntity](classes/BaseEntity.md) | Abstract root shared by every governanceDUO class |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AccessRequirement](classes/AccessRequirement.md) | Representation of a Synapse Access Requirement and its relationships to entit... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ConsentGroup](classes/ConsentGroup.md) | A cohort of individuals who consented into a study under the same consent ter... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[IRB](classes/IRB.md) | An Institutional Review Board (or equivalent Ethics Review Board) approval re... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Resource](classes/Resource.md) | Information that is relevant to resource access conditions |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Schema](classes/Schema.md) | Information that is relevant to resource access conditions |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Study](classes/Study.md) | Studies associated with a grant |
| [ContributionMixin](classes/ContributionMixin.md) | Contribution/authorship tracking |
| [CredentialRequirement](classes/CredentialRequirement.md) | One credential type a Policy Fabric policy_card requires the requester to pre... |
| [GovernanceMixin](classes/GovernanceMixin.md) | DUO-based data-use-modifier vocabulary and its conditional-requirement rules,... |
| [PolicyCardBinding](classes/PolicyCardBinding.md) | One row per verified tmp-policies policy_cards/<name>/ folder: which DUO code... |
| [PolicyCardBindingCollection](classes/PolicyCardBindingCollection.md) | Container class for policy_fabric_bindings |
| [PolicyFabricMixin](classes/PolicyFabricMixin.md) | Fields needed to deploy an AccessRequirement's governed entities into Policy ... |
| [ReferenceValueSource](classes/ReferenceValueSource.md) | One (referenceValueKey -> governanceDUO slot) mapping |
| [SynapseAccessRequirementMixin](classes/SynapseAccessRequirementMixin.md) | The Synapse-native ACCESS_REQUIREMENT row fields |



## Slots

| Slot | Description |
| --- | --- |
| [AccessRequirementKey](slots/AccessRequirementKey.md) | The Access Requirement id(s) associated with this object |
| [accessType](slots/accessType.md) | The kind of access this Access Requirement governs (ACCESS_REQUIREMENT |
| [activatedByAttribute](slots/activatedByAttribute.md) | The name of a Synapse annotation key that will be applied to entities release... |
| [activationValue](slots/activationValue.md) | The value of Synapse annotation recorded under activatedByAttribute that will... |
| [allowedAccountTypes](slots/allowedAccountTypes.md) | Account type(s) permitted to access the data (checked against UserPlatformCre... |
| [allowedPurposes](slots/allowedPurposes.md) | Research purpose term(s) for which use is allowed |
| [approvedProjects](slots/approvedProjects.md) | DID(s) of project(s) approved to use the data under this access requirement |
| [approvedUsers](slots/approvedUsers.md) | Identifier(s) of specifically approved users |
| [assetBindings](slots/assetBindings.md) | Policy Fabric Asset-registry DID(s), each paired with the Synapse entity id i... |
| [assetDid](slots/assetDid.md) | The Policy Fabric Asset-registry DID for synapseId |
| [attribution](slots/attribution.md) | The attribution statement for the data associated with the access requirement |
| [bindings](slots/bindings.md) |  |
| [capabilityOperation](slots/capabilityOperation.md) | The "name" field of the Capability Granted this policy_card's Rego emits on s... |
| [collaborationRequired](slots/collaborationRequired.md) | If collaboration is required for the access requirement, provide the PI email... |
| [concreteType](slots/concreteType.md) | Which kind of Access Requirement this is (ACCESS_REQUIREMENT |
| [consentGroupAgeMax](slots/consentGroupAgeMax.md) | The highest age of the participants in the consent group, in years |
| [consentGroupAgeMin](slots/consentGroupAgeMin.md) | The lowest age of the participants in the consent group, in years |
| [consentGroupDescription](slots/consentGroupDescription.md) | A description of the consent group |
| [consentGroupDiseases](slots/consentGroupDiseases.md) | The diseases of the participants in the consent group |
| [consentGroupFormReference](slots/consentGroupFormReference.md) | A reference to the consent form |
| [consentGroupFormVersion](slots/consentGroupFormVersion.md) | The version of the consent form that the group signed |
| [consentGroupName](slots/consentGroupName.md) | The name of the consent group |
| [consentGroupParticipantCount](slots/consentGroupParticipantCount.md) | The number of participants in the consent group |
| [consentGroupPeriodEnd](slots/consentGroupPeriodEnd.md) | The date on which the consent ends |
| [consentGroupPeriodStart](slots/consentGroupPeriodStart.md) | The date on which the consent starts |
| [consentGroupRegulatoryBasis](slots/consentGroupRegulatoryBasis.md) | The regulation or policy that is the legal basis of the consent |
| [consentGroupSex](slots/consentGroupSex.md) | The sex of the participants in the consent group |
| [consentGroupStatus](slots/consentGroupStatus.md) | The status of the consent for this group |
| [contributionDate](slots/contributionDate.md) | The date on which the access requirement was added |
| [contributorName](slots/contributorName.md) | The name of the person who added this access requirement |
| [createdBy](slots/createdBy.md) | Synapse numeric user id of the record's creator |
| [createdOn](slots/createdOn.md) | When the record was created (epoch milliseconds in the source Synapse tables) |
| [credentialType](slots/credentialType.md) |  |
| [currentRevNum](slots/currentRevNum.md) | The current revision number of the record (ACCESS_REQUIREMENT |
| [dataPermission](slots/dataPermission.md) | The permissions associated with the data under the access requirement |
| [dataTier](slots/dataTier.md) | The tier of data access associated with the access requirement |
| [dataTypeKey](slots/dataTypeKey.md) | The annotation key applied to a Synapse entity that contains a data type iden... |
| [dataTypeValue](slots/dataTypeValue.md) | The value that will be assigned to the key provided under dataTypeKey |
| [dataUseModifier](slots/dataUseModifier.md) | The DUO code (or Sage DUOPlus extension) this binding documents |
| [dataUseModifiers](slots/dataUseModifiers.md) | A list of data use modifiers that apply to the access requirement |
| [deidentificationType](slots/deidentificationType.md) | The type of de-identification applied to the data associated with the access ... |
| [diseaseSpecificResearch](slots/diseaseSpecificResearch.md) | The type(s) of disease research allowed by this access requirement |
| [entityIdList](slots/entityIdList.md) | Synapse ID(s) for Synapse container(s) (e |
| [etag](slots/etag.md) | Entity tag for optimistic concurrency control (a 36-character UUID) (ACCESS_R... |
| [geographicalRestriction](slots/geographicalRestriction.md) | The specific geographic region(s) to which use is limited by the access requi... |
| [grantAnnotationKey](slots/grantAnnotationKey.md) | The annotation key applied to a Synapse entity that contains a grant identifi... |
| [grantAnnotationValue](slots/grantAnnotationValue.md) | The value that will be assigned to the key provided under grantAnnotationKey |
| [grantNumber](slots/grantNumber.md) | The identifier associated with the award funding this study |
| [guardianDataSource](slots/guardianDataSource.md) | The data path/source configured for this asset's Guardian |
| [guardianUrl](slots/guardianUrl.md) | The deployed Guardian service URL for this asset |
| [id](slots/id.md) | A unique identifier for this record |
| [institutionDids](slots/institutionDids.md) | Institutions with specific restrictions associated with the access requiremen... |
| [institutionSpecificRestriction](slots/institutionSpecificRestriction.md) | Institutions with specific restrictions associated with the access requiremen... |
| [irbApprovalDate](slots/irbApprovalDate.md) | The date this IRB approval was granted |
| [irbApprovalStatus](slots/irbApprovalStatus.md) | The current status of this IRB approval |
| [irbAssociatedProjects](slots/irbAssociatedProjects.md) | Synapse Project id(s) this IRB approval covers directly, for cases not alread... |
| [irbExpirationDate](slots/irbExpirationDate.md) | The date this IRB approval expires, if applicable |
| [IRBKey](slots/IRBKey.md) | The IRB record id(s) associated with this object |
| [irbName](slots/irbName.md) | The name of the reviewing IRB or Ethics Review Board (e |
| [irbProtocolNumber](slots/irbProtocolNumber.md) | The IRB's own protocol or registration number for this approval, as assigned ... |
| [isTwoFaRequired](slots/isTwoFaRequired.md) | Whether two-factor authentication is required (ACCESS_REQUIREMENT |
| [keyIsMultivalued](slots/keyIsMultivalued.md) | True if this referenceValueKey's own policy_data_schema |
| [license](slots/license.md) | The license under which the data associated with the access requirement is sh... |
| [name](slots/name.md) | A Synapse-native display name (ACCESS_REQUIREMENT |
| [nonprofitLegalForms](slots/nonprofitLegalForms.md) | Legal entity form(s) qualifying as not-for-profit, coded per ISO 20275:2017 (... |
| [notAfter](slots/notAfter.md) | ISO-8601 datetime after which use is no longer permitted |
| [notes](slots/notes.md) | Free-text notes — used in particular to record why sourceSlot is left unset (... |
| [policyCardName](slots/policyCardName.md) | The literal tmp-policies policy_cards/<name>/ folder name, e |
| [policyContractDid](slots/policyContractDid.md) | The DID of the deployed rego_policy_agent/rego_token contract pair once this ... |
| [populationType](slots/populationType.md) | The population studied in the research associated with the access requirement |
| [prohibitedPurposes](slots/prohibitedPurposes.md) | Research purpose term(s) for which use is explicitly disallowed |
| [publicationMoratorium](slots/publicationMoratorium.md) | End date of the publication moratorium associated with the access requirement |
| [referenceValueKey](slots/referenceValueKey.md) | One of the containing binding's referenceValueKeys, e |
| [referenceValueKeys](slots/referenceValueKeys.md) | The policy_data_schema |
| [referenceValueSources](slots/referenceValueSources.md) |  |
| [registeredSchemaUrl](slots/registeredSchemaUrl.md) | URL associated with the annotation schema that will be applied to the resourc... |
| [requiredAgreementDocumentId](slots/requiredAgreementDocumentId.md) | DID of the terms/agreement document the requester must accept before this acc... |
| [requiredClaims](slots/requiredClaims.md) | Dot-path claim name(s) this policy_card's Rego logic actually reads, e |
| [requiredCredentials](slots/requiredCredentials.md) |  |
| [requiredProfileStatuses](slots/requiredProfileStatuses.md) | Profile status value(s) a requester's account must have (checked against User... |
| [researchSpecificRestrictions](slots/researchSpecificRestrictions.md) | Research-specific restrictions associated with the access requirement |
| [ResourceKey](slots/ResourceKey.md) | The identifier(s) for the Resource(s) associated with this schema |
| [SchemaKey](slots/SchemaKey.md) | The Schema id corresponding to a registered JSON schema that describes the ac... |
| [schemaUrl](slots/schemaUrl.md) | The registered URL associated with the access requirement JSON schema |
| [sourceField](slots/sourceField.md) | When sourceSlot names an inlined class (e |
| [sourceGeography](slots/sourceGeography.md) | The geographical source of the data associated with the access requirement |
| [sourceSlot](slots/sourceSlot.md) | The name of the governanceDUO slot (on GovernanceMixin, Study, or the PolicyF... |
| [speciesTypeKey](slots/speciesTypeKey.md) | The annotation key applied to a Synapse entity that contains a species identi... |
| [speciesTypeValue](slots/speciesTypeValue.md) | The value that will be assigned to the key provided under speciesTypeKey |
| [studyAnnotationKey](slots/studyAnnotationKey.md) | The annotation key applied to a Synapse entity that contains a study identifi... |
| [studyAnnotationValue](slots/studyAnnotationValue.md) | The value that will be assigned to the key provided under studyAnnotationKey |
| [studyDbgapAccessionId](slots/studyDbgapAccessionId.md) | A stable unique alphanumeric identifier assigned to a study and any objects b... |
| [studyDeidentificationMethodDescription](slots/studyDeidentificationMethodDescription.md) | Description of the process of removing potentially identifying data or data e... |
| [studyDeidentificationMethodSoftware](slots/studyDeidentificationMethodSoftware.md) | Software that was used to de-identify the data (if used) |
| [studyDeidentificationType](slots/studyDeidentificationType.md) | General description of the de-identification method |
| [studyDescription](slots/studyDescription.md) | Description of the study, including the types of experimental assays, model s... |
| [studyIndexDate](slots/studyIndexDate.md) | The reference event associated with timepoints in this study |
| [studyInvestigator](slots/studyInvestigator.md) | Investigator(s) associated with the project |
| [StudyKey](slots/StudyKey.md) | The Study id(s) associated with this object |
| [studyName](slots/studyName.md) | Name of the study |
| [studyParticipantNumber](slots/studyParticipantNumber.md) | The number of participant instances associated with systematic investigation ... |
| [studyProjectIdentifier](slots/studyProjectIdentifier.md) | The Synapse Project identifier (synID) with which this Study is related |
| [studySampleNumber](slots/studySampleNumber.md) | The number of specimens associated with systematic investigation into a subje... |
| [synapseId](slots/synapseId.md) | A Synapse entity id |
| [timeLimitOnUse](slots/timeLimitOnUse.md) | Time limit on the use of the data associated with the access requirement |
| [trustedIssuerDids](slots/trustedIssuerDids.md) | DID(s) of the Verifiable Credential issuer(s) this AccessRequirement's owner ... |
| [userSpecificRestriction](slots/userSpecificRestriction.md) | The user-specific restrictions associated with the access requirement |


## Enumerations

| Enumeration | Description |
| --- | --- |
| [AccessRequirementType](enums/AccessRequirementType.md) | An Access Requirement's Synapse concreteType, by its short class name |
| [ConsentGroupSexEnum](enums/ConsentGroupSexEnum.md) | The sex of the participants in a consent group |
| [ConsentRegulatoryBasisEnum](enums/ConsentRegulatoryBasisEnum.md) | The regulation or policy that is the legal basis of a consent |
| [ConsentStatusEnum](enums/ConsentStatusEnum.md) | The state of a consent |
| [CredentialTypeEnum](enums/CredentialTypeEnum.md) | The 15 Verifiable Credential types defined in tmp-policies/credentials/* |
| [DataPermissionEnum](enums/DataPermissionEnum.md) |  |
| [DataTier](enums/DataTier.md) | How restricted data is, in increasing order |
| [DataUseModifierEnum](enums/DataUseModifierEnum.md) | Data Use Ontology (DUO) modifier codes, plus Sage-local DUOPlus1-7 extensions... |
| [DeidentificationTypeEnum](enums/DeidentificationTypeEnum.md) | De-identification method categories |
| [GeographicalRegionEnum](enums/GeographicalRegionEnum.md) | ISO 3166-1 alpha-2 country codes |
| [IRBApprovalStatusEnum](enums/IRBApprovalStatusEnum.md) |  |
| [LicenseEnum](enums/LicenseEnum.md) | Licenses that can apply to a resource |
| [Permission](enums/Permission.md) | A Synapse ACCESS_TYPE (org |
| [StudyIndexDateEnum](enums/StudyIndexDateEnum.md) |  |


## Types

| Type | Description |
| --- | --- |
| [Boolean](types/Boolean.md) | A binary (true or false) value |
| [Curie](types/Curie.md) | a compact URI |
| [Date](types/Date.md) | a date (year, month and day) in an idealized calendar |
| [DateOrDatetime](types/DateOrDatetime.md) | Either a date or a datetime |
| [Datetime](types/Datetime.md) | The combination of a date and time |
| [Decimal](types/Decimal.md) | A real number with arbitrary precision that conforms to the xsd:decimal speci... |
| [Double](types/Double.md) | A real number that conforms to the xsd:double specification |
| [Float](types/Float.md) | A real number that conforms to the xsd:float specification |
| [Integer](types/Integer.md) | An integer |
| [Jsonpath](types/Jsonpath.md) | A string encoding a JSON Path |
| [Jsonpointer](types/Jsonpointer.md) | A string encoding a JSON Pointer |
| [Ncname](types/Ncname.md) | Prefix part of CURIE |
| [Nodeidentifier](types/Nodeidentifier.md) | A URI, CURIE or BNODE that represents a node in a model |
| [Objectidentifier](types/Objectidentifier.md) | A URI or CURIE that represents an object in the model |
| [Sparqlpath](types/Sparqlpath.md) | A string encoding a SPARQL Property Path |
| [String](types/String.md) | A character string |
| [Time](types/Time.md) | A time object represents a (local) time of day, independent of any particular... |
| [Uri](types/Uri.md) | a complete URI |
| [Uriorcurie](types/Uriorcurie.md) | a URI or a CURIE |


## Subsets

| Subset | Description |
| --- | --- |
