# C_MountJournal

[API index](README.md)

Namespace · 50 functions on WoW Forever, 50 documented by Blizzard

Blizzard system [MountJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountJournalDocumentation.lua)

**Functions:** [`ApplyMountEquipment`](#c_mountjournalapplymountequipment) · [`AreMountEquipmentEffectsSuppressed`](#c_mountjournalaremountequipmenteffectssuppressed) · [`ClearFanfare`](#c_mountjournalclearfanfare) · [`ClearRecentFanfares`](#c_mountjournalclearrecentfanfares) · [`Dismiss`](#c_mountjournaldismiss) · [`GetAllCreatureDisplayIDsForMountID`](#c_mountjournalgetallcreaturedisplayidsformountid) · [`GetAppliedMountEquipmentID`](#c_mountjournalgetappliedmountequipmentid) · [`GetCollectedDragonridingMounts`](#c_mountjournalgetcollecteddragonridingmounts) · [`GetCollectedFilterSetting`](#c_mountjournalgetcollectedfiltersetting) · [`GetDisplayedMountAllCreatureDisplayInfo`](#c_mountjournalgetdisplayedmountallcreaturedisplayinfo) · [`GetDisplayedMountID`](#c_mountjournalgetdisplayedmountid) · [`GetDisplayedMountInfo`](#c_mountjournalgetdisplayedmountinfo) · [`GetDisplayedMountInfoExtra`](#c_mountjournalgetdisplayedmountinfoextra) · [`GetDynamicFlightModeSpellID`](#c_mountjournalgetdynamicflightmodespellid) · [`GetIsFavorite`](#c_mountjournalgetisfavorite) · [`GetMountAllCreatureDisplayInfoByID`](#c_mountjournalgetmountallcreaturedisplayinfobyid) · [`GetMountEquipmentUnlockLevel`](#c_mountjournalgetmountequipmentunlocklevel) · [`GetMountFromItem`](#c_mountjournalgetmountfromitem) · [`GetMountFromSpell`](#c_mountjournalgetmountfromspell) · [`GetMountIDs`](#c_mountjournalgetmountids) · [`GetMountInfoByID`](#c_mountjournalgetmountinfobyid) · [`GetMountInfoExtraByID`](#c_mountjournalgetmountinfoextrabyid) · [`GetMountLink`](#c_mountjournalgetmountlink) · [`GetMountUsabilityByID`](#c_mountjournalgetmountusabilitybyid) · [`GetNumDisplayedMounts`](#c_mountjournalgetnumdisplayedmounts) · [`GetNumMounts`](#c_mountjournalgetnummounts) · [`GetNumMountsNeedingFanfare`](#c_mountjournalgetnummountsneedingfanfare) · [`HasDisplayableMount`](#c_mountjournalhasdisplayablemount) · [`IsDragonridingUnlocked`](#c_mountjournalisdragonridingunlocked) · [`IsItemMountEquipment`](#c_mountjournalisitemmountequipment) · [`IsMountEquipmentApplied`](#c_mountjournalismountequipmentapplied) · [`IsSourceChecked`](#c_mountjournalissourcechecked) · [`IsTypeChecked`](#c_mountjournalistypechecked) · [`IsUsingDefaultFilters`](#c_mountjournalisusingdefaultfilters) · [`IsValidSourceFilter`](#c_mountjournalisvalidsourcefilter) · [`IsValidTypeFilter`](#c_mountjournalisvalidtypefilter) · [`MountEquipmentAvailable`](#c_mountjournalmountequipmentavailable) · [`NeedsFanfare`](#c_mountjournalneedsfanfare) · [`Pickup`](#c_mountjournalpickup) · [`PickupDynamicFlightMode`](#c_mountjournalpickupdynamicflightmode) · [`SetAllSourceFilters`](#c_mountjournalsetallsourcefilters) · [`SetAllTypeFilters`](#c_mountjournalsetalltypefilters) · [`SetCollectedFilterSetting`](#c_mountjournalsetcollectedfiltersetting) · [`SetDefaultFilters`](#c_mountjournalsetdefaultfilters) · [`SetIsFavorite`](#c_mountjournalsetisfavorite) · [`SetSearch`](#c_mountjournalsetsearch) · [`SetSourceFilter`](#c_mountjournalsetsourcefilter) · [`SetTypeFilter`](#c_mountjournalsettypefilter) · [`SummonByID`](#c_mountjournalsummonbyid) · [`SwapDynamicFlightMode`](#c_mountjournalswapdynamicflightmode)

**Events:** [`MOUNT_EQUIPMENT_APPLY_RESULT`](events-2.md#mount_equipment_apply_result) · [`MOUNT_JOURNAL_SEARCH_UPDATED`](events-2.md#mount_journal_search_updated) · [`MOUNT_JOURNAL_USABILITY_CHANGED`](events-2.md#mount_journal_usability_changed) · [`NEW_MOUNT_ADDED`](events-2.md#new_mount_added)

**Types:** [`MountCreatureDisplayInfo`](#mountcreaturedisplayinfo) · [`MountInfo`](#mountinfo) · [`MountInfoExtra`](#mountinfoextra)

## Functions

### C_MountJournal.ApplyMountEquipment

```lua
canContinue = C_MountJournal.ApplyMountEquipment(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `canContinue` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.AreMountEquipmentEffectsSuppressed

```lua
areEffectsSuppressed = C_MountJournal.AreMountEquipmentEffectsSuppressed()
```

| Returns | Type | Notes |
|---|---|---|
| `areEffectsSuppressed` | `bool` |  |

### C_MountJournal.ClearFanfare

```lua
C_MountJournal.ClearFanfare(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.ClearRecentFanfares

```lua
C_MountJournal.ClearRecentFanfares()
```

### C_MountJournal.Dismiss

```lua
C_MountJournal.Dismiss()
```

### C_MountJournal.GetAllCreatureDisplayIDsForMountID

```lua
creatureDisplayIDs = C_MountJournal.GetAllCreatureDisplayIDsForMountID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `creatureDisplayIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetAppliedMountEquipmentID

```lua
itemID? = C_MountJournal.GetAppliedMountEquipmentID()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

### C_MountJournal.GetCollectedDragonridingMounts

```lua
mountIDs = C_MountJournal.GetCollectedDragonridingMounts()
```

| Returns | Type | Notes |
|---|---|---|
| `mountIDs` | `table`&lt;`number`&gt; |  |

### C_MountJournal.GetCollectedFilterSetting

```lua
isChecked = C_MountJournal.GetCollectedFilterSetting(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDisplayedMountAllCreatureDisplayInfo

```lua
allDisplayInfo = C_MountJournal.GetDisplayedMountAllCreatureDisplayInfo(mountIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mountIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `allDisplayInfo` | `table`&lt;[`MountCreatureDisplayInfo`](#mountcreaturedisplayinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDisplayedMountID

```lua
mountID = C_MountJournal.GetDisplayedMountID(displayIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `displayIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDisplayedMountInfo

```lua
name, spellID, icon, isActive, isUsable, sourceType, isFavorite, isFactionSpecific, faction?, shouldHideOnChar, isCollected, mountID, isSteadyFlight = C_MountJournal.GetDisplayedMountInfo(displayIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `displayIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `spellID` | `number` |  |
| `icon` | `fileID` |  |
| `isActive` | `bool` |  |
| `isUsable` | `bool` |  |
| `sourceType` | `number` |  |
| `isFavorite` | `bool` |  |
| `isFactionSpecific` | `bool` |  |
| `faction` | [`PvPFaction`](types.md#enumpvpfaction) | nilable |
| `shouldHideOnChar` | `bool` |  |
| `isCollected` | `bool` |  |
| `mountID` | `number` |  |
| `isSteadyFlight` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDisplayedMountInfoExtra

```lua
creatureDisplayInfoID?, description, source, isSelfMount, mountTypeID, uiModelSceneID, animID, spellVisualKitID, disablePlayerMountPreview = C_MountJournal.GetDisplayedMountInfoExtra(mountIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mountIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` | nilable |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `isSelfMount` | `bool` |  |
| `mountTypeID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `animID` | `number` |  |
| `spellVisualKitID` | `number` |  |
| `disablePlayerMountPreview` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDynamicFlightModeSpellID

```lua
spellID = C_MountJournal.GetDynamicFlightModeSpellID()
```

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

### C_MountJournal.GetIsFavorite

```lua
isFavorite, canSetFavorite = C_MountJournal.GetIsFavorite(mountIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mountIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |
| `canSetFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountAllCreatureDisplayInfoByID

```lua
allDisplayInfo = C_MountJournal.GetMountAllCreatureDisplayInfoByID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `allDisplayInfo` | `table`&lt;[`MountCreatureDisplayInfo`](#mountcreaturedisplayinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountEquipmentUnlockLevel

```lua
level = C_MountJournal.GetMountEquipmentUnlockLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_MountJournal.GetMountFromItem

```lua
mountID? = C_MountJournal.GetMountFromItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `mountID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountFromSpell

```lua
mountID? = C_MountJournal.GetMountFromSpell(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `mountID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenTainted`

### C_MountJournal.GetMountIDs

```lua
mountIDs = C_MountJournal.GetMountIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `mountIDs` | `table`&lt;`number`&gt; |  |

### C_MountJournal.GetMountInfoByID

```lua
name, spellID, icon, isActive, isUsable, sourceType, isFavorite, isFactionSpecific, faction?, shouldHideOnChar, isCollected, mountID, isSteadyFlight = C_MountJournal.GetMountInfoByID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `spellID` | `number` |  |
| `icon` | `fileID` |  |
| `isActive` | `bool` |  |
| `isUsable` | `bool` |  |
| `sourceType` | `number` |  |
| `isFavorite` | `bool` |  |
| `isFactionSpecific` | `bool` |  |
| `faction` | [`PvPFaction`](types.md#enumpvpfaction) | nilable |
| `shouldHideOnChar` | `bool` |  |
| `isCollected` | `bool` |  |
| `mountID` | `number` |  |
| `isSteadyFlight` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountInfoExtraByID

```lua
creatureDisplayInfoID?, description, source, isSelfMount, mountTypeID, uiModelSceneID, animID, spellVisualKitID, disablePlayerMountPreview = C_MountJournal.GetMountInfoExtraByID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` | nilable |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `isSelfMount` | `bool` |  |
| `mountTypeID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `animID` | `number` |  |
| `spellVisualKitID` | `number` |  |
| `disablePlayerMountPreview` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountLink

```lua
mountCreatureDisplayInfoLink? = C_MountJournal.GetMountLink(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `mountCreatureDisplayInfoLink` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountUsabilityByID

```lua
isUsable, useError? = C_MountJournal.GetMountUsabilityByID(mountID, checkIndoors)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |
| `checkIndoors` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUsable` | `bool` |  |
| `useError` | `cstring` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetNumDisplayedMounts

```lua
numMounts = C_MountJournal.GetNumDisplayedMounts()
```

| Returns | Type | Notes |
|---|---|---|
| `numMounts` | `number` |  |

### C_MountJournal.GetNumMounts

```lua
numMounts = C_MountJournal.GetNumMounts()
```

| Returns | Type | Notes |
|---|---|---|
| `numMounts` | `number` |  |

### C_MountJournal.GetNumMountsNeedingFanfare

```lua
numMountsNeedingFanfare = C_MountJournal.GetNumMountsNeedingFanfare()
```

| Returns | Type | Notes |
|---|---|---|
| `numMountsNeedingFanfare` | `number` |  |

### C_MountJournal.HasDisplayableMount

```lua
hasMount = C_MountJournal.HasDisplayableMount()
```

| Returns | Type | Notes |
|---|---|---|
| `hasMount` | `bool` |  |

### C_MountJournal.IsDragonridingUnlocked

```lua
isUnlocked = C_MountJournal.IsDragonridingUnlocked()
```

Returns whether the player has unlocked the ability to switch between Skyriding and steady flight styles for flying mounts .

| Returns | Type | Notes |
|---|---|---|
| `isUnlocked` | `bool` |  |

### C_MountJournal.IsItemMountEquipment

```lua
isMountEquipment = C_MountJournal.IsItemMountEquipment(itemLocation)
```

Determines if the item is mount equipment based on its class and subclass.

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isMountEquipment` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.IsMountEquipmentApplied

```lua
isApplied = C_MountJournal.IsMountEquipmentApplied()
```

| Returns | Type | Notes |
|---|---|---|
| `isApplied` | `bool` |  |

### C_MountJournal.IsSourceChecked

```lua
isChecked = C_MountJournal.IsSourceChecked(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.IsTypeChecked

```lua
isChecked = C_MountJournal.IsTypeChecked(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.IsUsingDefaultFilters

```lua
isUsingDefaultFilters = C_MountJournal.IsUsingDefaultFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_MountJournal.IsValidSourceFilter

```lua
isValid = C_MountJournal.IsValidSourceFilter(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.IsValidTypeFilter

```lua
isValid = C_MountJournal.IsValidTypeFilter(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.MountEquipmentAvailable

```lua
isMountEquipmentAvailable = C_MountJournal.MountEquipmentAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isMountEquipmentAvailable` | `bool` |  |

### C_MountJournal.NeedsFanfare

```lua
needsFanfare = C_MountJournal.NeedsFanfare(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `needsFanfare` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.Pickup

```lua
C_MountJournal.Pickup(displayIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `displayIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.PickupDynamicFlightMode

```lua
C_MountJournal.PickupDynamicFlightMode()
```

### C_MountJournal.SetAllSourceFilters

```lua
C_MountJournal.SetAllSourceFilters(isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetAllTypeFilters

```lua
C_MountJournal.SetAllTypeFilters(isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetCollectedFilterSetting

```lua
C_MountJournal.SetCollectedFilterSetting(filterIndex, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetDefaultFilters

```lua
C_MountJournal.SetDefaultFilters()
```

### C_MountJournal.SetIsFavorite

```lua
C_MountJournal.SetIsFavorite(mountIndex, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `mountIndex` | `luaIndex` |  |
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetSearch

```lua
C_MountJournal.SetSearch(searchValue)
```

| Argument | Type | Notes |
|---|---|---|
| `searchValue` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetSourceFilter

```lua
C_MountJournal.SetSourceFilter(filterIndex, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetTypeFilter

```lua
C_MountJournal.SetTypeFilter(filterIndex, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SummonByID

```lua
C_MountJournal.SummonByID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SwapDynamicFlightMode

```lua
C_MountJournal.SwapDynamicFlightMode()
```

## Types

### MountCreatureDisplayInfo

Structure · from [MountJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `creatureDisplayID` | `number` |  |
| `isVisible` | `bool` |  |

### MountInfo

Structure · from [MountJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `spellID` | `number` |  |
| `icon` | `fileID` |  |
| `isActive` | `bool` |  |
| `isUsable` | `bool` |  |
| `sourceType` | `number` |  |
| `isFavorite` | `bool` |  |
| `isFactionSpecific` | `bool` |  |
| `faction` | [`PvPFaction`](types.md#enumpvpfaction) | nilable |
| `shouldHideOnChar` | `bool` |  |
| `isCollected` | `bool` |  |
| `mountID` | `number` |  |
| `isSteadyFlight` | `bool` |  |

### MountInfoExtra

Structure · from [MountJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` | nilable |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `isSelfMount` | `bool` |  |
| `mountTypeID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `animID` | `number` |  |
| `spellVisualKitID` | `number` |  |
| `disablePlayerMountPreview` | `bool` |  |
