# C_EncounterTimeline

[API index](README.md)

Namespace · 34 functions on WoW Forever, 34 documented by Blizzard

Blizzard system [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua)

**Functions:** [`AddEditModeEvents`](#c_encountertimelineaddeditmodeevents) · [`AddScriptEvent`](#c_encountertimelineaddscriptevent) · [`CancelAllScriptEvents`](#c_encountertimelinecancelallscriptevents) · [`CancelEditModeEvents`](#c_encountertimelinecanceleditmodeevents) · [`CancelScriptEvent`](#c_encountertimelinecancelscriptevent) · [`FinishScriptEvent`](#c_encountertimelinefinishscriptevent) · [`GetCurrentTime`](#c_encountertimelinegetcurrenttime) · [`GetEventColor`](#c_encountertimelinegeteventcolor) · [`GetEventCountBySource`](#c_encountertimelinegeteventcountbysource) · [`GetEventHighlightTime`](#c_encountertimelinegeteventhighlighttime) · [`GetEventInfo`](#c_encountertimelinegeteventinfo) · [`GetEventList`](#c_encountertimelinegeteventlist) · [`GetEventState`](#c_encountertimelinegeteventstate) · [`GetEventTimeElapsed`](#c_encountertimelinegeteventtimeelapsed) · [`GetEventTimer`](#c_encountertimelinegeteventtimer) · [`GetEventTimeRemaining`](#c_encountertimelinegeteventtimeremaining) · [`GetEventTrack`](#c_encountertimelinegeteventtrack) · [`GetSortedEventList`](#c_encountertimelinegetsortedeventlist) · [`GetTrackInfo`](#c_encountertimelinegettrackinfo) · [`GetTrackList`](#c_encountertimelinegettracklist) · [`GetTrackMaxEventDuration`](#c_encountertimelinegettrackmaxeventduration) · [`GetTrackType`](#c_encountertimelinegettracktype) · [`GetViewType`](#c_encountertimelinegetviewtype) · [`HasActiveEvents`](#c_encountertimelinehasactiveevents) · [`HasAnyEvents`](#c_encountertimelinehasanyevents) · [`HasPausedEvents`](#c_encountertimelinehaspausedevents) · [`HasVisibleEvents`](#c_encountertimelinehasvisibleevents) · [`IsEventBlocked`](#c_encountertimelineiseventblocked) · [`IsFeatureAvailable`](#c_encountertimelineisfeatureavailable) · [`IsFeatureEnabled`](#c_encountertimelineisfeatureenabled) · [`PauseScriptEvent`](#c_encountertimelinepausescriptevent) · [`ResumeScriptEvent`](#c_encountertimelineresumescriptevent) · [`SetEventIconTextures`](#c_encountertimelineseteventicontextures) · [`SetViewType`](#c_encountertimelinesetviewtype)

**Events:** [`ENCOUNTER_TIMELINE_EVENT_ADDED`](events-1.md#encounter_timeline_event_added) · [`ENCOUNTER_TIMELINE_EVENT_BLOCK_STATE_CHANGED`](events-1.md#encounter_timeline_event_block_state_changed) · [`ENCOUNTER_TIMELINE_EVENT_COLOR_CHANGED`](events-1.md#encounter_timeline_event_color_changed) · [`ENCOUNTER_TIMELINE_EVENT_HIGHLIGHT`](events-1.md#encounter_timeline_event_highlight) · [`ENCOUNTER_TIMELINE_EVENT_REMOVED`](events-1.md#encounter_timeline_event_removed) · [`ENCOUNTER_TIMELINE_EVENT_STATE_CHANGED`](events-1.md#encounter_timeline_event_state_changed) · [`ENCOUNTER_TIMELINE_EVENT_TRACK_CHANGED`](events-1.md#encounter_timeline_event_track_changed) · [`ENCOUNTER_TIMELINE_LAYOUT_UPDATED`](events-1.md#encounter_timeline_layout_updated) · [`ENCOUNTER_TIMELINE_STATE_UPDATED`](events-1.md#encounter_timeline_state_updated) · [`ENCOUNTER_TIMELINE_VIEW_ACTIVATED`](events-1.md#encounter_timeline_view_activated) · [`ENCOUNTER_TIMELINE_VIEW_DEACTIVATED`](events-1.md#encounter_timeline_view_deactivated)

**Types:** [`EncounterTimelineEventFilter`](#encountertimelineeventfilter) · [`EncounterTimelineEventInfo`](#encountertimelineeventinfo) · [`EncounterTimelineScriptEventRequest`](#encountertimelinescripteventrequest) · [`EncounterTimelineTrackInfo`](#encountertimelinetrackinfo)

## Functions

### C_EncounterTimeline.AddEditModeEvents

```lua
loopTimerDuration = C_EncounterTimeline.AddEditModeEvents()
```

Adds a predefined set of events to the timeline for display in Edit Mode.

| Returns | Type | Notes |
|---|---|---|
| `loopTimerDuration` | `Seconds` |  |

### C_EncounterTimeline.AddScriptEvent

```lua
eventID = C_EncounterTimeline.AddScriptEvent(eventInfo)
```

Adds a custom event to the timeline.

| Argument | Type | Notes |
|---|---|---|
| `eventInfo` | [`EncounterTimelineScriptEventRequest`](#encountertimelinescripteventrequest) |  |

| Returns | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.CancelAllScriptEvents

```lua
C_EncounterTimeline.CancelAllScriptEvents()
```

Cancels all custom timeline events, removing them from the timeline.

### C_EncounterTimeline.CancelEditModeEvents

```lua
C_EncounterTimeline.CancelEditModeEvents()
```

Removes all Edit Mode events from the timeline.

### C_EncounterTimeline.CancelScriptEvent

```lua
C_EncounterTimeline.CancelScriptEvent(eventID)
```

Cancels a custom timeline event, removing it from the timeline.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.FinishScriptEvent

```lua
C_EncounterTimeline.FinishScriptEvent(eventID)
```

Finishes a custom timeline event, removing it from the timeline.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetCurrentTime

```lua
currentTime = C_EncounterTimeline.GetCurrentTime()
```

Returns the current timestamp used for rendering the timeline display.

| Returns | Type | Notes |
|---|---|---|
| `currentTime` | `Seconds` |  |

### C_EncounterTimeline.GetEventColor

```lua
color = C_EncounterTimeline.GetEventColor(eventID, overrideTrigger?)
```

Returns the current color used to render timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |
| `overrideTrigger` | [`EncounterEventColorTrigger`](types.md#enumencountereventcolortrigger) | optional |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) |  |

Flags: `RequiresValidTimelineEvent` `SecretWhenEncounterEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventCountBySource

```lua
count = C_EncounterTimeline.GetEventCountBySource(source)
```

Returns the number of present events in the timeline by their source type.

| Argument | Type | Notes |
|---|---|---|
| `source` | [`EncounterTimelineEventSource`](types.md#enumencountertimelineeventsource) |  |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterTimeline.GetEventHighlightTime

```lua
highlightTime = C_EncounterTimeline.GetEventHighlightTime()
```

Returns the duration at which timeline events will be highlighted for imminency.

| Returns | Type | Notes |
|---|---|---|
| `highlightTime` | `Seconds` |  |

### C_EncounterTimeline.GetEventInfo

```lua
info = C_EncounterTimeline.GetEventInfo(eventID)
```

Returns information about a timeline event. This data is generally expected to be static for the lifetime of an event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`EncounterTimelineEventInfo`](#encountertimelineeventinfo) |  |

Flags: `RequiresValidTimelineEvent` `SecretWhenEncounterEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventList

```lua
events = C_EncounterTimeline.GetEventList()
```

Returns an unsorted list of event IDs present in the timeline.

| Returns | Type | Notes |
|---|---|---|
| `events` | `table`&lt;`EncounterTimelineEventID`&gt; |  |

### C_EncounterTimeline.GetEventState

```lua
state = C_EncounterTimeline.GetEventState(eventID)
```

Returns the current state of a timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Returns | Type | Notes |
|---|---|---|
| `state` | [`EncounterTimelineEventState`](types.md#enumencountertimelineeventstate) |  |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventTimeElapsed

```lua
timeElapsed = C_EncounterTimeline.GetEventTimeElapsed(eventID)
```

Returns the elapsed duration of a timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Returns | Type | Notes |
|---|---|---|
| `timeElapsed` | `Seconds` |  |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventTimer

```lua
duration? = C_EncounterTimeline.GetEventTimer(eventID)
```

Returns a Duration object that tracks the elapsed duration of a timeline event. This object tracks the range [0, duration] of the event and automatically pauses its progression based on event state.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` | nilable |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventTimeRemaining

```lua
timeRemaining = C_EncounterTimeline.GetEventTimeRemaining(eventID)
```

Returns the remaining duration of a timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Returns | Type | Notes |
|---|---|---|
| `timeRemaining` | `Seconds` |  |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventTrack

```lua
track, trackSortIndex? = C_EncounterTimeline.GetEventTrack(eventID)
```

Returns information about the position of an event on the timeline.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Returns | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](types.md#enumencountertimelinetrack) |  |
| `trackSortIndex` | `luaIndex` | nilable |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetSortedEventList

```lua
events = C_EncounterTimeline.GetSortedEventList(maxEventCount?, maxEventDuration?, excludeTerminalStates, excludeHiddenEvents)
```

Returns a sorted list of event IDs present in the timeline from shortest to longest remaining durations, meeting the requirements of the specified filters.

| Argument | Type | Notes |
|---|---|---|
| `maxEventCount` | `number` | optional; Maximum number of sorted events to return. |
| `maxEventDuration` | `Seconds` | optional; Maximum duration of sorted events to return. |
| `excludeTerminalStates` | `bool` | default `true`; If false, include events that are terminal states such as Canceled or Finished. |
| `excludeHiddenEvents` | `bool` | default `true`; If false, include events that should be hidden by user configuration, such as events on long tracks when the user has opted to not show long countdowns. |

| Returns | Type | Notes |
|---|---|---|
| `events` | `table`&lt;`EncounterTimelineEventID`&gt; |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetTrackInfo

```lua
trackInfo = C_EncounterTimeline.GetTrackInfo(track)
```

Returns information for a single timeline track.

| Argument | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](types.md#enumencountertimelinetrack) |  |

| Returns | Type | Notes |
|---|---|---|
| `trackInfo` | [`EncounterTimelineTrackInfo`](#encountertimelinetrackinfo) |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetTrackList

```lua
tracks = C_EncounterTimeline.GetTrackList()
```

Returns information about all timeline tracks.

| Returns | Type | Notes |
|---|---|---|
| `tracks` | `table`&lt;[`EncounterTimelineTrackInfo`](#encountertimelinetrackinfo)&gt; |  |

### C_EncounterTimeline.GetTrackMaxEventDuration

```lua
maxEventDuration = C_EncounterTimeline.GetTrackMaxEventDuration(track)
```

Returns the maximum permitted event duration on a single timeline track.

| Argument | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](types.md#enumencountertimelinetrack) |  |

| Returns | Type | Notes |
|---|---|---|
| `maxEventDuration` | `Seconds` |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetTrackType

```lua
trackType = C_EncounterTimeline.GetTrackType(track)
```

Returns the type of a single timeline track.

| Argument | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](types.md#enumencountertimelinetrack) |  |

| Returns | Type | Notes |
|---|---|---|
| `trackType` | [`EncounterTimelineTrackType`](types.md#enumencountertimelinetracktype) |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetViewType

```lua
viewType = C_EncounterTimeline.GetViewType()
```

Returns the current view type of the timeline.

| Returns | Type | Notes |
|---|---|---|
| `viewType` | [`EncounterTimelineViewType`](types.md#enumencountertimelineviewtype) |  |

### C_EncounterTimeline.HasActiveEvents

```lua
hasActiveEvents = C_EncounterTimeline.HasActiveEvents()
```

Returns true if the timeline contains any events in the active state.

| Returns | Type | Notes |
|---|---|---|
| `hasActiveEvents` | `bool` |  |

### C_EncounterTimeline.HasAnyEvents

```lua
hasAnyEvents = C_EncounterTimeline.HasAnyEvents()
```

Returns true if the timeline contains any events in any state.

| Returns | Type | Notes |
|---|---|---|
| `hasAnyEvents` | `bool` |  |

### C_EncounterTimeline.HasPausedEvents

```lua
hasPausedEvents = C_EncounterTimeline.HasPausedEvents()
```

Returns true if the timeline contains any events in the paused state.

| Returns | Type | Notes |
|---|---|---|
| `hasPausedEvents` | `bool` |  |

### C_EncounterTimeline.HasVisibleEvents

```lua
hasVisibleEvents = C_EncounterTimeline.HasVisibleEvents()
```

Returns true if the timeline contains any events that are on visible tracks.

| Returns | Type | Notes |
|---|---|---|
| `hasVisibleEvents` | `bool` |  |

### C_EncounterTimeline.IsEventBlocked

```lua
blocked = C_EncounterTimeline.IsEventBlocked(eventID)
```

Returns true if the event is in a 'blocked' state, where the cast for this event may not occur due to encounter conditions not being met.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Returns | Type | Notes |
|---|---|---|
| `blocked` | `bool` |  |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.IsFeatureAvailable

```lua
isAvailable = C_EncounterTimeline.IsFeatureAvailable()
```

Returns true if the encounter timeline feature is available on this client.

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_EncounterTimeline.IsFeatureEnabled

```lua
isAvailableAndEnabled = C_EncounterTimeline.IsFeatureEnabled()
```

Returns true if the encounter timeline feature has been enabled by the player. This function will always return false if the feature is not available.

| Returns | Type | Notes |
|---|---|---|
| `isAvailableAndEnabled` | `bool` |  |

### C_EncounterTimeline.PauseScriptEvent

```lua
C_EncounterTimeline.PauseScriptEvent(eventID)
```

Pauses a custom timeline event, hiding it from the timeline. A paused event can later be resumed to show it again, or canceled.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.ResumeScriptEvent

```lua
C_EncounterTimeline.ResumeScriptEvent(eventID)
```

Resumes a custom timeline event, showing it on the timeline again if it is currently paused.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `RequiresValidTimelineEvent` `SecretArguments=NotAllowed`

### C_EncounterTimeline.SetEventIconTextures

```lua
C_EncounterTimeline.SetEventIconTextures(eventID, includeIcons, textures)
```

Updates a given vector of texture objects to reference art assets for icons associated with an event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |
| `includeIcons` | [`EncounterEventIconmask`](types.md#enumencountereventiconmask) | Mask to apply to candidate icons. Any icon bits not present in this set will not be assigned to textures. |
| `textures` | `table`&lt;`SimpleTexture`&gt; | Array of texture objects to update. This will change the assigned atlases and alpha values of the region, applying secret aspects to protect the data. |

Flags: `RequiresValidTimelineEvent` `SecretArguments=AllowedWhenUntainted`

### C_EncounterTimeline.SetViewType

```lua
C_EncounterTimeline.SetViewType(viewType)
```

Changes the view type for the timeline. This adjusts track layouts to be more appropriate for a specific mode and optimizes event processing.

| Argument | Type | Notes |
|---|---|---|
| `viewType` | [`EncounterTimelineViewType`](types.md#enumencountertimelineviewtype) |  |

Flags: `SecretArguments=NotAllowed`

## Types

### EncounterTimelineEventFilter

Structure · from [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `maxEventCount` | `number` | nilable; Maximum number of sorted events to return. |
| `maxEventDuration` | `Seconds` | nilable; Maximum duration of sorted events to return. |
| `excludeTerminalStates` | `bool` | default `true`; If false, include events that are terminal states such as Canceled or Finished. |
| `excludeHiddenEvents` | `bool` | default `true`; If false, include events that should be hidden by user configuration, such as events on long tracks when the user has opted to not show long countdowns. |

### EncounterTimelineEventInfo

Structure · from [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `EncounterTimelineEventID` | `NeverSecret`; Instance ID for this event. |
| `source` | [`EncounterTimelineEventSource`](types.md#enumencountertimelineeventsource) | `NeverSecret`; Source that this event came from. |
| `spellName` | `string` | Spell name associated with this event. For script events, this may instead be the contents of the 'overrideName' field if it wasn't empty. |
| `spellID` | `number` | Spell ID associated with this event. |
| `iconFileID` | `fileID` | Icon file ID associated with this event. |
| `duration` | `Seconds` | `NeverSecret`; Base duration of this event at the point that it was queued onto the timeline. |
| `maxQueueDuration` | `Seconds` | `NeverSecret`; Hold duration for this event after it reaches the end of the timeline. During this period, the event will sit in the queued track of the timeline until manually finished or this added duration expires. |
| `icons` | [`EncounterEventIconmask`](types.md#enumencountereventiconmask) | Bitmask of active icon states for this event. |
| `severity` | [`EncounterEventSeverity`](types.md#enumencountereventseverity) | Severity of this event. |
| `isApproximate` | `bool` | If true, this event is an approximation and may not occur exactly when the timeline suggests it will. |

### EncounterTimelineScriptEventRequest

Structure · from [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `iconFileID` | `fileID` |  |
| `duration` | `Seconds` |  |
| `maxQueueDuration` | `Seconds` | default `0` |
| `overrideName` | `stringView` | default `""` |
| `icons` | [`EncounterEventIconmask`](types.md#enumencountereventiconmask) | nilable |
| `severity` | [`EncounterEventSeverity`](types.md#enumencountereventseverity) | default `"Medium"` |
| `paused` | `bool` | default `false` |

### EncounterTimelineTrackInfo

Structure · from [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | [`EncounterTimelineTrack`](types.md#enumencountertimelinetrack) |  |
| `type` | [`EncounterTimelineTrackType`](types.md#enumencountertimelinetracktype) |  |
| `minimumDuration` | `Seconds` | nilable; The exclusive lower bound of durations for events on this track. If zero, this should be treated as an inclusive lower bound. This bound is ignored by the timeline sequence in circumstances where an adjacent Sorted track would exceed its maximum event count, requiring events be pushed 'to the left' by one track. |
| `maximumDuration` | `Seconds` | nilable; The inclusive upper bound of durations for events on this track. |
| `minimumEventIntroDuration` | `Seconds` | nilable; Lower duration bound for events that want to transition onto this track from an Indeterminate position. Events below this duration are artificially kept in the indeterminate track state until they can transition into a later track in the timeline sequence. |
| `minimumEventGapDuration` | `Seconds` | nilable; Minimum duration gap that must exist between two sequential candidate events for this track. If two event durations have a distance under this figure, the later of the two events will be artifically kept in the indeterminate track state until it can transition into a later track in the timeline sequence. |
| `maximumEventCount` | `number` | nilable; The maximum number of events permitted within this track. This only applies to Sorted tracks. |
| `sortDirection` | [`EncounterTimelineEventSortDirection`](types.md#enumencountertimelineeventsortdirection) | nilable; Sort ordering for events within this track. This only applies to Sorted tracks. |
