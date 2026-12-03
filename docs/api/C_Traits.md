# C_Traits

[API index](README.md)

Namespace · 53 functions on WoW Forever, 53 documented by Blizzard

Blizzard system [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

**Functions:** [`CanEditConfig`](#c_traitscaneditconfig) · [`CanPurchaseRank`](#c_traitscanpurchaserank) · [`CanRefundRank`](#c_traitscanrefundrank) · [`CascadeRepurchaseRanks`](#c_traitscascaderepurchaseranks) · [`ClearCascadeRepurchaseHistory`](#c_traitsclearcascaderepurchasehistory) · [`CloseTraitSystemInteraction`](#c_traitsclosetraitsysteminteraction) · [`CommitConfig`](#c_traitscommitconfig) · [`ConfigHasStagedChanges`](#c_traitsconfighasstagedchanges) · [`GenerateImportString`](#c_traitsgenerateimportstring) · [`GenerateInspectImportString`](#c_traitsgenerateinspectimportstring) · [`GetConditionInfo`](#c_traitsgetconditioninfo) · [`GetConfigIDBySystemID`](#c_traitsgetconfigidbysystemid) · [`GetConfigIDByTreeID`](#c_traitsgetconfigidbytreeid) · [`GetConfigInfo`](#c_traitsgetconfiginfo) · [`GetConfigsByType`](#c_traitsgetconfigsbytype) · [`GetConfigVariationID`](#c_traitsgetconfigvariationid) · [`GetDefinitionInfo`](#c_traitsgetdefinitioninfo) · [`GetEntryInfo`](#c_traitsgetentryinfo) · [`GetGroupCurrencyInfo`](#c_traitsgetgroupcurrencyinfo) · [`GetGroupDisplayInfoByTreeID`](#c_traitsgetgroupdisplayinfobytreeid) · [`GetIncreasedTraitData`](#c_traitsgetincreasedtraitdata) · [`GetLoadoutSerializationVersion`](#c_traitsgetloadoutserializationversion) · [`GetMaxAvailableTraitCurrency`](#c_traitsgetmaxavailabletraitcurrency) · [`GetNodeCost`](#c_traitsgetnodecost) · [`GetNodeInfo`](#c_traitsgetnodeinfo) · [`GetStagedChanges`](#c_traitsgetstagedchanges) · [`GetStagedChangesCost`](#c_traitsgetstagedchangescost) · [`GetSubTreeInfo`](#c_traitsgetsubtreeinfo) · [`GetSystemIDByTreeID`](#c_traitsgetsystemidbytreeid) · [`GetTraitCurrencyForAchievement`](#c_traitsgettraitcurrencyforachievement) · [`GetTraitCurrencyInfo`](#c_traitsgettraitcurrencyinfo) · [`GetTraitDescription`](#c_traitsgettraitdescription) · [`GetTraitSystemFlags`](#c_traitsgettraitsystemflags) · [`GetTraitSystemWidgetSetID`](#c_traitsgettraitsystemwidgetsetid) · [`GetTreeCurrencyInfo`](#c_traitsgettreecurrencyinfo) · [`GetTreeHash`](#c_traitsgettreehash) · [`GetTreeInfo`](#c_traitsgettreeinfo) · [`GetTreeNodes`](#c_traitsgettreenodes) · [`HasValidInspectData`](#c_traitshasvalidinspectdata) · [`IsReadyForCommit`](#c_traitsisreadyforcommit) · [`PurchaseAllRanks`](#c_traitspurchaseallranks) · [`PurchaseRank`](#c_traitspurchaserank) · [`RefundAllRanks`](#c_traitsrefundallranks) · [`RefundRank`](#c_traitsrefundrank) · [`ResetTree`](#c_traitsresettree) · [`ResetTreeByCurrency`](#c_traitsresettreebycurrency) · [`RollbackConfig`](#c_traitsrollbackconfig) · [`SetSelection`](#c_traitssetselection) · [`StageConfig`](#c_traitsstageconfig) · [`TalentTestUnlearnSpells`](#c_traitstalenttestunlearnspells) · [`TryPurchaseAllRanks`](#c_traitstrypurchaseallranks) · [`TryPurchaseToNode`](#c_traitstrypurchasetonode) · [`TryRefundToNode`](#c_traitstryrefundtonode)

**Events:** [`CONFIG_COMMIT_FAILED`](events-1.md#config_commit_failed) · [`TRAIT_COND_INFO_CHANGED`](events-2.md#trait_cond_info_changed) · [`TRAIT_CONFIG_CREATED`](events-2.md#trait_config_created) · [`TRAIT_CONFIG_DELETED`](events-2.md#trait_config_deleted) · [`TRAIT_CONFIG_LIST_UPDATED`](events-2.md#trait_config_list_updated) · [`TRAIT_CONFIG_UPDATED`](events-2.md#trait_config_updated) · [`TRAIT_NODE_CHANGED`](events-2.md#trait_node_changed) · [`TRAIT_NODE_CHANGED_PARTIAL`](events-2.md#trait_node_changed_partial) · [`TRAIT_NODE_ENTRY_UPDATED`](events-2.md#trait_node_entry_updated) · [`TRAIT_SUB_TREE_CHANGED`](events-2.md#trait_sub_tree_changed) · [`TRAIT_SYSTEM_INTERACTION_STARTED`](events-2.md#trait_system_interaction_started) · [`TRAIT_SYSTEM_NPC_CLOSED`](events-2.md#trait_system_npc_closed) · [`TRAIT_TREE_CHANGED`](events-2.md#trait_tree_changed) · [`TRAIT_TREE_CURRENCY_INFO_UPDATED`](events-2.md#trait_tree_currency_info_updated) · [`TRY_PURCHASE_TO_NODE_PARTIAL_SUCCESS`](events-2.md#try_purchase_to_node_partial_success)

**Types:** [`GroupCurrencyInfo`](#groupcurrencyinfo) · [`IncreasedTraitData`](#increasedtraitdata) · [`TraitCondInfo`](#traitcondinfo) · [`TraitConfigInfo`](#traitconfiginfo) · [`TraitCurrencyCost`](#traitcurrencycost) · [`TraitDefinitionInfo`](#traitdefinitioninfo) · [`TraitEntryInfo`](#traitentryinfo) · [`TraitEntryRankInfo`](#traitentryrankinfo) · [`TraitGateInfo`](#traitgateinfo) · [`TraitGroupDisplayInfo`](#traitgroupdisplayinfo) · [`TraitNodeInfo`](#traitnodeinfo) · [`TraitNodeInfoPartial`](#traitnodeinfopartial) · [`TraitOutEdgeInfo`](#traitoutedgeinfo) · [`TraitSubTreeInfo`](#traitsubtreeinfo) · [`TraitTreeInfo`](#traittreeinfo) · [`TreeCurrencyInfo`](#treecurrencyinfo)

## Functions

### C_Traits.CanEditConfig

```lua
canEdit, errorMessage = C_Traits.CanEditConfig(configID)
```

Returns whether the player can make changes to the specified talent config.

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canEdit` | `bool` |  |
| `errorMessage` | `cstring` | If canEdit is false, this will be filled out with text explaining why the player can not make changes. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.CanPurchaseRank

```lua
canPurchase = C_Traits.CanPurchaseRank(configID, nodeID, nodeEntryID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `nodeEntryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canPurchase` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.CanRefundRank

```lua
canRefund = C_Traits.CanRefundRank(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canRefund` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.CascadeRepurchaseRanks

```lua
success = C_Traits.CascadeRepurchaseRanks(configID, nodeID, entryID?)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `entryID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.ClearCascadeRepurchaseHistory

```lua
C_Traits.ClearCascadeRepurchaseHistory(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.CloseTraitSystemInteraction

```lua
C_Traits.CloseTraitSystemInteraction()
```

### C_Traits.CommitConfig

```lua
success = C_Traits.CommitConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.ConfigHasStagedChanges

```lua
hasChanges = C_Traits.ConfigHasStagedChanges(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasChanges` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GenerateImportString

```lua
importString = C_Traits.GenerateImportString(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `importString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GenerateInspectImportString

```lua
importString = C_Traits.GenerateInspectImportString(target)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `importString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConditionInfo

```lua
condInfo = C_Traits.GetConditionInfo(configID, condID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `condID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `condInfo` | [`TraitCondInfo`](#traitcondinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigIDBySystemID

```lua
configID = C_Traits.GetConfigIDBySystemID(systemID)
```

| Argument | Type | Notes |
|---|---|---|
| `systemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigIDByTreeID

```lua
configID = C_Traits.GetConfigIDByTreeID(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigInfo

```lua
configInfo = C_Traits.GetConfigInfo(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `configInfo` | [`TraitConfigInfo`](#traitconfiginfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigsByType

```lua
configIDs = C_Traits.GetConfigsByType(configType)
```

| Argument | Type | Notes |
|---|---|---|
| `configType` | [`TraitConfigType`](types-2.md#enumtraitconfigtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `configIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigVariationID

```lua
variationID = C_Traits.GetConfigVariationID(systemID)
```

| Argument | Type | Notes |
|---|---|---|
| `systemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `variationID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetDefinitionInfo

```lua
definitionInfo = C_Traits.GetDefinitionInfo(definitionID)
```

| Argument | Type | Notes |
|---|---|---|
| `definitionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `definitionInfo` | [`TraitDefinitionInfo`](#traitdefinitioninfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetEntryInfo

```lua
entryInfo = C_Traits.GetEntryInfo(configID, entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `entryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `entryInfo` | [`TraitEntryInfo`](#traitentryinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetGroupCurrencyInfo

```lua
groupCurrencyInfos = C_Traits.GetGroupCurrencyInfo(configID, groupIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `groupIDs` | `table`&lt;`number`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `groupCurrencyInfos` | `table`&lt;[`GroupCurrencyInfo`](#groupcurrencyinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetGroupDisplayInfoByTreeID

```lua
displayInfos = C_Traits.GetGroupDisplayInfoByTreeID(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `displayInfos` | `table`&lt;[`TraitGroupDisplayInfo`](#traitgroupdisplayinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetIncreasedTraitData

```lua
itemName = C_Traits.GetIncreasedTraitData(nodeID, entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `entryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemName` | `table`&lt;[`IncreasedTraitData`](#increasedtraitdata)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetLoadoutSerializationVersion

```lua
serializationVersion = C_Traits.GetLoadoutSerializationVersion()
```

| Returns | Type | Notes |
|---|---|---|
| `serializationVersion` | `number` |  |

### C_Traits.GetMaxAvailableTraitCurrency

```lua
maxAvailable = C_Traits.GetMaxAvailableTraitCurrency(traitCurrencyID, limitBySourcedMax)
```

| Argument | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |
| `limitBySourcedMax` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `maxAvailable` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetNodeCost

```lua
costs = C_Traits.GetNodeCost(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `costs` | `table`&lt;[`TraitCurrencyCost`](#traitcurrencycost)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetNodeInfo

```lua
nodeInfo = C_Traits.GetNodeInfo(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `nodeInfo` | [`TraitNodeInfo`](#traitnodeinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetStagedChanges

```lua
nodeIDsWithPurchases, nodeIDsWithRefunds, nodeIDsWithSelectionSwaps = C_Traits.GetStagedChanges(configID)
```

Returns IDs of Trait Nodes with pending changes, grouped by the type of change; Returns nothing if there are no pending changes

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `nodeIDsWithPurchases` | `table`&lt;`number`&gt; |  |
| `nodeIDsWithRefunds` | `table`&lt;`number`&gt; |  |
| `nodeIDsWithSelectionSwaps` | `table`&lt;`number`&gt; | Selection nodes that had a previously committed selected entry, and now have a different selected entry pending |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetStagedChangesCost

```lua
costs = C_Traits.GetStagedChangesCost(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `costs` | `table`&lt;[`TraitCurrencyCost`](#traitcurrencycost)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetSubTreeInfo

```lua
subTreeInfo = C_Traits.GetSubTreeInfo(configID, subTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `subTreeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `subTreeInfo` | [`TraitSubTreeInfo`](#traitsubtreeinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetSystemIDByTreeID

```lua
systemID = C_Traits.GetSystemIDByTreeID(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `systemID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitCurrencyForAchievement

```lua
amount = C_Traits.GetTraitCurrencyForAchievement(traitCurrencyID, achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |
| `achievementID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitCurrencyInfo

```lua
flags, type, currencyTypesID?, icon? = C_Traits.GetTraitCurrencyInfo(traitCurrencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `flags` | `number` |  |
| `type` | `number` |  |
| `currencyTypesID` | `number` | nilable |
| `icon` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitDescription

```lua
description = C_Traits.GetTraitDescription(entryID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |
| `rank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitSystemFlags

```lua
flags = C_Traits.GetTraitSystemFlags(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `flags` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitSystemWidgetSetID

```lua
uiWidgetSetID = C_Traits.GetTraitSystemWidgetSetID(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiWidgetSetID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTreeCurrencyInfo

```lua
treeCurrencyInfo = C_Traits.GetTreeCurrencyInfo(configID, treeID, excludeStagedChanges)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `treeID` | `number` |  |
| `excludeStagedChanges` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `treeCurrencyInfo` | `table`&lt;[`TreeCurrencyInfo`](#treecurrencyinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTreeHash

```lua
result = C_Traits.GetTreeHash(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTreeInfo

```lua
treeInfo = C_Traits.GetTreeInfo(configID, treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `treeInfo` | [`TraitTreeInfo`](#traittreeinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTreeNodes

```lua
nodeIDs = C_Traits.GetTreeNodes(treeID)
```

Returns a list of nodeIDs, sorted ascending, for a given treeID. Contains nodes for all class specializations.

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `nodeIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Traits.HasValidInspectData

```lua
hasValidInspectData = C_Traits.HasValidInspectData()
```

| Returns | Type | Notes |
|---|---|---|
| `hasValidInspectData` | `bool` |  |

### C_Traits.IsReadyForCommit

```lua
isReadyForCommit = C_Traits.IsReadyForCommit()
```

| Returns | Type | Notes |
|---|---|---|
| `isReadyForCommit` | `bool` |  |

### C_Traits.PurchaseAllRanks

```lua
success = C_Traits.PurchaseAllRanks(configID, nodeID, ignoreCost)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `ignoreCost` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.PurchaseRank

```lua
success = C_Traits.PurchaseRank(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.RefundAllRanks

```lua
success = C_Traits.RefundAllRanks(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.RefundRank

```lua
success = C_Traits.RefundRank(configID, nodeID, clearEdges?)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `clearEdges` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.ResetTree

```lua
success = C_Traits.ResetTree(configID, treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.ResetTreeByCurrency

```lua
success = C_Traits.ResetTreeByCurrency(configID, treeID, traitCurrencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `treeID` | `number` |  |
| `traitCurrencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.RollbackConfig

```lua
success = C_Traits.RollbackConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.SetSelection

```lua
success = C_Traits.SetSelection(configID, nodeID, nodeEntryID?, clearEdges?)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `nodeEntryID` | `number` | optional |
| `clearEdges` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.StageConfig

```lua
success = C_Traits.StageConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.TalentTestUnlearnSpells

```lua
C_Traits.TalentTestUnlearnSpells()
```

### C_Traits.TryPurchaseAllRanks

```lua
success = C_Traits.TryPurchaseAllRanks(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.TryPurchaseToNode

```lua
success = C_Traits.TryPurchaseToNode(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.TryRefundToNode

```lua
success = C_Traits.TryRefundToNode(configID, nodeID, entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `entryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### GroupCurrencyInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `traitNodeGroupID` | `number` |  |
| `currencyInfos` | `table`&lt;[`TreeCurrencyInfo`](#treecurrencyinfo)&gt; |  |

### IncreasedTraitData

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemNameIncreasing` | `string` |  |
| `itemQualityIncreasing` | [`ItemQuality`](types.md#enumitemquality) |  |
| `numPointsIncreased` | `number` |  |

### TraitCondInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `condID` | `number` |  |
| `ranksGranted` | `number` | nilable |
| `isAlwaysMet` | `bool` |  |
| `isMet` | `bool` | True if the source for the condition has been fulfilled. |
| `isGate` | `bool` |  |
| `isSufficient` | `bool` | True if meeting the requirements for the condition means any nodes using this condition are considered fulfilled if the condition is met. |
| `type` | `number` | The value from the TraitConditionType enum the condition uses. |
| `questID` | `number` | nilable |
| `achievementID` | `number` | nilable |
| `specSetID` | `number` | nilable |
| `playerLevel` | `number` | nilable |
| `traitCurrencyID` | `number` | nilable |
| `spentAmountRequired` | `number` | nilable |
| `tooltipFormat` | `string` | nilable |
| `traitCondAccountElementID` | `number` | nilable |

### TraitConfigInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `type` | [`TraitConfigType`](types-2.md#enumtraitconfigtype) |  |
| `name` | `string` |  |
| `treeIDs` | `table`&lt;`number`&gt; |  |
| `usesSharedActionBars` | `bool` |  |

### TraitCurrencyCost

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `amount` | `number` |  |

### TraitDefinitionInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable |
| `overrideName` | `string` | nilable |
| `overrideSubtext` | `string` | nilable |
| `overrideDescription` | `string` | nilable |
| `overrideIcon` | `number` | nilable |
| `overriddenSpellID` | `number` | nilable |
| `subType` | [`TraitDefinitionSubType`](types-2.md#enumtraitdefinitionsubtype) | nilable |

### TraitEntryInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `definitionID` | `number` | nilable; Nil on SubTreeSelection Node Entries |
| `subTreeID` | `number` | nilable; Populated only on SubTreeSelection Node Entries; This is the SubTree that is activated if this Entry is chosen |
| `type` | [`TraitNodeEntryType`](types-2.md#enumtraitnodeentrytype) |  |
| `maxRanks` | `number` |  |
| `isAvailable` | `bool` |  |
| `isDisplayError` | `bool` | True if this entry fails the TRAIT_CONDITION_TYPE_DISPLAY_ERROR condition check. Used to communicate a problem with the node to the player (e.g. A prerequisite node has not been purchased.) but will not prevent the player from spending points on the node. |
| `conditionIDs` | `table`&lt;`number`&gt; |  |

### TraitEntryRankInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |
| `rank` | `number` |  |

### TraitGateInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `topLeftNodeID` | `number` |  |
| `conditionID` | `number` |  |

### TraitGroupDisplayInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `treeID` | `number` |  |
| `skillLineID` | `number` |  |
| `orderIndex` | `number` |  |
| `displayName` | `cstring` |  |
| `icon` | `number` |  |

### TraitNodeInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `posX` | `number` |  |
| `posY` | `number` |  |
| `flags` | `number` |  |
| `entryIDs` | `table`&lt;`number`&gt; |  |
| `entryIDsWithCommittedRanks` | `table`&lt;`number`&gt; |  |
| `canPurchaseRank` | `bool` |  |
| `canRefundRank` | `bool` |  |
| `isAvailable` | `bool` |  |
| `isVisible` | `bool` |  |
| `isDisplayError` | `bool` | True if this node fails the TRAIT_CONDITION_TYPE_DISPLAY_ERROR condition check. Used to communicate a problem with the node to the player (e.g. A prerequisite node has not been purchased.) but will not prevent the player from spending points on the node. |
| `ranksPurchased` | `number` |  |
| `ranksIncreased` | `number` |  |
| `entryIDToRanksIncreased` | `LuaValueVariant` | A map of the entry IDs on this node to the number of ranks increased. This covers all entries on the node, which is important in the case of selection nodes where we have more than one option that could be increased. |
| `activeRank` | `number` |  |
| `currentRank` | `number` |  |
| `activeEntry` | [`TraitEntryRankInfo`](#traitentryrankinfo) | nilable |
| `nextEntry` | [`TraitEntryRankInfo`](#traitentryrankinfo) | nilable |
| `maxRanks` | `number` |  |
| `totalMaxRanks` | `number` |  |
| `type` | [`TraitNodeType`](types-2.md#enumtraitnodetype) |  |
| `visibleEdges` | `table`&lt;[`TraitOutEdgeInfo`](#traitoutedgeinfo)&gt; |  |
| `meetsEdgeRequirements` | `bool` |  |
| `groupIDs` | `table`&lt;`number`&gt; |  |
| `conditionIDs` | `table`&lt;`number`&gt; |  |
| `isCascadeRepurchasable` | `bool` |  |
| `cascadeRepurchaseEntryID` | `number` | nilable |
| `subTreeID` | `number` | nilable; The SubTree this Node belongs to; Nil if it is not part of a SubTree |
| `subTreeActive` | `bool` | nilable; True if this node has a SubTreeID, and the SubTree is chosen or staged; May be nil if not part of a SubTree at all |

### TraitNodeInfoPartial

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `canPurchaseRank` | `bool` | nilable |
| `canRefundRank` | `bool` | nilable |
| `isAvailable` | `bool` | nilable |
| `isVisible` | `bool` | nilable |
| `ranksPurchased` | `number` | nilable |
| `activeRank` | `number` | nilable |
| `currentRank` | `number` | nilable |
| `meetsEdgeRequirements` | `bool` | nilable |
| `isCascadeRepurchasable` | `bool` | nilable |
| `activeEntryID` | `number` | nilable |
| `subTreeActive` | `bool` | nilable |

### TraitOutEdgeInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `targetNode` | `number` |  |
| `type` | `number` |  |
| `visualStyle` | `number` |  |
| `isActive` | `bool` |  |

### TraitSubTreeInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `string` | nilable |
| `description` | `string` | nilable |
| `iconElementID` | `textureAtlas` | nilable |
| `traitCurrencyID` | `number` | nilable |
| `isActive` | `bool` |  |
| `subTreeSelectionNodeIDs` | `table`&lt;`number`&gt; | SubTreeSelectionNodes whose choice entries include this SubTree |
| `posX` | `number` | Center X node position calculated from the posX values of all of this subTree's nodes |
| `posY` | `number` | Topmost Y node position taken from the posY values of all of this subTree's nodes |

### TraitTreeInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `gates` | `table`&lt;[`TraitGateInfo`](#traitgateinfo)&gt; |  |
| `hideSingleRankNumbers` | `bool` |  |
| `cannotRefund` | `bool` |  |
| `rootNodeID` | `number` | nilable |
| `uiTextureKit` | `textureKit` |  |
| `titleText` | `string` | nilable |

### TreeCurrencyInfo

Structure · from [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |
| `quantity` | `number` |  |
| `maxQuantity` | `number` | nilable |
| `spent` | `number` |  |
| `spentInTree` | `number` | nilable |
