# C_Ping

[API index](README.md)

Namespace · 6 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [PingManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerDocumentation.lua)

**Functions:** [`GetCooldownInfo`](#c_pinggetcooldowninfo) · [`GetDefaultPingOptions`](#c_pinggetdefaultpingoptions) · [`GetTextureKitForType`](#c_pinggettexturekitfortype) · [`IsPingSystemEnabled`](#c_pingispingsystemenabled) · [`SendMacroPing`](#c_pingsendmacroping) · [`TogglePingListener`](#c_pingtogglepinglistener)

**Events:** [`PING_SYSTEM_ERROR`](events-2.md#ping_system_error)

**Types:** [`PingTypeInfo`](#pingtypeinfo)

## Functions

### C_Ping.GetCooldownInfo

```lua
cooldownInfo = C_Ping.GetCooldownInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `cooldownInfo` | [`PingCooldownInfo`](types-2.md#pingcooldowninfo) |  |

### C_Ping.GetDefaultPingOptions

```lua
pingTypes = C_Ping.GetDefaultPingOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `pingTypes` | `table`&lt;[`PingTypeInfo`](#pingtypeinfo)&gt; |  |

### C_Ping.GetTextureKitForType

```lua
uiTextureKitID = C_Ping.GetTextureKitForType(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PingSubjectType`](types.md#enumpingsubjecttype) |  |

| Returns | Type | Notes |
|---|---|---|
| `uiTextureKitID` | `textureKit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Ping.IsPingSystemEnabled

```lua
isEnabled = C_Ping.IsPingSystemEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_Ping.SendMacroPing

```lua
C_Ping.SendMacroPing(macroInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `macroInfo` | [`PingMacroInfo`](types-2.md#pingmacroinfo) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Ping.TogglePingListener

```lua
C_Ping.TogglePingListener(down)
```

| Argument | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## Types

### PingTypeInfo

Structure · from [PingManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `orderIndex` | `number` |  |
| `type` | [`PingSubjectType`](types.md#enumpingsubjecttype) |  |
| `uiTextureKitID` | `textureKit` |  |
