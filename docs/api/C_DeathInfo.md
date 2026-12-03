# C_DeathInfo

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua)

**Functions:** [`GetCorpseMapPosition`](#c_deathinfogetcorpsemapposition) · [`GetDeathReleasePosition`](#c_deathinfogetdeathreleaseposition) · [`GetGraveyardsForMap`](#c_deathinfogetgraveyardsformap) · [`GetSelfResurrectOptions`](#c_deathinfogetselfresurrectoptions) · [`UseSelfResurrectOption`](#c_deathinfouseselfresurrectoption)

**Events:** [`AREA_SPIRIT_HEALER_IN_RANGE`](events-1.md#area_spirit_healer_in_range) · [`AREA_SPIRIT_HEALER_OUT_OF_RANGE`](events-1.md#area_spirit_healer_out_of_range) · [`CEMETERY_PREFERENCE_UPDATED`](events-1.md#cemetery_preference_updated) · [`CONFIRM_XP_LOSS`](events-1.md#confirm_xp_loss) · [`CORPSE_IN_INSTANCE`](events-1.md#corpse_in_instance) · [`CORPSE_IN_RANGE`](events-1.md#corpse_in_range) · [`CORPSE_OUT_OF_RANGE`](events-1.md#corpse_out_of_range) · [`PLAYER_ALIVE`](events-2.md#player_alive) · [`PLAYER_DEAD`](events-2.md#player_dead) · [`PLAYER_SKINNED`](events-2.md#player_skinned) · [`PLAYER_UNGHOST`](events-2.md#player_unghost) · [`REQUEST_CEMETERY_LIST_RESPONSE`](events-2.md#request_cemetery_list_response) · [`RESURRECT_REQUEST`](events-2.md#resurrect_request) · [`SELF_RES_SPELL_CHANGED`](events-2.md#self_res_spell_changed)

**Types:** [`Enum.SelfResurrectOptionType`](#enumselfresurrectoptiontype) · [`GraveyardMapInfo`](#graveyardmapinfo) · [`SelfResurrectOption`](#selfresurrectoption)

## Functions

### C_DeathInfo.GetCorpseMapPosition

```lua
position? = C_DeathInfo.GetCorpseMapPosition(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `position` | `vector2` (`Vector2DMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathInfo.GetDeathReleasePosition

```lua
position? = C_DeathInfo.GetDeathReleasePosition(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `position` | `vector2` (`Vector2DMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathInfo.GetGraveyardsForMap

```lua
graveyards = C_DeathInfo.GetGraveyardsForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `graveyards` | `table`&lt;[`GraveyardMapInfo`](#graveyardmapinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathInfo.GetSelfResurrectOptions

```lua
options = C_DeathInfo.GetSelfResurrectOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `options` | `table`&lt;[`SelfResurrectOption`](#selfresurrectoption)&gt; |  |

Flags: `MayReturnNothing`

### C_DeathInfo.UseSelfResurrectOption

```lua
C_DeathInfo.UseSelfResurrectOption(optionType, id)
```

| Argument | Type | Notes |
|---|---|---|
| `optionType` | [`SelfResurrectOptionType`](#enumselfresurrectoptiontype) |  |
| `id` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.SelfResurrectOptionType

Enumeration · from [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Spell` | `0` |  |
| `Item` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### GraveyardMapInfo

Structure · from [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `textureIndex` | `number` |  |
| `graveyardID` | `number` |  |
| `isGraveyardSelectable` | `bool` |  |

### SelfResurrectOption

Structure · from [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `optionType` | [`SelfResurrectOptionType`](#enumselfresurrectoptiontype) |  |
| `id` | `number` |  |
| `canUse` | `bool` |  |
| `isLimited` | `bool` |  |
| `priority` | `number` |  |
