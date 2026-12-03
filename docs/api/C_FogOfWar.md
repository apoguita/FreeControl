# C_FogOfWar

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [FogOfWar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FogOfWarDocumentation.lua)

**Functions:** [`GetFogOfWarForMap`](#c_fogofwargetfogofwarformap) · [`GetFogOfWarInfo`](#c_fogofwargetfogofwarinfo)

**Events:** [`FOG_OF_WAR_UPDATED`](events-1.md#fog_of_war_updated)

**Types:** [`FogOfWarInfo`](#fogofwarinfo)

## Functions

### C_FogOfWar.GetFogOfWarForMap

```lua
fogOfWarID? = C_FogOfWar.GetFogOfWarForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `fogOfWarID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_FogOfWar.GetFogOfWarInfo

```lua
fogOfWarInfo? = C_FogOfWar.GetFogOfWarInfo(fogOfWarID)
```

| Argument | Type | Notes |
|---|---|---|
| `fogOfWarID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `fogOfWarInfo` | [`FogOfWarInfo`](#fogofwarinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### FogOfWarInfo

Structure · from [FogOfWar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FogOfWarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `fogOfWarID` | `number` |  |
| `backgroundAtlas` | `textureAtlas` |  |
| `maskAtlas` | `textureAtlas` |  |
| `maskScalar` | `number` |  |
