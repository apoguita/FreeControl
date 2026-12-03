# C_PerksActivities

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua)

**Functions:** [`AddTrackedPerksActivity`](#c_perksactivitiesaddtrackedperksactivity) · [`ClearPerksActivitiesPendingCompletion`](#c_perksactivitiesclearperksactivitiespendingcompletion) · [`GetAllPerksActivityTags`](#c_perksactivitiesgetallperksactivitytags) · [`GetPerksActivitiesInfo`](#c_perksactivitiesgetperksactivitiesinfo) · [`GetPerksActivitiesPendingCompletion`](#c_perksactivitiesgetperksactivitiespendingcompletion) · [`GetPerksActivityChatLink`](#c_perksactivitiesgetperksactivitychatlink) · [`GetPerksActivityInfo`](#c_perksactivitiesgetperksactivityinfo) · [`GetPerksUIThemePrefix`](#c_perksactivitiesgetperksuithemeprefix) · [`GetTrackedPerksActivities`](#c_perksactivitiesgettrackedperksactivities) · [`RemoveTrackedPerksActivity`](#c_perksactivitiesremovetrackedperksactivity)

**Events:** [`PERKS_ACTIVITIES_TRACKED_LIST_CHANGED`](events-2.md#perks_activities_tracked_list_changed) · [`PERKS_ACTIVITIES_TRACKED_UPDATED`](events-2.md#perks_activities_tracked_updated) · [`PERKS_ACTIVITIES_UPDATED`](events-2.md#perks_activities_updated) · [`PERKS_ACTIVITY_COMPLETED`](events-2.md#perks_activity_completed)

**Types:** [`PerksActivitiesInfo`](#perksactivitiesinfo) · [`PerksActivitiesPending`](#perksactivitiespending) · [`PerksActivitiesTracked`](#perksactivitiestracked) · [`PerksActivityCondition`](#perksactivitycondition) · [`PerksActivityInfo`](#perksactivityinfo) · [`PerksActivityTags`](#perksactivitytags) · [`PerksActivityThresholdInfo`](#perksactivitythresholdinfo)

## Functions

### C_PerksActivities.AddTrackedPerksActivity

```lua
C_PerksActivities.AddTrackedPerksActivity(perksActivityID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksActivities.ClearPerksActivitiesPendingCompletion

```lua
C_PerksActivities.ClearPerksActivitiesPendingCompletion()
```

### C_PerksActivities.GetAllPerksActivityTags

```lua
tags = C_PerksActivities.GetAllPerksActivityTags()
```

| Returns | Type | Notes |
|---|---|---|
| `tags` | [`PerksActivityTags`](#perksactivitytags) |  |

### C_PerksActivities.GetPerksActivitiesInfo

```lua
info = C_PerksActivities.GetPerksActivitiesInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PerksActivitiesInfo`](#perksactivitiesinfo) |  |

### C_PerksActivities.GetPerksActivitiesPendingCompletion

```lua
pending = C_PerksActivities.GetPerksActivitiesPendingCompletion()
```

| Returns | Type | Notes |
|---|---|---|
| `pending` | [`PerksActivitiesPending`](#perksactivitiespending) |  |

### C_PerksActivities.GetPerksActivityChatLink

```lua
link = C_PerksActivities.GetPerksActivityChatLink(perksActivityID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksActivities.GetPerksActivityInfo

```lua
info? = C_PerksActivities.GetPerksActivityInfo(perksActivityID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PerksActivityInfo`](#perksactivityinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksActivities.GetPerksUIThemePrefix

```lua
kitPrefix = C_PerksActivities.GetPerksUIThemePrefix()
```

| Returns | Type | Notes |
|---|---|---|
| `kitPrefix` | `string` |  |

### C_PerksActivities.GetTrackedPerksActivities

```lua
trackedPerksActivities = C_PerksActivities.GetTrackedPerksActivities()
```

| Returns | Type | Notes |
|---|---|---|
| `trackedPerksActivities` | [`PerksActivitiesTracked`](#perksactivitiestracked) |  |

### C_PerksActivities.RemoveTrackedPerksActivity

```lua
C_PerksActivities.RemoveTrackedPerksActivity(perksActivityID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### PerksActivitiesInfo

Structure · from [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `activePerksMonth` | `number` |  |
| `displayMonthName` | `cstring` |  |
| `secondsRemaining` | `time_t` |  |
| `activities` | `table`&lt;[`PerksActivityInfo`](#perksactivityinfo)&gt; |  |
| `thresholds` | `table`&lt;[`PerksActivityThresholdInfo`](#perksactivitythresholdinfo)&gt; |  |

### PerksActivitiesPending

Structure · from [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `pendingIDs` | `table`&lt;`number`&gt; |  |

### PerksActivitiesTracked

Structure · from [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `trackedIDs` | `table`&lt;`number`&gt; |  |

### PerksActivityCondition

Structure · from [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isMet` | `bool` |  |
| `text` | `cstring` |  |
| `uiPriority` | `number` |  |

### PerksActivityInfo

Structure · from [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `activityName` | `cstring` |  |
| `description` | `string` |  |
| `thresholdContributionAmount` | `number` |  |
| `completed` | `bool` |  |
| `inProgress` | `bool` |  |
| `tracked` | `bool` |  |
| `supersedes` | `number` |  |
| `uiPriority` | `number` |  |
| `areAllConditionsMet` | `bool` |  |
| `conditions` | `table`&lt;[`PerksActivityCondition`](#perksactivitycondition)&gt; |  |
| `eventName` | `cstring` | nilable |
| `eventStartTime` | `time_t` | nilable |
| `eventEndTime` | `time_t` | nilable |
| `requirementsList` | `table`&lt;[`CriteriaRequirement`](types.md#criteriarequirement)&gt; |  |
| `criteriaList` | `table`&lt;[`CriteriaRequiredValue`](types.md#criteriarequiredvalue)&gt; |  |
| `tagNames` | `table`&lt;`string`&gt; |  |

### PerksActivityTags

Structure · from [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `tagName` | `table`&lt;`string`&gt; |  |

### PerksActivityThresholdInfo

Structure · from [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `thresholdOrderIndex` | `number` |  |
| `currencyAwardAmount` | `number` |  |
| `requiredContributionAmount` | `number` |  |
| `pendingReward` | `bool` |  |
| `itemReward` | `number` | nilable |
