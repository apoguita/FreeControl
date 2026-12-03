# C_ChallengeMode

[API index](README.md)

Namespace · 29 functions on WoW Forever, 29 documented by Blizzard

Blizzard system [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua)

**Functions:** [`CanUseKeystoneInCurrentMap`](#c_challengemodecanusekeystoneincurrentmap) · [`ClearKeystone`](#c_challengemodeclearkeystone) · [`CloseKeystoneFrame`](#c_challengemodeclosekeystoneframe) · [`GetActiveChallengeMapID`](#c_challengemodegetactivechallengemapid) · [`GetActiveKeystoneInfo`](#c_challengemodegetactivekeystoneinfo) · [`GetAffixInfo`](#c_challengemodegetaffixinfo) · [`GetChallengeCompletionInfo`](#c_challengemodegetchallengecompletioninfo) · [`GetDeathCount`](#c_challengemodegetdeathcount) · [`GetDungeonScoreRarityColor`](#c_challengemodegetdungeonscoreraritycolor) · [`GetGuildLeaders`](#c_challengemodegetguildleaders) · [`GetKeystoneLevelRarityColor`](#c_challengemodegetkeystonelevelraritycolor) · [`GetLeaverPenaltyWarningTimeLeft`](#c_challengemodegetleaverpenaltywarningtimeleft) · [`GetMapScoreInfo`](#c_challengemodegetmapscoreinfo) · [`GetMapTable`](#c_challengemodegetmaptable) · [`GetMapUIInfo`](#c_challengemodegetmapuiinfo) · [`GetOverallDungeonScore`](#c_challengemodegetoveralldungeonscore) · [`GetPowerLevelDamageHealthMod`](#c_challengemodegetpowerleveldamagehealthmod) · [`GetSlottedKeystoneInfo`](#c_challengemodegetslottedkeystoneinfo) · [`GetSpecificDungeonOverallScoreRarityColor`](#c_challengemodegetspecificdungeonoverallscoreraritycolor) · [`GetSpecificDungeonScoreRarityColor`](#c_challengemodegetspecificdungeonscoreraritycolor) · [`GetStartTime`](#c_challengemodegetstarttime) · [`HasSlottedKeystone`](#c_challengemodehasslottedkeystone) · [`IsChallengeModeActive`](#c_challengemodeischallengemodeactive) · [`IsChallengeModeResettable`](#c_challengemodeischallengemoderesettable) · [`RemoveKeystone`](#c_challengemoderemovekeystone) · [`RequestLeaders`](#c_challengemoderequestleaders) · [`Reset`](#c_challengemodereset) · [`SlotKeystone`](#c_challengemodeslotkeystone) · [`StartChallengeMode`](#c_challengemodestartchallengemode)

**Events:** [`CHALLENGE_MODE_COMPLETED`](events-1.md#challenge_mode_completed) · [`CHALLENGE_MODE_COMPLETED_REWARDS`](events-1.md#challenge_mode_completed_rewards) · [`CHALLENGE_MODE_DEATH_COUNT_UPDATED`](events-1.md#challenge_mode_death_count_updated) · [`CHALLENGE_MODE_KEYSTONE_RECEPTABLE_OPEN`](events-1.md#challenge_mode_keystone_receptable_open) · [`CHALLENGE_MODE_KEYSTONE_SLOTTED`](events-1.md#challenge_mode_keystone_slotted) · [`CHALLENGE_MODE_LEADERBOARD_RESULT`](events-1.md#challenge_mode_leaderboard_result) · [`CHALLENGE_MODE_LEADERS_UPDATE`](events-1.md#challenge_mode_leaders_update) · [`CHALLENGE_MODE_LEAVER_TIMER_ENDED`](events-1.md#challenge_mode_leaver_timer_ended) · [`CHALLENGE_MODE_LEAVER_TIMER_STARTED`](events-1.md#challenge_mode_leaver_timer_started) · [`CHALLENGE_MODE_MAPS_UPDATE`](events-1.md#challenge_mode_maps_update) · [`CHALLENGE_MODE_MEMBER_INFO_UPDATED`](events-1.md#challenge_mode_member_info_updated) · [`CHALLENGE_MODE_NEW_RECORD`](events-1.md#challenge_mode_new_record) · [`CHALLENGE_MODE_RESET`](events-1.md#challenge_mode_reset) · [`CHALLENGE_MODE_START`](events-1.md#challenge_mode_start)

**Types:** [`ChallengeCompletionInfo`](#challengecompletioninfo) · [`ChallengeModeBestTime`](#challengemodebesttime) · [`ChallengeModeBestTimeMember`](#challengemodebesttimemember) · [`ChallengeModeCompletionMemberInfo`](#challengemodecompletionmemberinfo) · [`ChallengeModeGuildAttemptMember`](#challengemodeguildattemptmember) · [`ChallengeModeGuildTopAttempt`](#challengemodeguildtopattempt) · [`ChallengeModeReward`](#challengemodereward)

## Functions

### C_ChallengeMode.CanUseKeystoneInCurrentMap

```lua
canUse = C_ChallengeMode.CanUseKeystoneInCurrentMap(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.ClearKeystone

```lua
C_ChallengeMode.ClearKeystone()
```

### C_ChallengeMode.CloseKeystoneFrame

```lua
C_ChallengeMode.CloseKeystoneFrame()
```

### C_ChallengeMode.GetActiveChallengeMapID

```lua
mapChallengeModeID? = C_ChallengeMode.GetActiveChallengeMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` | nilable |

### C_ChallengeMode.GetActiveKeystoneInfo

```lua
activeKeystoneLevel, activeAffixIDs, wasActiveKeystoneCharged = C_ChallengeMode.GetActiveKeystoneInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `activeKeystoneLevel` | `number` |  |
| `activeAffixIDs` | `table`&lt;`number`&gt; |  |
| `wasActiveKeystoneCharged` | `bool` |  |

### C_ChallengeMode.GetAffixInfo

```lua
name, description, filedataid = C_ChallengeMode.GetAffixInfo(affixID)
```

| Argument | Type | Notes |
|---|---|---|
| `affixID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `filedataid` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetChallengeCompletionInfo

```lua
info = C_ChallengeMode.GetChallengeCompletionInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ChallengeCompletionInfo`](#challengecompletioninfo) |  |

### C_ChallengeMode.GetDeathCount

```lua
numDeaths, timeLost = C_ChallengeMode.GetDeathCount()
```

| Returns | Type | Notes |
|---|---|---|
| `numDeaths` | `number` |  |
| `timeLost` | `number` |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetDungeonScoreRarityColor

```lua
scoreColor = C_ChallengeMode.GetDungeonScoreRarityColor(dungeonScore)
```

Returns a color value from the passed in overall season M+ rating.

| Argument | Type | Notes |
|---|---|---|
| `dungeonScore` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `scoreColor` | `colorRGB` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetGuildLeaders

```lua
topAttempt = C_ChallengeMode.GetGuildLeaders()
```

| Returns | Type | Notes |
|---|---|---|
| `topAttempt` | `table`&lt;[`ChallengeModeGuildTopAttempt`](#challengemodeguildtopattempt)&gt; |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetKeystoneLevelRarityColor

```lua
levelScore = C_ChallengeMode.GetKeystoneLevelRarityColor(level)
```

Returns a color value from the passed in keystone level.

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `levelScore` | `colorRGB` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetLeaverPenaltyWarningTimeLeft

```lua
timeLeftSeconds = C_ChallengeMode.GetLeaverPenaltyWarningTimeLeft()
```

Returns how much time is left before player is automatically flagged as a leaver (and removed from the group) for exiting a restricted challenge mode instance

| Returns | Type | Notes |
|---|---|---|
| `timeLeftSeconds` | `number` | default `0` |

### C_ChallengeMode.GetMapScoreInfo

```lua
displayScores = C_ChallengeMode.GetMapScoreInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `displayScores` | `table`&lt;[`MythicPlusRatingLinkInfo`](types-2.md#mythicplusratinglinkinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetMapTable

```lua
mapChallengeModeIDs = C_ChallengeMode.GetMapTable()
```

| Returns | Type | Notes |
|---|---|---|
| `mapChallengeModeIDs` | `table`&lt;`number`&gt; |  |

### C_ChallengeMode.GetMapUIInfo

```lua
name, id, timeLimit, texture?, backgroundTexture, mapID = C_ChallengeMode.GetMapUIInfo(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `id` | `number` |  |
| `timeLimit` | `number` |  |
| `texture` | `number` | nilable |
| `backgroundTexture` | `number` |  |
| `mapID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetOverallDungeonScore

```lua
overallDungeonScore = C_ChallengeMode.GetOverallDungeonScore()
```

Gets the overall season mythic+ rating for the player.

| Returns | Type | Notes |
|---|---|---|
| `overallDungeonScore` | `number` |  |

### C_ChallengeMode.GetPowerLevelDamageHealthMod

```lua
damageMod, healthMod = C_ChallengeMode.GetPowerLevelDamageHealthMod(powerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `powerLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `damageMod` | `number` |  |
| `healthMod` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetSlottedKeystoneInfo

```lua
mapChallengeModeID, affixIDs, keystoneLevel = C_ChallengeMode.GetSlottedKeystoneInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `affixIDs` | `table`&lt;`number`&gt; |  |
| `keystoneLevel` | `number` |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetSpecificDungeonOverallScoreRarityColor

```lua
specificDungeonOverallScoreColor = C_ChallengeMode.GetSpecificDungeonOverallScoreRarityColor(specificDungeonOverallScore)
```

Returns a color value from the passed in mythic+ rating from the combined affix scores for a specific dungeon

| Argument | Type | Notes |
|---|---|---|
| `specificDungeonOverallScore` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specificDungeonOverallScoreColor` | `colorRGB` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetSpecificDungeonScoreRarityColor

```lua
specificDungeonScoreColor = C_ChallengeMode.GetSpecificDungeonScoreRarityColor(specificDungeonScore)
```

Returns a color value from the passed in mythic+ rating for a specific dungeon.

| Argument | Type | Notes |
|---|---|---|
| `specificDungeonScore` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specificDungeonScoreColor` | `colorRGB` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetStartTime

```lua
startTime = C_ChallengeMode.GetStartTime()
```

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |

### C_ChallengeMode.HasSlottedKeystone

```lua
hasSlottedKeystone = C_ChallengeMode.HasSlottedKeystone()
```

| Returns | Type | Notes |
|---|---|---|
| `hasSlottedKeystone` | `bool` |  |

### C_ChallengeMode.IsChallengeModeActive

```lua
challengeModeActive = C_ChallengeMode.IsChallengeModeActive()
```

| Returns | Type | Notes |
|---|---|---|
| `challengeModeActive` | `bool` |  |

### C_ChallengeMode.IsChallengeModeResettable

```lua
canReset = C_ChallengeMode.IsChallengeModeResettable()
```

| Returns | Type | Notes |
|---|---|---|
| `canReset` | `bool` |  |

### C_ChallengeMode.RemoveKeystone

```lua
removalSuccessful = C_ChallengeMode.RemoveKeystone()
```

| Returns | Type | Notes |
|---|---|---|
| `removalSuccessful` | `bool` |  |

### C_ChallengeMode.RequestLeaders

```lua
C_ChallengeMode.RequestLeaders(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.Reset

```lua
C_ChallengeMode.Reset()
```

### C_ChallengeMode.SlotKeystone

```lua
C_ChallengeMode.SlotKeystone()
```

### C_ChallengeMode.StartChallengeMode

```lua
success = C_ChallengeMode.StartChallengeMode()
```

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

## Types

### ChallengeCompletionInfo

Structure · from [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` | default `0` |
| `level` | `number` | default `0` |
| `time` | `number` | default `0` |
| `onTime` | `bool` | default `false` |
| `keystoneUpgradeLevels` | `number` | default `0` |
| `practiceRun` | `bool` | default `false` |
| `oldOverallDungeonScore` | `number` | nilable |
| `newOverallDungeonScore` | `number` | nilable |
| `isMapRecord` | `bool` | default `false` |
| `isAffixRecord` | `bool` | default `false` |
| `isEligibleForScore` | `bool` | default `false` |
| `members` | `table`&lt;[`ChallengeModeCompletionMemberInfo`](#challengemodecompletionmemberinfo)&gt; |  |

### ChallengeModeBestTime

Structure · from [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `durationMs` | `number` |  |
| `members` | `table`&lt;[`ChallengeModeBestTimeMember`](#challengemodebesttimemember)&gt; |  |

### ChallengeModeBestTimeMember

Structure · from [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `classFileName` | `cstring` |  |
| `className` | `cstring` |  |
| `specializationID` | `number` |  |

### ChallengeModeCompletionMemberInfo

Structure · from [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `memberGUID` | `WOWGUID` |  |
| `name` | `string` |  |

### ChallengeModeGuildAttemptMember

Structure · from [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `classFileName` | `cstring` |  |

### ChallengeModeGuildTopAttempt

Structure · from [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `classFileName` | `cstring` |  |
| `keystoneLevel` | `number` |  |
| `mapChallengeModeID` | `number` |  |
| `isYou` | `bool` |  |
| `members` | `table`&lt;[`ChallengeModeGuildAttemptMember`](#challengemodeguildattemptmember)&gt; |  |

### ChallengeModeReward

Structure · from [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `rewardID` | `number` |  |
| `displayInfoID` | `number` |  |
| `quantity` | `number` |  |
| `isCurrency` | `bool` |  |
