# C_Soulbinds

[API index](README.md)

Namespace · 39 functions on WoW Forever, 39 documented by Blizzard

Blizzard system [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua)

**Functions:** [`ActivateSoulbind`](#c_soulbindsactivatesoulbind) · [`CanActivateSoulbind`](#c_soulbindscanactivatesoulbind) · [`CanModifySoulbind`](#c_soulbindscanmodifysoulbind) · [`CanResetConduitsInSoulbind`](#c_soulbindscanresetconduitsinsoulbind) · [`CanSwitchActiveSoulbindTreeBranch`](#c_soulbindscanswitchactivesoulbindtreebranch) · [`CloseUI`](#c_soulbindscloseui) · [`CommitPendingConduitsInSoulbind`](#c_soulbindscommitpendingconduitsinsoulbind) · [`FindNodeIDActuallyInstalled`](#c_soulbindsfindnodeidactuallyinstalled) · [`FindNodeIDAppearingInstalled`](#c_soulbindsfindnodeidappearinginstalled) · [`FindNodeIDPendingInstall`](#c_soulbindsfindnodeidpendinginstall) · [`FindNodeIDPendingUninstall`](#c_soulbindsfindnodeidpendinguninstall) · [`GetActiveSoulbindID`](#c_soulbindsgetactivesoulbindid) · [`GetConduitCollection`](#c_soulbindsgetconduitcollection) · [`GetConduitCollectionCount`](#c_soulbindsgetconduitcollectioncount) · [`GetConduitCollectionData`](#c_soulbindsgetconduitcollectiondata) · [`GetConduitCollectionDataAtCursor`](#c_soulbindsgetconduitcollectiondataatcursor) · [`GetConduitCollectionDataByVirtualID`](#c_soulbindsgetconduitcollectiondatabyvirtualid) · [`GetConduitDisplayed`](#c_soulbindsgetconduitdisplayed) · [`GetConduitHyperlink`](#c_soulbindsgetconduithyperlink) · [`GetConduitIDPendingInstall`](#c_soulbindsgetconduitidpendinginstall) · [`GetConduitQuality`](#c_soulbindsgetconduitquality) · [`GetConduitRank`](#c_soulbindsgetconduitrank) · [`GetConduitSpellID`](#c_soulbindsgetconduitspellid) · [`GetInstalledConduitID`](#c_soulbindsgetinstalledconduitid) · [`GetNode`](#c_soulbindsgetnode) · [`GetSoulbindData`](#c_soulbindsgetsoulbinddata) · [`GetSpecsAssignedToSoulbind`](#c_soulbindsgetspecsassignedtosoulbind) · [`GetTree`](#c_soulbindsgettree) · [`HasAnyInstalledConduitInSoulbind`](#c_soulbindshasanyinstalledconduitinsoulbind) · [`HasAnyPendingConduits`](#c_soulbindshasanypendingconduits) · [`HasPendingConduitsInSoulbind`](#c_soulbindshaspendingconduitsinsoulbind) · [`IsConduitInstalled`](#c_soulbindsisconduitinstalled) · [`IsConduitInstalledInSoulbind`](#c_soulbindsisconduitinstalledinsoulbind) · [`IsItemConduitByItemInfo`](#c_soulbindsisitemconduitbyiteminfo) · [`IsNodePendingModify`](#c_soulbindsisnodependingmodify) · [`IsUnselectedConduitPendingInSoulbind`](#c_soulbindsisunselectedconduitpendinginsoulbind) · [`ModifyNode`](#c_soulbindsmodifynode) · [`SelectNode`](#c_soulbindsselectnode) · [`UnmodifyNode`](#c_soulbindsunmodifynode)

**Events:** [`SOULBIND_ACTIVATED`](events-2.md#soulbind_activated) · [`SOULBIND_CONDUIT_COLLECTION_CLEARED`](events-2.md#soulbind_conduit_collection_cleared) · [`SOULBIND_CONDUIT_COLLECTION_REMOVED`](events-2.md#soulbind_conduit_collection_removed) · [`SOULBIND_CONDUIT_COLLECTION_UPDATED`](events-2.md#soulbind_conduit_collection_updated) · [`SOULBIND_CONDUIT_INSTALLED`](events-2.md#soulbind_conduit_installed) · [`SOULBIND_CONDUIT_UNINSTALLED`](events-2.md#soulbind_conduit_uninstalled) · [`SOULBIND_FORGE_INTERACTION_ENDED`](events-2.md#soulbind_forge_interaction_ended) · [`SOULBIND_FORGE_INTERACTION_STARTED`](events-2.md#soulbind_forge_interaction_started) · [`SOULBIND_NODE_LEARNED`](events-2.md#soulbind_node_learned) · [`SOULBIND_NODE_UNLEARNED`](events-2.md#soulbind_node_unlearned) · [`SOULBIND_NODE_UPDATED`](events-2.md#soulbind_node_updated) · [`SOULBIND_PATH_CHANGED`](events-2.md#soulbind_path_changed) · [`SOULBIND_PENDING_CONDUIT_CHANGED`](events-2.md#soulbind_pending_conduit_changed)

**Types:** [`ConduitCollectionData`](#conduitcollectiondata) · [`SoulbindConduitData`](#soulbindconduitdata) · [`SoulbindData`](#soulbinddata) · [`SoulbindModelSceneData`](#soulbindmodelscenedata) · [`SoulbindNode`](#soulbindnode) · [`SoulbindTree`](#soulbindtree)

## Functions

### C_Soulbinds.ActivateSoulbind

```lua
C_Soulbinds.ActivateSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.CanActivateSoulbind

```lua
result, errorDescription? = C_Soulbinds.CanActivateSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
| `errorDescription` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.CanModifySoulbind

```lua
result = C_Soulbinds.CanModifySoulbind()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Soulbinds.CanResetConduitsInSoulbind

```lua
result, errorDescription? = C_Soulbinds.CanResetConduitsInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
| `errorDescription` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.CanSwitchActiveSoulbindTreeBranch

```lua
result = C_Soulbinds.CanSwitchActiveSoulbindTreeBranch()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Soulbinds.CloseUI

```lua
C_Soulbinds.CloseUI()
```

### C_Soulbinds.CommitPendingConduitsInSoulbind

```lua
C_Soulbinds.CommitPendingConduitsInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.FindNodeIDActuallyInstalled

```lua
nodeID = C_Soulbinds.FindNodeIDActuallyInstalled(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.FindNodeIDAppearingInstalled

```lua
nodeID = C_Soulbinds.FindNodeIDAppearingInstalled(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.FindNodeIDPendingInstall

```lua
nodeID = C_Soulbinds.FindNodeIDPendingInstall(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.FindNodeIDPendingUninstall

```lua
nodeID = C_Soulbinds.FindNodeIDPendingUninstall(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetActiveSoulbindID

```lua
soulbindID = C_Soulbinds.GetActiveSoulbindID()
```

| Returns | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

### C_Soulbinds.GetConduitCollection

```lua
collectionData = C_Soulbinds.GetConduitCollection(conduitType)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitType` | [`SoulbindConduitType`](types-2.md#enumsoulbindconduittype) |  |

| Returns | Type | Notes |
|---|---|---|
| `collectionData` | `table`&lt;[`ConduitCollectionData`](#conduitcollectiondata)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitCollectionCount

```lua
count = C_Soulbinds.GetConduitCollectionCount()
```

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### C_Soulbinds.GetConduitCollectionData

```lua
collectionData? = C_Soulbinds.GetConduitCollectionData(conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData`](#conduitcollectiondata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitCollectionDataAtCursor

```lua
collectionData? = C_Soulbinds.GetConduitCollectionDataAtCursor()
```

| Returns | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData`](#conduitcollectiondata) | nilable |

### C_Soulbinds.GetConduitCollectionDataByVirtualID

```lua
collectionData? = C_Soulbinds.GetConduitCollectionDataByVirtualID(virtualID)
```

| Argument | Type | Notes |
|---|---|---|
| `virtualID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData`](#conduitcollectiondata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitDisplayed

```lua
conduitID = C_Soulbinds.GetConduitDisplayed(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitHyperlink

```lua
link = C_Soulbinds.GetConduitHyperlink(conduitID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `rank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitIDPendingInstall

```lua
conduitID = C_Soulbinds.GetConduitIDPendingInstall(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitQuality

```lua
quality = C_Soulbinds.GetConduitQuality(conduitID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `rank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `quality` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitRank

```lua
conduitRank = C_Soulbinds.GetConduitRank(conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `conduitRank` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitSpellID

```lua
spellID = C_Soulbinds.GetConduitSpellID(conduitID, conduitRank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetInstalledConduitID

```lua
conduitID = C_Soulbinds.GetInstalledConduitID(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetNode

```lua
node = C_Soulbinds.GetNode(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `node` | [`SoulbindNode`](#soulbindnode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetSoulbindData

```lua
data = C_Soulbinds.GetSoulbindData(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`SoulbindData`](#soulbinddata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetSpecsAssignedToSoulbind

```lua
specIDs = C_Soulbinds.GetSpecsAssignedToSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetTree

```lua
tree = C_Soulbinds.GetTree(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `tree` | [`SoulbindTree`](#soulbindtree) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.HasAnyInstalledConduitInSoulbind

```lua
result = C_Soulbinds.HasAnyInstalledConduitInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.HasAnyPendingConduits

```lua
result = C_Soulbinds.HasAnyPendingConduits()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Soulbinds.HasPendingConduitsInSoulbind

```lua
result = C_Soulbinds.HasPendingConduitsInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsConduitInstalled

```lua
result = C_Soulbinds.IsConduitInstalled(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsConduitInstalledInSoulbind

```lua
result = C_Soulbinds.IsConduitInstalledInSoulbind(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsItemConduitByItemInfo

```lua
result = C_Soulbinds.IsItemConduitByItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsNodePendingModify

```lua
result = C_Soulbinds.IsNodePendingModify(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsUnselectedConduitPendingInSoulbind

```lua
result = C_Soulbinds.IsUnselectedConduitPendingInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.ModifyNode

```lua
C_Soulbinds.ModifyNode(nodeID, conduitID, type)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `conduitID` | `number` |  |
| `type` | [`SoulbindConduitTransactionType`](types-2.md#enumsoulbindconduittransactiontype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.SelectNode

```lua
C_Soulbinds.SelectNode(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.UnmodifyNode

```lua
C_Soulbinds.UnmodifyNode(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ConduitCollectionData

Structure · from [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |
| `conduitItemLevel` | `number` |  |
| `conduitType` | [`SoulbindConduitType`](types-2.md#enumsoulbindconduittype) |  |
| `conduitSpecSetID` | `number` |  |
| `conduitSpecIDs` | `table`&lt;`number`&gt; |  |
| `conduitSpecName` | `cstring` | nilable |
| `covenantID` | `number` | nilable |
| `conduitItemID` | `number` |  |

### SoulbindConduitData

Structure · from [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |

### SoulbindData

Structure · from [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `covenantID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `textureKit` | `textureKit` |  |
| `unlocked` | `bool` |  |
| `cvarIndex` | `luaIndex` |  |
| `tree` | [`SoulbindTree`](#soulbindtree) |  |
| `modelSceneData` | [`SoulbindModelSceneData`](#soulbindmodelscenedata) |  |
| `activationSoundKitID` | `number` |  |
| `playerConditionReason` | `cstring` | nilable |

### SoulbindModelSceneData

Structure · from [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` |  |
| `modelSceneActorID` | `number` |  |

### SoulbindNode

Structure · from [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `row` | `number` |  |
| `column` | `number` |  |
| `icon` | `fileID` |  |
| `spellID` | `number` |  |
| `playerConditionReason` | `cstring` | nilable |
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |
| `state` | [`SoulbindNodeState`](types-2.md#enumsoulbindnodestate) |  |
| `conduitType` | [`SoulbindConduitType`](types-2.md#enumsoulbindconduittype) | nilable |
| `parentNodeIDs` | `table`&lt;`number`&gt; |  |
| `failureRenownRequirement` | `number` | nilable |
| `socketEnhanced` | `bool` | nilable |

### SoulbindTree

Structure · from [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `editable` | `bool` |  |
| `nodes` | `table`&lt;[`SoulbindNode`](#soulbindnode)&gt; |  |
