# C_ColorOverrides

[API index](README.md)

Namespace · 6 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [ColorOverrides](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ColorOverridesDocumentation.lua)

**Functions:** [`ClearColorOverrides`](#c_coloroverridesclearcoloroverrides) · [`GetColorForQuality`](#c_coloroverridesgetcolorforquality) · [`GetColorOverrideInfo`](#c_coloroverridesgetcoloroverrideinfo) · [`GetDefaultColorForQuality`](#c_coloroverridesgetdefaultcolorforquality) · [`RemoveColorOverride`](#c_coloroverridesremovecoloroverride) · [`SetColorOverride`](#c_coloroverridessetcoloroverride)

**Events:** [`COLOR_OVERRIDES_RESET`](events-1.md#color_overrides_reset) · [`COLOR_OVERRIDE_UPDATED`](events-1.md#color_override_updated)

**Types:** [`ColorOverrideInfo`](#coloroverrideinfo)

## Functions

### C_ColorOverrides.ClearColorOverrides

```lua
C_ColorOverrides.ClearColorOverrides()
```

### C_ColorOverrides.GetColorForQuality

```lua
color = C_ColorOverrides.GetColorForQuality(quality)
```

| Argument | Type | Notes |
|---|---|---|
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorOverrides.GetColorOverrideInfo

```lua
overrideInfo? = C_ColorOverrides.GetColorOverrideInfo(overrideType)
```

| Argument | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](types.md#enumcoloroverride) |  |

| Returns | Type | Notes |
|---|---|---|
| `overrideInfo` | [`ColorOverrideInfo`](#coloroverrideinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorOverrides.GetDefaultColorForQuality

```lua
color = C_ColorOverrides.GetDefaultColorForQuality(quality)
```

| Argument | Type | Notes |
|---|---|---|
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorOverrides.RemoveColorOverride

```lua
C_ColorOverrides.RemoveColorOverride(overrideType)
```

| Argument | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](types.md#enumcoloroverride) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorOverrides.SetColorOverride

```lua
C_ColorOverrides.SetColorOverride(overrideType, color)
```

| Argument | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](types.md#enumcoloroverride) |  |
| `color` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ColorOverrideInfo

Structure · from [ColorOverrides](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ColorOverridesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](types.md#enumcoloroverride) |  |
| `overrideColor` | `colorRGB` (`ColorMixin`) |  |
| `overrideColorString` | `string` |  |
