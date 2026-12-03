# C_VignetteInfo

[API index](README.md)

Namespace · 6 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [Vignette](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VignetteInfoDocumentation.lua)

**Functions:** [`FindBestUniqueVignette`](#c_vignetteinfofindbestuniquevignette) · [`GetHealthPercent`](#c_vignetteinfogethealthpercent) · [`GetRecommendedGroupSize`](#c_vignetteinfogetrecommendedgroupsize) · [`GetVignetteInfo`](#c_vignetteinfogetvignetteinfo) · [`GetVignettePosition`](#c_vignetteinfogetvignetteposition) · [`GetVignettes`](#c_vignetteinfogetvignettes)

**Events:** [`VIGNETTES_UPDATED`](events-2.md#vignettes_updated) · [`VIGNETTE_MINIMAP_UPDATED`](events-2.md#vignette_minimap_updated)

**Types:** [`VignetteInfo`](#vignetteinfo)

## Functions

### C_VignetteInfo.FindBestUniqueVignette

```lua
bestUniqueVignetteIndex? = C_VignetteInfo.FindBestUniqueVignette(vignetteGUIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUIDs` | `table`&lt;`WOWGUID`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `bestUniqueVignetteIndex` | `luaIndex` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetHealthPercent

```lua
healthPct? = C_VignetteInfo.GetHealthPercent(vignetteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `healthPct` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetRecommendedGroupSize

```lua
minGroupSize, maxGroupSize = C_VignetteInfo.GetRecommendedGroupSize(vignetteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `minGroupSize` | `number` |  |
| `maxGroupSize` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetVignetteInfo

```lua
vignetteInfo? = C_VignetteInfo.GetVignetteInfo(vignetteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `vignetteInfo` | [`VignetteInfo`](#vignetteinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetVignettePosition

```lua
vignettePosition, vignetteFacing? = C_VignetteInfo.GetVignettePosition(vignetteGUID, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `vignettePosition` | `vector2` (`Vector2DMixin`) |  |
| `vignetteFacing` | `number` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetVignettes

```lua
vignetteGUIDs = C_VignetteInfo.GetVignettes()
```

| Returns | Type | Notes |
|---|---|---|
| `vignetteGUIDs` | `table`&lt;`WOWGUID`&gt; |  |

## Types

### VignetteInfo

Structure · from [Vignette](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VignetteInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |
| `objectGUID` | `WOWGUID` |  |
| `name` | `cstring` |  |
| `isDead` | `bool` |  |
| `onWorldMap` | `bool` |  |
| `zoneInfiniteAOI` | `bool` |  |
| `onMinimap` | `bool` |  |
| `isUnique` | `bool` |  |
| `inFogOfWar` | `bool` |  |
| `atlasName` | `textureAtlas` |  |
| `hasTooltip` | `bool` |  |
| `vignetteID` | `number` |  |
| `type` | [`VignetteType`](types-2.md#enumvignettetype) |  |
| `rewardQuestID` | `number` |  |
| `tooltipWidgetSet` | `number` | nilable |
| `iconWidgetSet` | `number` | nilable |
| `addPaddingAboveTooltipWidgets` | `bool` | nilable |
| `mapPin` | [`UIMapPinInfo`](types-2.md#uimappininfo) | nilable |
| `objectiveType` | [`VignetteObjectiveType`](types-2.md#enumvignetteobjectivetype) | nilable |
