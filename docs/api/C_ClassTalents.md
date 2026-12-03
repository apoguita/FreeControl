# C_ClassTalents

[API index](README.md)

Namespace · 31 functions on WoW Forever, 31 documented by Blizzard

Blizzard system [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua)

**Functions:** [`CanChangeTalents`](#c_classtalentscanchangetalents) · [`CanCreateNewConfig`](#c_classtalentscancreatenewconfig) · [`CanEditTalents`](#c_classtalentscanedittalents) · [`CommitConfig`](#c_classtalentscommitconfig) · [`DeleteConfig`](#c_classtalentsdeleteconfig) · [`GetActiveConfigID`](#c_classtalentsgetactiveconfigid) · [`GetActiveHeroTalentSpec`](#c_classtalentsgetactiveherotalentspec) · [`GetConfigIDsBySpecID`](#c_classtalentsgetconfigidsbyspecid) · [`GetHasStarterBuild`](#c_classtalentsgethasstarterbuild) · [`GetHeroTalentSpecsForClassSpec`](#c_classtalentsgetherotalentspecsforclassspec) · [`GetLastSelectedSavedConfigID`](#c_classtalentsgetlastselectedsavedconfigid) · [`GetNextStarterBuildPurchase`](#c_classtalentsgetnextstarterbuildpurchase) · [`GetStarterBuildActive`](#c_classtalentsgetstarterbuildactive) · [`GetTraitTreeForSpec`](#c_classtalentsgettraittreeforspec) · [`HasUnspentHeroTalentPoints`](#c_classtalentshasunspentherotalentpoints) · [`HasUnspentTalentPoints`](#c_classtalentshasunspenttalentpoints) · [`ImportLoadout`](#c_classtalentsimportloadout) · [`InitializeViewLoadout`](#c_classtalentsinitializeviewloadout) · [`IsConfigPopulated`](#c_classtalentsisconfigpopulated) · [`LoadConfig`](#c_classtalentsloadconfig) · [`RenameConfig`](#c_classtalentsrenameconfig) · [`RequestNewConfig`](#c_classtalentsrequestnewconfig) · [`SaveConfig`](#c_classtalentssaveconfig) · [`SetStarterBuildActive`](#c_classtalentssetstarterbuildactive) · [`SetUsesSharedActionBars`](#c_classtalentssetusessharedactionbars) · [`SwitchToLoadoutByIndex`](#c_classtalentsswitchtoloadoutbyindex) · [`SwitchToLoadoutByName`](#c_classtalentsswitchtoloadoutbyname) · [`SwitchToSpecializationByIndex`](#c_classtalentsswitchtospecializationbyindex) · [`SwitchToSpecializationByName`](#c_classtalentsswitchtospecializationbyname) · [`UpdateLastSelectedSavedConfigID`](#c_classtalentsupdatelastselectedsavedconfigid) · [`ViewLoadout`](#c_classtalentsviewloadout)

**Events:** [`ACTIVE_COMBAT_CONFIG_CHANGED`](events-1.md#active_combat_config_changed) · [`CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_INDEX`](events-1.md#class_talents_switch_to_loadout_by_index) · [`CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_NAME`](events-1.md#class_talents_switch_to_loadout_by_name) · [`CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_INDEX`](events-1.md#class_talents_switch_to_specialization_by_index) · [`CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_NAME`](events-1.md#class_talents_switch_to_specialization_by_name) · [`SELECTED_LOADOUT_CHANGED`](events-2.md#selected_loadout_changed) · [`SPECIALIZATION_CHANGE_CAST_FAILED`](events-2.md#specialization_change_cast_failed) · [`STARTER_BUILD_ACTIVATION_FAILED`](events-2.md#starter_build_activation_failed)

**Types:** [`Enum.LoadConfigResult`](#enumloadconfigresult) · [`ImportLoadoutEntryInfo`](#importloadoutentryinfo)

## Functions

### C_ClassTalents.CanChangeTalents

```lua
canChange, canAdd, changeError? = C_ClassTalents.CanChangeTalents()
```

Returns true only if the player has staged changes and can commit their talents in their current state.

| Returns | Type | Notes |
|---|---|---|
| `canChange` | `bool` |  |
| `canAdd` | `bool` |  |
| `changeError` | `string` | nilable |

### C_ClassTalents.CanCreateNewConfig

```lua
canCreate = C_ClassTalents.CanCreateNewConfig()
```

| Returns | Type | Notes |
|---|---|---|
| `canCreate` | `bool` |  |

### C_ClassTalents.CanEditTalents

```lua
canEdit, changeError = C_ClassTalents.CanEditTalents()
```

Returns true if the player could switch talents if they staged a proper loadout.

| Returns | Type | Notes |
|---|---|---|
| `canEdit` | `bool` |  |
| `changeError` | `cstring` |  |

### C_ClassTalents.CommitConfig

```lua
success = C_ClassTalents.CommitConfig(savedConfigID?)
```

| Argument | Type | Notes |
|---|---|---|
| `savedConfigID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.DeleteConfig

```lua
success = C_ClassTalents.DeleteConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.GetActiveConfigID

```lua
activeConfigID? = C_ClassTalents.GetActiveConfigID()
```

| Returns | Type | Notes |
|---|---|---|
| `activeConfigID` | `number` | nilable |

### C_ClassTalents.GetActiveHeroTalentSpec

```lua
heroSpecID? = C_ClassTalents.GetActiveHeroTalentSpec()
```

Returns the SubTreeID of the player's active Hero Talent Specialization SubTree.

| Returns | Type | Notes |
|---|---|---|
| `heroSpecID` | `number` | nilable; SubTreeID of the player's active Hero Talent Specialization or nil if no Specialization is active. |

### C_ClassTalents.GetConfigIDsBySpecID

```lua
configIDs = C_ClassTalents.GetConfigIDsBySpecID(specID?)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `configIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.GetHasStarterBuild

```lua
hasStarterBuild = C_ClassTalents.GetHasStarterBuild()
```

| Returns | Type | Notes |
|---|---|---|
| `hasStarterBuild` | `bool` |  |

### C_ClassTalents.GetHeroTalentSpecsForClassSpec

```lua
subTreeIDs?, requiredPlayerLevel? = C_ClassTalents.GetHeroTalentSpecsForClassSpec(configID?, classSpecID?)
```

Returns the SubTreeIDs of the Hero Talent Specializations available to a Class Specialization and config; Returns nothing if none available

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` | optional; If not supplied, defaults to the player's active config |
| `classSpecID` | `number` | optional; If not supplied, defaults to the player's active spec |

| Returns | Type | Notes |
|---|---|---|
| `subTreeIDs` | `table`&lt;`number`&gt; | nilable; SubTreeIDs of each Hero Talent Specialization |
| `requiredPlayerLevel` | `number` | nilable; The player level at which one of the Hero Talent Specializations can be activated |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.GetLastSelectedSavedConfigID

```lua
configID? = C_ClassTalents.GetLastSelectedSavedConfigID(specID)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `configID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.GetNextStarterBuildPurchase

```lua
nodeID?, entryID? = C_ClassTalents.GetNextStarterBuildPurchase()
```

| Returns | Type | Notes |
|---|---|---|
| `nodeID` | `number` | nilable |
| `entryID` | `number` | nilable |

### C_ClassTalents.GetStarterBuildActive

```lua
isActive = C_ClassTalents.GetStarterBuildActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### C_ClassTalents.GetTraitTreeForSpec

```lua
treeID? = C_ClassTalents.GetTraitTreeForSpec(specID)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `treeID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.HasUnspentHeroTalentPoints

```lua
hasUnspentPoints, numHeroPoints = C_ClassTalents.HasUnspentHeroTalentPoints()
```

Returns whether the player has any unspent talent points in their active hero talent tree. If hasUnspentPoints is true, numHeroPoints will be greater than zero.

| Returns | Type | Notes |
|---|---|---|
| `hasUnspentPoints` | `bool` |  |
| `numHeroPoints` | `number` |  |

### C_ClassTalents.HasUnspentTalentPoints

```lua
hasUnspentPoints, numClassPoints, numSpecPoints = C_ClassTalents.HasUnspentTalentPoints()
```

Returns whether the player has any unspent talent points in their class or spec talent trees. If hasUnspentPoints is true, the number of unspent points for at least one of the trees will be greater than zero. Hero talent points are not included by this function.

| Returns | Type | Notes |
|---|---|---|
| `hasUnspentPoints` | `bool` |  |
| `numClassPoints` | `number` |  |
| `numSpecPoints` | `number` |  |

### C_ClassTalents.ImportLoadout

```lua
success, importError = C_ClassTalents.ImportLoadout(configID, entries, name, importString?)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `entries` | `table`&lt;[`ImportLoadoutEntryInfo`](#importloadoutentryinfo)&gt; |  |
| `name` | `string` |  |
| `importString` | `string` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `importError` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.InitializeViewLoadout

```lua
C_ClassTalents.InitializeViewLoadout(specID, level)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.IsConfigPopulated

```lua
isPopulated = C_ClassTalents.IsConfigPopulated(configID)
```

New configs may or may not be populated and ready to load immediately after creation. Avoid calling for configs intentionally created empty.

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPopulated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.LoadConfig

```lua
result, changeError?, newLearnedNodeIDs = C_ClassTalents.LoadConfig(configID, autoApply)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `autoApply` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`LoadConfigResult`](#enumloadconfigresult) |  |
| `changeError` | `string` | nilable |
| `newLearnedNodeIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.RenameConfig

```lua
success = C_ClassTalents.RenameConfig(configID, name)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `name` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.RequestNewConfig

```lua
success = C_ClassTalents.RequestNewConfig(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SaveConfig

```lua
success = C_ClassTalents.SaveConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SetStarterBuildActive

```lua
result = C_ClassTalents.SetStarterBuildActive(active)
```

| Argument | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`LoadConfigResult`](#enumloadconfigresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SetUsesSharedActionBars

```lua
C_ClassTalents.SetUsesSharedActionBars(configID, usesShared)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `usesShared` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SwitchToLoadoutByIndex

```lua
C_ClassTalents.SwitchToLoadoutByIndex(loadoutIndex)
```

Loads loadout for the current specialization by dropdown index. Indices start at 1.

| Argument | Type | Notes |
|---|---|---|
| `loadoutIndex` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SwitchToLoadoutByName

```lua
C_ClassTalents.SwitchToLoadoutByName(loadoutName)
```

Loads loadout for the current specialization by name. Loads the first one found in the case of duplicate names.

| Argument | Type | Notes |
|---|---|---|
| `loadoutName` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SwitchToSpecializationByIndex

```lua
C_ClassTalents.SwitchToSpecializationByIndex(specIndex)
```

Activates specialization for the current class by index in the order within the Specializations tab. Indices start at 1.

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SwitchToSpecializationByName

```lua
C_ClassTalents.SwitchToSpecializationByName(specName)
```

Activates specialization for the current class by spec name.

| Argument | Type | Notes |
|---|---|---|
| `specName` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.UpdateLastSelectedSavedConfigID

```lua
C_ClassTalents.UpdateLastSelectedSavedConfigID(specID, configID?)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `configID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.ViewLoadout

```lua
success = C_ClassTalents.ViewLoadout(entries, importString?)
```

| Argument | Type | Notes |
|---|---|---|
| `entries` | `table`&lt;[`ImportLoadoutEntryInfo`](#importloadoutentryinfo)&gt; |  |
| `importString` | `string` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.LoadConfigResult

Enumeration · from [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Error` | `0` |  |
| `NoChangesNecessary` | `1` |  |
| `LoadInProgress` | `2` |  |
| `Ready` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### ImportLoadoutEntryInfo

Structure · from [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `ranksGranted` | `number` |  |
| `ranksPurchased` | `number` |  |
| `selectionEntryID` | `number` |  |
