# C_IncomingSummon

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [IncomingSummon](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IncomingSummonDocumentation.lua)

**Functions:** [`HasIncomingSummon`](#c_incomingsummonhasincomingsummon) · [`IncomingSummonStatus`](#c_incomingsummonincomingsummonstatus)

**Types:** [`Enum.SummonStatus`](#enumsummonstatus)

## Functions

### C_IncomingSummon.HasIncomingSummon

```lua
summon = C_IncomingSummon.HasIncomingSummon(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `summon` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_IncomingSummon.IncomingSummonStatus

```lua
status = C_IncomingSummon.IncomingSummonStatus(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `status` | [`SummonStatus`](#enumsummonstatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.SummonStatus

Enumeration · from [IncomingSummon](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IncomingSummonDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Pending` | `1` |  |
| `Accepted` | `2` |  |
| `Declined` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3
