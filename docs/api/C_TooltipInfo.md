# C_TooltipInfo

[API index](README.md)

Namespace · 82 functions on WoW Forever, 82 documented by Blizzard

Blizzard system [TooltipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TooltipInfoDocumentation.lua)

**Functions:** [`GetAchievementByID`](#c_tooltipinfogetachievementbyid) · [`GetAction`](#c_tooltipinfogetaction) · [`GetArtifactItem`](#c_tooltipinfogetartifactitem) · [`GetArtifactPowerByID`](#c_tooltipinfogetartifactpowerbyid) · [`GetAzeriteEssence`](#c_tooltipinfogetazeriteessence) · [`GetAzeriteEssenceSlot`](#c_tooltipinfogetazeriteessenceslot) · [`GetAzeritePower`](#c_tooltipinfogetazeritepower) · [`GetBackpackToken`](#c_tooltipinfogetbackpacktoken) · [`GetBagItem`](#c_tooltipinfogetbagitem) · [`GetBagItemChild`](#c_tooltipinfogetbagitemchild) · [`GetBuybackItem`](#c_tooltipinfogetbuybackitem) · [`GetCompanionPet`](#c_tooltipinfogetcompanionpet) · [`GetConduit`](#c_tooltipinfogetconduit) · [`GetCurrencyByID`](#c_tooltipinfogetcurrencybyid) · [`GetCurrencyToken`](#c_tooltipinfogetcurrencytoken) · [`GetEnhancedConduit`](#c_tooltipinfogetenhancedconduit) · [`GetEquipmentSet`](#c_tooltipinfogetequipmentset) · [`GetExistingSocketGem`](#c_tooltipinfogetexistingsocketgem) · [`GetGuildBankItem`](#c_tooltipinfogetguildbankitem) · [`GetHeirloomByItemID`](#c_tooltipinfogetheirloombyitemid) · [`GetHyperlink`](#c_tooltipinfogethyperlink) · [`GetInboxItem`](#c_tooltipinfogetinboxitem) · [`GetInstanceLockEncountersComplete`](#c_tooltipinfogetinstancelockencounterscomplete) · [`GetInventoryItem`](#c_tooltipinfogetinventoryitem) · [`GetInventoryItemByID`](#c_tooltipinfogetinventoryitembyid) · [`GetItemByGUID`](#c_tooltipinfogetitembyguid) · [`GetItemByID`](#c_tooltipinfogetitembyid) · [`GetItemByItemModifiedAppearanceID`](#c_tooltipinfogetitembyitemmodifiedappearanceid) · [`GetItemInteractionItem`](#c_tooltipinfogetiteminteractionitem) · [`GetItemKey`](#c_tooltipinfogetitemkey) · [`GetLFGDungeonReward`](#c_tooltipinfogetlfgdungeonreward) · [`GetLFGDungeonShortageReward`](#c_tooltipinfogetlfgdungeonshortagereward) · [`GetLootCurrency`](#c_tooltipinfogetlootcurrency) · [`GetLootItem`](#c_tooltipinfogetlootitem) · [`GetLootRollItem`](#c_tooltipinfogetlootrollitem) · [`GetMerchantCostItem`](#c_tooltipinfogetmerchantcostitem) · [`GetMerchantItem`](#c_tooltipinfogetmerchantitem) · [`GetMinimapMouseover`](#c_tooltipinfogetminimapmouseover) · [`GetMountBySpellID`](#c_tooltipinfogetmountbyspellid) · [`GetOutfit`](#c_tooltipinfogetoutfit) · [`GetOwnedItemByID`](#c_tooltipinfogetowneditembyid) · [`GetPetAction`](#c_tooltipinfogetpetaction) · [`GetPossession`](#c_tooltipinfogetpossession) · [`GetPvpBrawl`](#c_tooltipinfogetpvpbrawl) · [`GetPvpTalent`](#c_tooltipinfogetpvptalent) · [`GetQuestCurrency`](#c_tooltipinfogetquestcurrency) · [`GetQuestItem`](#c_tooltipinfogetquestitem) · [`GetQuestLogCurrency`](#c_tooltipinfogetquestlogcurrency) · [`GetQuestLogItem`](#c_tooltipinfogetquestlogitem) · [`GetQuestLogSpecialItem`](#c_tooltipinfogetquestlogspecialitem) · [`GetQuestPartyProgress`](#c_tooltipinfogetquestpartyprogress) · [`GetRecipeRankInfo`](#c_tooltipinfogetreciperankinfo) · [`GetRecipeReagentItem`](#c_tooltipinfogetrecipereagentitem) · [`GetRecipeResultItem`](#c_tooltipinfogetreciperesultitem) · [`GetRecipeResultItemForOrder`](#c_tooltipinfogetreciperesultitemfororder) · [`GetRuneforgeResultItem`](#c_tooltipinfogetruneforgeresultitem) · [`GetSendMailItem`](#c_tooltipinfogetsendmailitem) · [`GetShapeshift`](#c_tooltipinfogetshapeshift) · [`GetSlottedKeystone`](#c_tooltipinfogetslottedkeystone) · [`GetSocketedItem`](#c_tooltipinfogetsocketeditem) · [`GetSocketedRelic`](#c_tooltipinfogetsocketedrelic) · [`GetSocketGem`](#c_tooltipinfogetsocketgem) · [`GetSpellBookItem`](#c_tooltipinfogetspellbookitem) · [`GetSpellByID`](#c_tooltipinfogetspellbyid) · [`GetTalent`](#c_tooltipinfogettalent) · [`GetTotem`](#c_tooltipinfogettotem) · [`GetToyByItemID`](#c_tooltipinfogettoybyitemid) · [`GetTradePlayerItem`](#c_tooltipinfogettradeplayeritem) · [`GetTradeTargetItem`](#c_tooltipinfogettradetargetitem) · [`GetTrainerService`](#c_tooltipinfogettrainerservice) · [`GetTraitEntry`](#c_tooltipinfogettraitentry) · [`GetUnit`](#c_tooltipinfogetunit) · [`GetUnitAura`](#c_tooltipinfogetunitaura) · [`GetUnitAuraByAuraInstanceID`](#c_tooltipinfogetunitaurabyaurainstanceid) · [`GetUnitBuff`](#c_tooltipinfogetunitbuff) · [`GetUnitBuffByAuraInstanceID`](#c_tooltipinfogetunitbuffbyaurainstanceid) · [`GetUnitDebuff`](#c_tooltipinfogetunitdebuff) · [`GetUnitDebuffByAuraInstanceID`](#c_tooltipinfogetunitdebuffbyaurainstanceid) · [`GetUpgradeItem`](#c_tooltipinfogetupgradeitem) · [`GetWeeklyReward`](#c_tooltipinfogetweeklyreward) · [`GetWorldCursor`](#c_tooltipinfogetworldcursor) · [`GetWorldLootObject`](#c_tooltipinfogetworldlootobject)

**Events:** [`HIDE_HYPERLINK_TOOLTIP`](events-1.md#hide_hyperlink_tooltip) · [`SHOW_HYPERLINK_TOOLTIP`](events-2.md#show_hyperlink_tooltip) · [`TOOLTIP_DATA_UPDATE`](events-2.md#tooltip_data_update)

## Functions

### C_TooltipInfo.GetAchievementByID

```lua
data = C_TooltipInfo.GetAchievementByID(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetAction

```lua
data = C_TooltipInfo.GetAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetArtifactItem

```lua
data = C_TooltipInfo.GetArtifactItem()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetArtifactPowerByID

```lua
data = C_TooltipInfo.GetArtifactPowerByID(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetAzeriteEssence

```lua
data = C_TooltipInfo.GetAzeriteEssence(essenceID, rank?)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `rank` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetAzeriteEssenceSlot

```lua
data = C_TooltipInfo.GetAzeriteEssenceSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`AzeriteEssenceSlot`](types.md#enumazeriteessenceslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetAzeritePower

```lua
data = C_TooltipInfo.GetAzeritePower(itemID, itemLevel, powerID, owningItemLink?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemLevel` | `number` |  |
| `powerID` | `number` |  |
| `owningItemLink` | `cstring` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetBackpackToken

```lua
data = C_TooltipInfo.GetBackpackToken(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetBagItem

```lua
data = C_TooltipInfo.GetBagItem(bagIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetBagItemChild

```lua
data = C_TooltipInfo.GetBagItemChild(bagIndex, slotIndex, equipSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `equipSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetBuybackItem

```lua
data = C_TooltipInfo.GetBuybackItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetCompanionPet

```lua
data = C_TooltipInfo.GetCompanionPet(petGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `petGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetConduit

```lua
data = C_TooltipInfo.GetConduit(conduitID, conduitRank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetCurrencyByID

```lua
data = C_TooltipInfo.GetCurrencyByID(currencyID, amount?)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `amount` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetCurrencyToken

```lua
data = C_TooltipInfo.GetCurrencyToken(tokenIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `tokenIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetEnhancedConduit

```lua
data = C_TooltipInfo.GetEnhancedConduit(conduitID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `rank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetEquipmentSet

```lua
data = C_TooltipInfo.GetEquipmentSet(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetExistingSocketGem

```lua
data = C_TooltipInfo.GetExistingSocketGem(index, toDestroy?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `toDestroy` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetGuildBankItem

```lua
data = C_TooltipInfo.GetGuildBankItem(tab, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `tab` | `luaIndex` |  |
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetHeirloomByItemID

```lua
data = C_TooltipInfo.GetHeirloomByItemID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetHyperlink

```lua
data = C_TooltipInfo.GetHyperlink(hyperlink, optionalArg1?, optionalArg2?, hideVendorPrice?)
```

| Argument | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |
| `optionalArg1` | `number` | optional |
| `optionalArg2` | `number` | optional |
| `hideVendorPrice` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetInboxItem

```lua
data = C_TooltipInfo.GetInboxItem(messageIndex, attachmentIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `messageIndex` | `luaIndex` |  |
| `attachmentIndex` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetInstanceLockEncountersComplete

```lua
data = C_TooltipInfo.GetInstanceLockEncountersComplete(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetInventoryItem

```lua
data = C_TooltipInfo.GetInventoryItem(unit, slot, hideUselessStats?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `slot` | `luaIndex` |  |
| `hideUselessStats` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetInventoryItemByID

```lua
data = C_TooltipInfo.GetInventoryItemByID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetItemByGUID

```lua
data = C_TooltipInfo.GetItemByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetItemByID

```lua
data = C_TooltipInfo.GetItemByID(itemID, quality?, itemContext?, treasureContextLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quality` | `number` | optional |
| `itemContext` | `number` | optional |
| `treasureContextLevel` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetItemByItemModifiedAppearanceID

```lua
data = C_TooltipInfo.GetItemByItemModifiedAppearanceID(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetItemInteractionItem

```lua
data = C_TooltipInfo.GetItemInteractionItem()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetItemKey

```lua
data = C_TooltipInfo.GetItemKey(itemID, itemLevel, itemSuffix, requiredLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemLevel` | `number` |  |
| `itemSuffix` | `number` |  |
| `requiredLevel` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLFGDungeonReward

```lua
data = C_TooltipInfo.GetLFGDungeonReward(dungeonID, lootIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |
| `lootIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLFGDungeonShortageReward

```lua
data = C_TooltipInfo.GetLFGDungeonShortageReward(dungeonID, shortageSeverity, lootIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |
| `shortageSeverity` | `luaIndex` |  |
| `lootIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLootCurrency

```lua
data = C_TooltipInfo.GetLootCurrency(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLootItem

```lua
data = C_TooltipInfo.GetLootItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLootRollItem

```lua
data = C_TooltipInfo.GetLootRollItem(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetMerchantCostItem

```lua
data = C_TooltipInfo.GetMerchantCostItem(slot, costIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |
| `costIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetMerchantItem

```lua
data = C_TooltipInfo.GetMerchantItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetMinimapMouseover

```lua
data = C_TooltipInfo.GetMinimapMouseover()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetMountBySpellID

```lua
data = C_TooltipInfo.GetMountBySpellID(spellID, checkIndoors?)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |
| `checkIndoors` | `bool` | optional; `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_TooltipInfo.GetOutfit

```lua
data = C_TooltipInfo.GetOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetOwnedItemByID

```lua
data = C_TooltipInfo.GetOwnedItemByID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetPetAction

```lua
data = C_TooltipInfo.GetPetAction(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetPossession

```lua
data = C_TooltipInfo.GetPossession(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetPvpBrawl

```lua
data = C_TooltipInfo.GetPvpBrawl(isSpecial?)
```

| Argument | Type | Notes |
|---|---|---|
| `isSpecial` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetPvpTalent

```lua
data = C_TooltipInfo.GetPvpTalent(talentID, isInspect?, groupIndex?, talentIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `isInspect` | `bool` | optional |
| `groupIndex` | `luaIndex` | optional |
| `talentIndex` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestCurrency

```lua
data = C_TooltipInfo.GetQuestCurrency(type, currencyIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `currencyIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestItem

```lua
data = C_TooltipInfo.GetQuestItem(type, itemIndex, allowCollectionText?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `itemIndex` | `luaIndex` |  |
| `allowCollectionText` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestLogCurrency

```lua
data = C_TooltipInfo.GetQuestLogCurrency(type, currencyIndex, questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `currencyIndex` | `luaIndex` |  |
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestLogItem

```lua
data = C_TooltipInfo.GetQuestLogItem(type, itemIndex, questID?, allowCollectionText?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `itemIndex` | `luaIndex` |  |
| `questID` | `number` | optional |
| `allowCollectionText` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestLogSpecialItem

```lua
data = C_TooltipInfo.GetQuestLogSpecialItem(questIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestPartyProgress

```lua
data = C_TooltipInfo.GetQuestPartyProgress(questID, omitTitle?, ignoreActivePlayer?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `omitTitle` | `bool` | optional |
| `ignoreActivePlayer` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRecipeRankInfo

```lua
data = C_TooltipInfo.GetRecipeRankInfo(recipeID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `rank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRecipeReagentItem

```lua
data = C_TooltipInfo.GetRecipeReagentItem(recipeSpellID, dataSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `dataSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRecipeResultItem

```lua
data = C_TooltipInfo.GetRecipeResultItem(recipeID, reagentInfos?, recraftItemGUID?, recipeLevel?, overrideQualityID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `reagentInfos` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |
| `recraftItemGUID` | `WOWGUID` | optional |
| `recipeLevel` | `luaIndex` | optional |
| `overrideQualityID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRecipeResultItemForOrder

```lua
data = C_TooltipInfo.GetRecipeResultItemForOrder(recipeID, reagentInfos?, orderID?, recipeLevel?, overrideQualityID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `reagentInfos` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |
| `orderID` | `BigUInteger` | optional |
| `recipeLevel` | `luaIndex` | optional |
| `overrideQualityID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRuneforgeResultItem

```lua
data = C_TooltipInfo.GetRuneforgeResultItem(itemGUID, itemLevel, powerID?, modifiers?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `itemLevel` | `number` |  |
| `powerID` | `number` | optional |
| `modifiers` | `table`&lt;`number`&gt; | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSendMailItem

```lua
data = C_TooltipInfo.GetSendMailItem(attachmentIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `attachmentIndex` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetShapeshift

```lua
data = C_TooltipInfo.GetShapeshift(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSlottedKeystone

```lua
data = C_TooltipInfo.GetSlottedKeystone()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetSocketedItem

```lua
data = C_TooltipInfo.GetSocketedItem()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetSocketedRelic

```lua
data = C_TooltipInfo.GetSocketedRelic(slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSocketGem

```lua
data = C_TooltipInfo.GetSocketGem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSpellBookItem

```lua
data = C_TooltipInfo.GetSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSpellByID

```lua
data = C_TooltipInfo.GetSpellByID(spellID, isPet?, showSubtext?, dontOverride?, difficultyID?, isLink?)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |
| `isPet` | `bool` | optional; `NeverSecret` |
| `showSubtext` | `bool` | optional; `NeverSecret` |
| `dontOverride` | `bool` | optional; `NeverSecret` |
| `difficultyID` | `number` | optional; `NeverSecret` |
| `isLink` | `bool` | optional; `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_TooltipInfo.GetTalent

```lua
data = C_TooltipInfo.GetTalent(talentID, isInspect?, groupIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `isInspect` | `bool` | optional |
| `groupIndex` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTotem

```lua
data = C_TooltipInfo.GetTotem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetToyByItemID

```lua
data = C_TooltipInfo.GetToyByItemID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTradePlayerItem

```lua
data = C_TooltipInfo.GetTradePlayerItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTradeTargetItem

```lua
data = C_TooltipInfo.GetTradeTargetItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTrainerService

```lua
data = C_TooltipInfo.GetTrainerService(serviceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `serviceIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTraitEntry

```lua
data = C_TooltipInfo.GetTraitEntry(entryID, rank?)
```

| Argument | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |
| `rank` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnit

```lua
data = C_TooltipInfo.GetUnit(unit, hideStatus?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `hideStatus` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitAura

```lua
data = C_TooltipInfo.GetUnitAura(unitToken, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` | `NeverSecret` |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitAuraByAuraInstanceID

```lua
data = C_TooltipInfo.GetUnitAuraByAuraInstanceID(unitToken, auraInstanceID, filter?)
```

Obtains aura info like other functions with the caveat that the filters will always at least include the typically mutually exclusive HELPFUL\|HARMFUL regardless of what the argument value is set to

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitBuff

```lua
data = C_TooltipInfo.GetUnitBuff(unitToken, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitBuffByAuraInstanceID

```lua
data = C_TooltipInfo.GetUnitBuffByAuraInstanceID(unitToken, auraInstanceID, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitDebuff

```lua
data = C_TooltipInfo.GetUnitDebuff(unitToken, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitDebuffByAuraInstanceID

```lua
data = C_TooltipInfo.GetUnitDebuffByAuraInstanceID(unitToken, auraInstanceID, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUpgradeItem

```lua
data = C_TooltipInfo.GetUpgradeItem()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetWeeklyReward

```lua
data = C_TooltipInfo.GetWeeklyReward(itemDBID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemDBID` | `WeeklyRewardItemDBID` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetWorldCursor

```lua
data = C_TooltipInfo.GetWorldCursor()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetWorldLootObject

```lua
data = C_TooltipInfo.GetWorldLootObject(unitTokenString)
```

| Argument | Type | Notes |
|---|---|---|
| `unitTokenString` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`
