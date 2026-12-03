# C_DelvesUI

[API index](README.md)

Namespace · 40 functions on WoW Forever, 40 documented by Blizzard

Blizzard system [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua)

**Functions:** [`GetActiveDelveTier`](#c_delvesuigetactivedelvetier) · [`GetCompanionInfoForActivePlayer`](#c_delvesuigetcompanioninfoforactiveplayer) · [`GetCreatureDisplayInfoForCompanion`](#c_delvesuigetcreaturedisplayinfoforcompanion) · [`GetCurioLink`](#c_delvesuigetcuriolink) · [`GetCurioNodeForCompanion`](#c_delvesuigetcurionodeforcompanion) · [`GetCurioRarityByTraitCondAccountElementID`](#c_delvesuigetcurioraritybytraitcondaccountelementid) · [`GetCurrentDelvesSeasonNumber`](#c_delvesuigetcurrentdelvesseasonnumber) · [`GetDelveEntranceBackgroundWidgetSetID`](#c_delvesuigetdelveentrancebackgroundwidgetsetid) · [`GetDelveEntranceDescriptionString`](#c_delvesuigetdelveentrancedescriptionstring) · [`GetDelveEntranceHeaderString`](#c_delvesuigetdelveentranceheaderstring) · [`GetDelveEntranceMapID`](#c_delvesuigetdelveentrancemapid) · [`GetDelveEntranceTiers`](#c_delvesuigetdelveentrancetiers) · [`GetDelveEntranceTitleString`](#c_delvesuigetdelveentrancetitlestring) · [`GetDelvesAffixSpellsForSeason`](#c_delvesuigetdelvesaffixspellsforseason) · [`GetDelvesFactionForSeason`](#c_delvesuigetdelvesfactionforseason) · [`GetDelvesMinRequiredLevel`](#c_delvesuigetdelvesminrequiredlevel) · [`GetFactionForCompanion`](#c_delvesuigetfactionforcompanion) · [`GetFlavorNodeForCompanion`](#c_delvesuigetflavornodeforcompanion) · [`GetFlavorNodeNameForCompanion`](#c_delvesuigetflavornodenameforcompanion) · [`GetLockedTextForCompanion`](#c_delvesuigetlockedtextforcompanion) · [`GetModelSceneForCompanion`](#c_delvesuigetmodelsceneforcompanion) · [`GetPlayerCompanionPDEID`](#c_delvesuigetplayercompanionpdeid) · [`GetRoleNodeForCompanion`](#c_delvesuigetrolenodeforcompanion) · [`GetRoleSubtreeForCompanion`](#c_delvesuigetrolesubtreeforcompanion) · [`GetTieredEntranceOptionalAffixTraitTreeID`](#c_delvesuigettieredentranceoptionalaffixtraittreeid) · [`GetTieredEntrancePDEID`](#c_delvesuigettieredentrancepdeid) · [`GetTieredEntranceType`](#c_delvesuigettieredentrancetype) · [`GetTraitTreeForCompanion`](#c_delvesuigettraittreeforcompanion) · [`GetUnseenCuriosBySlotType`](#c_delvesuigetunseencuriosbyslottype) · [`GetWorldTierDifficultyForActivePlayer`](#c_delvesuigetworldtierdifficultyforactiveplayer) · [`HasActiveDelve`](#c_delvesuihasactivedelve) · [`HasActiveLair`](#c_delvesuihasactivelair) · [`HasActiveLFGLair`](#c_delvesuihasactivelfglair) · [`IsDelveEntranceTierEnabled`](#c_delvesuiisdelveentrancetierenabled) · [`IsEligibleForActiveDelveRewards`](#c_delvesuiiseligibleforactivedelverewards) · [`IsInLair`](#c_delvesuiisinlair) · [`IsTraitTreeForCompanion`](#c_delvesuiistraittreeforcompanion) · [`RequestPartyEligibilityForDelveTiers`](#c_delvesuirequestpartyeligibilityfordelvetiers) · [`SaveSeenCuriosBySlotType`](#c_delvesuisaveseencuriosbyslottype) · [`SelectDelveEntranceTier`](#c_delvesuiselectdelveentrancetier)

**Events:** [`ACTIVE_DELVE_DATA_UPDATE`](events-1.md#active_delve_data_update) · [`DELVES_ACCOUNT_DATA_ELEMENT_CHANGED`](events-1.md#delves_account_data_element_changed) · [`DELVE_ASSIST_ACTION`](events-1.md#delve_assist_action) · [`PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED`](events-2.md#party_eligibility_for_delve_tiers_changed) · [`SHOW_DELVES_COMPANION_CONFIGURATION_UI`](events-2.md#show_delves_companion_configuration_ui) · [`WALK_IN_DATA_UPDATE`](events-2.md#walk_in_data_update)

**Types:** [`Enum.CompanionRoleType`](#enumcompanionroletype) · [`Enum.CurioType`](#enumcuriotype) · [`Enum.TieredEntranceRewardType`](#enumtieredentrancerewardtype) · [`TieredEntranceRewardInfo`](#tieredentrancerewardinfo) · [`TieredEntranceTierInfo`](#tieredentrancetierinfo)

## Functions

### C_DelvesUI.GetActiveDelveTier

```lua
tierInfo = C_DelvesUI.GetActiveDelveTier()
```

Returns the entrance tier information for the active Delve (via party data). Assumes only Delves use this type for now.

| Returns | Type | Notes |
|---|---|---|
| `tierInfo` | [`TieredEntranceTierInfo`](#tieredentrancetierinfo) |  |

### C_DelvesUI.GetCompanionInfoForActivePlayer

```lua
playerCompanionInfoID = C_DelvesUI.GetCompanionInfoForActivePlayer()
```

| Returns | Type | Notes |
|---|---|---|
| `playerCompanionInfoID` | `number` |  |

### C_DelvesUI.GetCreatureDisplayInfoForCompanion

```lua
creatureDisplayInfoID = C_DelvesUI.GetCreatureDisplayInfoForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetCurioLink

```lua
curioLink = C_DelvesUI.GetCurioLink(spellID, rarity)
```

Given the spell ID for an owned curio and its rarity, return a spell link style hyperlink for the curio spell, since they aren't items when learned

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |
| `rarity` | [`CurioRarity`](types.md#enumcuriorarity) | `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `curioLink` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_DelvesUI.GetCurioNodeForCompanion

```lua
nodeID = C_DelvesUI.GetCurioNodeForCompanion(curioType, companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `curioType` | [`CurioType`](#enumcuriotype) |  |
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetCurioRarityByTraitCondAccountElementID

```lua
rarity = C_DelvesUI.GetCurioRarityByTraitCondAccountElementID(traitCondAccountElementID)
```

| Argument | Type | Notes |
|---|---|---|
| `traitCondAccountElementID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rarity` | [`CurioRarity`](types.md#enumcuriorarity) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetCurrentDelvesSeasonNumber

```lua
seasonNumber = C_DelvesUI.GetCurrentDelvesSeasonNumber()
```

| Returns | Type | Notes |
|---|---|---|
| `seasonNumber` | `number` |  |

### C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID

```lua
backgroundWidgetSetID = C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID()
```

| Returns | Type | Notes |
|---|---|---|
| `backgroundWidgetSetID` | `number` |  |

### C_DelvesUI.GetDelveEntranceDescriptionString

```lua
description? = C_DelvesUI.GetDelveEntranceDescriptionString()
```

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` | nilable |

### C_DelvesUI.GetDelveEntranceHeaderString

```lua
header? = C_DelvesUI.GetDelveEntranceHeaderString()
```

| Returns | Type | Notes |
|---|---|---|
| `header` | `string` | nilable |

### C_DelvesUI.GetDelveEntranceMapID

```lua
mapID = C_DelvesUI.GetDelveEntranceMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

### C_DelvesUI.GetDelveEntranceTiers

```lua
levelInfo = C_DelvesUI.GetDelveEntranceTiers()
```

| Returns | Type | Notes |
|---|---|---|
| `levelInfo` | `table`&lt;[`TieredEntranceTierInfo`](#tieredentrancetierinfo)&gt; |  |

### C_DelvesUI.GetDelveEntranceTitleString

```lua
title? = C_DelvesUI.GetDelveEntranceTitleString()
```

| Returns | Type | Notes |
|---|---|---|
| `title` | `cstring` | nilable |

### C_DelvesUI.GetDelvesAffixSpellsForSeason

```lua
affixSpellIDs = C_DelvesUI.GetDelvesAffixSpellsForSeason()
```

| Returns | Type | Notes |
|---|---|---|
| `affixSpellIDs` | `table`&lt;`number`&gt; |  |

### C_DelvesUI.GetDelvesFactionForSeason

```lua
factionID = C_DelvesUI.GetDelvesFactionForSeason()
```

| Returns | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

### C_DelvesUI.GetDelvesMinRequiredLevel

```lua
minRequiredLevel? = C_DelvesUI.GetDelvesMinRequiredLevel()
```

Players must be at or above the min level + offset to enter Delves. This function returns that min level.

| Returns | Type | Notes |
|---|---|---|
| `minRequiredLevel` | `number` | nilable |

### C_DelvesUI.GetFactionForCompanion

```lua
factionID = C_DelvesUI.GetFactionForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetFlavorNodeForCompanion

```lua
nodeID = C_DelvesUI.GetFlavorNodeForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetFlavorNodeNameForCompanion

```lua
name = C_DelvesUI.GetFlavorNodeNameForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetLockedTextForCompanion

```lua
text = C_DelvesUI.GetLockedTextForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetModelSceneForCompanion

```lua
modelSceneID = C_DelvesUI.GetModelSceneForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `modelSceneID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetPlayerCompanionPDEID

```lua
pdeID = C_DelvesUI.GetPlayerCompanionPDEID(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `pdeID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetRoleNodeForCompanion

```lua
nodeID = C_DelvesUI.GetRoleNodeForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetRoleSubtreeForCompanion

```lua
subTreeID = C_DelvesUI.GetRoleSubtreeForCompanion(roleType, companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `roleType` | [`CompanionRoleType`](#enumcompanionroletype) |  |
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `subTreeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetTieredEntranceOptionalAffixTraitTreeID

```lua
treeID? = C_DelvesUI.GetTieredEntranceOptionalAffixTraitTreeID()
```

| Returns | Type | Notes |
|---|---|---|
| `treeID` | `number` | nilable |

### C_DelvesUI.GetTieredEntrancePDEID

```lua
pdeID = C_DelvesUI.GetTieredEntrancePDEID()
```

| Returns | Type | Notes |
|---|---|---|
| `pdeID` | `number` |  |

### C_DelvesUI.GetTieredEntranceType

```lua
entranceType = C_DelvesUI.GetTieredEntranceType()
```

| Returns | Type | Notes |
|---|---|---|
| `entranceType` | [`TieredEntranceType`](types-2.md#enumtieredentrancetype) |  |

### C_DelvesUI.GetTraitTreeForCompanion

```lua
treeID = C_DelvesUI.GetTraitTreeForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetUnseenCuriosBySlotType

```lua
unseenCurioNodeIDs = C_DelvesUI.GetUnseenCuriosBySlotType(slotType, ownedCurioNodeIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `slotType` | [`CompanionConfigSlotTypes`](types.md#enumcompanionconfigslottypes) |  |
| `ownedCurioNodeIDs` | `table`&lt;`number`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `unseenCurioNodeIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetWorldTierDifficultyForActivePlayer

```lua
difficulty = C_DelvesUI.GetWorldTierDifficultyForActivePlayer()
```

| Returns | Type | Notes |
|---|---|---|
| `difficulty` | [`WorldTierDifficulty`](types-2.md#enumworldtierdifficulty) |  |

### C_DelvesUI.HasActiveDelve

```lua
result = C_DelvesUI.HasActiveDelve()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.HasActiveLair

```lua
result = C_DelvesUI.HasActiveLair()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.HasActiveLFGLair

```lua
result = C_DelvesUI.HasActiveLFGLair()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.IsDelveEntranceTierEnabled

```lua
isEnabled, failureReason? = C_DelvesUI.IsDelveEntranceTierEnabled(tier)
```

| Argument | Type | Notes |
|---|---|---|
| `tier` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |
| `failureReason` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.IsEligibleForActiveDelveRewards

```lua
result = C_DelvesUI.IsEligibleForActiveDelveRewards(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.IsInLair

```lua
result = C_DelvesUI.IsInLair()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.IsTraitTreeForCompanion

```lua
isForCompanion = C_DelvesUI.IsTraitTreeForCompanion(traitTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `traitTreeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isForCompanion` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.RequestPartyEligibilityForDelveTiers

```lua
C_DelvesUI.RequestPartyEligibilityForDelveTiers(mapID)
```

Queries private party members to see what level they have unlocked for the Delve. Ineligible members are added to the tooltip of dropdown entries.

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.SaveSeenCuriosBySlotType

```lua
C_DelvesUI.SaveSeenCuriosBySlotType(slotType, ownedCurioNodeIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `slotType` | [`CompanionConfigSlotTypes`](types.md#enumcompanionconfigslottypes) |  |
| `ownedCurioNodeIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.SelectDelveEntranceTier

```lua
C_DelvesUI.SelectDelveEntranceTier(tier)
```

| Argument | Type | Notes |
|---|---|---|
| `tier` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.CompanionRoleType

Enumeration · from [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Dps` | `0` |  |
| `Heal` | `1` |  |
| `Tank` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CurioType

Enumeration · from [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Combat` | `0` |  |
| `Utility` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.TieredEntranceRewardType

Enumeration · from [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Item` | `0` |  |
| `Currency` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### TieredEntranceRewardInfo

Structure · from [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `quantity` | `number` |  |
| `rewardType` | [`TieredEntranceRewardType`](#enumtieredentrancerewardtype) |  |
| `context` | `ItemCreationContext` |  |

### TieredEntranceTierInfo

Structure · from [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `tier` | `number` |  |
| `suggestedILvl` | `number` |  |
| `overrideTooltipSpellID` | `number` |  |
| `unlocked` | `bool` |  |
| `tierDescription` | `string` |  |
| `rewards` | `table`&lt;[`TieredEntranceRewardInfo`](#tieredentrancerewardinfo)&gt; |  |
| `modifierUIWidgetSetID` | `number` |  |
| `lockedReason` | `string` | nilable |
| `queueAsLFG` | `bool` |  |
| `difficultyID` | `number` |  |
