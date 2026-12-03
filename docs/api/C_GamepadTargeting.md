# C_GamepadTargeting

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [GamepadTargetingManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamepadTargetingDocumentation.lua)

**Functions:** [`Disable`](#c_gamepadtargetingdisable) · [`Enable`](#c_gamepadtargetingenable) · [`SetFilter`](#c_gamepadtargetingsetfilter)

**Types:** [`Enum.GamepadTargetingFilters`](#enumgamepadtargetingfilters)

## Functions

### C_GamepadTargeting.Disable

```lua
targetAlreadySelected = C_GamepadTargeting.Disable()
```

| Returns | Type | Notes |
|---|---|---|
| `targetAlreadySelected` | `bool` |  |

### C_GamepadTargeting.Enable

```lua
C_GamepadTargeting.Enable()
```

### C_GamepadTargeting.SetFilter

```lua
C_GamepadTargeting.SetFilter(filter)
```

| Argument | Type | Notes |
|---|---|---|
| `filter` | [`GamepadTargetingFilters`](#enumgamepadtargetingfilters) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.GamepadTargetingFilters

Enumeration · from [GamepadTargetingManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamepadTargetingDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Hostile` | `0` |  |
| `Friendly` | `1` |  |
| `All` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2
