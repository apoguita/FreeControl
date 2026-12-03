# C_Item

[API index](README.md)

Namespace · 121 functions on WoW Forever, 121 documented by Blizzard

Blizzard system [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua)

**Functions:** [`ActionBindsItem`](#c_itemactionbindsitem) · [`BindEnchant`](#c_itembindenchant) · [`CanBeRefunded`](#c_itemcanberefunded) · [`CanItemTransmogAppearance`](#c_itemcanitemtransmogappearance) · [`CanScrapItem`](#c_itemcanscrapitem) · [`CanViewItemPowers`](#c_itemcanviewitempowers) · [`ConfirmBindOnUse`](#c_itemconfirmbindonuse) · [`ConfirmDeleteItem`](#c_itemconfirmdeleteitem) · [`ConfirmNoRefundOnUse`](#c_itemconfirmnorefundonuse) · [`ConfirmOnUse`](#c_itemconfirmonuse) · [`DeleteItem`](#c_itemdeleteitem) · [`DoesItemContainSpec`](#c_itemdoesitemcontainspec) · [`DoesItemExist`](#c_itemdoesitemexist) · [`DoesItemExistByID`](#c_itemdoesitemexistbyid) · [`DoesItemMatchBonusTreeReplacement`](#c_itemdoesitemmatchbonustreereplacement) · [`DoesItemMatchSpellItemCondition`](#c_itemdoesitemmatchspellitemcondition) · [`DoesItemMatchTargetEnchantingSpell`](#c_itemdoesitemmatchtargetenchantingspell) · [`DoesItemMatchTrackJump`](#c_itemdoesitemmatchtrackjump) · [`DropItemOnUnit`](#c_itemdropitemonunit) · [`EndBoundTradeable`](#c_itemendboundtradeable) · [`EndRefund`](#c_itemendrefund) · [`EquipItemByName`](#c_itemequipitembyname) · [`GetAppliedItemTransmogInfo`](#c_itemgetapplieditemtransmoginfo) · [`GetBaseItemTransmogInfo`](#c_itemgetbaseitemtransmoginfo) · [`GetCurrentItemLevel`](#c_itemgetcurrentitemlevel) · [`GetCurrentItemTransmogInfo`](#c_itemgetcurrentitemtransmoginfo) · [`GetDelvePreviewItemLink`](#c_itemgetdelvepreviewitemlink) · [`GetDelvePreviewItemQuality`](#c_itemgetdelvepreviewitemquality) · [`GetDetailedItemLevelInfo`](#c_itemgetdetaileditemlevelinfo) · [`GetFirstTriggeredSpellForItem`](#c_itemgetfirsttriggeredspellforitem) · [`GetItemChildInfo`](#c_itemgetitemchildinfo) · [`GetItemClassInfo`](#c_itemgetitemclassinfo) · [`GetItemConversionOutputIcon`](#c_itemgetitemconversionoutputicon) · [`GetItemCooldown`](#c_itemgetitemcooldown) · [`GetItemCount`](#c_itemgetitemcount) · [`GetItemCreationContext`](#c_itemgetitemcreationcontext) · [`GetItemFamily`](#c_itemgetitemfamily) · [`GetItemGem`](#c_itemgetitemgem) · [`GetItemGemID`](#c_itemgetitemgemid) · [`GetItemGUID`](#c_itemgetitemguid) · [`GetItemIcon`](#c_itemgetitemicon) · [`GetItemIconByID`](#c_itemgetitemiconbyid) · [`GetItemID`](#c_itemgetitemid) · [`GetItemIDByGUID`](#c_itemgetitemidbyguid) · [`GetItemIDForItemInfo`](#c_itemgetitemidforiteminfo) · [`GetItemInfo`](#c_itemgetiteminfo) · [`GetItemInfoInstant`](#c_itemgetiteminfoinstant) · [`GetItemInventorySlotInfo`](#c_itemgetiteminventoryslotinfo) · [`GetItemInventorySlotKey`](#c_itemgetiteminventoryslotkey) · [`GetItemInventoryType`](#c_itemgetiteminventorytype) · [`GetItemInventoryTypeByID`](#c_itemgetiteminventorytypebyid) · [`GetItemLearnTransmogSet`](#c_itemgetitemlearntransmogset) · [`GetItemLink`](#c_itemgetitemlink) · [`GetItemLinkByGUID`](#c_itemgetitemlinkbyguid) · [`GetItemLocation`](#c_itemgetitemlocation) · [`GetItemMaxStackSize`](#c_itemgetitemmaxstacksize) · [`GetItemMaxStackSizeByID`](#c_itemgetitemmaxstacksizebyid) · [`GetItemName`](#c_itemgetitemname) · [`GetItemNameByID`](#c_itemgetitemnamebyid) · [`GetItemNumAddedSockets`](#c_itemgetitemnumaddedsockets) · [`GetItemNumSockets`](#c_itemgetitemnumsockets) · [`GetItemQuality`](#c_itemgetitemquality) · [`GetItemQualityByID`](#c_itemgetitemqualitybyid) · [`GetItemQualityColor`](#c_itemgetitemqualitycolor) · [`GetItemSetInfo`](#c_itemgetitemsetinfo) · [`GetItemSpecInfo`](#c_itemgetitemspecinfo) · [`GetItemSpell`](#c_itemgetitemspell) · [`GetItemStatDelta`](#c_itemgetitemstatdelta) · [`GetItemStats`](#c_itemgetitemstats) · [`GetItemSubClassInfo`](#c_itemgetitemsubclassinfo) · [`GetItemUniqueness`](#c_itemgetitemuniqueness) · [`GetItemUniquenessByID`](#c_itemgetitemuniquenessbyid) · [`GetItemUpgradeInfo`](#c_itemgetitemupgradeinfo) · [`GetLimitedCurrencyItemInfo`](#c_itemgetlimitedcurrencyiteminfo) · [`GetSetBonusesForSpecializationByItemID`](#c_itemgetsetbonusesforspecializationbyitemid) · [`GetStackCount`](#c_itemgetstackcount) · [`GetWeaponEnchantInfo`](#c_itemgetweaponenchantinfo) · [`IsAnimaItemByID`](#c_itemisanimaitembyid) · [`IsArtifactPowerItem`](#c_itemisartifactpoweritem) · [`IsBound`](#c_itemisbound) · [`IsBoundToAccountUntilEquip`](#c_itemisboundtoaccountuntilequip) · [`IsConsumableItem`](#c_itemisconsumableitem) · [`IsCorruptedItem`](#c_itemiscorrupteditem) · [`IsCosmeticItem`](#c_itemiscosmeticitem) · [`IsCurioItem`](#c_itemiscurioitem) · [`IsCurrentItem`](#c_itemiscurrentitem) · [`IsDecorItem`](#c_itemisdecoritem) · [`IsDressableItemByID`](#c_itemisdressableitembyid) · [`IsEquippableItem`](#c_itemisequippableitem) · [`IsEquippedItem`](#c_itemisequippeditem) · [`IsEquippedItemType`](#c_itemisequippeditemtype) · [`IsHarmfulItem`](#c_itemisharmfulitem) · [`IsHelpfulItem`](#c_itemishelpfulitem) · [`IsItemBindToAccount`](#c_itemisitembindtoaccount) · [`IsItemBindToAccountUntilEquip`](#c_itemisitembindtoaccountuntilequip) · [`IsItemConduit`](#c_itemisitemconduit) · [`IsItemConvertibleAndValidForPlayer`](#c_itemisitemconvertibleandvalidforplayer) · [`IsItemCorrupted`](#c_itemisitemcorrupted) · [`IsItemCorruptionRelated`](#c_itemisitemcorruptionrelated) · [`IsItemCorruptionResistant`](#c_itemisitemcorruptionresistant) · [`IsItemDataCached`](#c_itemisitemdatacached) · [`IsItemDataCachedByID`](#c_itemisitemdatacachedbyid) · [`IsItemGUIDInInventory`](#c_itemisitemguidininventory) · [`IsItemInRange`](#c_itemisiteminrange) · [`IsItemKeystoneByID`](#c_itemisitemkeystonebyid) · [`IsItemSpecificToPlayerClass`](#c_itemisitemspecifictoplayerclass) · [`IsLocked`](#c_itemislocked) · [`IsRelicItem`](#c_itemisrelicitem) · [`IsUsableItem`](#c_itemisusableitem) · [`ItemHasRange`](#c_itemitemhasrange) · [`LockItem`](#c_itemlockitem) · [`LockItemByGUID`](#c_itemlockitembyguid) · [`PickupItem`](#c_itempickupitem) · [`ReplaceEnchant`](#c_itemreplaceenchant) · [`ReplaceTradeEnchant`](#c_itemreplacetradeenchant) · [`ReplaceTradeskillEnchant`](#c_itemreplacetradeskillenchant) · [`RequestLoadItemData`](#c_itemrequestloaditemdata) · [`RequestLoadItemDataByID`](#c_itemrequestloaditemdatabyid) · [`UnlockItem`](#c_itemunlockitem) · [`UnlockItemByGUID`](#c_itemunlockitembyguid) · [`UseItemByName`](#c_itemuseitembyname)

**Events:** [`ACTION_WILL_BIND_ITEM`](events-1.md#action_will_bind_item) · [`BIND_ENCHANT`](events-1.md#bind_enchant) · [`CHARACTER_ITEM_FIXUP_NOTIFICATION`](events-1.md#character_item_fixup_notification) · [`CONFIRM_BEFORE_USE`](events-1.md#confirm_before_use) · [`CONVERT_TO_BIND_TO_ACCOUNT_CONFIRM`](events-1.md#convert_to_bind_to_account_confirm) · [`DELETE_ITEM_CONFIRM`](events-1.md#delete_item_confirm) · [`END_BOUND_TRADEABLE`](events-1.md#end_bound_tradeable) · [`GET_ITEM_INFO_RECEIVED`](events-1.md#get_item_info_received) · [`ITEM_CHANGED`](events-2.md#item_changed) · [`ITEM_CONVERSION_DATA_READY`](events-2.md#item_conversion_data_ready) · [`ITEM_COUNT_CHANGED`](events-2.md#item_count_changed) · [`ITEM_DATA_LOAD_RESULT`](events-2.md#item_data_load_result) · [`MERCHANT_CONFIRM_TRADE_TIMER_REMOVAL`](events-2.md#merchant_confirm_trade_timer_removal) · [`REPLACE_ENCHANT`](events-2.md#replace_enchant) · [`REPLACE_TRADESKILL_ENCHANT`](events-2.md#replace_tradeskill_enchant) · [`TRADE_REPLACE_ENCHANT`](events-2.md#trade_replace_enchant) · [`USE_BIND_CONFIRM`](events-2.md#use_bind_confirm) · [`USE_NO_REFUND_CONFIRM`](events-2.md#use_no_refund_confirm) · [`WEAPON_ENCHANT_CHANGED`](events-2.md#weapon_enchant_changed)

**Types:** [`ItemInfoResult`](#iteminforesult) · [`ItemUpgradeInfo`](#itemupgradeinfo) · [`WeaponEnchantInfo`](#weaponenchantinfo)

## Functions

### C_Item.ActionBindsItem

```lua
C_Item.ActionBindsItem()
```

### C_Item.BindEnchant

```lua
C_Item.BindEnchant()
```

### C_Item.CanBeRefunded

```lua
canBeRefunded = C_Item.CanBeRefunded(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `canBeRefunded` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.CanItemTransmogAppearance

```lua
canTransmog, errorCode = C_Item.CanItemTransmogAppearance(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `canTransmog` | `bool` |  |
| `errorCode` | [`TransmogOutfitSlotError`](types-2.md#enumtransmogoutfitsloterror) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.CanScrapItem

```lua
canBeScrapped = C_Item.CanScrapItem(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `canBeScrapped` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.CanViewItemPowers

```lua
isItemViewable = C_Item.CanViewItemPowers(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isItemViewable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.ConfirmBindOnUse

```lua
C_Item.ConfirmBindOnUse()
```

### C_Item.ConfirmDeleteItem

```lua
C_Item.ConfirmDeleteItem(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Item.ConfirmNoRefundOnUse

```lua
C_Item.ConfirmNoRefundOnUse()
```

### C_Item.ConfirmOnUse

```lua
C_Item.ConfirmOnUse()
```

### C_Item.DeleteItem

```lua
C_Item.DeleteItem(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemContainSpec

```lua
result = C_Item.DoesItemContainSpec(itemInfo, classID, specID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `classID` | `number` |  |
| `specID` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemExist

```lua
itemExists = C_Item.DoesItemExist(emptiableItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `emptiableItemLocation` | `EmptiableItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `itemExists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemExistByID

```lua
itemExists = C_Item.DoesItemExistByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemExists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemMatchBonusTreeReplacement

```lua
matchesBonusTree = C_Item.DoesItemMatchBonusTreeReplacement(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `matchesBonusTree` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemMatchSpellItemCondition

```lua
matches = C_Item.DoesItemMatchSpellItemCondition(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemMatchTargetEnchantingSpell

```lua
matchesTargetEnchantingSpell = C_Item.DoesItemMatchTargetEnchantingSpell(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `matchesTargetEnchantingSpell` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemMatchTrackJump

```lua
matchesTrackJump = C_Item.DoesItemMatchTrackJump(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `matchesTrackJump` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DropItemOnUnit

```lua
C_Item.DropItemOnUnit(unitGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitGUID` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.EndBoundTradeable

```lua
C_Item.EndBoundTradeable(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.EndRefund

```lua
C_Item.EndRefund(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.EquipItemByName

```lua
C_Item.EquipItemByName(itemInfo, dstSlot?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `dstSlot` | `luaIndex` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetAppliedItemTransmogInfo

```lua
info? = C_Item.GetAppliedItemTransmogInfo(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | `ItemTransmogInfo` (`ItemTransmogInfoMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetBaseItemTransmogInfo

```lua
info? = C_Item.GetBaseItemTransmogInfo(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | `ItemTransmogInfo` (`ItemTransmogInfoMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetCurrentItemLevel

```lua
currentItemLevel? = C_Item.GetCurrentItemLevel(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `currentItemLevel` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetCurrentItemTransmogInfo

```lua
info? = C_Item.GetCurrentItemTransmogInfo(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | `ItemTransmogInfo` (`ItemTransmogInfoMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetDelvePreviewItemLink

```lua
itemLink? = C_Item.GetDelvePreviewItemLink(itemID, context)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `context` | `ItemCreationContext` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetDelvePreviewItemQuality

```lua
itemQuality = C_Item.GetDelvePreviewItemQuality(itemID, context)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `context` | `ItemCreationContext` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemQuality` | [`ItemQuality`](types.md#enumitemquality) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetDetailedItemLevelInfo

```lua
actualItemLevel, previewLevel, sparseItemLevel = C_Item.GetDetailedItemLevelInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `actualItemLevel` | `number` |  |
| `previewLevel` | `bool` |  |
| `sparseItemLevel` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetFirstTriggeredSpellForItem

```lua
spellID? = C_Item.GetFirstTriggeredSpellForItem(itemID, itemQuality)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemQuality` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemChildInfo

```lua
result = C_Item.GetItemChildInfo(itemInfo, slotID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `slotID` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemClassInfo

```lua
result = C_Item.GetItemClassInfo(itemClassID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemClassID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemConversionOutputIcon

```lua
icon? = C_Item.GetItemConversionOutputIcon(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `icon` | `fileID` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemCooldown

```lua
startTimeSeconds, durationSeconds, enableCooldownTimer = C_Item.GetItemCooldown(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTimeSeconds` | `number` |  |
| `durationSeconds` | `number` |  |
| `enableCooldownTimer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemCount

```lua
count = C_Item.GetItemCount(itemInfo, includeBank, includeUses, includeReagentBank, includeAccountBank)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `includeBank` | `bool` | default `false` |
| `includeUses` | `bool` | default `false` |
| `includeReagentBank` | `bool` | default `false` |
| `includeAccountBank` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemCreationContext

```lua
itemID, creationContext = C_Item.GetItemCreationContext(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `creationContext` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemFamily

```lua
result? = C_Item.GetItemFamily(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemGem

```lua
gemName, gemLink = C_Item.GetItemGem(hyperlink, index)
```

| Argument | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `gemName` | `string` |  |
| `gemLink` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemGemID

```lua
gemID = C_Item.GetItemGemID(itemInfo, index)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `gemID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemGUID

```lua
itemGUID = C_Item.GetItemGUID(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemIcon

```lua
icon? = C_Item.GetItemIcon(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `icon` | `fileID` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemIconByID

```lua
icon? = C_Item.GetItemIconByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `icon` | `fileID` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemID

```lua
itemID = C_Item.GetItemID(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemIDByGUID

```lua
itemID? = C_Item.GetItemIDByGUID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemIDForItemInfo

```lua
itemID = C_Item.GetItemIDForItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInfo

```lua
itemName, itemLink, itemQuality, itemLevel, itemMinLevel, itemType, itemSubType, itemStackCount, itemEquipLoc, itemTexture, sellPrice, classID, subclassID, bindType, expansionID, setID?, isCraftingReagent, itemDescription = C_Item.GetItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemName` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `itemQuality` | [`ItemQuality`](types.md#enumitemquality) |  |
| `itemLevel` | `number` |  |
| `itemMinLevel` | `number` |  |
| `itemType` | `cstring` |  |
| `itemSubType` | `cstring` |  |
| `itemStackCount` | `number` |  |
| `itemEquipLoc` | `cstring` |  |
| `itemTexture` | `fileID` |  |
| `sellPrice` | `number` |  |
| `classID` | `number` |  |
| `subclassID` | `number` |  |
| `bindType` | `number` |  |
| `expansionID` | `number` |  |
| `setID` | `number` | nilable |
| `isCraftingReagent` | `bool` |  |
| `itemDescription` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInfoInstant

```lua
itemID, itemType, itemSubType, itemEquipLoc, icon, classID, subClassID = C_Item.GetItemInfoInstant(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemType` | `cstring` |  |
| `itemSubType` | `cstring` |  |
| `itemEquipLoc` | `cstring` |  |
| `icon` | `fileID` |  |
| `classID` | `number` |  |
| `subClassID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInventorySlotInfo

```lua
result = C_Item.GetItemInventorySlotInfo(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | [`InventoryType`](types.md#enuminventorytype) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInventorySlotKey

```lua
result = C_Item.GetItemInventorySlotKey(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | [`InventoryType`](types.md#enuminventorytype) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInventoryType

```lua
inventoryType? = C_Item.GetItemInventoryType(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `inventoryType` | [`InventoryType`](types.md#enuminventorytype) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInventoryTypeByID

```lua
inventoryType? = C_Item.GetItemInventoryTypeByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `inventoryType` | [`InventoryType`](types.md#enuminventorytype) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemLearnTransmogSet

```lua
setID? = C_Item.GetItemLearnTransmogSet(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `setID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemLink

```lua
itemLink? = C_Item.GetItemLink(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemLinkByGUID

```lua
itemLink? = C_Item.GetItemLinkByGUID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemLocation

```lua
itemLocation? = C_Item.GetItemLocation(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemMaxStackSize

```lua
stackSize? = C_Item.GetItemMaxStackSize(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `stackSize` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemMaxStackSizeByID

```lua
stackSize? = C_Item.GetItemMaxStackSizeByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `stackSize` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemName

```lua
itemName? = C_Item.GetItemName(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `itemName` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemNameByID

```lua
itemName? = C_Item.GetItemNameByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemName` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemNumAddedSockets

```lua
socketCount = C_Item.GetItemNumAddedSockets(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `socketCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemNumSockets

```lua
socketCount = C_Item.GetItemNumSockets(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `socketCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemQuality

```lua
itemQuality? = C_Item.GetItemQuality(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `itemQuality` | [`ItemQuality`](types.md#enumitemquality) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemQualityByID

```lua
itemQuality? = C_Item.GetItemQualityByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemQuality` | [`ItemQuality`](types.md#enumitemquality) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemQualityColor

```lua
colorRGBR, colorRGBG, colorRGBB, qualityString = C_Item.GetItemQualityColor(quality)
```

| Argument | Type | Notes |
|---|---|---|
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |

| Returns | Type | Notes |
|---|---|---|
| `colorRGBR` | `number` |  |
| `colorRGBG` | `number` |  |
| `colorRGBB` | `number` |  |
| `qualityString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemSetInfo

```lua
result = C_Item.GetItemSetInfo(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemSpecInfo

```lua
specTable = C_Item.GetItemSpecInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `specTable` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemSpell

```lua
spellName, spellID = C_Item.GetItemSpell(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellName` | `cstring` |  |
| `spellID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemStatDelta

```lua
statTable = C_Item.GetItemStatDelta(itemLink1, itemLink2)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLink1` | `cstring` |  |
| `itemLink2` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `statTable` | `LuaValueVariant` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemStats

```lua
statTable = C_Item.GetItemStats(itemLink)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `statTable` | `LuaValueVariant` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemSubClassInfo

```lua
subClassName, subClassUsesInvType = C_Item.GetItemSubClassInfo(itemClassID, itemSubClassID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemClassID` | `number` |  |
| `itemSubClassID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `subClassName` | `cstring` |  |
| `subClassUsesInvType` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemUniqueness

```lua
limitCategory, limitMax = C_Item.GetItemUniqueness(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `limitCategory` | `number` |  |
| `limitMax` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemUniquenessByID

```lua
isUnique, limitCategoryName?, limitCategoryCount?, limitCategoryID? = C_Item.GetItemUniquenessByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUnique` | `bool` |  |
| `limitCategoryName` | `cstring` | nilable |
| `limitCategoryCount` | `number` | nilable |
| `limitCategoryID` | `number` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemUpgradeInfo

```lua
itemUpgradeInfo? = C_Item.GetItemUpgradeInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemUpgradeInfo` | [`ItemUpgradeInfo`](#itemupgradeinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetLimitedCurrencyItemInfo

```lua
name, icon, quantity, maxQuantity, totalEarned = C_Item.GetLimitedCurrencyItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |
| `quantity` | `number` |  |
| `maxQuantity` | `number` |  |
| `totalEarned` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetSetBonusesForSpecializationByItemID

```lua
itemSetSpellIDs = C_Item.GetSetBonusesForSpecializationByItemID(specID, itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemSetSpellIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Item.GetStackCount

```lua
stackCount = C_Item.GetStackCount(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `stackCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetWeaponEnchantInfo

```lua
enchants = C_Item.GetWeaponEnchantInfo(weaponSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `weaponSlot` | [`WeaponSlot`](types-2.md#enumweaponslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `enchants` | `table`&lt;[`WeaponEnchantInfo`](#weaponenchantinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsAnimaItemByID

```lua
isAnimaItem = C_Item.IsAnimaItemByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAnimaItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsArtifactPowerItem

```lua
result = C_Item.IsArtifactPowerItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsBound

```lua
isBound = C_Item.IsBound(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isBound` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsBoundToAccountUntilEquip

```lua
isBoundToAccountUntilEquip = C_Item.IsBoundToAccountUntilEquip(itemLocation)
```

You can use IsItemBindToAccountUntilEquip instead if the item is not in your inventory

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isBoundToAccountUntilEquip` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsConsumableItem

```lua
result = C_Item.IsConsumableItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsCorruptedItem

```lua
result? = C_Item.IsCorruptedItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsCosmeticItem

```lua
result? = C_Item.IsCosmeticItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsCurioItem

```lua
result? = C_Item.IsCurioItem(itemInfo)
```

Returns whether the item is a consumable curio that can be applied to a delves companion.

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsCurrentItem

```lua
result = C_Item.IsCurrentItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsDecorItem

```lua
isDecor? = C_Item.IsDecorItem(itemInfo)
```

Returns whether the item is a consumable decor item.

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isDecor` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsDressableItemByID

```lua
isDressableItem = C_Item.IsDressableItemByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isDressableItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsEquippableItem

```lua
result = C_Item.IsEquippableItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsEquippedItem

```lua
result = C_Item.IsEquippedItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsEquippedItemType

```lua
result = C_Item.IsEquippedItemType(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsHarmfulItem

```lua
result = C_Item.IsHarmfulItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsHelpfulItem

```lua
result = C_Item.IsHelpfulItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemBindToAccount

```lua
isItemBindToAccount = C_Item.IsItemBindToAccount(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isItemBindToAccount` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemBindToAccountUntilEquip

```lua
isItemBindToAccountUntilEquip = C_Item.IsItemBindToAccountUntilEquip(itemInfo)
```

You can use IsBoundToAccountUntilEquip instead if the item exists in your inventory

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isItemBindToAccountUntilEquip` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemConduit

```lua
isConduit = C_Item.IsItemConduit(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isConduit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemConvertibleAndValidForPlayer

```lua
isItemConvertibleAndValidForPlayer = C_Item.IsItemConvertibleAndValidForPlayer(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isItemConvertibleAndValidForPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemCorrupted

```lua
isCorrupted = C_Item.IsItemCorrupted(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isCorrupted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemCorruptionRelated

```lua
isCorruptionRelated = C_Item.IsItemCorruptionRelated(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isCorruptionRelated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemCorruptionResistant

```lua
isCorruptionResistant = C_Item.IsItemCorruptionResistant(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isCorruptionResistant` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemDataCached

```lua
isCached = C_Item.IsItemDataCached(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isCached` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemDataCachedByID

```lua
isCached = C_Item.IsItemDataCachedByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCached` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemGUIDInInventory

```lua
valid = C_Item.IsItemGUIDInInventory(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemInRange

```lua
result? = C_Item.IsItemInRange(itemInfo, targetToken)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `targetToken` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemKeystoneByID

```lua
isKeystone = C_Item.IsItemKeystoneByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isKeystone` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemSpecificToPlayerClass

```lua
isItemSpecificToPlayerClass = C_Item.IsItemSpecificToPlayerClass(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isItemSpecificToPlayerClass` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsLocked

```lua
isLocked = C_Item.IsLocked(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsRelicItem

```lua
result? = C_Item.IsRelicItem(itemInfo)
```

Returns whether the item is a consumable relic  that can be applied to an artifact weapon.

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsUsableItem

```lua
usable, noMana = C_Item.IsUsableItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `usable` | `bool` |  |
| `noMana` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.ItemHasRange

```lua
result = C_Item.ItemHasRange(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.LockItem

```lua
C_Item.LockItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.LockItemByGUID

```lua
C_Item.LockItemByGUID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.PickupItem

```lua
C_Item.PickupItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.ReplaceEnchant

```lua
C_Item.ReplaceEnchant()
```

### C_Item.ReplaceTradeEnchant

```lua
C_Item.ReplaceTradeEnchant()
```

### C_Item.ReplaceTradeskillEnchant

```lua
C_Item.ReplaceTradeskillEnchant()
```

### C_Item.RequestLoadItemData

```lua
C_Item.RequestLoadItemData(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.RequestLoadItemDataByID

```lua
C_Item.RequestLoadItemDataByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.UnlockItem

```lua
C_Item.UnlockItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.UnlockItemByGUID

```lua
C_Item.UnlockItemByGUID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.UseItemByName

```lua
C_Item.UseItemByName(itemInfo, target?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `target` | `cstring` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ItemInfoResult

Structure · from [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemName` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `itemQuality` | [`ItemQuality`](types.md#enumitemquality) |  |
| `itemLevel` | `number` |  |
| `itemMinLevel` | `number` |  |
| `itemType` | `cstring` |  |
| `itemSubType` | `cstring` |  |
| `itemStackCount` | `number` |  |
| `itemEquipLoc` | `cstring` |  |
| `itemTexture` | `fileID` |  |
| `sellPrice` | `number` |  |
| `classID` | `number` |  |
| `subclassID` | `number` |  |
| `bindType` | `number` |  |
| `expansionID` | `number` |  |
| `setID` | `number` | nilable |
| `isCraftingReagent` | `bool` |  |
| `itemDescription` | `cstring` |  |

### ItemUpgradeInfo

Structure · from [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currentLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `maxItemLevel` | `number` |  |
| `trackString` | `cstring` | nilable |
| `trackStringID` | `number` | nilable |

### WeaponEnchantInfo

Structure · from [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `hasEnchant` | `bool` |  |
| `enchantType` | [`ItemEnchantType`](types.md#enumitemenchanttype) |  |
| `timeLeft` | `number` |  |
| `charges` | `number` |  |
| `enchantID` | `number` |  |
| `enchantIconID` | `number` |  |
