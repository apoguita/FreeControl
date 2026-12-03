# C_RecruitAFriend

[API index](README.md)

Namespace · 16 functions on WoW Forever, 16 documented by Blizzard

Blizzard system [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

**Functions:** [`CanSummonFriend`](#c_recruitafriendcansummonfriend) · [`ClaimActivityReward`](#c_recruitafriendclaimactivityreward) · [`ClaimNextReward`](#c_recruitafriendclaimnextreward) · [`GenerateRecruitmentLink`](#c_recruitafriendgeneraterecruitmentlink) · [`GetRAFInfo`](#c_recruitafriendgetrafinfo) · [`GetRAFSystemInfo`](#c_recruitafriendgetrafsysteminfo) · [`GetRecruitActivityRequirementsText`](#c_recruitafriendgetrecruitactivityrequirementstext) · [`GetRecruitInfo`](#c_recruitafriendgetrecruitinfo) · [`GetSummonFriendCooldown`](#c_recruitafriendgetsummonfriendcooldown) · [`IsRecruitAFriendLinked`](#c_recruitafriendisrecruitafriendlinked) · [`IsRecruitingEnabled`](#c_recruitafriendisrecruitingenabled) · [`IsSystemEnabled`](#c_recruitafriendissystemenabled) · [`IsSystemSupported`](#c_recruitafriendissystemsupported) · [`RemoveRAFRecruit`](#c_recruitafriendremoverafrecruit) · [`RequestUpdatedRecruitmentInfo`](#c_recruitafriendrequestupdatedrecruitmentinfo) · [`SummonFriend`](#c_recruitafriendsummonfriend)

**Events:** [`RAF_INFO_UPDATED`](events-2.md#raf_info_updated) · [`RAF_RECRUITING_ENABLED_STATUS`](events-2.md#raf_recruiting_enabled_status) · [`RAF_REWARD_CLAIM_FAILED`](events-2.md#raf_reward_claim_failed) · [`RAF_SYSTEM_ENABLED_STATUS`](events-2.md#raf_system_enabled_status) · [`RAF_SYSTEM_INFO_UPDATED`](events-2.md#raf_system_info_updated)

**Types:** [`Enum.RafRecruitActivityState`](#enumrafrecruitactivitystate) · [`Enum.RafRecruitSubStatus`](#enumrafrecruitsubstatus) · [`Enum.RafRewardType`](#enumrafrewardtype) · [`RafAppearanceInfo`](#rafappearanceinfo) · [`RafAppearanceSetInfo`](#rafappearancesetinfo) · [`RafIllusionInfo`](#rafillusioninfo) · [`RafInfo`](#rafinfo) · [`RafMonthCount`](#rafmonthcount) · [`RafMountInfo`](#rafmountinfo) · [`RafPetInfo`](#rafpetinfo) · [`RafRecruit`](#rafrecruit) · [`RafRecruitActivity`](#rafrecruitactivity) · [`RafRecruitmentinfo`](#rafrecruitmentinfo) · [`RafReward`](#rafreward) · [`RafSystemInfo`](#rafsysteminfo) · [`RafTitleInfo`](#raftitleinfo) · [`RafVersionInfo`](#rafversioninfo)

## Functions

### C_RecruitAFriend.CanSummonFriend

```lua
canSummon, reason = C_RecruitAFriend.CanSummonFriend(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `canSummon` | `bool` |  |
| `reason` | [`RecruitAFriendFailure`](types.md#enumrecruitafriendfailure) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.ClaimActivityReward

```lua
success = C_RecruitAFriend.ClaimActivityReward(activityID, acceptanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `acceptanceID` | `RecruitAcceptanceID` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.ClaimNextReward

```lua
success = C_RecruitAFriend.ClaimNextReward(rafVersion?)
```

| Argument | Type | Notes |
|---|---|---|
| `rafVersion` | [`RecruitAFriendRewardsVersion`](types.md#enumrecruitafriendrewardsversion) | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.GenerateRecruitmentLink

```lua
success = C_RecruitAFriend.GenerateRecruitmentLink()
```

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`

### C_RecruitAFriend.GetRAFInfo

```lua
info = C_RecruitAFriend.GetRAFInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`RafInfo`](#rafinfo) |  |

### C_RecruitAFriend.GetRAFSystemInfo

```lua
systemInfo = C_RecruitAFriend.GetRAFSystemInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `systemInfo` | [`RafSystemInfo`](#rafsysteminfo) |  |

### C_RecruitAFriend.GetRecruitActivityRequirementsText

```lua
requirementsText = C_RecruitAFriend.GetRecruitActivityRequirementsText(activityID, acceptanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `acceptanceID` | `RecruitAcceptanceID` |  |

| Returns | Type | Notes |
|---|---|---|
| `requirementsText` | `table`&lt;`string`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.GetRecruitInfo

```lua
active, faction = C_RecruitAFriend.GetRecruitInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |
| `faction` | `number` |  |

### C_RecruitAFriend.GetSummonFriendCooldown

```lua
startTimeSeconds, durationSeconds, enableCooldownTimer = C_RecruitAFriend.GetSummonFriendCooldown()
```

| Returns | Type | Notes |
|---|---|---|
| `startTimeSeconds` | `number` |  |
| `durationSeconds` | `number` |  |
| `enableCooldownTimer` | `bool` |  |

### C_RecruitAFriend.IsRecruitAFriendLinked

```lua
result = C_RecruitAFriend.IsRecruitAFriendLinked(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.IsRecruitingEnabled

```lua
enabled = C_RecruitAFriend.IsRecruitingEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_RecruitAFriend.IsSystemEnabled

```lua
isSystemEnabled = C_RecruitAFriend.IsSystemEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isSystemEnabled` | `bool` |  |

### C_RecruitAFriend.IsSystemSupported

```lua
isSystemSupported = C_RecruitAFriend.IsSystemSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isSystemSupported` | `bool` |  |

### C_RecruitAFriend.RemoveRAFRecruit

```lua
success = C_RecruitAFriend.RemoveRAFRecruit(wowAccountGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `wowAccountGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.RequestUpdatedRecruitmentInfo

```lua
success = C_RecruitAFriend.RequestUpdatedRecruitmentInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`

### C_RecruitAFriend.SummonFriend

```lua
C_RecruitAFriend.SummonFriend(target, name)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `WOWGUID` |  |
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.RafRecruitActivityState

Enumeration · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Incomplete` | `0` |  |
| `Complete` | `1` |  |
| `RewardClaimed` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.RafRecruitSubStatus

Enumeration · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Trial` | `0` |  |
| `Active` | `1` |  |
| `Inactive` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.RafRewardType

Enumeration · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Pet` | `0` |  |
| `Mount` | `1` |  |
| `Appearance` | `2` |  |
| `Title` | `3` |  |
| `GameTime` | `4` |  |
| `AppearanceSet` | `5` |  |
| `Illusion` | `6` |  |
| `Invalid` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### RafAppearanceInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |

### RafAppearanceSetInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `setID` | `number` |  |
| `setName` | `string` |  |
| `appearanceIDs` | `table`&lt;`number`&gt; |  |

### RafIllusionInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellItemEnchantmentID` | `number` |  |

### RafInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `versions` | `table`&lt;[`RafVersionInfo`](#rafversioninfo)&gt; |  |
| `recruitmentInfo` | [`RafRecruitmentinfo`](#rafrecruitmentinfo) | nilable |
| `recruits` | `table`&lt;[`RafRecruit`](#rafrecruit)&gt; |  |
| `claimInProgress` | `bool` |  |

### RafMonthCount

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `lifetimeMonths` | `number` |  |
| `spentMonths` | `number` |  |
| `availableMonths` | `number` |  |

### RafMountInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `mountID` | `number` |  |

### RafPetInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |
| `speciesID` | `number` |  |
| `displayID` | `number` |  |
| `speciesName` | `string` |  |
| `description` | `string` |  |

### RafRecruit

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `wowAccountGUID` | `WOWGUID` |  |
| `battleTag` | `string` |  |
| `monthsRemaining` | `number` |  |
| `subStatus` | [`RafRecruitSubStatus`](#enumrafrecruitsubstatus) |  |
| `acceptanceID` | `RecruitAcceptanceID` |  |
| `versionRecruited` | [`RecruitAFriendRewardsVersion`](types.md#enumrecruitafriendrewardsversion) |  |
| `activities` | `table`&lt;[`RafRecruitActivity`](#rafrecruitactivity)&gt; |  |

### RafRecruitActivity

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `rewardQuestID` | `number` |  |
| `state` | [`RafRecruitActivityState`](#enumrafrecruitactivitystate) |  |

### RafRecruitmentinfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `recruitmentCode` | `string` |  |
| `recruitmentURL` | `string` |  |
| `expireTime` | `number` |  |
| `remainingTimeSeconds` | `number` |  |
| `totalUses` | `number` |  |
| `remainingUses` | `number` |  |
| `sourceRealm` | `string` |  |
| `sourceFaction` | `string` |  |

### RafReward

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `rewardID` | `number` |  |
| `rafVersion` | [`RecruitAFriendRewardsVersion`](types.md#enumrecruitafriendrewardsversion) |  |
| `itemID` | `number` |  |
| `rewardType` | [`RafRewardType`](#enumrafrewardtype) |  |
| `petInfo` | [`RafPetInfo`](#rafpetinfo) | nilable |
| `mountInfo` | [`RafMountInfo`](#rafmountinfo) | nilable |
| `appearanceInfo` | [`RafAppearanceInfo`](#rafappearanceinfo) | nilable |
| `titleInfo` | [`RafTitleInfo`](#raftitleinfo) | nilable |
| `appearanceSetInfo` | [`RafAppearanceSetInfo`](#rafappearancesetinfo) | nilable |
| `illusionInfo` | [`RafIllusionInfo`](#rafillusioninfo) | nilable |
| `canClaim` | `bool` |  |
| `claimed` | `bool` |  |
| `canAfford` | `bool` |  |
| `repeatable` | `bool` |  |
| `repeatableClaimCount` | `number` |  |
| `monthsRequired` | `number` |  |
| `monthCost` | `number` |  |
| `availableInMonths` | `number` |  |
| `iconID` | `fileID` |  |

### RafSystemInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `maxRecruits` | `number` |  |
| `maxRecruitMonths` | `number` |  |
| `maxRecruitmentUses` | `number` |  |
| `daysInCycle` | `number` |  |

### RafTitleInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `titleMaskID` | `number` |  |

### RafVersionInfo

Structure · from [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `rafVersion` | [`RecruitAFriendRewardsVersion`](types.md#enumrecruitafriendrewardsversion) |  |
| `monthCount` | [`RafMonthCount`](#rafmonthcount) |  |
| `rewards` | `table`&lt;[`RafReward`](#rafreward)&gt; |  |
| `nextReward` | [`RafReward`](#rafreward) | nilable |
| `numAffordableRewards` | `number` |  |
| `numRecruits` | `number` |  |
