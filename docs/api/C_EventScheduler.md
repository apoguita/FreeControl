# C_EventScheduler

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [EventSchedulerUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EventSchedulerUIDocumentation.lua)

**Functions:** [`CanShowEvents`](#c_eventschedulercanshowevents) · [`ClearReminder`](#c_eventschedulerclearreminder) · [`GetActiveContinentName`](#c_eventschedulergetactivecontinentname) · [`GetEventUiMapID`](#c_eventschedulergeteventuimapid) · [`GetEventZoneName`](#c_eventschedulergeteventzonename) · [`GetOngoingEvents`](#c_eventschedulergetongoingevents) · [`GetScheduledEvents`](#c_eventschedulergetscheduledevents) · [`HasData`](#c_eventschedulerhasdata) · [`HasSavedReminders`](#c_eventschedulerhassavedreminders) · [`RequestEvents`](#c_eventschedulerrequestevents) · [`SetReminder`](#c_eventschedulersetreminder)

**Events:** [`EVENT_SCHEDULER_UPDATE`](events-1.md#event_scheduler_update)

**Types:** [`EventDisplayInfo`](#eventdisplayinfo) · [`OngoingEventInfo`](#ongoingeventinfo) · [`ScheduledEventInfo`](#scheduledeventinfo)

## Functions

### C_EventScheduler.CanShowEvents

```lua
canShow = C_EventScheduler.CanShowEvents()
```

Returns true if there are any events eligible to show for the player.

| Returns | Type | Notes |
|---|---|---|
| `canShow` | `bool` |  |

### C_EventScheduler.ClearReminder

```lua
C_EventScheduler.ClearReminder(eventKey)
```

Clears reminder on a scheduled event. Must use endTime to identify which specific instance in the case of repeating ones.

| Argument | Type | Notes |
|---|---|---|
| `eventKey` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EventScheduler.GetActiveContinentName

```lua
name = C_EventScheduler.GetActiveContinentName()
```

Returns the name of the continent with current events

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `MayReturnNothing`

### C_EventScheduler.GetEventUiMapID

```lua
uiMapID? = C_EventScheduler.GetEventUiMapID(areaPoiID)
```

Will try to figure out a UiMap for an areaPOI.

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EventScheduler.GetEventZoneName

```lua
name? = C_EventScheduler.GetEventZoneName(areaPoiID)
```

Will try to figure out a map zone name for an areaPOI

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EventScheduler.GetOngoingEvents

```lua
events = C_EventScheduler.GetOngoingEvents()
```

Will request data from the server on a throttle

| Returns | Type | Notes |
|---|---|---|
| `events` | `table`&lt;[`OngoingEventInfo`](#ongoingeventinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_EventScheduler.GetScheduledEvents

```lua
events = C_EventScheduler.GetScheduledEvents()
```

Will request data from the server on a throttle

| Returns | Type | Notes |
|---|---|---|
| `events` | `table`&lt;[`ScheduledEventInfo`](#scheduledeventinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_EventScheduler.HasData

```lua
hasData = C_EventScheduler.HasData()
```

True if the server sent a list, even if the list had 0 events.

| Returns | Type | Notes |
|---|---|---|
| `hasData` | `bool` |  |

### C_EventScheduler.HasSavedReminders

```lua
hasSavedReminders = C_EventScheduler.HasSavedReminders()
```

Returns whether there are any event reminders saved. Can include reminders that have expired since set and haven't gotten removed yet. Has to be called after cvars are loaded.

| Returns | Type | Notes |
|---|---|---|
| `hasSavedReminders` | `bool` |  |

### C_EventScheduler.RequestEvents

```lua
C_EventScheduler.RequestEvents()
```

Requests events from the server, subject to throttle

### C_EventScheduler.SetReminder

```lua
C_EventScheduler.SetReminder(eventKey)
```

Sets reminder on a scheduled event. Must use endTime to identify which specific instance in the case of repeating ones.

| Argument | Type | Notes |
|---|---|---|
| `eventKey` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### EventDisplayInfo

Structure · from [EventSchedulerUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EventSchedulerUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `hideTimeLeft` | `bool` | default `false` |
| `hideDescription` | `bool` | default `false` |
| `overrideAtlas` | `textureAtlas` | nilable |
| `overrideTooltipWidgetSetID` | `number` | nilable |

### OngoingEventInfo

Structure · from [EventSchedulerUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EventSchedulerUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `rewardsClaimed` | `bool` | default `false` |
| `displayInfo` | [`EventDisplayInfo`](#eventdisplayinfo) |  |

### ScheduledEventInfo

Structure · from [EventSchedulerUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EventSchedulerUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `eventKey` | `string` |  |
| `eventID` | `number` |  |
| `areaPoiID` | `number` |  |
| `startTime` | `time_t` |  |
| `endTime` | `time_t` |  |
| `duration` | `time_t` |  |
| `hasReminder` | `bool` | default `false` |
| `rewardsClaimed` | `bool` | default `false` |
| `displayInfo` | [`EventDisplayInfo`](#eventdisplayinfo) |  |
