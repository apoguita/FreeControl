# C_AlliedRaces

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [AlliedRaces](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AlliedRacesFrameDocumentation.lua)

**Functions:** [`GetAllRacialAbilitiesFromID`](#c_alliedracesgetallracialabilitiesfromid) · [`GetRaceInfoByID`](#c_alliedracesgetraceinfobyid)

**Events:** [`ALLIED_RACE_CLOSE`](events-1.md#allied_race_close) · [`ALLIED_RACE_OPEN`](events-1.md#allied_race_open)

**Types:** [`AlliedRaceInfo`](#alliedraceinfo) · [`AlliedRaceRacialAbility`](#alliedraceracialability)

## Functions

### C_AlliedRaces.GetAllRacialAbilitiesFromID

```lua
allDisplayInfo = C_AlliedRaces.GetAllRacialAbilitiesFromID(raceID)
```

| Argument | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `allDisplayInfo` | `table`&lt;[`AlliedRaceRacialAbility`](#alliedraceracialability)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AlliedRaces.GetRaceInfoByID

```lua
info = C_AlliedRaces.GetRaceInfoByID(raceID)
```

| Argument | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`AlliedRaceInfo`](#alliedraceinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

## Types

### AlliedRaceInfo

Structure · from [AlliedRaces](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AlliedRacesFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |
| `maleModelID` | `number` |  |
| `femaleModelID` | `number` |  |
| `achievementIds` | `table`&lt;`number`&gt; |  |
| `maleName` | `cstring` |  |
| `femaleName` | `cstring` |  |
| `description` | `cstring` |  |
| `raceFileString` | `cstring` |  |
| `crestAtlas` | `textureAtlas` |  |
| `modelBackgroundAtlas` | `textureAtlas` |  |
| `bannerColor` | `colorRGB` (`ColorMixin`) |  |

### AlliedRaceRacialAbility

Structure · from [AlliedRaces](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AlliedRacesFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |
| `name` | `cstring` |  |
| `icon` | `fileID` |  |
