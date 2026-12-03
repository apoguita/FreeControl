# C_WeeklyRewards

[API index](README.md)

Namespace · 21 functions on WoW Forever, 21 documented by Blizzard

Blizzard system [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua)

**Functions:** [`AreRewardsForCurrentRewardPeriod`](#c_weeklyrewardsarerewardsforcurrentrewardperiod) · [`CanClaimRewards`](#c_weeklyrewardscanclaimrewards) · [`ClaimReward`](#c_weeklyrewardsclaimreward) · [`CloseInteraction`](#c_weeklyrewardscloseinteraction) · [`GetActivities`](#c_weeklyrewardsgetactivities) · [`GetActivityEncounterInfo`](#c_weeklyrewardsgetactivityencounterinfo) · [`GetConquestWeeklyProgress`](#c_weeklyrewardsgetconquestweeklyprogress) · [`GetDifficultyIDForActivityTier`](#c_weeklyrewardsgetdifficultyidforactivitytier) · [`GetExampleRewardItemHyperlinks`](#c_weeklyrewardsgetexamplerewarditemhyperlinks) · [`GetItemHyperlink`](#c_weeklyrewardsgetitemhyperlink) · [`GetNextActivitiesIncrease`](#c_weeklyrewardsgetnextactivitiesincrease) · [`GetNextMythicPlusIncrease`](#c_weeklyrewardsgetnextmythicplusincrease) · [`GetNumCompletedDungeonRuns`](#c_weeklyrewardsgetnumcompleteddungeonruns) · [`GetSortedProgressForActivity`](#c_weeklyrewardsgetsortedprogressforactivity) · [`HasAvailableRewards`](#c_weeklyrewardshasavailablerewards) · [`HasGeneratedRewards`](#c_weeklyrewardshasgeneratedrewards) · [`HasInteraction`](#c_weeklyrewardshasinteraction) · [`IsWeeklyChestRetired`](#c_weeklyrewardsisweeklychestretired) · [`OnUIInteract`](#c_weeklyrewardsonuiinteract) · [`ShouldShowFinalRetirementMessage`](#c_weeklyrewardsshouldshowfinalretirementmessage) · [`ShouldShowRetirementMessage`](#c_weeklyrewardsshouldshowretirementmessage)

**Events:** [`WEEKLY_REWARDS_ITEM_CHANGED`](events-2.md#weekly_rewards_item_changed) · [`WEEKLY_REWARDS_UPDATE`](events-2.md#weekly_rewards_update)

**Types:** [`ConquestWeeklyProgress`](#conquestweeklyprogress) · [`Enum.ConquestProgressBarDisplayType`](#enumconquestprogressbardisplaytype) · [`WeeklyRewardActivityEncounterInfo`](#weeklyrewardactivityencounterinfo) · [`WeeklyRewardActivityInfo`](#weeklyrewardactivityinfo) · [`WeeklyRewardActivityRewardInfo`](#weeklyrewardactivityrewardinfo) · [`WeeklyRewardActivityTierProgress`](#weeklyrewardactivitytierprogress)

## Functions

### C_WeeklyRewards.AreRewardsForCurrentRewardPeriod

```lua
isCurrentPeriod = C_WeeklyRewards.AreRewardsForCurrentRewardPeriod()
```

| Returns | Type | Notes |
|---|---|---|
| `isCurrentPeriod` | `bool` |  |

### C_WeeklyRewards.CanClaimRewards

```lua
canClaimRewards = C_WeeklyRewards.CanClaimRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `canClaimRewards` | `bool` |  |

### C_WeeklyRewards.ClaimReward

```lua
C_WeeklyRewards.ClaimReward(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.CloseInteraction

```lua
C_WeeklyRewards.CloseInteraction()
```

### C_WeeklyRewards.GetActivities

```lua
activities = C_WeeklyRewards.GetActivities(type?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `WeeklyRewardChestThresholdType` | optional |

| Returns | Type | Notes |
|---|---|---|
| `activities` | `table`&lt;[`WeeklyRewardActivityInfo`](#weeklyrewardactivityinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetActivityEncounterInfo

```lua
info = C_WeeklyRewards.GetActivityEncounterInfo(type, index)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `WeeklyRewardChestThresholdType` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`WeeklyRewardActivityEncounterInfo`](#weeklyrewardactivityencounterinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetConquestWeeklyProgress

```lua
weeklyProgress = C_WeeklyRewards.GetConquestWeeklyProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `weeklyProgress` | [`ConquestWeeklyProgress`](#conquestweeklyprogress) |  |

### C_WeeklyRewards.GetDifficultyIDForActivityTier

```lua
difficultyID = C_WeeklyRewards.GetDifficultyIDForActivityTier(activityTierID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityTierID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetExampleRewardItemHyperlinks

```lua
hyperlink, upgradeHyperlink = C_WeeklyRewards.GetExampleRewardItemHyperlinks(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hyperlink` | `string` |  |
| `upgradeHyperlink` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetItemHyperlink

```lua
hyperlink = C_WeeklyRewards.GetItemHyperlink(itemDBID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemDBID` | `WeeklyRewardItemDBID` |  |

| Returns | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetNextActivitiesIncrease

```lua
hasSeasonData, nextActivityTierID?, nextLevel?, itemLevel? = C_WeeklyRewards.GetNextActivitiesIncrease(activityTierID, level)
```

| Argument | Type | Notes |
|---|---|---|
| `activityTierID` | `number` |  |
| `level` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSeasonData` | `bool` |  |
| `nextActivityTierID` | `number` | nilable |
| `nextLevel` | `number` | nilable |
| `itemLevel` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetNextMythicPlusIncrease

```lua
hasSeasonData, nextMythicPlusLevel?, itemLevel? = C_WeeklyRewards.GetNextMythicPlusIncrease(mythicPlusLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `mythicPlusLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSeasonData` | `bool` |  |
| `nextMythicPlusLevel` | `number` | nilable |
| `itemLevel` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetNumCompletedDungeonRuns

```lua
numHeroic, numMythic, numMythicPlus = C_WeeklyRewards.GetNumCompletedDungeonRuns()
```

| Returns | Type | Notes |
|---|---|---|
| `numHeroic` | `number` |  |
| `numMythic` | `number` |  |
| `numMythicPlus` | `number` |  |

### C_WeeklyRewards.GetSortedProgressForActivity

```lua
progress = C_WeeklyRewards.GetSortedProgressForActivity(type, combineSharedDifficulty)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `WeeklyRewardChestThresholdType` |  |
| `combineSharedDifficulty` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `progress` | `table`&lt;[`WeeklyRewardActivityTierProgress`](#weeklyrewardactivitytierprogress)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.HasAvailableRewards

```lua
hasAvailableRewards = C_WeeklyRewards.HasAvailableRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAvailableRewards` | `bool` |  |

### C_WeeklyRewards.HasGeneratedRewards

```lua
hasGeneratedRewards = C_WeeklyRewards.HasGeneratedRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `hasGeneratedRewards` | `bool` |  |

### C_WeeklyRewards.HasInteraction

```lua
isInteracting = C_WeeklyRewards.HasInteraction()
```

| Returns | Type | Notes |
|---|---|---|
| `isInteracting` | `bool` |  |

### C_WeeklyRewards.IsWeeklyChestRetired

```lua
isRetired = C_WeeklyRewards.IsWeeklyChestRetired()
```

| Returns | Type | Notes |
|---|---|---|
| `isRetired` | `bool` |  |

### C_WeeklyRewards.OnUIInteract

```lua
C_WeeklyRewards.OnUIInteract()
```

### C_WeeklyRewards.ShouldShowFinalRetirementMessage

```lua
showRetirementMessage = C_WeeklyRewards.ShouldShowFinalRetirementMessage()
```

| Returns | Type | Notes |
|---|---|---|
| `showRetirementMessage` | `bool` |  |

### C_WeeklyRewards.ShouldShowRetirementMessage

```lua
showRetirementMessage = C_WeeklyRewards.ShouldShowRetirementMessage()
```

| Returns | Type | Notes |
|---|---|---|
| `showRetirementMessage` | `bool` |  |

## Types

### ConquestWeeklyProgress

Structure · from [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `progress` | `number` |  |
| `maxProgress` | `number` |  |
| `displayType` | [`ConquestProgressBarDisplayType`](#enumconquestprogressbardisplaytype) |  |
| `unlocksCompleted` | `number` |  |
| `maxUnlocks` | `number` |  |
| `sampleItemHyperlink` | `string` |  |

### Enum.ConquestProgressBarDisplayType

Enumeration · from [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FirstChest` | `0` |  |
| `AdditionalChest` | `1` |  |
| `Seasonal` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### WeeklyRewardActivityEncounterInfo

Structure · from [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `bestDifficulty` | `number` |  |
| `uiOrder` | `number` |  |
| `instanceID` | `number` |  |

### WeeklyRewardActivityInfo

Structure · from [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | `WeeklyRewardChestThresholdType` |  |
| `index` | `luaIndex` |  |
| `threshold` | `number` |  |
| `progress` | `number` |  |
| `id` | `number` |  |
| `activityTierID` | `number` |  |
| `level` | `number` |  |
| `claimID` | `number` | nilable |
| `raidString` | `cstring` | nilable |
| `rewards` | `table`&lt;[`WeeklyRewardActivityRewardInfo`](#weeklyrewardactivityrewardinfo)&gt; |  |

### WeeklyRewardActivityRewardInfo

Structure · from [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | `CachedRewardType` |  |
| `id` | `number` |  |
| `quantity` | `number` |  |
| `itemDBID` | `WeeklyRewardItemDBID` | nilable |

### WeeklyRewardActivityTierProgress

Structure · from [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `activityTierID` | `number` |  |
| `difficulty` | `number` |  |
| `numPoints` | `number` |  |
