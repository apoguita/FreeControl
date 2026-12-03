# C_ItemUpgrade

[API index](README.md)

Namespace · 16 functions on WoW Forever, 16 documented by Blizzard

Blizzard system [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua)

**Functions:** [`CanUpgradeItem`](#c_itemupgradecanupgradeitem) · [`ClearItemUpgrade`](#c_itemupgradeclearitemupgrade) · [`CloseItemUpgrade`](#c_itemupgradecloseitemupgrade) · [`GetHighWatermarkForItem`](#c_itemupgradegethighwatermarkforitem) · [`GetHighWatermarkForSlot`](#c_itemupgradegethighwatermarkforslot) · [`GetHighWatermarkSlotForItem`](#c_itemupgradegethighwatermarkslotforitem) · [`GetItemHyperlink`](#c_itemupgradegetitemhyperlink) · [`GetItemUpgradeCurrentLevel`](#c_itemupgradegetitemupgradecurrentlevel) · [`GetItemUpgradeEffect`](#c_itemupgradegetitemupgradeeffect) · [`GetItemUpgradeItemInfo`](#c_itemupgradegetitemupgradeiteminfo) · [`GetItemUpgradePvpItemLevelDeltaValues`](#c_itemupgradegetitemupgradepvpitemleveldeltavalues) · [`GetNumItemUpgradeEffects`](#c_itemupgradegetnumitemupgradeeffects) · [`IsItemBound`](#c_itemupgradeisitembound) · [`SetItemUpgradeFromCursorItem`](#c_itemupgradesetitemupgradefromcursoritem) · [`SetItemUpgradeFromLocation`](#c_itemupgradesetitemupgradefromlocation) · [`UpgradeItem`](#c_itemupgradeupgradeitem)

**Events:** [`ITEM_UPGRADE_FAILED`](events-2.md#item_upgrade_failed) · [`ITEM_UPGRADE_MASTER_SET_ITEM`](events-2.md#item_upgrade_master_set_item) · [`ITEM_UPGRADE_MASTER_UPDATE`](events-2.md#item_upgrade_master_update)

**Types:** [`ItemUpgradeCostDiscountInfo`](#itemupgradecostdiscountinfo) · [`ItemUpgradeCurrencyCost`](#itemupgradecurrencycost) · [`ItemUpgradeItemCost`](#itemupgradeitemcost) · [`ItemUpgradeItemInfo`](#itemupgradeiteminfo) · [`ItemUpgradeLevelInfo`](#itemupgradelevelinfo) · [`ItemUpgradeSeasonalCostType`](#itemupgradeseasonalcosttype) · [`ItemUpgradeStat`](#itemupgradestat)

## Functions

### C_ItemUpgrade.CanUpgradeItem

```lua
isValid = C_ItemUpgrade.CanUpgradeItem(baseItem)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.ClearItemUpgrade

```lua
C_ItemUpgrade.ClearItemUpgrade()
```

### C_ItemUpgrade.CloseItemUpgrade

```lua
C_ItemUpgrade.CloseItemUpgrade()
```

### C_ItemUpgrade.GetHighWatermarkForItem

```lua
characterHighWatermark, accountHighWatermark = C_ItemUpgrade.GetHighWatermarkForItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` | Item ID, Link, or Name |

| Returns | Type | Notes |
|---|---|---|
| `characterHighWatermark` | `number` |  |
| `accountHighWatermark` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetHighWatermarkForSlot

```lua
characterHighWatermark, accountHighWatermark = C_ItemUpgrade.GetHighWatermarkForSlot(itemRedundancySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `itemRedundancySlot` | `number` | Must be an Enum.ItemRedundancySlot value |

| Returns | Type | Notes |
|---|---|---|
| `characterHighWatermark` | `number` |  |
| `accountHighWatermark` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetHighWatermarkSlotForItem

```lua
itemRedundancySlot = C_ItemUpgrade.GetHighWatermarkSlotForItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` | Item ID, Link, or Name |

| Returns | Type | Notes |
|---|---|---|
| `itemRedundancySlot` | `number` | Enum.ItemRedundancySlot value |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetItemHyperlink

```lua
link = C_ItemUpgrade.GetItemHyperlink()
```

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `MayReturnNothing`

### C_ItemUpgrade.GetItemUpgradeCurrentLevel

```lua
itemLevel, isPvpItemLevel = C_ItemUpgrade.GetItemUpgradeCurrentLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `itemLevel` | `number` |  |
| `isPvpItemLevel` | `bool` |  |

Flags: `MayReturnNothing`

### C_ItemUpgrade.GetItemUpgradeEffect

```lua
outBaseEffect, outUpgradedEffect = C_ItemUpgrade.GetItemUpgradeEffect(effectIndex, numUpgradeLevels?)
```

| Argument | Type | Notes |
|---|---|---|
| `effectIndex` | `number` |  |
| `numUpgradeLevels` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `outBaseEffect` | `string` |  |
| `outUpgradedEffect` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetItemUpgradeItemInfo

```lua
itemInfo = C_ItemUpgrade.GetItemUpgradeItemInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `itemInfo` | [`ItemUpgradeItemInfo`](#itemupgradeiteminfo) |  |

Flags: `MayReturnNothing`

### C_ItemUpgrade.GetItemUpgradePvpItemLevelDeltaValues

```lua
currentPvPItemLevel, upgradedPvPItemLevel = C_ItemUpgrade.GetItemUpgradePvpItemLevelDeltaValues(numUpgradeLevels)
```

| Argument | Type | Notes |
|---|---|---|
| `numUpgradeLevels` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currentPvPItemLevel` | `number` |  |
| `upgradedPvPItemLevel` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetNumItemUpgradeEffects

```lua
numItemUpgradeEffects = C_ItemUpgrade.GetNumItemUpgradeEffects()
```

| Returns | Type | Notes |
|---|---|---|
| `numItemUpgradeEffects` | `number` |  |

### C_ItemUpgrade.IsItemBound

```lua
isBound = C_ItemUpgrade.IsItemBound()
```

| Returns | Type | Notes |
|---|---|---|
| `isBound` | `bool` |  |

### C_ItemUpgrade.SetItemUpgradeFromCursorItem

```lua
C_ItemUpgrade.SetItemUpgradeFromCursorItem()
```

### C_ItemUpgrade.SetItemUpgradeFromLocation

```lua
C_ItemUpgrade.SetItemUpgradeFromLocation(itemToSet)
```

| Argument | Type | Notes |
|---|---|---|
| `itemToSet` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.UpgradeItem

```lua
C_ItemUpgrade.UpgradeItem(numUpgrades)
```

| Argument | Type | Notes |
|---|---|---|
| `numUpgrades` | `number` | default `1` |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ItemUpgradeCostDiscountInfo

Structure · from [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isDiscounted` | `bool` |  |
| `discountHighWatermark` | `number` |  |
| `isPartialTwoHandDiscount` | `bool` |  |
| `isAccountWideDiscount` | `bool` |  |
| `doesCurrentCharacterMeetHighWatermark` | `bool` | Reflects whether current character meets discount's high watermark, even if discount itself is account-wide |

### ItemUpgradeCurrencyCost

Structure · from [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `cost` | `number` |  |
| `currencyID` | `number` |  |
| `discountInfo` | [`ItemUpgradeCostDiscountInfo`](#itemupgradecostdiscountinfo) |  |

### ItemUpgradeItemCost

Structure · from [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `cost` | `number` |  |
| `itemID` | `number` |  |
| `discountInfo` | [`ItemUpgradeCostDiscountInfo`](#itemupgradecostdiscountinfo) |  |

### ItemUpgradeItemInfo

Structure · from [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `iconID` | `number` |  |
| `name` | `string` |  |
| `itemUpgradeable` | `bool` |  |
| `displayQuality` | `number` |  |
| `highWatermarkSlot` | `number` |  |
| `currUpgrade` | `number` |  |
| `maxUpgrade` | `number` |  |
| `minItemLevel` | `number` |  |
| `maxItemLevel` | `number` |  |
| `upgradeLevelInfos` | `table`&lt;[`ItemUpgradeLevelInfo`](#itemupgradelevelinfo)&gt; |  |
| `customUpgradeString` | `string` | nilable |
| `upgradeCostTypesForSeason` | `table`&lt;[`ItemUpgradeSeasonalCostType`](#itemupgradeseasonalcosttype)&gt; |  |

### ItemUpgradeLevelInfo

Structure · from [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `upgradeLevel` | `number` |  |
| `displayQuality` | `number` |  |
| `itemLevelIncrement` | `number` |  |
| `levelStats` | `table`&lt;[`ItemUpgradeStat`](#itemupgradestat)&gt; |  |
| `currencyCostsToUpgrade` | `table`&lt;[`ItemUpgradeCurrencyCost`](#itemupgradecurrencycost)&gt; |  |
| `itemCostsToUpgrade` | `table`&lt;[`ItemUpgradeItemCost`](#itemupgradeitemcost)&gt; |  |
| `moneyCost` | `WOWMONEY` | nilable |
| `failureMessage` | `string` | nilable |

### ItemUpgradeSeasonalCostType

Structure · from [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua)

Costs are made up of either an Item OR a Currency, so either itemID or currencyID will be nil

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |
| `currencyID` | `number` | nilable |
| `orderIndex` | `number` |  |
| `sourceString` | `string` | nilable |

### ItemUpgradeStat

Structure · from [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `displayString` | `string` |  |
| `statValue` | `number` |  |
| `active` | `bool` |  |
