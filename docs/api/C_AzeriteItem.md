# C_AzeriteItem

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [AzeriteItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteItemDocumentation.lua)

**Functions:** [`FindActiveAzeriteItem`](#c_azeriteitemfindactiveazeriteitem) · [`GetAzeriteItemXPInfo`](#c_azeriteitemgetazeriteitemxpinfo) · [`GetPowerLevel`](#c_azeriteitemgetpowerlevel) · [`GetUnlimitedPowerLevel`](#c_azeriteitemgetunlimitedpowerlevel) · [`HasActiveAzeriteItem`](#c_azeriteitemhasactiveazeriteitem) · [`IsAzeriteItem`](#c_azeriteitemisazeriteitem) · [`IsAzeriteItemAtMaxLevel`](#c_azeriteitemisazeriteitematmaxlevel) · [`IsAzeriteItemByID`](#c_azeriteitemisazeriteitembyid) · [`IsAzeriteItemEnabled`](#c_azeriteitemisazeriteitemenabled) · [`IsUnlimitedLevelingUnlocked`](#c_azeriteitemisunlimitedlevelingunlocked)

**Events:** [`AZERITE_ITEM_ENABLED_STATE_CHANGED`](events-1.md#azerite_item_enabled_state_changed) · [`AZERITE_ITEM_EXPERIENCE_CHANGED`](events-1.md#azerite_item_experience_changed) · [`AZERITE_ITEM_POWER_LEVEL_CHANGED`](events-1.md#azerite_item_power_level_changed)

**Types:** [`UnlockedAzeriteEmpoweredItems`](#unlockedazeriteempowereditems)

## Functions

### C_AzeriteItem.FindActiveAzeriteItem

```lua
activeAzeriteItemLocation = C_AzeriteItem.FindActiveAzeriteItem()
```

| Returns | Type | Notes |
|---|---|---|
| `activeAzeriteItemLocation` | `AzeriteItemLocation` (`ItemLocationMixin`) |  |

Flags: `MayReturnNothing`

### C_AzeriteItem.GetAzeriteItemXPInfo

```lua
xp, totalLevelXP = C_AzeriteItem.GetAzeriteItemXPInfo(azeriteItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `xp` | `number` |  |
| `totalLevelXP` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.GetPowerLevel

```lua
powerLevel = C_AzeriteItem.GetPowerLevel(azeriteItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `powerLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.GetUnlimitedPowerLevel

```lua
powerLevel = C_AzeriteItem.GetUnlimitedPowerLevel(azeriteItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `powerLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.HasActiveAzeriteItem

```lua
hasActiveAzeriteItem = C_AzeriteItem.HasActiveAzeriteItem()
```

| Returns | Type | Notes |
|---|---|---|
| `hasActiveAzeriteItem` | `bool` |  |

### C_AzeriteItem.IsAzeriteItem

```lua
isAzeriteItem = C_AzeriteItem.IsAzeriteItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isAzeriteItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.IsAzeriteItemAtMaxLevel

```lua
isAtMax = C_AzeriteItem.IsAzeriteItemAtMaxLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `isAtMax` | `bool` |  |

### C_AzeriteItem.IsAzeriteItemByID

```lua
isAzeriteItem = C_AzeriteItem.IsAzeriteItemByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAzeriteItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.IsAzeriteItemEnabled

```lua
isEnabled = C_AzeriteItem.IsAzeriteItemEnabled(azeriteItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.IsUnlimitedLevelingUnlocked

```lua
isUnlimitedLevelingUnlocked = C_AzeriteItem.IsUnlimitedLevelingUnlocked()
```

| Returns | Type | Notes |
|---|---|---|
| `isUnlimitedLevelingUnlocked` | `bool` |  |

## Types

### UnlockedAzeriteEmpoweredItems

Structure · from [AzeriteItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteItemDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `unlockedItem` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |
| `tierIndex` | `luaIndex` |  |
