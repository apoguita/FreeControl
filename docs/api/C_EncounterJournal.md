# C_EncounterJournal

[API index](README.md)

Namespace · 22 functions on WoW Forever, 22 documented by Blizzard

Blizzard system [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua)

**Functions:** [`GetBaseDifficultyID`](#c_encounterjournalgetbasedifficultyid) · [`GetDungeonEntrancesForMap`](#c_encounterjournalgetdungeonentrancesformap) · [`GetEncounterJournalLink`](#c_encounterjournalgetencounterjournallink) · [`GetEncountersOnMap`](#c_encounterjournalgetencountersonmap) · [`GetInstanceForGameMap`](#c_encounterjournalgetinstanceforgamemap) · [`GetLootInfo`](#c_encounterjournalgetlootinfo) · [`GetLootInfoByIndex`](#c_encounterjournalgetlootinfobyindex) · [`GetSectionIconFlags`](#c_encounterjournalgetsectioniconflags) · [`GetSectionInfo`](#c_encounterjournalgetsectioninfo) · [`GetSlotFilter`](#c_encounterjournalgetslotfilter) · [`InitalizeSelectedTier`](#c_encounterjournalinitalizeselectedtier) · [`InstanceHasDifficultyID`](#c_encounterjournalinstancehasdifficultyid) · [`InstanceHasLoot`](#c_encounterjournalinstancehasloot) · [`IsEncounterComplete`](#c_encounterjournalisencountercomplete) · [`OnClose`](#c_encounterjournalonclose) · [`OnOpen`](#c_encounterjournalonopen) · [`ResetSlotFilter`](#c_encounterjournalresetslotfilter) · [`SetPreviewMythicPlusLevel`](#c_encounterjournalsetpreviewmythicpluslevel) · [`SetPreviewPvpTier`](#c_encounterjournalsetpreviewpvptier) · [`SetSlotFilter`](#c_encounterjournalsetslotfilter) · [`SetTab`](#c_encounterjournalsettab) · [`StartArathiRPE`](#c_encounterjournalstartarathirpe)

**Events:** [`EJ_DIFFICULTY_UPDATE`](events-1.md#ej_difficulty_update) · [`EJ_LOOT_DATA_RECIEVED`](events-1.md#ej_loot_data_recieved) · [`SHOW_JOURNEYS_UI`](events-2.md#show_journeys_ui)

**Types:** [`DungeonEntranceMapInfo`](#dungeonentrancemapinfo) · [`EncounterJournalItemInfo`](#encounterjournaliteminfo) · [`EncounterJournalMapEncounterInfo`](#encounterjournalmapencounterinfo) · [`EncounterJournalSectionInfo`](#encounterjournalsectioninfo) · [`Enum.ItemSlotFilterType`](#enumitemslotfiltertype)

## Functions

### C_EncounterJournal.GetBaseDifficultyID

```lua
baseDifficultyID = C_EncounterJournal.GetBaseDifficultyID(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `baseDifficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetDungeonEntrancesForMap

```lua
dungeonEntrances = C_EncounterJournal.GetDungeonEntrancesForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `dungeonEntrances` | `table`&lt;[`DungeonEntranceMapInfo`](#dungeonentrancemapinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetEncounterJournalLink

```lua
link = C_EncounterJournal.GetEncounterJournalLink(linkType, ID, displayText, difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `linkType` | [`JournalLinkTypes`](types.md#enumjournallinktypes) |  |
| `ID` | `number` |  |
| `displayText` | `string` |  |
| `difficultyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetEncountersOnMap

```lua
encounters = C_EncounterJournal.GetEncountersOnMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `encounters` | `table`&lt;[`EncounterJournalMapEncounterInfo`](#encounterjournalmapencounterinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetInstanceForGameMap

```lua
journalInstanceID? = C_EncounterJournal.GetInstanceForGameMap(mapID)
```

GameMap as opposed to UIMap since we use a mapID not a uiMapID.

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `journalInstanceID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetLootInfo

```lua
itemInfo = C_EncounterJournal.GetLootInfo(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemInfo` | [`EncounterJournalItemInfo`](#encounterjournaliteminfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetLootInfoByIndex

```lua
itemInfo = C_EncounterJournal.GetLootInfoByIndex(index, encounterIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `encounterIndex` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `itemInfo` | [`EncounterJournalItemInfo`](#encounterjournaliteminfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetSectionIconFlags

```lua
iconFlags? = C_EncounterJournal.GetSectionIconFlags(sectionID)
```

Represents the icon indices for this EJ section.  An icon index can be used to arrive at texture coordinates for specific encounter types, e.g.: EncounterJournal_SetFlagIcon

| Argument | Type | Notes |
|---|---|---|
| `sectionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `iconFlags` | `table`&lt;`number`&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetSectionInfo

```lua
info = C_EncounterJournal.GetSectionInfo(sectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `sectionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`EncounterJournalSectionInfo`](#encounterjournalsectioninfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetSlotFilter

```lua
filter = C_EncounterJournal.GetSlotFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `filter` | [`ItemSlotFilterType`](#enumitemslotfiltertype) |  |

### C_EncounterJournal.InitalizeSelectedTier

```lua
C_EncounterJournal.InitalizeSelectedTier()
```

### C_EncounterJournal.InstanceHasDifficultyID

```lua
hasDifficultyID = C_EncounterJournal.InstanceHasDifficultyID(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasDifficultyID` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.InstanceHasLoot

```lua
hasLoot = C_EncounterJournal.InstanceHasLoot(instanceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `instanceID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `hasLoot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.IsEncounterComplete

```lua
isEncounterComplete = C_EncounterJournal.IsEncounterComplete(journalEncounterID)
```

| Argument | Type | Notes |
|---|---|---|
| `journalEncounterID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEncounterComplete` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.OnClose

```lua
C_EncounterJournal.OnClose()
```

Flags: `HasRestrictions`

### C_EncounterJournal.OnOpen

```lua
C_EncounterJournal.OnOpen()
```

Flags: `HasRestrictions`

### C_EncounterJournal.ResetSlotFilter

```lua
C_EncounterJournal.ResetSlotFilter()
```

### C_EncounterJournal.SetPreviewMythicPlusLevel

```lua
C_EncounterJournal.SetPreviewMythicPlusLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.SetPreviewPvpTier

```lua
C_EncounterJournal.SetPreviewPvpTier(tier)
```

| Argument | Type | Notes |
|---|---|---|
| `tier` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.SetSlotFilter

```lua
C_EncounterJournal.SetSlotFilter(filterSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `filterSlot` | [`ItemSlotFilterType`](#enumitemslotfiltertype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.SetTab

```lua
C_EncounterJournal.SetTab(tabIdx)
```

| Argument | Type | Notes |
|---|---|---|
| `tabIdx` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.StartArathiRPE

```lua
C_EncounterJournal.StartArathiRPE()
```

## Types

### DungeonEntranceMapInfo

Structure · from [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `atlasName` | `string` |  |
| `journalInstanceID` | `number` |  |

### EncounterJournalItemInfo

Structure · from [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `encounterID` | `number` | nilable |
| `name` | `string` | nilable |
| `itemQuality` | `string` | nilable |
| `filterType` | [`ItemSlotFilterType`](#enumitemslotfiltertype) | nilable |
| `icon` | `fileID` | nilable |
| `slot` | `string` | nilable |
| `armorType` | `string` | nilable |
| `link` | `string` | nilable |
| `handError` | `bool` | nilable |
| `weaponTypeError` | `bool` | nilable |
| `displayAsPerPlayerLoot` | `bool` | nilable |
| `displayAsVeryRare` | `bool` | nilable |
| `displayAsExtremelyRare` | `bool` | nilable |
| `displaySeasonID` | `number` | nilable |

### EncounterJournalMapEncounterInfo

Structure · from [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `mapX` | `number` |  |
| `mapY` | `number` |  |

### EncounterJournalSectionInfo

Structure · from [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `title` | `cstring` |  |
| `description` | `string` | nilable |
| `headerType` | `number` |  |
| `abilityIcon` | `fileID` |  |
| `creatureDisplayID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `siblingSectionID` | `number` | nilable |
| `firstChildSectionID` | `number` | nilable |
| `filteredByDifficulty` | `bool` |  |
| `link` | `string` |  |
| `startsOpen` | `bool` |  |

### Enum.ItemSlotFilterType

Enumeration · from [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Head` | `0` |  |
| `Neck` | `1` |  |
| `Shoulder` | `2` |  |
| `Cloak` | `3` |  |
| `Chest` | `4` |  |
| `Wrist` | `5` |  |
| `Hand` | `6` |  |
| `Waist` | `7` |  |
| `Legs` | `8` |  |
| `Feet` | `9` |  |
| `MainHand` | `10` |  |
| `OffHand` | `11` |  |
| `Finger` | `12` |  |
| `Trinket` | `13` |  |
| `Other` | `14` |  |
| `NoFilter` | `15` |  |

NumValues 16, MinValue 0, MaxValue 15
