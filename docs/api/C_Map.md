# C_Map

[API index](README.md)

Namespace · 40 functions on WoW Forever, 40 documented by Blizzard

Blizzard system [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua)

**Functions:** [`CanSetUserWaypointOnMap`](#c_mapcansetuserwaypointonmap) · [`ClearUserWaypoint`](#c_mapclearuserwaypoint) · [`CloseWorldMapInteraction`](#c_mapcloseworldmapinteraction) · [`GetAreaInfo`](#c_mapgetareainfo) · [`GetBestMapForUnit`](#c_mapgetbestmapforunit) · [`GetBountySetMaps`](#c_mapgetbountysetmaps) · [`GetFallbackWorldMapID`](#c_mapgetfallbackworldmapid) · [`GetMapArtBackgroundAtlas`](#c_mapgetmapartbackgroundatlas) · [`GetMapArtHelpTextPosition`](#c_mapgetmaparthelptextposition) · [`GetMapArtID`](#c_mapgetmapartid) · [`GetMapArtLayers`](#c_mapgetmapartlayers) · [`GetMapArtLayerTextures`](#c_mapgetmapartlayertextures) · [`GetMapArtZoneTextPosition`](#c_mapgetmapartzonetextposition) · [`GetMapBannersForMap`](#c_mapgetmapbannersformap) · [`GetMapChildrenInfo`](#c_mapgetmapchildreninfo) · [`GetMapDisplayInfo`](#c_mapgetmapdisplayinfo) · [`GetMapGroupID`](#c_mapgetmapgroupid) · [`GetMapGroupMembersInfo`](#c_mapgetmapgroupmembersinfo) · [`GetMapHighlightInfoAtPosition`](#c_mapgetmaphighlightinfoatposition) · [`GetMapHighlightPulseInfo`](#c_mapgetmaphighlightpulseinfo) · [`GetMapInfo`](#c_mapgetmapinfo) · [`GetMapInfoAtPosition`](#c_mapgetmapinfoatposition) · [`GetMapLevels`](#c_mapgetmaplevels) · [`GetMapLinksForMap`](#c_mapgetmaplinksformap) · [`GetMapPosFromWorldPos`](#c_mapgetmapposfromworldpos) · [`GetMapRectOnMap`](#c_mapgetmaprectonmap) · [`GetMapWorldSize`](#c_mapgetmapworldsize) · [`GetPlayerMapPosition`](#c_mapgetplayermapposition) · [`GetUserWaypoint`](#c_mapgetuserwaypoint) · [`GetUserWaypointFromHyperlink`](#c_mapgetuserwaypointfromhyperlink) · [`GetUserWaypointHyperlink`](#c_mapgetuserwaypointhyperlink) · [`GetUserWaypointPositionForMap`](#c_mapgetuserwaypointpositionformap) · [`GetWorldPosFromMapPos`](#c_mapgetworldposfrommappos) · [`HasUserWaypoint`](#c_maphasuserwaypoint) · [`IsCityMap`](#c_mapiscitymap) · [`IsMapValidForNavBarDropdown`](#c_mapismapvalidfornavbardropdown) · [`MapHasArt`](#c_mapmaphasart) · [`OpenWorldMap`](#c_mapopenworldmap) · [`RequestPreloadMap`](#c_maprequestpreloadmap) · [`SetUserWaypoint`](#c_mapsetuserwaypoint)

**Events:** [`NEW_WMO_CHUNK`](events-2.md#new_wmo_chunk) · [`PLAYER_MAP_CHANGED`](events-2.md#player_map_changed) · [`USER_WAYPOINT_UPDATED`](events-2.md#user_waypoint_updated) · [`WORLD_MAP_OPEN`](events-2.md#world_map_open) · [`ZONE_CHANGED`](events-2.md#zone_changed) · [`ZONE_CHANGED_INDOORS`](events-2.md#zone_changed_indoors) · [`ZONE_CHANGED_NEW_AREA`](events-2.md#zone_changed_new_area)

**Types:** [`MapBannerInfo`](#mapbannerinfo) · [`MapLinkInfo`](#maplinkinfo) · [`UiMapDetails`](#uimapdetails) · [`UiMapGroupMemberInfo`](#uimapgroupmemberinfo) · [`UiMapHighlightInfo`](#uimaphighlightinfo) · [`UiMapLayerInfo`](#uimaplayerinfo)

## Functions

### C_Map.CanSetUserWaypointOnMap

```lua
canSet = C_Map.CanSetUserWaypointOnMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.ClearUserWaypoint

```lua
C_Map.ClearUserWaypoint()
```

### C_Map.CloseWorldMapInteraction

```lua
C_Map.CloseWorldMapInteraction()
```

### C_Map.GetAreaInfo

```lua
name = C_Map.GetAreaInfo(areaID)
```

| Argument | Type | Notes |
|---|---|---|
| `areaID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetBestMapForUnit

```lua
uiMapID? = C_Map.GetBestMapForUnit(unitToken)
```

Only works for the player and party members.

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetBountySetMaps

```lua
mapIDs = C_Map.GetBountySetMaps(bountySetID)
```

| Argument | Type | Notes |
|---|---|---|
| `bountySetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `mapIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetFallbackWorldMapID

```lua
uiMapID = C_Map.GetFallbackWorldMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

### C_Map.GetMapArtBackgroundAtlas

```lua
atlasName = C_Map.GetMapArtBackgroundAtlas(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `atlasName` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtHelpTextPosition

```lua
position = C_Map.GetMapArtHelpTextPosition(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `position` | [`MapCanvasPosition`](types.md#enummapcanvasposition) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtID

```lua
uiMapArtID = C_Map.GetMapArtID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiMapArtID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtLayers

```lua
layerInfo = C_Map.GetMapArtLayers(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `layerInfo` | `table`&lt;[`UiMapLayerInfo`](#uimaplayerinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtLayerTextures

```lua
textures = C_Map.GetMapArtLayerTextures(uiMapID, layerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `layerIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `textures` | `table`&lt;`fileID`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtZoneTextPosition

```lua
position = C_Map.GetMapArtZoneTextPosition(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `position` | [`MapCanvasPosition`](types.md#enummapcanvasposition) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapBannersForMap

```lua
mapBanners = C_Map.GetMapBannersForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `mapBanners` | `table`&lt;[`MapBannerInfo`](#mapbannerinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapChildrenInfo

```lua
info = C_Map.GetMapChildrenInfo(uiMapID, mapType?, allDescendants?)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `mapType` | [`UIMapType`](types-2.md#enumuimaptype) | optional |
| `allDescendants` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`UiMapDetails`](#uimapdetails)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapDisplayInfo

```lua
hideIcons = C_Map.GetMapDisplayInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hideIcons` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapGroupID

```lua
uiMapGroupID = C_Map.GetMapGroupID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiMapGroupID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapGroupMembersInfo

```lua
info = C_Map.GetMapGroupMembersInfo(uiMapGroupID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapGroupID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`UiMapGroupMemberInfo`](#uimapgroupmemberinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapHighlightInfoAtPosition

```lua
fileDataID, atlasID, texturePercentageX, texturePercentageY, textureX, textureY, scrollChildX, scrollChildY = C_Map.GetMapHighlightInfoAtPosition(uiMapID, x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `fileDataID` | `fileID` |  |
| `atlasID` | `textureAtlas` |  |
| `texturePercentageX` | `number` |  |
| `texturePercentageY` | `number` |  |
| `textureX` | `number` |  |
| `textureY` | `number` |  |
| `scrollChildX` | `number` |  |
| `scrollChildY` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapHighlightPulseInfo

```lua
fileDataID, atlasID, texturePercentageX, texturePercentageY, textureX, textureY, scrollChildX, scrollChildY = C_Map.GetMapHighlightPulseInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `fileDataID` | `fileID` |  |
| `atlasID` | `textureAtlas` |  |
| `texturePercentageX` | `number` |  |
| `texturePercentageY` | `number` |  |
| `textureX` | `number` |  |
| `textureY` | `number` |  |
| `scrollChildX` | `number` |  |
| `scrollChildY` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapInfo

```lua
info = C_Map.GetMapInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`UiMapDetails`](#uimapdetails) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapInfoAtPosition

```lua
info = C_Map.GetMapInfoAtPosition(uiMapID, x, y, ignoreZoneMapPositionData?)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |
| `ignoreZoneMapPositionData` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`UiMapDetails`](#uimapdetails) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapLevels

```lua
playerMinLevel, playerMaxLevel, petMinLevel, petMaxLevel = C_Map.GetMapLevels(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `playerMinLevel` | `number` |  |
| `playerMaxLevel` | `number` |  |
| `petMinLevel` | `number` | default `0` |
| `petMaxLevel` | `number` | default `0` |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapLinksForMap

```lua
mapLinks = C_Map.GetMapLinksForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `mapLinks` | `table`&lt;[`MapLinkInfo`](#maplinkinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapPosFromWorldPos

```lua
uiMapID, mapPosition = C_Map.GetMapPosFromWorldPos(continentID, worldPosition, overrideUiMapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `continentID` | `number` |  |
| `worldPosition` | `vector2` (`Vector2DMixin`) |  |
| `overrideUiMapID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `mapPosition` | `vector2` (`Vector2DMixin`) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapRectOnMap

```lua
minX, maxX, minY, maxY = C_Map.GetMapRectOnMap(uiMapID, topUiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `topUiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `minX` | `number` |  |
| `maxX` | `number` |  |
| `minY` | `number` |  |
| `maxY` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapWorldSize

```lua
width, height = C_Map.GetMapWorldSize(uiMapID)
```

Returns the size in yards of the area represented by the map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `width` | `number` |  |
| `height` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetPlayerMapPosition

```lua
position? = C_Map.GetPlayerMapPosition(uiMapID, unitToken)
```

Only works for the player and party members.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `position` | `vector2` (`Vector2DMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetUserWaypoint

```lua
point = C_Map.GetUserWaypoint()
```

| Returns | Type | Notes |
|---|---|---|
| `point` | `UiMapPoint` |  |

Flags: `MayReturnNothing`

### C_Map.GetUserWaypointFromHyperlink

```lua
point = C_Map.GetUserWaypointFromHyperlink(hyperlink)
```

| Argument | Type | Notes |
|---|---|---|
| `hyperlink` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `point` | `UiMapPoint` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetUserWaypointHyperlink

```lua
hyperlink = C_Map.GetUserWaypointHyperlink()
```

| Returns | Type | Notes |
|---|---|---|
| `hyperlink` | `string` |  |

Flags: `MayReturnNothing`

### C_Map.GetUserWaypointPositionForMap

```lua
mapPosition = C_Map.GetUserWaypointPositionForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `mapPosition` | `vector2` (`Vector2DMixin`) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.GetWorldPosFromMapPos

```lua
continentID, worldPosition = C_Map.GetWorldPosFromMapPos(uiMapID, mapPosition)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `mapPosition` | `vector2` (`Vector2DMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `continentID` | `number` |  |
| `worldPosition` | `vector2` (`Vector2DMixin`) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Map.HasUserWaypoint

```lua
hasUserWaypoint = C_Map.HasUserWaypoint()
```

| Returns | Type | Notes |
|---|---|---|
| `hasUserWaypoint` | `bool` |  |

### C_Map.IsCityMap

```lua
isCityMap = C_Map.IsCityMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCityMap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.IsMapValidForNavBarDropdown

```lua
isValid = C_Map.IsMapValidForNavBarDropdown(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.MapHasArt

```lua
hasArt = C_Map.MapHasArt(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasArt` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.OpenWorldMap

```lua
C_Map.OpenWorldMap(uiMapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Map.RequestPreloadMap

```lua
C_Map.RequestPreloadMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.SetUserWaypoint

```lua
wasSet = C_Map.SetUserWaypoint(point)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `UiMapPoint` |  |

| Returns | Type | Notes |
|---|---|---|
| `wasSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### MapBannerInfo

Structure · from [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `name` | `cstring` |  |
| `atlasName` | `string` |  |
| `uiTextureKit` | `textureKit` | nilable |

### MapLinkInfo

Structure · from [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `atlasName` | `string` |  |
| `linkedUiMapID` | `number` |  |

### UiMapDetails

Structure · from [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `name` | `cstring` |  |
| `mapType` | [`UIMapType`](types-2.md#enumuimaptype) |  |
| `parentMapID` | `number` |  |
| `flags` | [`UIMapFlag`](types-2.md#enumuimapflag) |  |

### UiMapGroupMemberInfo

Structure · from [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `relativeHeightIndex` | `number` |  |
| `name` | `cstring` |  |

### UiMapHighlightInfo

Structure · from [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `fileDataID` | `fileID` |  |
| `atlasID` | `textureAtlas` |  |
| `texturePercentageX` | `number` |  |
| `texturePercentageY` | `number` |  |
| `textureX` | `number` |  |
| `textureY` | `number` |  |
| `scrollChildX` | `number` |  |
| `scrollChildY` | `number` |  |

### UiMapLayerInfo

Structure · from [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `layerWidth` | `number` |  |
| `layerHeight` | `number` |  |
| `tileWidth` | `number` |  |
| `tileHeight` | `number` |  |
| `minScale` | `number` |  |
| `maxScale` | `number` |  |
| `additionalZoomSteps` | `number` |  |
