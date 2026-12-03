# C_LimitedInput

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [LimitedInput](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LimitedInputDocumentation.lua)

**Functions:** [`LimitedInputAllowed`](#c_limitedinputlimitedinputallowed)

**Types:** [`Enum.LimitedInputType`](#enumlimitedinputtype)

## Functions

### C_LimitedInput.LimitedInputAllowed

```lua
allowed = C_LimitedInput.LimitedInputAllowed(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`LimitedInputType`](#enumlimitedinputtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.LimitedInputType

Enumeration · from [LimitedInput](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LimitedInputDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `MouseMove` | `0` |  |
| `MouseDown` | `1` |  |
| `MouseUp` | `2` |  |
| `MouseWheel` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3
