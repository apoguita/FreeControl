# C_ContributionCollector

[API index](README.md)

Namespace · 18 functions on WoW Forever, 18 documented by Blizzard

Blizzard system [ContributionCollector](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContributionCollectorDocumentation.lua)

**Functions:** [`Close`](#c_contributioncollectorclose) · [`Contribute`](#c_contributioncollectorcontribute) · [`GetActive`](#c_contributioncollectorgetactive) · [`GetAtlases`](#c_contributioncollectorgetatlases) · [`GetBuffs`](#c_contributioncollectorgetbuffs) · [`GetContributionAppearance`](#c_contributioncollectorgetcontributionappearance) · [`GetContributionCollectorsForMap`](#c_contributioncollectorgetcontributioncollectorsformap) · [`GetContributionResult`](#c_contributioncollectorgetcontributionresult) · [`GetDescription`](#c_contributioncollectorgetdescription) · [`GetManagedContributionsForCreatureID`](#c_contributioncollectorgetmanagedcontributionsforcreatureid) · [`GetName`](#c_contributioncollectorgetname) · [`GetOrderIndex`](#c_contributioncollectorgetorderindex) · [`GetRequiredContributionCurrency`](#c_contributioncollectorgetrequiredcontributioncurrency) · [`GetRequiredContributionItem`](#c_contributioncollectorgetrequiredcontributionitem) · [`GetRewardQuestID`](#c_contributioncollectorgetrewardquestid) · [`GetState`](#c_contributioncollectorgetstate) · [`HasPendingContribution`](#c_contributioncollectorhaspendingcontribution) · [`IsAwaitingRewardQuestData`](#c_contributioncollectorisawaitingrewardquestdata)

**Events:** [`CONTRIBUTION_CHANGED`](events-1.md#contribution_changed) · [`CONTRIBUTION_COLLECTOR_PENDING`](events-1.md#contribution_collector_pending) · [`CONTRIBUTION_COLLECTOR_UPDATE`](events-1.md#contribution_collector_update) · [`CONTRIBUTION_COLLECTOR_UPDATE_SINGLE`](events-1.md#contribution_collector_update_single)

**Types:** [`ContributionAppearance`](#contributionappearance) · [`ContributionMapInfo`](#contributionmapinfo) · [`Enum.ContributionResult`](#enumcontributionresult)

## Functions

### C_ContributionCollector.Close

```lua
C_ContributionCollector.Close()
```

### C_ContributionCollector.Contribute

```lua
C_ContributionCollector.Contribute(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetActive

```lua
contributionID, ... = C_ContributionCollector.GetActive()
```

| Returns | Type | Notes |
|---|---|---|
| `contributionID` | `number` | repeats (stride index 1) |

Forever (wowless): `outstride=1`

### C_ContributionCollector.GetAtlases

```lua
atlasName = C_ContributionCollector.GetAtlases(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `atlasName` | `table`&lt;`textureAtlas`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetBuffs

```lua
spellID, ... = C_ContributionCollector.GetBuffs(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1`

### C_ContributionCollector.GetContributionAppearance

```lua
appearance? = C_ContributionCollector.GetContributionAppearance(contributionID, contributionState)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |
| `contributionState` | [`ContributionState`](types.md#enumcontributionstate) |  |

| Returns | Type | Notes |
|---|---|---|
| `appearance` | [`ContributionAppearance`](#contributionappearance) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetContributionCollectorsForMap

```lua
contributionCollectors = C_ContributionCollector.GetContributionCollectorsForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `contributionCollectors` | `table`&lt;[`ContributionMapInfo`](#contributionmapinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetContributionResult

```lua
result = C_ContributionCollector.GetContributionResult(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ContributionResult`](#enumcontributionresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetDescription

```lua
description = C_ContributionCollector.GetDescription(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | `cstring` | default `""` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetManagedContributionsForCreatureID

```lua
contributionID, ... = C_ContributionCollector.GetManagedContributionsForCreatureID(creatureID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `contributionID` | `number` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1`

### C_ContributionCollector.GetName

```lua
name = C_ContributionCollector.GetName(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `""` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetOrderIndex

```lua
orderIndex = C_ContributionCollector.GetOrderIndex(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `orderIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetRequiredContributionCurrency

```lua
currencyID, currencyAmount = C_ContributionCollector.GetRequiredContributionCurrency(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currencyID` | `number` | default `0` |
| `currencyAmount` | `number` | default `0` |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetRequiredContributionItem

```lua
itemID, itemCount = C_ContributionCollector.GetRequiredContributionItem(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` | default `0` |
| `itemCount` | `number` | default `0` |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetRewardQuestID

```lua
questID = C_ContributionCollector.GetRewardQuestID(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetState

```lua
contributionState, contributionPercentageComplete, timeOfNextStateChange?, startTime = C_ContributionCollector.GetState(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `contributionState` | [`ContributionState`](types.md#enumcontributionstate) | default `"None"` |
| `contributionPercentageComplete` | `number` |  |
| `timeOfNextStateChange` | `time_t` | nilable |
| `startTime` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.HasPendingContribution

```lua
hasPending = C_ContributionCollector.HasPendingContribution(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasPending` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.IsAwaitingRewardQuestData

```lua
awaitingData = C_ContributionCollector.IsAwaitingRewardQuestData(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `awaitingData` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ContributionAppearance

Structure · from [ContributionCollector](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContributionCollectorDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `stateName` | `cstring` |  |
| `stateColor` | `colorRGB` (`ColorMixin`) |  |
| `tooltipLine` | `cstring` |  |
| `tooltipUseTimeRemaining` | `bool` |  |
| `statusBarAtlas` | `textureAtlas` |  |
| `borderAtlas` | `textureAtlas` |  |
| `bannerAtlas` | `textureAtlas` |  |

### ContributionMapInfo

Structure · from [ContributionCollector](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContributionCollectorDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `atlasName` | `string` |  |
| `collectorCreatureID` | `number` |  |

### Enum.ContributionResult

Enumeration · from [ContributionCollector](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContributionCollectorDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `MustBeNearNpc` | `1` |  |
| `IncorrectState` | `2` |  |
| `InvalidID` | `3` |  |
| `QuestDataMissing` | `4` |  |
| `FailedConditionCheck` | `5` |  |
| `UnableToCompleteTurnIn` | `6` |  |
| `InternalError` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7
