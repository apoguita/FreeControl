# C_LootHistory

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua)

**Functions:** [`GetAllEncounterInfos`](#c_loothistorygetallencounterinfos) · [`GetInfoForEncounter`](#c_loothistorygetinfoforencounter) · [`GetLootHistoryTime`](#c_loothistorygetloothistorytime) · [`GetSortedDropsForEncounter`](#c_loothistorygetsorteddropsforencounter) · [`GetSortedInfoForDrop`](#c_loothistorygetsortedinfofordrop)

**Events:** [`LOOT_HISTORY_CLEAR_HISTORY`](events-2.md#loot_history_clear_history) · [`LOOT_HISTORY_GO_TO_ENCOUNTER`](events-2.md#loot_history_go_to_encounter) · [`LOOT_HISTORY_ONE_HUNDRED_ROLL`](events-2.md#loot_history_one_hundred_roll) · [`LOOT_HISTORY_UPDATE_DROP`](events-2.md#loot_history_update_drop) · [`LOOT_HISTORY_UPDATE_ENCOUNTER`](events-2.md#loot_history_update_encounter)

**Types:** [`EncounterLootDropInfo`](#encounterlootdropinfo) · [`EncounterLootDropRollInfo`](#encounterlootdroprollinfo) · [`EncounterLootDrops`](#encounterlootdrops) · [`EncounterLootInfo`](#encounterlootinfo) · [`Enum.EncounterLootDropRollState`](#enumencounterlootdroprollstate)

## Functions

### C_LootHistory.GetAllEncounterInfos

```lua
infos = C_LootHistory.GetAllEncounterInfos()
```

| Returns | Type | Notes |
|---|---|---|
| `infos` | `table`&lt;[`EncounterLootInfo`](#encounterlootinfo)&gt; |  |

### C_LootHistory.GetInfoForEncounter

```lua
info? = C_LootHistory.GetInfoForEncounter(encounterID)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`EncounterLootInfo`](#encounterlootinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LootHistory.GetLootHistoryTime

```lua
time = C_LootHistory.GetLootHistoryTime()
```

| Returns | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### C_LootHistory.GetSortedDropsForEncounter

```lua
drops? = C_LootHistory.GetSortedDropsForEncounter(encounterID)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `drops` | `table`&lt;[`EncounterLootDropInfo`](#encounterlootdropinfo)&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LootHistory.GetSortedInfoForDrop

```lua
info? = C_LootHistory.GetSortedInfoForDrop(encounterID, lootListKey)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListKey` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`EncounterLootDropInfo`](#encounterlootdropinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### EncounterLootDropInfo

Structure · from [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `lootListKey` | `number` |  |
| `itemHyperlink` | `string` |  |
| `playerRollState` | [`EncounterLootDropRollState`](#enumencounterlootdroprollstate) |  |
| `currentLeader` | [`EncounterLootDropRollInfo`](#encounterlootdroprollinfo) | nilable |
| `isTied` | `bool` | default `false` |
| `winner` | [`EncounterLootDropRollInfo`](#encounterlootdroprollinfo) | nilable |
| `allPassed` | `bool` | default `false` |
| `rollInfos` | `table`&lt;[`EncounterLootDropRollInfo`](#encounterlootdroprollinfo)&gt; |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

### EncounterLootDropRollInfo

Structure · from [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `playerGUID` | `WOWGUID` |  |
| `playerClass` | `string` |  |
| `isSelf` | `bool` |  |
| `state` | [`EncounterLootDropRollState`](#enumencounterlootdroprollstate) |  |
| `isWinner` | `bool` | default `false` |
| `roll` | `number` | nilable |

### EncounterLootDrops

Structure · from [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `drops` | `table`&lt;[`EncounterLootDropInfo`](#encounterlootdropinfo)&gt; |  |

### EncounterLootInfo

Structure · from [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `encounterName` | `string` |  |
| `encounterID` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

### Enum.EncounterLootDropRollState

Enumeration · from [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NeedMainSpec` | `0` |  |
| `NeedOffSpec` | `1` |  |
| `Transmog` | `2` |  |
| `Greed` | `3` |  |
| `NoRoll` | `4` |  |
| `Pass` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5
