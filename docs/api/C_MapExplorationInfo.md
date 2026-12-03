# C_MapExplorationInfo

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [MapExplorationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapExplorationDocumentation.lua)

**Functions:** [`GetExploredAreaIDsAtPosition`](#c_mapexplorationinfogetexploredareaidsatposition) · [`GetExploredMapTextures`](#c_mapexplorationinfogetexploredmaptextures)

**Events:** [`MAP_EXPLORATION_UPDATED`](events-2.md#map_exploration_updated)

**Types:** [`UiMapExplorationHitRect`](#uimapexplorationhitrect) · [`UiMapExplorationInfo`](#uimapexplorationinfo)

## Functions

### C_MapExplorationInfo.GetExploredAreaIDsAtPosition

```lua
areaID? = C_MapExplorationInfo.GetExploredAreaIDsAtPosition(uiMapID, normalizedPosition)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `normalizedPosition` | `vector2` (`Vector2DMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `areaID` | `table`&lt;`number`&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MapExplorationInfo.GetExploredMapTextures

```lua
overlayInfo = C_MapExplorationInfo.GetExploredMapTextures(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `overlayInfo` | `table`&lt;[`UiMapExplorationInfo`](#uimapexplorationinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

## Types

### UiMapExplorationHitRect

Structure · from [MapExplorationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapExplorationDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `top` | `number` |  |
| `bottom` | `number` |  |
| `left` | `number` |  |
| `right` | `number` |  |

### UiMapExplorationInfo

Structure · from [MapExplorationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapExplorationDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `textureWidth` | `number` |  |
| `textureHeight` | `number` |  |
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |
| `isShownByMouseOver` | `bool` |  |
| `isDrawOnTopLayer` | `bool` |  |
| `fileDataIDs` | `table`&lt;`number`&gt; |  |
| `hitRect` | [`UiMapExplorationHitRect`](#uimapexplorationhitrect) |  |
