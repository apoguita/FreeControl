# C_BlizzCon2026

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [BlizzCon2026Scripts](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlizzCon2026Documentation.lua)

**Functions:** [`GetExperience`](#c_blizzcon2026getexperience) · [`IsActive`](#c_blizzcon2026isactive) · [`IsColdSwapFeatureEnabled`](#c_blizzcon2026iscoldswapfeatureenabled) · [`SetExperience`](#c_blizzcon2026setexperience)

**Events:** [`BC_26_COLD_SWAP_FEATURE_ENABLED_CHANGED`](events-1.md#bc_26_cold_swap_feature_enabled_changed) · [`BC_26_EXPERIENCE_CHANGED`](events-1.md#bc_26_experience_changed)

**Types:** [`Enum.Bc26Experience`](#enumbc26experience)

## Functions

### C_BlizzCon2026.GetExperience

```lua
experience = C_BlizzCon2026.GetExperience()
```

| Returns | Type | Notes |
|---|---|---|
| `experience` | [`Bc26Experience`](#enumbc26experience) |  |

### C_BlizzCon2026.IsActive

```lua
isActive = C_BlizzCon2026.IsActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### C_BlizzCon2026.IsColdSwapFeatureEnabled

```lua
isEnabled = C_BlizzCon2026.IsColdSwapFeatureEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_BlizzCon2026.SetExperience

```lua
C_BlizzCon2026.SetExperience(experience)
```

| Argument | Type | Notes |
|---|---|---|
| `experience` | [`Bc26Experience`](#enumbc26experience) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.Bc26Experience

Enumeration · from [BlizzCon2026Scripts](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlizzCon2026Documentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Skyborne` | `0` |  |
| `Dungeon` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1
