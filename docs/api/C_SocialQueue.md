# C_SocialQueue

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [SocialQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueDocumentation.lua)

Blizzard system [SocialQueueSystemStatus](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueSystemStatusDocumentation.lua)

**Functions:** [`GetAllGroups`](#c_socialqueuegetallgroups) · [`GetConfig`](#c_socialqueuegetconfig) · [`GetGroupForPlayer`](#c_socialqueuegetgroupforplayer) · [`GetGroupInfo`](#c_socialqueuegetgroupinfo) · [`GetGroupMembers`](#c_socialqueuegetgroupmembers) · [`GetGroupQueues`](#c_socialqueuegetgroupqueues) · [`IsSystemEnabled`](#c_socialqueueissystemenabled) · [`IsSystemSupported`](#c_socialqueueissystemsupported) · [`RequestToJoin`](#c_socialqueuerequesttojoin) · [`SignalToastDisplayed`](#c_socialqueuesignaltoastdisplayed)

**Events:** [`SOCIAL_QUEUE_CONFIG_UPDATED`](events-2.md#social_queue_config_updated) · [`SOCIAL_QUEUE_UPDATE`](events-2.md#social_queue_update) · [`SOCIAL_UI_SOCIAL_QUEUE_SYSTEM_STATUS_UPDATED`](events-2.md#social_ui_social_queue_system_status_updated)

**Types:** [`SocialQueueConfig`](#socialqueueconfig) · [`SocialQueueGroupInfo`](#socialqueuegroupinfo) · [`SocialQueueGroupQueueInfo`](#socialqueuegroupqueueinfo) · [`SocialQueuePlayerInfo`](#socialqueueplayerinfo)

## Functions

### C_SocialQueue.GetAllGroups

```lua
groupGUIDs = C_SocialQueue.GetAllGroups(allowNonJoinable, allowNonQueuedGroups)
```

| Argument | Type | Notes |
|---|---|---|
| `allowNonJoinable` | `bool` | default `false` |
| `allowNonQueuedGroups` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `groupGUIDs` | `table`&lt;`WOWGUID`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.GetConfig

```lua
config = C_SocialQueue.GetConfig()
```

| Returns | Type | Notes |
|---|---|---|
| `config` | [`SocialQueueConfig`](#socialqueueconfig) |  |

Flags: `MayReturnNothing`

### C_SocialQueue.GetGroupForPlayer

```lua
groupGUID, isSoloQueueParty = C_SocialQueue.GetGroupForPlayer(playerGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |
| `isSoloQueueParty` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.GetGroupInfo

```lua
canJoin, numQueues, needTank, needHealer, needDamage, isSoloQueueParty, questSessionActive, leaderGUID = C_SocialQueue.GetGroupInfo(groupGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `canJoin` | `bool` |  |
| `numQueues` | `number` |  |
| `needTank` | `bool` |  |
| `needHealer` | `bool` |  |
| `needDamage` | `bool` |  |
| `isSoloQueueParty` | `bool` |  |
| `questSessionActive` | `bool` |  |
| `leaderGUID` | `WOWGUID` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.GetGroupMembers

```lua
groupMembers = C_SocialQueue.GetGroupMembers(groupGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `groupMembers` | `table`&lt;[`SocialQueuePlayerInfo`](#socialqueueplayerinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.GetGroupQueues

```lua
queues = C_SocialQueue.GetGroupQueues(groupGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `queues` | `table`&lt;[`SocialQueueGroupQueueInfo`](#socialqueuegroupqueueinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.IsSystemEnabled

```lua
isSystemEnabled = C_SocialQueue.IsSystemEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isSystemEnabled` | `bool` |  |

### C_SocialQueue.IsSystemSupported

```lua
isSystemSupported = C_SocialQueue.IsSystemSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isSystemSupported` | `bool` |  |

### C_SocialQueue.RequestToJoin

```lua
requestSuccessful = C_SocialQueue.RequestToJoin(groupGUID, applyAsTank, applyAsHealer, applyAsDamage)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |
| `applyAsTank` | `bool` | default `false` |
| `applyAsHealer` | `bool` | default `false` |
| `applyAsDamage` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `requestSuccessful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.SignalToastDisplayed

```lua
C_SocialQueue.SignalToastDisplayed(groupGUID, priority)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |
| `priority` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### SocialQueueConfig

Structure · from [SocialQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `TOASTS_DISABLED` | `bool` |  |
| `TOAST_DURATION` | `number` |  |
| `DELAY_DURATION` | `number` |  |
| `QUEUE_MULTIPLIER` | `number` |  |
| `PLAYER_MULTIPLIER` | `number` |  |
| `PLAYER_FRIEND_VALUE` | `number` |  |
| `PLAYER_GUILD_VALUE` | `number` |  |
| `THROTTLE_INITIAL_THRESHOLD` | `number` |  |
| `THROTTLE_DECAY_TIME` | `number` |  |
| `THROTTLE_PRIORITY_SPIKE` | `number` |  |
| `THROTTLE_MIN_THRESHOLD` | `number` |  |
| `THROTTLE_PVP_PRIORITY_NORMAL` | `number` |  |
| `THROTTLE_PVP_PRIORITY_LOW` | `number` |  |
| `THROTTLE_PVP_HONOR_THRESHOLD` | `number` |  |
| `THROTTLE_LFGLIST_PRIORITY_DEFAULT` | `number` |  |
| `THROTTLE_LFGLIST_PRIORITY_ABOVE` | `number` |  |
| `THROTTLE_LFGLIST_PRIORITY_BELOW` | `number` |  |
| `THROTTLE_LFGLIST_ILVL_SCALING_ABOVE` | `number` |  |
| `THROTTLE_LFGLIST_ILVL_SCALING_BELOW` | `number` |  |
| `THROTTLE_RF_PRIORITY_ABOVE` | `number` |  |
| `THROTTLE_RF_ILVL_SCALING_ABOVE` | `number` |  |
| `THROTTLE_DF_MAX_ITEM_LEVEL` | `number` |  |
| `THROTTLE_DF_BEST_PRIORITY` | `number` |  |

### SocialQueueGroupInfo

Structure · from [SocialQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `canJoin` | `bool` |  |
| `numQueues` | `number` |  |
| `needTank` | `bool` |  |
| `needHealer` | `bool` |  |
| `needDamage` | `bool` |  |
| `isSoloQueueParty` | `bool` |  |
| `questSessionActive` | `bool` |  |
| `leaderGUID` | `WOWGUID` |  |

### SocialQueueGroupQueueInfo

Structure · from [SocialQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `clientID` | `number` |  |
| `eligible` | `bool` |  |
| `needTank` | `bool` |  |
| `needHealer` | `bool` |  |
| `needDamage` | `bool` |  |
| `isAutoAccept` | `bool` |  |
| `queueData` | [`QueueSpecificInfo`](types-2.md#queuespecificinfo) |  |

### SocialQueuePlayerInfo

Structure · from [SocialQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `clubId` | `ClubId` | nilable |
