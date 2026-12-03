# C_AzeriteEmpoweredItem

[API index](README.md)

Namespace · 18 functions on WoW Forever, 18 documented by Blizzard

Blizzard system [AzeriteEmpoweredItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEmpoweredItemDocumentation.lua)

**Functions:** [`CanSelectPower`](#c_azeriteempowereditemcanselectpower) · [`ConfirmAzeriteEmpoweredItemRespec`](#c_azeriteempowereditemconfirmazeriteempowereditemrespec) · [`GetAllTierInfo`](#c_azeriteempowereditemgetalltierinfo) · [`GetAllTierInfoByItemID`](#c_azeriteempowereditemgetalltierinfobyitemid) · [`GetAzeriteEmpoweredItemRespecCost`](#c_azeriteempowereditemgetazeriteempowereditemrespeccost) · [`GetPowerInfo`](#c_azeriteempowereditemgetpowerinfo) · [`GetPowerText`](#c_azeriteempowereditemgetpowertext) · [`GetSpecsForPower`](#c_azeriteempowereditemgetspecsforpower) · [`HasAnyUnselectedPowers`](#c_azeriteempowereditemhasanyunselectedpowers) · [`HasBeenViewed`](#c_azeriteempowereditemhasbeenviewed) · [`IsAzeriteEmpoweredItem`](#c_azeriteempowereditemisazeriteempowereditem) · [`IsAzeriteEmpoweredItemByID`](#c_azeriteempowereditemisazeriteempowereditembyid) · [`IsAzeritePreviewSourceDisplayable`](#c_azeriteempowereditemisazeritepreviewsourcedisplayable) · [`IsHeartOfAzerothEquipped`](#c_azeriteempowereditemisheartofazerothequipped) · [`IsPowerAvailableForSpec`](#c_azeriteempowereditemispoweravailableforspec) · [`IsPowerSelected`](#c_azeriteempowereditemispowerselected) · [`SelectPower`](#c_azeriteempowereditemselectpower) · [`SetHasBeenViewed`](#c_azeriteempowereditemsethasbeenviewed)

**Events:** [`AZERITE_EMPOWERED_ITEM_EQUIPPED_STATUS_CHANGED`](events-1.md#azerite_empowered_item_equipped_status_changed) · [`AZERITE_EMPOWERED_ITEM_SELECTION_UPDATED`](events-1.md#azerite_empowered_item_selection_updated)

**Types:** [`AzeriteEmpoweredItemPowerInfo`](#azeriteempowereditempowerinfo) · [`AzeriteEmpoweredItemPowerText`](#azeriteempowereditempowertext) · [`AzeriteEmpoweredItemTierInfo`](#azeriteempowereditemtierinfo) · [`AzeriteSpecInfo`](#azeritespecinfo) · [`Enum.AzeritePowerLevel`](#enumazeritepowerlevel)

## Functions

### C_AzeriteEmpoweredItem.CanSelectPower

```lua
canSelect = C_AzeriteEmpoweredItem.CanSelectPower(azeriteEmpoweredItemLocation, powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canSelect` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.ConfirmAzeriteEmpoweredItemRespec

```lua
C_AzeriteEmpoweredItem.ConfirmAzeriteEmpoweredItemRespec(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetAllTierInfo

```lua
tierInfo = C_AzeriteEmpoweredItem.GetAllTierInfo(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `tierInfo` | `table`&lt;[`AzeriteEmpoweredItemTierInfo`](#azeriteempowereditemtierinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetAllTierInfoByItemID

```lua
tierInfo = C_AzeriteEmpoweredItem.GetAllTierInfoByItemID(itemInfo, classID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `classID` | `number` | optional; Specify a class ID to get tier information about that class, otherwise uses the player's class if left nil |

| Returns | Type | Notes |
|---|---|---|
| `tierInfo` | `table`&lt;[`AzeriteEmpoweredItemTierInfo`](#azeriteempowereditemtierinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetAzeriteEmpoweredItemRespecCost

```lua
cost = C_AzeriteEmpoweredItem.GetAzeriteEmpoweredItemRespecCost()
```

| Returns | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_AzeriteEmpoweredItem.GetPowerInfo

```lua
powerInfo = C_AzeriteEmpoweredItem.GetPowerInfo(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `powerInfo` | [`AzeriteEmpoweredItemPowerInfo`](#azeriteempowereditempowerinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetPowerText

```lua
powerText = C_AzeriteEmpoweredItem.GetPowerText(azeriteEmpoweredItemLocation, powerID, level)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |
| `powerID` | `number` |  |
| `level` | [`AzeritePowerLevel`](#enumazeritepowerlevel) |  |

| Returns | Type | Notes |
|---|---|---|
| `powerText` | [`AzeriteEmpoweredItemPowerText`](#azeriteempowereditempowertext) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetSpecsForPower

```lua
specInfo = C_AzeriteEmpoweredItem.GetSpecsForPower(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specInfo` | `table`&lt;[`AzeriteSpecInfo`](#azeritespecinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.HasAnyUnselectedPowers

```lua
hasAnyUnselectedPowers = C_AzeriteEmpoweredItem.HasAnyUnselectedPowers(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasAnyUnselectedPowers` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.HasBeenViewed

```lua
hasBeenViewed = C_AzeriteEmpoweredItem.HasBeenViewed(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasBeenViewed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItem

```lua
isAzeriteEmpoweredItem = C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isAzeriteEmpoweredItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItemByID

```lua
isAzeriteEmpoweredItem = C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItemByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAzeriteEmpoweredItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsAzeritePreviewSourceDisplayable

```lua
isAzeritePreviewSourceDisplayable = C_AzeriteEmpoweredItem.IsAzeritePreviewSourceDisplayable(itemInfo, classID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `classID` | `number` | optional; Specify a class ID to determine if its displayable for that class, otherwise uses the player's class if left nil |

| Returns | Type | Notes |
|---|---|---|
| `isAzeritePreviewSourceDisplayable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsHeartOfAzerothEquipped

```lua
isHeartOfAzerothEquipped = C_AzeriteEmpoweredItem.IsHeartOfAzerothEquipped()
```

| Returns | Type | Notes |
|---|---|---|
| `isHeartOfAzerothEquipped` | `bool` |  |

### C_AzeriteEmpoweredItem.IsPowerAvailableForSpec

```lua
isPowerAvailableForSpec = C_AzeriteEmpoweredItem.IsPowerAvailableForSpec(powerID, specID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |
| `specID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPowerAvailableForSpec` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsPowerSelected

```lua
isSelected = C_AzeriteEmpoweredItem.IsPowerSelected(azeriteEmpoweredItemLocation, powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSelected` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.SelectPower

```lua
success = C_AzeriteEmpoweredItem.SelectPower(azeriteEmpoweredItemLocation, powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.SetHasBeenViewed

```lua
C_AzeriteEmpoweredItem.SetHasBeenViewed(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AzeriteEmpoweredItemPowerInfo

Structure · from [AzeriteEmpoweredItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEmpoweredItemDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `azeritePowerID` | `number` |  |
| `spellID` | `number` |  |

### AzeriteEmpoweredItemPowerText

Structure · from [AzeriteEmpoweredItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEmpoweredItemDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |

### AzeriteEmpoweredItemTierInfo

Structure · from [AzeriteEmpoweredItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEmpoweredItemDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `azeritePowerIDs` | `table`&lt;`number`&gt; |  |
| `unlockLevel` | `number` |  |

### AzeriteSpecInfo

Structure · from [AzeriteEmpoweredItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEmpoweredItemDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `specID` | `number` |  |

### Enum.AzeritePowerLevel

Enumeration · from [AzeriteEmpoweredItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEmpoweredItemDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Base` | `0` |  |
| `Upgraded` | `1` |  |
| `Downgraded` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2
