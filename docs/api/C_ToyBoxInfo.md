# C_ToyBoxInfo

[API index](README.md)

Namespace · 6 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [ToyBoxInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ToyBoxInfoDocumentation.lua)

**Functions:** [`ClearFanfare`](#c_toyboxinfoclearfanfare) · [`HasAnyToy`](#c_toyboxinfohasanytoy) · [`IsToySourceValid`](#c_toyboxinfoistoysourcevalid) · [`IsUsingDefaultFilters`](#c_toyboxinfoisusingdefaultfilters) · [`NeedsFanfare`](#c_toyboxinfoneedsfanfare) · [`SetDefaultFilters`](#c_toyboxinfosetdefaultfilters)

**Events:** [`NEW_TOY_ADDED`](events-2.md#new_toy_added) · [`TOYS_UPDATED`](events-2.md#toys_updated)

## Functions

### C_ToyBoxInfo.ClearFanfare

```lua
C_ToyBoxInfo.ClearFanfare(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ToyBoxInfo.HasAnyToy

```lua
hasToy = C_ToyBoxInfo.HasAnyToy()
```

| Returns | Type | Notes |
|---|---|---|
| `hasToy` | `bool` |  |

### C_ToyBoxInfo.IsToySourceValid

```lua
isToySourceValid = C_ToyBoxInfo.IsToySourceValid(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isToySourceValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ToyBoxInfo.IsUsingDefaultFilters

```lua
isUsingDefaultFilters = C_ToyBoxInfo.IsUsingDefaultFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_ToyBoxInfo.NeedsFanfare

```lua
needsFanfare = C_ToyBoxInfo.NeedsFanfare(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `needsFanfare` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ToyBoxInfo.SetDefaultFilters

```lua
C_ToyBoxInfo.SetDefaultFilters()
```
