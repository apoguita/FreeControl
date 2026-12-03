# C_DeathRecap

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [DeathRecap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathRecapDocumentation.lua)

**Functions:** [`GetRecapEvents`](#c_deathrecapgetrecapevents) · [`GetRecapLink`](#c_deathrecapgetrecaplink) · [`GetRecapMaxHealth`](#c_deathrecapgetrecapmaxhealth) · [`HasRecapEvents`](#c_deathrecaphasrecapevents)

**Types:** [`DeathRecapEventInfo`](#deathrecapeventinfo)

## Functions

### C_DeathRecap.GetRecapEvents

```lua
events = C_DeathRecap.GetRecapEvents(recapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recapID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `events` | `table`&lt;[`DeathRecapEventInfo`](#deathrecapeventinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathRecap.GetRecapLink

```lua
link = C_DeathRecap.GetRecapLink(recapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recapID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `link` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathRecap.GetRecapMaxHealth

```lua
maxHealth = C_DeathRecap.GetRecapMaxHealth(recapID?)
```

Returns the max health for the unit that died in the provided death recap.

| Argument | Type | Notes |
|---|---|---|
| `recapID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `maxHealth` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathRecap.HasRecapEvents

```lua
hasEvents = C_DeathRecap.HasRecapEvents(recapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recapID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `hasEvents` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### DeathRecapEventInfo

Structure · from [DeathRecap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathRecapDocumentation.lua)
