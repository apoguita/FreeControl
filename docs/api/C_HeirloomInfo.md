# C_HeirloomInfo

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [HeirloomInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HeirloomInfoDocumentation.lua)

**Functions:** [`AreAllCollectionFiltersChecked`](#c_heirloominfoareallcollectionfilterschecked) · [`AreAllSourceFiltersChecked`](#c_heirloominfoareallsourcefilterschecked) · [`HeirloomsAvailable`](#c_heirloominfoheirloomsavailable) · [`IsHeirloomSourceValid`](#c_heirloominfoisheirloomsourcevalid) · [`IsUsingDefaultFilters`](#c_heirloominfoisusingdefaultfilters) · [`SetAllCollectionFilters`](#c_heirloominfosetallcollectionfilters) · [`SetAllSourceFilters`](#c_heirloominfosetallsourcefilters) · [`SetDefaultFilters`](#c_heirloominfosetdefaultfilters)

**Events:** [`HEIRLOOMS_UPDATED`](events-1.md#heirlooms_updated) · [`HEIRLOOM_UPGRADE_TARGETING_CHANGED`](events-1.md#heirloom_upgrade_targeting_changed)

## Functions

### C_HeirloomInfo.AreAllCollectionFiltersChecked

```lua
areAllCollectionFiltersChecked = C_HeirloomInfo.AreAllCollectionFiltersChecked()
```

| Returns | Type | Notes |
|---|---|---|
| `areAllCollectionFiltersChecked` | `bool` |  |

### C_HeirloomInfo.AreAllSourceFiltersChecked

```lua
areAllSourceFiltersChecked = C_HeirloomInfo.AreAllSourceFiltersChecked()
```

| Returns | Type | Notes |
|---|---|---|
| `areAllSourceFiltersChecked` | `bool` |  |

### C_HeirloomInfo.HeirloomsAvailable

```lua
areHeirloomsAvailable = C_HeirloomInfo.HeirloomsAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `areHeirloomsAvailable` | `bool` |  |

### C_HeirloomInfo.IsHeirloomSourceValid

```lua
isHeirloomSourceValid = C_HeirloomInfo.IsHeirloomSourceValid(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHeirloomSourceValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HeirloomInfo.IsUsingDefaultFilters

```lua
isUsingDefaultFilters = C_HeirloomInfo.IsUsingDefaultFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_HeirloomInfo.SetAllCollectionFilters

```lua
C_HeirloomInfo.SetAllCollectionFilters(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HeirloomInfo.SetAllSourceFilters

```lua
C_HeirloomInfo.SetAllSourceFilters(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HeirloomInfo.SetDefaultFilters

```lua
C_HeirloomInfo.SetDefaultFilters()
```
