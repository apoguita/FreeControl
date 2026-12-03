# C_Minimap

[API index](README.md)

Namespace · 23 functions on WoW Forever, 23 documented by Blizzard

Blizzard system [Minimap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapDocumentation.lua)

**Functions:** [`CanTrackBattlePets`](#c_minimapcantrackbattlepets) · [`ClearAllTracking`](#c_minimapclearalltracking) · [`ClearMinimapInsetInfo`](#c_minimapclearminimapinsetinfo) · [`GetDefaultTrackingValue`](#c_minimapgetdefaulttrackingvalue) · [`GetDrawGroundTextures`](#c_minimapgetdrawgroundtextures) · [`GetNumQuestPOIWorldEffects`](#c_minimapgetnumquestpoiworldeffects) · [`GetNumTrackingTypes`](#c_minimapgetnumtrackingtypes) · [`GetPOITextureCoords`](#c_minimapgetpoitexturecoords) · [`GetTrackingFilter`](#c_minimapgettrackingfilter) · [`GetTrackingInfo`](#c_minimapgettrackinginfo) · [`GetUiMapID`](#c_minimapgetuimapid) · [`GetViewRadius`](#c_minimapgetviewradius) · [`IsFilteredOut`](#c_minimapisfilteredout) · [`IsInsideQuestBlob`](#c_minimapisinsidequestblob) · [`IsRotateMinimapIgnored`](#c_minimapisrotateminimapignored) · [`IsTrackingAccountCompletedQuests`](#c_minimapistrackingaccountcompletedquests) · [`IsTrackingBattlePets`](#c_minimapistrackingbattlepets) · [`IsTrackingHiddenQuests`](#c_minimapistrackinghiddenquests) · [`SetDrawGroundTextures`](#c_minimapsetdrawgroundtextures) · [`SetIgnoreRotateMinimap`](#c_minimapsetignorerotateminimap) · [`SetMinimapInsetInfo`](#c_minimapsetminimapinsetinfo) · [`SetTracking`](#c_minimapsettracking) · [`ShouldUseHybridMinimap`](#c_minimapshouldusehybridminimap)

**Events:** [`MINIMAP_PING`](events-2.md#minimap_ping) · [`MINIMAP_UPDATE_TRACKING`](events-2.md#minimap_update_tracking) · [`MINIMAP_UPDATE_ZOOM`](events-2.md#minimap_update_zoom) · [`PLAYER_INSIDE_QUEST_BLOB_STATE_CHANGED`](events-2.md#player_inside_quest_blob_state_changed)

**Types:** [`MinimapScriptTrackingFilter`](#minimapscripttrackingfilter) · [`MinimapScriptTrackingInfo`](#minimapscripttrackinginfo)

## Functions

### C_Minimap.CanTrackBattlePets

```lua
CanTrackBattlePets = C_Minimap.CanTrackBattlePets()
```

| Returns | Type | Notes |
|---|---|---|
| `CanTrackBattlePets` | `bool` |  |

### C_Minimap.ClearAllTracking

```lua
C_Minimap.ClearAllTracking()
```

### C_Minimap.ClearMinimapInsetInfo

```lua
C_Minimap.ClearMinimapInsetInfo()
```

### C_Minimap.GetDefaultTrackingValue

```lua
defaultValue = C_Minimap.GetDefaultTrackingValue(filterType)
```

| Argument | Type | Notes |
|---|---|---|
| `filterType` | [`MinimapTrackingFilter`](types.md#enumminimaptrackingfilter) |  |

| Returns | Type | Notes |
|---|---|---|
| `defaultValue` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetDrawGroundTextures

```lua
draw = C_Minimap.GetDrawGroundTextures()
```

| Returns | Type | Notes |
|---|---|---|
| `draw` | `bool` |  |

### C_Minimap.GetNumQuestPOIWorldEffects

```lua
worldEffectCount = C_Minimap.GetNumQuestPOIWorldEffects()
```

| Returns | Type | Notes |
|---|---|---|
| `worldEffectCount` | `number` |  |

### C_Minimap.GetNumTrackingTypes

```lua
numTrackingTypes = C_Minimap.GetNumTrackingTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `numTrackingTypes` | `number` |  |

### C_Minimap.GetPOITextureCoords

```lua
textureCoordsX, textureCoordsY, textureCoordsZ, textureCoordsW = C_Minimap.GetPOITextureCoords(index?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `textureCoordsX` | `number` |  |
| `textureCoordsY` | `number` |  |
| `textureCoordsZ` | `number` |  |
| `textureCoordsW` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetTrackingFilter

```lua
trackingType = C_Minimap.GetTrackingFilter(spellIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `trackingType` | [`MinimapScriptTrackingFilter`](#minimapscripttrackingfilter) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetTrackingInfo

```lua
trackingInfo? = C_Minimap.GetTrackingInfo(spellIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `trackingInfo` | [`MinimapScriptTrackingInfo`](#minimapscripttrackinginfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetUiMapID

```lua
uiMapID? = C_Minimap.GetUiMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` | nilable |

### C_Minimap.GetViewRadius

```lua
yards = C_Minimap.GetViewRadius()
```

| Returns | Type | Notes |
|---|---|---|
| `yards` | `number` |  |

### C_Minimap.IsFilteredOut

```lua
isFiltered = C_Minimap.IsFilteredOut(filterType)
```

| Argument | Type | Notes |
|---|---|---|
| `filterType` | [`MinimapTrackingFilter`](types.md#enumminimaptrackingfilter) |  |

| Returns | Type | Notes |
|---|---|---|
| `isFiltered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.IsInsideQuestBlob

```lua
isInside = C_Minimap.IsInsideQuestBlob(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.IsRotateMinimapIgnored

```lua
isIgnored = C_Minimap.IsRotateMinimapIgnored()
```

| Returns | Type | Notes |
|---|---|---|
| `isIgnored` | `bool` |  |

### C_Minimap.IsTrackingAccountCompletedQuests

```lua
IsTrackingAccountCompletedQuests = C_Minimap.IsTrackingAccountCompletedQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `IsTrackingAccountCompletedQuests` | `bool` |  |

### C_Minimap.IsTrackingBattlePets

```lua
isTrackingBattlePets = C_Minimap.IsTrackingBattlePets()
```

| Returns | Type | Notes |
|---|---|---|
| `isTrackingBattlePets` | `bool` |  |

### C_Minimap.IsTrackingHiddenQuests

```lua
isTrackingHiddenQuests = C_Minimap.IsTrackingHiddenQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `isTrackingHiddenQuests` | `bool` |  |

### C_Minimap.SetDrawGroundTextures

```lua
C_Minimap.SetDrawGroundTextures(draw)
```

| Argument | Type | Notes |
|---|---|---|
| `draw` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.SetIgnoreRotateMinimap

```lua
C_Minimap.SetIgnoreRotateMinimap(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.SetMinimapInsetInfo

```lua
C_Minimap.SetMinimapInsetInfo(minAngle, maxAngle, scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `minAngle` | `number` |  |
| `maxAngle` | `number` |  |
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.SetTracking

```lua
C_Minimap.SetTracking(index, on)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `on` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.ShouldUseHybridMinimap

```lua
shouldUse = C_Minimap.ShouldUseHybridMinimap()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldUse` | `bool` |  |

## Types

### MinimapScriptTrackingFilter

Structure · from [Minimap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable |
| `filterID` | [`MinimapTrackingFilter`](types.md#enumminimaptrackingfilter) | nilable |

### MinimapScriptTrackingInfo

Structure · from [Minimap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `texture` | `fileID` |  |
| `active` | `bool` |  |
| `type` | `cstring` |  |
| `subType` | `number` |  |
| `spellID` | `number` | nilable |
