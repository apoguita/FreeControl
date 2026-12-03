# C_AreaPoiInfo

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [AreaPoiInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AreaPoiInfoDocumentation.lua)

**Functions:** [`GetAreaPOIForMap`](#c_areapoiinfogetareapoiformap) · [`GetAreaPOIInfo`](#c_areapoiinfogetareapoiinfo) · [`GetAreaPOISecondsLeft`](#c_areapoiinfogetareapoisecondsleft) · [`GetDelvesForMap`](#c_areapoiinfogetdelvesformap) · [`GetDragonridingRacesForMap`](#c_areapoiinfogetdragonridingracesformap) · [`GetEventsForMap`](#c_areapoiinfogeteventsformap) · [`GetQuestHubsForMap`](#c_areapoiinfogetquesthubsformap) · [`IsAreaPOITimed`](#c_areapoiinfoisareapoitimed)

**Events:** [`AREA_POIS_UPDATED`](events-1.md#area_pois_updated)

**Types:** [`AreaPOIInfo`](#areapoiinfo)

## Functions

### C_AreaPoiInfo.GetAreaPOIForMap

```lua
areaPoiIDs = C_AreaPoiInfo.GetAreaPOIForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetAreaPOIInfo

```lua
poiInfo = C_AreaPoiInfo.GetAreaPOIInfo(uiMapID?, areaPoiID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` | optional |
| `areaPoiID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `poiInfo` | [`AreaPOIInfo`](#areapoiinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetAreaPOISecondsLeft

```lua
secondsLeft = C_AreaPoiInfo.GetAreaPOISecondsLeft(areaPoiID)
```

Returns the number of seconds until the POI expires.

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `secondsLeft` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetDelvesForMap

```lua
areaPoiIDs = C_AreaPoiInfo.GetDelvesForMap(uiMapID)
```

Returns all area POIInfos flagged as delves for the given map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetDragonridingRacesForMap

```lua
areaPoiIDs = C_AreaPoiInfo.GetDragonridingRacesForMap(uiMapID)
```

Returns all area POIInfos flagged as dragonriding races for the given map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetEventsForMap

```lua
areaPoiIDs = C_AreaPoiInfo.GetEventsForMap(uiMapID)
```

Returns all area POIInfos flagged as events for the given map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetQuestHubsForMap

```lua
areaPoiIDs = C_AreaPoiInfo.GetQuestHubsForMap(uiMapID)
```

Returns all area POIInfos flagged as quest hubs for the given map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.IsAreaPOITimed

```lua
isTimed, hideTimerInTooltip? = C_AreaPoiInfo.IsAreaPOITimed(areaPoiID)
```

This statically determines if the POI is timed, GetAreaPOITimeLeft retrieves the value from the server and may return nothing for long intervals

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTimed` | `bool` |  |
| `hideTimerInTooltip` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AreaPOIInfo

Structure · from [AreaPoiInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AreaPoiInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `description` | `cstring` | nilable |
| `linkedUiMapID` | `number` | nilable |
| `textureIndex` | `number` | nilable |
| `tooltipWidgetSet` | `number` | nilable |
| `iconWidgetSet` | `number` | nilable |
| `atlasName` | `string` | nilable |
| `uiTextureKit` | `textureKit` | nilable |
| `shouldGlow` | `bool` |  |
| `factionID` | `number` | nilable |
| `isPrimaryMapForPOI` | `bool` |  |
| `isAlwaysOnFlightmap` | `bool` |  |
| `addPaddingAboveTooltipWidgets` | `bool` | nilable |
| `highlightWorldQuestsOnHover` | `bool` |  |
| `highlightVignettesOnHover` | `bool` |  |
| `isCurrentEvent` | `bool` |  |
| `isSuppressible` | `bool` |  |
| `isLocked` | `bool` | default `false` |
