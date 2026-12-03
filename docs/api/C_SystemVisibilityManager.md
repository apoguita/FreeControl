# C_SystemVisibilityManager

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [UISystemVisibilityManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UISystemVisibilityManagerDocumentation.lua)

**Functions:** [`IsSystemVisible`](#c_systemvisibilitymanagerissystemvisible)

**Events:** [`SYSTEM_VISIBILITY_CHANGED`](events-2.md#system_visibility_changed)

**Types:** [`Enum.UISystemType`](#enumuisystemtype)

## Functions

### C_SystemVisibilityManager.IsSystemVisible

```lua
visible = C_SystemVisibilityManager.IsSystemVisible(system)
```

| Argument | Type | Notes |
|---|---|---|
| `system` | [`UISystemType`](#enumuisystemtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.UISystemType

Enumeration · from [UISystemVisibilityManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UISystemVisibilityManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InGameNavigation` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0
