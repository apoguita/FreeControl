# C_AchievementInfo

[API index](README.md)

Namespace · 6 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua)

**Functions:** [`AreGuildAchievementsEnabled`](#c_achievementinfoareguildachievementsenabled) · [`GetRewardItemID`](#c_achievementinfogetrewarditemid) · [`GetSupercedingAchievements`](#c_achievementinfogetsupercedingachievements) · [`IsGuildAchievement`](#c_achievementinfoisguildachievement) · [`IsValidAchievement`](#c_achievementinfoisvalidachievement) · [`SetPortraitTexture`](#c_achievementinfosetportraittexture)

**Events:** [`ACHIEVEMENT_EARNED`](events-1.md#achievement_earned) · [`ACHIEVEMENT_PLAYER_NAME`](events-1.md#achievement_player_name) · [`ACHIEVEMENT_SEARCH_UPDATED`](events-1.md#achievement_search_updated) · [`CRITERIA_COMPLETE`](events-1.md#criteria_complete) · [`CRITERIA_EARNED`](events-1.md#criteria_earned) · [`CRITERIA_UPDATE`](events-1.md#criteria_update) · [`INSPECT_ACHIEVEMENT_READY`](events-2.md#inspect_achievement_ready) · [`RECEIVED_ACHIEVEMENT_LIST`](events-2.md#received_achievement_list) · [`RECEIVED_ACHIEVEMENT_MEMBER_LIST`](events-2.md#received_achievement_member_list) · [`TRACKED_ACHIEVEMENT_LIST_CHANGED`](events-2.md#tracked_achievement_list_changed) · [`TRACKED_ACHIEVEMENT_UPDATE`](events-2.md#tracked_achievement_update)

## Functions

### C_AchievementInfo.AreGuildAchievementsEnabled

```lua
enabled = C_AchievementInfo.AreGuildAchievementsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_AchievementInfo.GetRewardItemID

```lua
rewardItemID? = C_AchievementInfo.GetRewardItemID(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rewardItemID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AchievementInfo.GetSupercedingAchievements

```lua
supercedingAchievements = C_AchievementInfo.GetSupercedingAchievements(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `supercedingAchievements` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AchievementInfo.IsGuildAchievement

```lua
isGuild = C_AchievementInfo.IsGuildAchievement(achievementId)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isGuild` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AchievementInfo.IsValidAchievement

```lua
isValidAchievement = C_AchievementInfo.IsValidAchievement(achievementId)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValidAchievement` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AchievementInfo.SetPortraitTexture

```lua
C_AchievementInfo.SetPortraitTexture(textureObject)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
