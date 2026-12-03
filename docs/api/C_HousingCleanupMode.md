# C_HousingCleanupMode

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [HousingCleanupModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCleanupModeUIDocumentation.lua)

**Functions:** [`GetHoveredDecorInfo`](#c_housingcleanupmodegethovereddecorinfo) · [`IsHoveringDecor`](#c_housingcleanupmodeishoveringdecor) · [`RemoveSelectedDecor`](#c_housingcleanupmoderemoveselecteddecor)

**Events:** [`HOUSING_CLEANUP_MODE_HOVERED_TARGET_CHANGED`](events-1.md#housing_cleanup_mode_hovered_target_changed) · [`HOUSING_CLEANUP_MODE_TARGET_SELECTED`](events-1.md#housing_cleanup_mode_target_selected)

**Types:** [`Enum.HousingCleanupModeTargetType`](#enumhousingcleanupmodetargettype)

## Functions

### C_HousingCleanupMode.GetHoveredDecorInfo

```lua
info? = C_HousingCleanupMode.GetHoveredDecorInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingCleanupMode.IsHoveringDecor

```lua
isHoveringDecor = C_HousingCleanupMode.IsHoveringDecor()
```

| Returns | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingCleanupMode.RemoveSelectedDecor

```lua
C_HousingCleanupMode.RemoveSelectedDecor()
```

## Types

### Enum.HousingCleanupModeTargetType

Enumeration · from [HousingCleanupModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCleanupModeUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Decor` | `1` |  |
| `HouseExterior` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2
