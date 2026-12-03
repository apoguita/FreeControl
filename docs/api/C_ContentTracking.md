# C_ContentTracking

[API index](README.md)

Namespace · 18 functions on WoW Forever, 18 documented by Blizzard

Blizzard system [ContentTracking](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingDocumentation.lua)

**Functions:** [`GetBestMapForTrackable`](#c_contenttrackinggetbestmapfortrackable) · [`GetCollectableSourceTrackingEnabled`](#c_contenttrackinggetcollectablesourcetrackingenabled) · [`GetCollectableSourceTypes`](#c_contenttrackinggetcollectablesourcetypes) · [`GetCurrentTrackingTarget`](#c_contenttrackinggetcurrenttrackingtarget) · [`GetEncounterTrackingInfo`](#c_contenttrackinggetencountertrackinginfo) · [`GetNextWaypointForTrackable`](#c_contenttrackinggetnextwaypointfortrackable) · [`GetObjectiveText`](#c_contenttrackinggetobjectivetext) · [`GetTitle`](#c_contenttrackinggettitle) · [`GetTrackablesOnMap`](#c_contenttrackinggettrackablesonmap) · [`GetTrackedIDs`](#c_contenttrackinggettrackedids) · [`GetVendorTrackingInfo`](#c_contenttrackinggetvendortrackinginfo) · [`GetWaypointText`](#c_contenttrackinggetwaypointtext) · [`IsNavigable`](#c_contenttrackingisnavigable) · [`IsTrackable`](#c_contenttrackingistrackable) · [`IsTracking`](#c_contenttrackingistracking) · [`StartTracking`](#c_contenttrackingstarttracking) · [`StopTracking`](#c_contenttrackingstoptracking) · [`ToggleTracking`](#c_contenttrackingtoggletracking)

**Events:** [`CONTENT_TRACKING_IS_ENABLED_UPDATE`](events-1.md#content_tracking_is_enabled_update) · [`CONTENT_TRACKING_LIST_UPDATE`](events-1.md#content_tracking_list_update) · [`CONTENT_TRACKING_UPDATE`](events-1.md#content_tracking_update) · [`TRACKABLE_INFO_UPDATE`](events-2.md#trackable_info_update) · [`TRACKING_TARGET_INFO_UPDATE`](events-2.md#tracking_target_info_update)

## Functions

### C_ContentTracking.GetBestMapForTrackable

```lua
result, mapID? = C_ContentTracking.GetBestMapForTrackable(trackableType, trackableID, ignoreWaypoint)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `trackableID` | `number` |  |
| `ignoreWaypoint` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ContentTrackingResult`](types.md#enumcontenttrackingresult) |  |
| `mapID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetCollectableSourceTrackingEnabled

```lua
isEnabled = C_ContentTracking.GetCollectableSourceTrackingEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_ContentTracking.GetCollectableSourceTypes

```lua
collectableSourceTypes = C_ContentTracking.GetCollectableSourceTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `collectableSourceTypes` | `table`&lt;[`ContentTrackingType`](types.md#enumcontenttrackingtype)&gt; |  |

### C_ContentTracking.GetCurrentTrackingTarget

```lua
targetType, targetID = C_ContentTracking.GetCurrentTrackingTarget(type, id)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `targetType` | [`ContentTrackingTargetType`](types.md#enumcontenttrackingtargettype) |  |
| `targetID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetEncounterTrackingInfo

```lua
trackingInfo = C_ContentTracking.GetEncounterTrackingInfo(journalEncounterID)
```

| Argument | Type | Notes |
|---|---|---|
| `journalEncounterID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `trackingInfo` | [`EncounterTrackingInfo`](types.md#encountertrackinginfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetNextWaypointForTrackable

```lua
result, mapInfo? = C_ContentTracking.GetNextWaypointForTrackable(trackableType, trackableID, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `trackableID` | `number` |  |
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ContentTrackingResult`](types.md#enumcontenttrackingresult) |  |
| `mapInfo` | [`ContentTrackingMapInfo`](types.md#contenttrackingmapinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetObjectiveText

```lua
objectiveText = C_ContentTracking.GetObjectiveText(targetType, targetID, includeHyperlinks)
```

| Argument | Type | Notes |
|---|---|---|
| `targetType` | [`ContentTrackingTargetType`](types.md#enumcontenttrackingtargettype) |  |
| `targetID` | `number` |  |
| `includeHyperlinks` | `bool` | default `true` |

| Returns | Type | Notes |
|---|---|---|
| `objectiveText` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetTitle

```lua
title = C_ContentTracking.GetTitle(trackableType, trackableID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `trackableID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `title` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetTrackablesOnMap

```lua
result, trackableMapInfos = C_ContentTracking.GetTrackablesOnMap(trackableType, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ContentTrackingResult`](types.md#enumcontenttrackingresult) |  |
| `trackableMapInfos` | `table`&lt;[`ContentTrackingMapInfo`](types.md#contenttrackingmapinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetTrackedIDs

```lua
entryIDs = C_ContentTracking.GetTrackedIDs(trackableType)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `entryIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetVendorTrackingInfo

```lua
vendorTrackingInfo = C_ContentTracking.GetVendorTrackingInfo(collectableEntryID)
```

| Argument | Type | Notes |
|---|---|---|
| `collectableEntryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `vendorTrackingInfo` | [`VendorTrackingInfo`](types-2.md#vendortrackinginfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetWaypointText

```lua
waypointText = C_ContentTracking.GetWaypointText(trackableType, trackableID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `trackableID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `waypointText` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.IsNavigable

```lua
result, isNavigable = C_ContentTracking.IsNavigable(trackableType, trackableID)
```

If successful, returns if the trackable is either on your current map, or if we're able to determine a route to that map from your location via waypoints.

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `trackableID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ContentTrackingResult`](types.md#enumcontenttrackingresult) |  |
| `isNavigable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.IsTrackable

```lua
isTrackable = C_ContentTracking.IsTrackable(type, id)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTrackable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.IsTracking

```lua
isTracking = C_ContentTracking.IsTracking(type, id)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTracking` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.StartTracking

```lua
error? = C_ContentTracking.StartTracking(type, id)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `error` | [`ContentTrackingError`](types.md#enumcontenttrackingerror) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.StopTracking

```lua
C_ContentTracking.StopTracking(type, id, stopType)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `id` | `number` |  |
| `stopType` | [`ContentTrackingStopType`](types.md#enumcontenttrackingstoptype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.ToggleTracking

```lua
error? = C_ContentTracking.ToggleTracking(type, id, stopType)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `id` | `number` |  |
| `stopType` | [`ContentTrackingStopType`](types.md#enumcontenttrackingstoptype) |  |

| Returns | Type | Notes |
|---|---|---|
| `error` | [`ContentTrackingError`](types.md#enumcontenttrackingerror) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`
