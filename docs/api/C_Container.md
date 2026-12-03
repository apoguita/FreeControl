# C_Container

[API index](README.md)

Namespace · 47 functions on WoW Forever, 47 documented by Blizzard

Blizzard system [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua)

**Functions:** [`CalculateTotalNumberOfFreeBagSlots`](#c_containercalculatetotalnumberoffreebagslots) · [`ContainerIDToInventoryID`](#c_containercontaineridtoinventoryid) · [`ContainerRefundItemPurchase`](#c_containercontainerrefunditempurchase) · [`GetBackpackAutosortDisabled`](#c_containergetbackpackautosortdisabled) · [`GetBackpackSellJunkDisabled`](#c_containergetbackpackselljunkdisabled) · [`GetBagName`](#c_containergetbagname) · [`GetBagSlotFlag`](#c_containergetbagslotflag) · [`GetBankAutosortDisabled`](#c_containergetbankautosortdisabled) · [`GetContainerFreeSlots`](#c_containergetcontainerfreeslots) · [`GetContainerItemCooldown`](#c_containergetcontaineritemcooldown) · [`GetContainerItemDurability`](#c_containergetcontaineritemdurability) · [`GetContainerItemEquipmentSetInfo`](#c_containergetcontaineritemequipmentsetinfo) · [`GetContainerItemID`](#c_containergetcontaineritemid) · [`GetContainerItemInfo`](#c_containergetcontaineriteminfo) · [`GetContainerItemLink`](#c_containergetcontaineritemlink) · [`GetContainerItemPurchaseCurrency`](#c_containergetcontaineritempurchasecurrency) · [`GetContainerItemPurchaseInfo`](#c_containergetcontaineritempurchaseinfo) · [`GetContainerItemPurchaseItem`](#c_containergetcontaineritempurchaseitem) · [`GetContainerItemQuestInfo`](#c_containergetcontaineritemquestinfo) · [`GetContainerNumFreeSlots`](#c_containergetcontainernumfreeslots) · [`GetContainerNumSlots`](#c_containergetcontainernumslots) · [`GetInsertItemsLeftToRight`](#c_containergetinsertitemslefttoright) · [`GetItemCooldown`](#c_containergetitemcooldown) · [`GetMaxArenaCurrency`](#c_containergetmaxarenacurrency) · [`GetSortBagsRightToLeft`](#c_containergetsortbagsrighttoleft) · [`HasContainerItem`](#c_containerhascontaineritem) · [`IsBattlePayItem`](#c_containerisbattlepayitem) · [`IsContainerFiltered`](#c_containeriscontainerfiltered) · [`PickupContainerItem`](#c_containerpickupcontaineritem) · [`PlayerHasHearthstone`](#c_containerplayerhashearthstone) · [`SetBackpackAutosortDisabled`](#c_containersetbackpackautosortdisabled) · [`SetBackpackSellJunkDisabled`](#c_containersetbackpackselljunkdisabled) · [`SetBagPortraitTexture`](#c_containersetbagportraittexture) · [`SetBagSlotFlag`](#c_containersetbagslotflag) · [`SetBankAutosortDisabled`](#c_containersetbankautosortdisabled) · [`SetInsertItemsLeftToRight`](#c_containersetinsertitemslefttoright) · [`SetItemSearch`](#c_containersetitemsearch) · [`SetSortBagsRightToLeft`](#c_containersetsortbagsrighttoleft) · [`ShowContainerSellCursor`](#c_containershowcontainersellcursor) · [`SocketContainerItem`](#c_containersocketcontaineritem) · [`SortAccountBankBags`](#c_containersortaccountbankbags) · [`SortBags`](#c_containersortbags) · [`SortBank`](#c_containersortbank) · [`SortBankBags`](#c_containersortbankbags) · [`SplitContainerItem`](#c_containersplitcontaineritem) · [`UseContainerItem`](#c_containerusecontaineritem) · [`UseHearthstone`](#c_containerusehearthstone)

**Events:** [`BAG_CLOSED`](events-1.md#bag_closed) · [`BAG_CONTAINER_UPDATE`](events-1.md#bag_container_update) · [`BAG_NEW_ITEMS_UPDATED`](events-1.md#bag_new_items_updated) · [`BAG_OPEN`](events-1.md#bag_open) · [`BAG_OVERFLOW_WITH_FULL_INVENTORY`](events-1.md#bag_overflow_with_full_inventory) · [`BAG_SLOT_FLAGS_UPDATED`](events-1.md#bag_slot_flags_updated) · [`BAG_UPDATE`](events-1.md#bag_update) · [`BAG_UPDATE_COOLDOWN`](events-1.md#bag_update_cooldown) · [`BAG_UPDATE_DELAYED`](events-1.md#bag_update_delayed) · [`EQUIP_BIND_REFUNDABLE_CONFIRM`](events-1.md#equip_bind_refundable_confirm) · [`EQUIP_BIND_TRADEABLE_CONFIRM`](events-1.md#equip_bind_tradeable_confirm) · [`EXPAND_BAG_BAR_CHANGED`](events-1.md#expand_bag_bar_changed) · [`INVENTORY_SEARCH_UPDATE`](events-2.md#inventory_search_update) · [`ITEM_LOCKED`](events-2.md#item_locked) · [`ITEM_LOCK_CHANGED`](events-2.md#item_lock_changed) · [`ITEM_UNLOCKED`](events-2.md#item_unlocked) · [`USE_COMBINED_BAGS_CHANGED`](events-2.md#use_combined_bags_changed)

**Types:** [`ContainerItemInfo`](#containeriteminfo) · [`ItemPurchaseCurrency`](#itempurchasecurrency) · [`ItemPurchaseInfo`](#itempurchaseinfo) · [`ItemPurchaseItem`](#itempurchaseitem) · [`ItemQuestInfo`](#itemquestinfo)

## Functions

### C_Container.CalculateTotalNumberOfFreeBagSlots

```lua
totalFreeSlots = C_Container.CalculateTotalNumberOfFreeBagSlots()
```

| Returns | Type | Notes |
|---|---|---|
| `totalFreeSlots` | `number` |  |

### C_Container.ContainerIDToInventoryID

```lua
inventoryID = C_Container.ContainerIDToInventoryID(containerID)
```

| Argument | Type | Notes |
|---|---|---|
| `containerID` | [`BagIndex`](types.md#enumbagindex) |  |

| Returns | Type | Notes |
|---|---|---|
| `inventoryID` | `luaIndex` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.ContainerRefundItemPurchase

```lua
C_Container.ContainerRefundItemPurchase(containerIndex, slotIndex, isEquipped)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `isEquipped` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetBackpackAutosortDisabled

```lua
isDisabled = C_Container.GetBackpackAutosortDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

### C_Container.GetBackpackSellJunkDisabled

```lua
isDisabled = C_Container.GetBackpackSellJunkDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

### C_Container.GetBagName

```lua
name = C_Container.GetBagName(bagIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](types.md#enumbagindex) |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetBagSlotFlag

```lua
isSet = C_Container.GetBagSlotFlag(bagIndex, flag)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `flag` | [`BagSlotFlags`](types.md#enumbagslotflags) |  |

| Returns | Type | Notes |
|---|---|---|
| `isSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetBankAutosortDisabled

```lua
isDisabled = C_Container.GetBankAutosortDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

### C_Container.GetContainerFreeSlots

```lua
freeSlots = C_Container.GetContainerFreeSlots(containerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |

| Returns | Type | Notes |
|---|---|---|
| `freeSlots` | `table`&lt;`luaIndex`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemCooldown

```lua
startTime, duration, enable = C_Container.GetContainerItemCooldown(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemDurability

```lua
durability, maxDurability = C_Container.GetContainerItemDurability(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `durability` | `number` |  |
| `maxDurability` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemEquipmentSetInfo

```lua
inSet, setList = C_Container.GetContainerItemEquipmentSetInfo(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `inSet` | `bool` |  |
| `setList` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemID

```lua
containerID = C_Container.GetContainerItemID(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `containerID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemInfo

```lua
containerInfo = C_Container.GetContainerItemInfo(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `containerInfo` | [`ContainerItemInfo`](#containeriteminfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemLink

```lua
itemLink = C_Container.GetContainerItemLink(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemPurchaseCurrency

```lua
currencyInfo = C_Container.GetContainerItemPurchaseCurrency(containerIndex, slotIndex, itemIndex, isEquipped)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `itemIndex` | `luaIndex` |  |
| `isEquipped` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `currencyInfo` | [`ItemPurchaseCurrency`](#itempurchasecurrency) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemPurchaseInfo

```lua
info = C_Container.GetContainerItemPurchaseInfo(containerIndex, slotIndex, isEquipped)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `isEquipped` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ItemPurchaseInfo`](#itempurchaseinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemPurchaseItem

```lua
itemInfo = C_Container.GetContainerItemPurchaseItem(containerIndex, slotIndex, itemIndex, isEquipped)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `itemIndex` | `luaIndex` |  |
| `isEquipped` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemInfo` | [`ItemPurchaseItem`](#itempurchaseitem) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemQuestInfo

```lua
questInfo = C_Container.GetContainerItemQuestInfo(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `questInfo` | [`ItemQuestInfo`](#itemquestinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerNumFreeSlots

```lua
numFreeSlots, bagFamily? = C_Container.GetContainerNumFreeSlots(bagIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](types.md#enumbagindex) |  |

| Returns | Type | Notes |
|---|---|---|
| `numFreeSlots` | `number` |  |
| `bagFamily` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerNumSlots

```lua
numSlots = C_Container.GetContainerNumSlots(containerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |

| Returns | Type | Notes |
|---|---|---|
| `numSlots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetInsertItemsLeftToRight

```lua
isEnabled = C_Container.GetInsertItemsLeftToRight()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_Container.GetItemCooldown

```lua
startTime, duration, enable = C_Container.GetItemCooldown(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Container.GetMaxArenaCurrency

```lua
maxCurrency = C_Container.GetMaxArenaCurrency()
```

| Returns | Type | Notes |
|---|---|---|
| `maxCurrency` | `number` |  |

### C_Container.GetSortBagsRightToLeft

```lua
isEnabled = C_Container.GetSortBagsRightToLeft()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_Container.HasContainerItem

```lua
hasItem = C_Container.HasContainerItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.IsBattlePayItem

```lua
isBattlePayItem = C_Container.IsBattlePayItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isBattlePayItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.IsContainerFiltered

```lua
isFiltered = C_Container.IsContainerFiltered(containerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |

| Returns | Type | Notes |
|---|---|---|
| `isFiltered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.PickupContainerItem

```lua
C_Container.PickupContainerItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.PlayerHasHearthstone

```lua
itemID? = C_Container.PlayerHasHearthstone()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

### C_Container.SetBackpackAutosortDisabled

```lua
C_Container.SetBackpackAutosortDisabled(disable)
```

| Argument | Type | Notes |
|---|---|---|
| `disable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetBackpackSellJunkDisabled

```lua
C_Container.SetBackpackSellJunkDisabled(disable)
```

| Argument | Type | Notes |
|---|---|---|
| `disable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetBagPortraitTexture

```lua
C_Container.SetBagPortraitTexture(texture, bagIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `bagIndex` | [`BagIndex`](types.md#enumbagindex) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetBagSlotFlag

```lua
C_Container.SetBagSlotFlag(bagIndex, flag, isSet)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `flag` | [`BagSlotFlags`](types.md#enumbagslotflags) |  |
| `isSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetBankAutosortDisabled

```lua
C_Container.SetBankAutosortDisabled(disable)
```

| Argument | Type | Notes |
|---|---|---|
| `disable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetInsertItemsLeftToRight

```lua
C_Container.SetInsertItemsLeftToRight(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetItemSearch

```lua
C_Container.SetItemSearch(searchString)
```

| Argument | Type | Notes |
|---|---|---|
| `searchString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetSortBagsRightToLeft

```lua
C_Container.SetSortBagsRightToLeft(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.ShowContainerSellCursor

```lua
C_Container.ShowContainerSellCursor(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SocketContainerItem

```lua
success = C_Container.SocketContainerItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SortAccountBankBags

```lua
C_Container.SortAccountBankBags()
```

### C_Container.SortBags

```lua
C_Container.SortBags()
```

### C_Container.SortBank

```lua
C_Container.SortBank(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SortBankBags

```lua
C_Container.SortBankBags()
```

### C_Container.SplitContainerItem

```lua
C_Container.SplitContainerItem(containerIndex, slotIndex, amount)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.UseContainerItem

```lua
C_Container.UseContainerItem(containerIndex, slotIndex, unitToken?, bankType?, reagentBankOpen)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `unitToken` | `UnitToken` | optional |
| `bankType` | [`BankType`](types.md#enumbanktype) | optional |
| `reagentBankOpen` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.UseHearthstone

```lua
used = C_Container.UseHearthstone()
```

| Returns | Type | Notes |
|---|---|---|
| `used` | `bool` |  |

## Types

### ContainerItemInfo

Structure · from [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `iconFileID` | `fileID` |  |
| `stackCount` | `number` |  |
| `isLocked` | `bool` |  |
| `quality` | [`ItemQuality`](types.md#enumitemquality) | nilable |
| `isReadable` | `bool` |  |
| `hasLoot` | `bool` |  |
| `hyperlink` | `string` |  |
| `isFiltered` | `bool` |  |
| `hasNoValue` | `bool` |  |
| `itemID` | `number` |  |
| `isBound` | `bool` |  |
| `itemName` | `string` |  |

### ItemPurchaseCurrency

Structure · from [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `iconFileID` | `number` | nilable |
| `currencyCount` | `number` |  |
| `name` | `cstring` |  |

### ItemPurchaseInfo

Structure · from [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `money` | `WOWMONEY` |  |
| `itemCount` | `number` |  |
| `refundSeconds` | `time_t` |  |
| `currencyCount` | `number` |  |
| `hasEnchants` | `bool` |  |

### ItemPurchaseItem

Structure · from [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `iconFileID` | `number` | nilable |
| `itemCount` | `number` |  |
| `hyperlink` | `string` |  |

### ItemQuestInfo

Structure · from [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isQuestItem` | `bool` |  |
| `questID` | `number` | nilable |
| `isActive` | `bool` |  |
