# C_IslandsQueue

[API index](README.md)

Namespace · 6 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [IslandsQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IslandsQueueUIDocumentation.lua)

**Functions:** [`CloseIslandsQueueScreen`](#c_islandsqueuecloseislandsqueuescreen) · [`GetIslandDifficultyInfo`](#c_islandsqueuegetislanddifficultyinfo) · [`GetIslandsMaxGroupSize`](#c_islandsqueuegetislandsmaxgroupsize) · [`GetIslandsWeeklyQuestID`](#c_islandsqueuegetislandsweeklyquestid) · [`QueueForIsland`](#c_islandsqueuequeueforisland) · [`RequestPreloadRewardData`](#c_islandsqueuerequestpreloadrewarddata)

**Events:** [`ISLANDS_QUEUE_CLOSE`](events-2.md#islands_queue_close) · [`ISLANDS_QUEUE_OPEN`](events-2.md#islands_queue_open)

**Types:** [`IslandsQueueDifficultyInfo`](#islandsqueuedifficultyinfo)

## Functions

### C_IslandsQueue.CloseIslandsQueueScreen

```lua
C_IslandsQueue.CloseIslandsQueueScreen()
```

### C_IslandsQueue.GetIslandDifficultyInfo

```lua
islandDifficultyInfo = C_IslandsQueue.GetIslandDifficultyInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `islandDifficultyInfo` | `table`&lt;[`IslandsQueueDifficultyInfo`](#islandsqueuedifficultyinfo)&gt; |  |

### C_IslandsQueue.GetIslandsMaxGroupSize

```lua
maxGroupSize = C_IslandsQueue.GetIslandsMaxGroupSize()
```

| Returns | Type | Notes |
|---|---|---|
| `maxGroupSize` | `number` |  |

### C_IslandsQueue.GetIslandsWeeklyQuestID

```lua
questID? = C_IslandsQueue.GetIslandsWeeklyQuestID()
```

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |

### C_IslandsQueue.QueueForIsland

```lua
C_IslandsQueue.QueueForIsland(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_IslandsQueue.RequestPreloadRewardData

```lua
C_IslandsQueue.RequestPreloadRewardData(questId)
```

| Argument | Type | Notes |
|---|---|---|
| `questId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### IslandsQueueDifficultyInfo

Structure · from [IslandsQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IslandsQueueUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `difficultyId` | `number` |  |
| `previewRewardQuestId` | `number` |  |
