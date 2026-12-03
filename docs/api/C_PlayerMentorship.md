# C_PlayerMentorship

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [PlayerMentorship](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerMentorshipDocumentation.lua)

**Functions:** [`GetMentorLevelRequirement`](#c_playermentorshipgetmentorlevelrequirement) · [`GetMentorRequirements`](#c_playermentorshipgetmentorrequirements) · [`GetMentorshipStatus`](#c_playermentorshipgetmentorshipstatus) · [`IsActivePlayerConsideredNewcomer`](#c_playermentorshipisactiveplayerconsiderednewcomer) · [`IsMentorRestricted`](#c_playermentorshipismentorrestricted)

**Events:** [`MENTORSHIP_STATUS_CHANGED`](events-2.md#mentorship_status_changed) · [`NEWCOMER_GRADUATION`](events-2.md#newcomer_graduation)

## Functions

### C_PlayerMentorship.GetMentorLevelRequirement

```lua
level? = C_PlayerMentorship.GetMentorLevelRequirement()
```

| Returns | Type | Notes |
|---|---|---|
| `level` | `number` | nilable |

### C_PlayerMentorship.GetMentorRequirements

```lua
achievementIDs, optionalAchievementIDs, optionalCompleteAtLeastCount = C_PlayerMentorship.GetMentorRequirements()
```

| Returns | Type | Notes |
|---|---|---|
| `achievementIDs` | `table`&lt;`number`&gt; |  |
| `optionalAchievementIDs` | `table`&lt;`number`&gt; |  |
| `optionalCompleteAtLeastCount` | `number` |  |

### C_PlayerMentorship.GetMentorshipStatus

```lua
status = C_PlayerMentorship.GetMentorshipStatus(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `status` | [`PlayerMentorshipStatus`](types.md#enumplayermentorshipstatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerMentorship.IsActivePlayerConsideredNewcomer

```lua
isConsideredNewcomer = C_PlayerMentorship.IsActivePlayerConsideredNewcomer()
```

| Returns | Type | Notes |
|---|---|---|
| `isConsideredNewcomer` | `bool` |  |

### C_PlayerMentorship.IsMentorRestricted

```lua
isRestricted = C_PlayerMentorship.IsMentorRestricted()
```

| Returns | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |
