# C_InvasionInfo

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [InvasionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InvasionInfoDocumentation.lua)

**Functions:** [`AreInvasionsAvailable`](#c_invasioninfoareinvasionsavailable) · [`GetInvasionForUiMapID`](#c_invasioninfogetinvasionforuimapid) · [`GetInvasionInfo`](#c_invasioninfogetinvasioninfo) · [`GetInvasionTimeLeft`](#c_invasioninfogetinvasiontimeleft)

**Types:** [`InvasionMapInfo`](#invasionmapinfo)

## Functions

### C_InvasionInfo.AreInvasionsAvailable

```lua
areInvasionsAvailable = C_InvasionInfo.AreInvasionsAvailable()
```

Returns true if invasions are active in the same physical area as the player.

| Returns | Type | Notes |
|---|---|---|
| `areInvasionsAvailable` | `bool` |  |

### C_InvasionInfo.GetInvasionForUiMapID

```lua
invasionID? = C_InvasionInfo.GetInvasionForUiMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `invasionID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_InvasionInfo.GetInvasionInfo

```lua
invasionInfo = C_InvasionInfo.GetInvasionInfo(invasionID)
```

| Argument | Type | Notes |
|---|---|---|
| `invasionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `invasionInfo` | [`InvasionMapInfo`](#invasionmapinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_InvasionInfo.GetInvasionTimeLeft

```lua
timeLeftMinutes? = C_InvasionInfo.GetInvasionTimeLeft(invasionID)
```

| Argument | Type | Notes |
|---|---|---|
| `invasionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `timeLeftMinutes` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### InvasionMapInfo

Structure · from [InvasionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InvasionInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `invasionID` | `number` |  |
| `name` | `string` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `atlasName` | `textureAtlas` |  |
| `rewardQuestID` | `number` | nilable |
