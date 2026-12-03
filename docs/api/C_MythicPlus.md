# C_MythicPlus

[API index](README.md)

Namespace · 21 functions on WoW Forever, 21 documented by Blizzard

Blizzard system [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua)

**Functions:** [`GetCurrentAffixes`](#c_mythicplusgetcurrentaffixes) · [`GetCurrentSeason`](#c_mythicplusgetcurrentseason) · [`GetCurrentSeasonValues`](#c_mythicplusgetcurrentseasonvalues) · [`GetCurrentUIDisplaySeason`](#c_mythicplusgetcurrentuidisplayseason) · [`GetEndOfRunGearSequenceLevel`](#c_mythicplusgetendofrungearsequencelevel) · [`GetLastWeeklyBestInformation`](#c_mythicplusgetlastweeklybestinformation) · [`GetOwnedKeystoneChallengeMapID`](#c_mythicplusgetownedkeystonechallengemapid) · [`GetOwnedKeystoneLevel`](#c_mythicplusgetownedkeystonelevel) · [`GetOwnedKeystoneMapID`](#c_mythicplusgetownedkeystonemapid) · [`GetRewardLevelForDifficultyLevel`](#c_mythicplusgetrewardlevelfordifficultylevel) · [`GetRewardLevelFromKeystoneLevel`](#c_mythicplusgetrewardlevelfromkeystonelevel) · [`GetRunHistory`](#c_mythicplusgetrunhistory) · [`GetSeasonBestAffixScoreInfoForMap`](#c_mythicplusgetseasonbestaffixscoreinfoformap) · [`GetSeasonBestForMap`](#c_mythicplusgetseasonbestformap) · [`GetSeasonBestMythicRatingFromThisExpansion`](#c_mythicplusgetseasonbestmythicratingfromthisexpansion) · [`GetWeeklyBestForMap`](#c_mythicplusgetweeklybestformap) · [`GetWeeklyChestRewardLevel`](#c_mythicplusgetweeklychestrewardlevel) · [`IsMythicPlusActive`](#c_mythicplusismythicplusactive) · [`RequestCurrentAffixes`](#c_mythicplusrequestcurrentaffixes) · [`RequestMapInfo`](#c_mythicplusrequestmapinfo) · [`RequestRewards`](#c_mythicplusrequestrewards)

**Events:** [`MYTHIC_PLUS_CURRENT_AFFIX_UPDATE`](events-2.md#mythic_plus_current_affix_update) · [`MYTHIC_PLUS_NEW_WEEKLY_RECORD`](events-2.md#mythic_plus_new_weekly_record)

**Types:** [`MapSeasonBestInfo`](#mapseasonbestinfo) · [`MythicPlusDate`](#mythicplusdate) · [`MythicPlusKeystoneAffix`](#mythicpluskeystoneaffix) · [`MythicPlusMember`](#mythicplusmember) · [`MythicPlusRunInfo`](#mythicplusruninfo) · [`SeasonTimeInfo`](#seasontimeinfo)

## Functions

### C_MythicPlus.GetCurrentAffixes

```lua
affixIDs = C_MythicPlus.GetCurrentAffixes()
```

| Returns | Type | Notes |
|---|---|---|
| `affixIDs` | `table`&lt;[`MythicPlusKeystoneAffix`](#mythicpluskeystoneaffix)&gt; |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetCurrentSeason

```lua
seasonID = C_MythicPlus.GetCurrentSeason()
```

| Returns | Type | Notes |
|---|---|---|
| `seasonID` | `number` |  |

### C_MythicPlus.GetCurrentSeasonValues

```lua
displaySeasonID, milestoneSeasonID, rewardSeasonID = C_MythicPlus.GetCurrentSeasonValues()
```

| Returns | Type | Notes |
|---|---|---|
| `displaySeasonID` | `number` |  |
| `milestoneSeasonID` | `number` |  |
| `rewardSeasonID` | `number` |  |

### C_MythicPlus.GetCurrentUIDisplaySeason

```lua
seasonID? = C_MythicPlus.GetCurrentUIDisplaySeason()
```

| Returns | Type | Notes |
|---|---|---|
| `seasonID` | `number` | nilable |

### C_MythicPlus.GetEndOfRunGearSequenceLevel

```lua
sequenceLevel? = C_MythicPlus.GetEndOfRunGearSequenceLevel(keystoneLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `keystoneLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sequenceLevel` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetLastWeeklyBestInformation

```lua
challengeMapId, level = C_MythicPlus.GetLastWeeklyBestInformation()
```

| Returns | Type | Notes |
|---|---|---|
| `challengeMapId` | `number` |  |
| `level` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetOwnedKeystoneChallengeMapID

```lua
challengeMapID = C_MythicPlus.GetOwnedKeystoneChallengeMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `challengeMapID` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetOwnedKeystoneLevel

```lua
keyStoneLevel = C_MythicPlus.GetOwnedKeystoneLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `keyStoneLevel` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetOwnedKeystoneMapID

```lua
mapID = C_MythicPlus.GetOwnedKeystoneMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetRewardLevelForDifficultyLevel

```lua
weeklyRewardLevel, endOfRunRewardLevel = C_MythicPlus.GetRewardLevelForDifficultyLevel(difficultyLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `weeklyRewardLevel` | `number` |  |
| `endOfRunRewardLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetRewardLevelFromKeystoneLevel

```lua
rewardLevel? = C_MythicPlus.GetRewardLevelFromKeystoneLevel(keystoneLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `keystoneLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rewardLevel` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetRunHistory

```lua
runs = C_MythicPlus.GetRunHistory(includePreviousWeeks, includeIncompleteRuns, currentSeasonOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `includePreviousWeeks` | `bool` | default `false` |
| `includeIncompleteRuns` | `bool` | default `false` |
| `currentSeasonOnly` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `runs` | `table`&lt;[`MythicPlusRunInfo`](#mythicplusruninfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetSeasonBestAffixScoreInfoForMap

```lua
affixScores, bestOverAllScore = C_MythicPlus.GetSeasonBestAffixScoreInfoForMap(mapChallengeModeID)
```

Gets the active players best runs by the seasonal tracked affixes as well as their overall score for the current season.

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `affixScores` | `table`&lt;[`MythicPlusAffixScoreInfo`](types-2.md#mythicplusaffixscoreinfo)&gt; |  |
| `bestOverAllScore` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetSeasonBestForMap

```lua
intimeInfo?, overtimeInfo? = C_MythicPlus.GetSeasonBestForMap(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `intimeInfo` | [`MapSeasonBestInfo`](#mapseasonbestinfo) | nilable |
| `overtimeInfo` | [`MapSeasonBestInfo`](#mapseasonbestinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetSeasonBestMythicRatingFromThisExpansion

```lua
bestSeasonScore, bestSeason = C_MythicPlus.GetSeasonBestMythicRatingFromThisExpansion()
```

| Returns | Type | Notes |
|---|---|---|
| `bestSeasonScore` | `number` |  |
| `bestSeason` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetWeeklyBestForMap

```lua
durationSec, level, completionDate, affixIDs, members, dungeonScore = C_MythicPlus.GetWeeklyBestForMap(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |
| `level` | `number` |  |
| `completionDate` | [`CalendarTime`](types.md#calendartime) |  |
| `affixIDs` | `table`&lt;`number`&gt; |  |
| `members` | `table`&lt;[`MythicPlusMember`](#mythicplusmember)&gt; |  |
| `dungeonScore` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetWeeklyChestRewardLevel

```lua
currentWeekBestLevel, weeklyRewardLevel, nextDifficultyWeeklyRewardLevel, nextBestLevel = C_MythicPlus.GetWeeklyChestRewardLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `currentWeekBestLevel` | `number` |  |
| `weeklyRewardLevel` | `number` |  |
| `nextDifficultyWeeklyRewardLevel` | `number` |  |
| `nextBestLevel` | `number` |  |

### C_MythicPlus.IsMythicPlusActive

```lua
isMythicPlusActive = C_MythicPlus.IsMythicPlusActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isMythicPlusActive` | `bool` |  |

### C_MythicPlus.RequestCurrentAffixes

```lua
C_MythicPlus.RequestCurrentAffixes()
```

### C_MythicPlus.RequestMapInfo

```lua
C_MythicPlus.RequestMapInfo()
```

### C_MythicPlus.RequestRewards

```lua
C_MythicPlus.RequestRewards()
```

## Types

### MapSeasonBestInfo

Structure · from [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |
| `level` | `number` |  |
| `completionDate` | [`CalendarTime`](types.md#calendartime) |  |
| `affixIDs` | `table`&lt;`number`&gt; |  |
| `members` | `table`&lt;[`MythicPlusMember`](#mythicplusmember)&gt; |  |
| `dungeonScore` | `number` |  |

### MythicPlusDate

Structure · from [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `year` | `number` |  |
| `month` | `number` |  |
| `day` | `number` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |
| `weekday` | `luaIndex` |  |

### MythicPlusKeystoneAffix

Structure · from [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `seasonID` | `number` |  |

### MythicPlusMember

Structure · from [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `specID` | `number` |  |
| `classID` | `number` |  |

### MythicPlusRunInfo

Structure · from [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `level` | `number` |  |
| `thisWeek` | `bool` |  |
| `completed` | `bool` |  |
| `runScore` | `number` |  |
| `durationSec` | `number` |  |
| `completionDate` | [`CalendarTime`](types.md#calendartime) |  |
| `season` | `number` |  |

### SeasonTimeInfo

Structure · from [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `bestTime` | `number` |  |
| `lastTime` | `number` |  |
| `medal` | `number` |  |
