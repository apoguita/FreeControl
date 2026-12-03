# C_NeighborhoodInitiative

[API index](README.md)

Namespace · 20 functions on WoW Forever, 20 documented by Blizzard

Blizzard system [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua)

**Functions:** [`AddTrackedInitiativeTask`](#c_neighborhoodinitiativeaddtrackedinitiativetask) · [`GetActiveNeighborhood`](#c_neighborhoodinitiativegetactiveneighborhood) · [`GetAvailableHouseXP`](#c_neighborhoodinitiativegetavailablehousexp) · [`GetInitiativeActivityLogInfo`](#c_neighborhoodinitiativegetinitiativeactivityloginfo) · [`GetInitiativeTaskChatLink`](#c_neighborhoodinitiativegetinitiativetaskchatlink) · [`GetInitiativeTaskInfo`](#c_neighborhoodinitiativegetinitiativetaskinfo) · [`GetInitiativeTaskRewardScaling`](#c_neighborhoodinitiativegetinitiativetaskrewardscaling) · [`GetNeighborhoodInitiativeInfo`](#c_neighborhoodinitiativegetneighborhoodinitiativeinfo) · [`GetRequiredLevel`](#c_neighborhoodinitiativegetrequiredlevel) · [`GetTrackedInitiativeTasks`](#c_neighborhoodinitiativegettrackedinitiativetasks) · [`IsInitiativeEnabled`](#c_neighborhoodinitiativeisinitiativeenabled) · [`IsPlayerInNeighborhoodGroup`](#c_neighborhoodinitiativeisplayerinneighborhoodgroup) · [`IsViewingActiveNeighborhood`](#c_neighborhoodinitiativeisviewingactiveneighborhood) · [`PlayerHasInitiativeAccess`](#c_neighborhoodinitiativeplayerhasinitiativeaccess) · [`PlayerMeetsRequiredLevel`](#c_neighborhoodinitiativeplayermeetsrequiredlevel) · [`RemoveTrackedInitiativeTask`](#c_neighborhoodinitiativeremovetrackedinitiativetask) · [`RequestInitiativeActivityLog`](#c_neighborhoodinitiativerequestinitiativeactivitylog) · [`RequestNeighborhoodInitiativeInfo`](#c_neighborhoodinitiativerequestneighborhoodinitiativeinfo) · [`SetActiveNeighborhood`](#c_neighborhoodinitiativesetactiveneighborhood) · [`SetViewingNeighborhood`](#c_neighborhoodinitiativesetviewingneighborhood)

**Events:** [`INITIATIVE_ACTIVITY_LOG_UPDATED`](events-2.md#initiative_activity_log_updated) · [`INITIATIVE_COMPLETED`](events-2.md#initiative_completed) · [`INITIATIVE_TASKS_TRACKED_LIST_CHANGED`](events-2.md#initiative_tasks_tracked_list_changed) · [`INITIATIVE_TASKS_TRACKED_UPDATED`](events-2.md#initiative_tasks_tracked_updated) · [`INITIATIVE_TASK_COMPLETED`](events-2.md#initiative_task_completed) · [`NEIGHBORHOOD_INITIATIVE_UPDATED`](events-2.md#neighborhood_initiative_updated)

**Types:** [`InitiativeActivityLogEntry`](#initiativeactivitylogentry) · [`InitiativeActivityLogInfo`](#initiativeactivityloginfo) · [`InitiativeMilestoneInfo`](#initiativemilestoneinfo) · [`InitiativeMilestoneRewardInfo`](#initiativemilestonerewardinfo) · [`InitiativeTaskInfo`](#initiativetaskinfo) · [`InitiativeTasksTracked`](#initiativetaskstracked) · [`NeighborhoodInitiativeInfo`](#neighborhoodinitiativeinfo)

## Functions

### C_NeighborhoodInitiative.AddTrackedInitiativeTask

```lua
C_NeighborhoodInitiative.AddTrackedInitiativeTask(initiativeTaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.GetActiveNeighborhood

```lua
neighborhoodGUID = C_NeighborhoodInitiative.GetActiveNeighborhood()
```

| Returns | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

### C_NeighborhoodInitiative.GetAvailableHouseXP

```lua
availabeXP = C_NeighborhoodInitiative.GetAvailableHouseXP()
```

| Returns | Type | Notes |
|---|---|---|
| `availabeXP` | `number` |  |

### C_NeighborhoodInitiative.GetInitiativeActivityLogInfo

```lua
info? = C_NeighborhoodInitiative.GetInitiativeActivityLogInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`InitiativeActivityLogInfo`](#initiativeactivityloginfo) | nilable |

### C_NeighborhoodInitiative.GetInitiativeTaskChatLink

```lua
link = C_NeighborhoodInitiative.GetInitiativeTaskChatLink(initiativeTaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.GetInitiativeTaskInfo

```lua
info? = C_NeighborhoodInitiative.GetInitiativeTaskInfo(initiativeTaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`InitiativeTaskInfo`](#initiativetaskinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.GetInitiativeTaskRewardScaling

```lua
scaledAmount = C_NeighborhoodInitiative.GetInitiativeTaskRewardScaling(taskID, numItems)
```

| Argument | Type | Notes |
|---|---|---|
| `taskID` | `number` |  |
| `numItems` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `scaledAmount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.GetNeighborhoodInitiativeInfo

```lua
info? = C_NeighborhoodInitiative.GetNeighborhoodInitiativeInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`NeighborhoodInitiativeInfo`](#neighborhoodinitiativeinfo) | nilable |

### C_NeighborhoodInitiative.GetRequiredLevel

```lua
reqLevel = C_NeighborhoodInitiative.GetRequiredLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `reqLevel` | `number` |  |

### C_NeighborhoodInitiative.GetTrackedInitiativeTasks

```lua
trackedInitiativeTasks = C_NeighborhoodInitiative.GetTrackedInitiativeTasks()
```

| Returns | Type | Notes |
|---|---|---|
| `trackedInitiativeTasks` | [`InitiativeTasksTracked`](#initiativetaskstracked) |  |

### C_NeighborhoodInitiative.IsInitiativeEnabled

```lua
enabled = C_NeighborhoodInitiative.IsInitiativeEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_NeighborhoodInitiative.IsPlayerInNeighborhoodGroup

```lua
inValidGroup = C_NeighborhoodInitiative.IsPlayerInNeighborhoodGroup()
```

| Returns | Type | Notes |
|---|---|---|
| `inValidGroup` | `bool` |  |

### C_NeighborhoodInitiative.IsViewingActiveNeighborhood

```lua
isViewingActiveNeighborhood = C_NeighborhoodInitiative.IsViewingActiveNeighborhood()
```

| Returns | Type | Notes |
|---|---|---|
| `isViewingActiveNeighborhood` | `bool` |  |

### C_NeighborhoodInitiative.PlayerHasInitiativeAccess

```lua
success = C_NeighborhoodInitiative.PlayerHasInitiativeAccess()
```

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### C_NeighborhoodInitiative.PlayerMeetsRequiredLevel

```lua
success = C_NeighborhoodInitiative.PlayerMeetsRequiredLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### C_NeighborhoodInitiative.RemoveTrackedInitiativeTask

```lua
C_NeighborhoodInitiative.RemoveTrackedInitiativeTask(initiativeTaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.RequestInitiativeActivityLog

```lua
C_NeighborhoodInitiative.RequestInitiativeActivityLog()
```

### C_NeighborhoodInitiative.RequestNeighborhoodInitiativeInfo

```lua
C_NeighborhoodInitiative.RequestNeighborhoodInitiativeInfo()
```

### C_NeighborhoodInitiative.SetActiveNeighborhood

```lua
C_NeighborhoodInitiative.SetActiveNeighborhood(neighborhoodGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.SetViewingNeighborhood

```lua
C_NeighborhoodInitiative.SetViewingNeighborhood(neighborhoodGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### InitiativeActivityLogEntry

Structure · from [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `taskID` | `number` |  |
| `playerName` | `string` |  |
| `taskName` | `cstring` |  |
| `completionTime` | `time_t` |  |
| `amount` | `number` |  |

### InitiativeActivityLogInfo

Structure · from [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |
| `neighborhoodGUID` | `WOWGUID` |  |
| `nextUpdateTime` | `time_t` |  |
| `taskActivity` | `table`&lt;[`InitiativeActivityLogEntry`](#initiativeactivitylogentry)&gt; |  |

### InitiativeMilestoneInfo

Structure · from [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `milestoneOrderIndex` | `number` |  |
| `requiredContributionAmount` | `number` |  |
| `rewards` | `table`&lt;[`InitiativeMilestoneRewardInfo`](#initiativemilestonerewardinfo)&gt; |  |

### InitiativeMilestoneRewardInfo

Structure · from [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `description` | `string` |  |
| `decorID` | `number` |  |
| `decorQuantity` | `number` |  |
| `favor` | `number` |  |
| `money` | `WOWMONEY` |  |
| `rewardQuestID` | `number` |  |

### InitiativeTaskInfo

Structure · from [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `taskName` | `cstring` |  |
| `description` | `string` |  |
| `progressContributionAmount` | `number` |  |
| `tracked` | `bool` |  |
| `supersedes` | `number` |  |
| `timesCompleted` | `number` |  |
| `completed` | `bool` |  |
| `inProgress` | `bool` |  |
| `taskType` | [`NeighborhoodInitiativeTaskType`](types.md#enumneighborhoodinitiativetasktype) |  |
| `sortOrder` | `number` |  |
| `rewardQuestID` | `number` |  |
| `requirementsList` | `table`&lt;[`CriteriaRequirement`](types.md#criteriarequirement)&gt; |  |
| `criteriaList` | `table`&lt;[`CriteriaRequiredValue`](types.md#criteriarequiredvalue)&gt; |  |

### InitiativeTasksTracked

Structure · from [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `trackedIDs` | `table`&lt;`number`&gt; |  |

### NeighborhoodInitiativeInfo

Structure · from [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |
| `neighborhoodGUID` | `WOWGUID` |  |
| `initiativeID` | `number` |  |
| `currentCycleID` | `number` |  |
| `progressRequired` | `number` |  |
| `currentProgress` | `number` |  |
| `playerTotalContribution` | `number` |  |
| `duration` | `time_t` |  |
| `tasks` | `table`&lt;[`InitiativeTaskInfo`](#initiativetaskinfo)&gt; |  |
| `milestones` | `table`&lt;[`InitiativeMilestoneInfo`](#initiativemilestoneinfo)&gt; |  |
| `title` | `string` |  |
| `description` | `string` |  |
