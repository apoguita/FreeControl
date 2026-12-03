# C_TradeSkillUI

[API index](README.md)

Namespace · 146 functions on WoW Forever, 89 documented by Blizzard

Blizzard system [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua)

**Functions:** [`AnyRecipeCategoriesFiltered`](#c_tradeskilluianyrecipecategoriesfiltered) · [`AreAnyInventorySlotsFiltered`](#c_tradeskilluiareanyinventoryslotsfiltered) · [`CancelProfessionRespec`](#c_tradeskilluicancelprofessionrespec) · [`CanObliterateCursorItem`](#c_tradeskilluicanobliteratecursoritem) · [`CanStoreEnchantInItem`](#c_tradeskilluicanstoreenchantinitem) · [`CanTradeSkillListLink`](#c_tradeskilluicantradeskilllistlink) · [`CanTradeSkillShowCraftingUI`](#c_tradeskilluicantradeskillshowcraftingui) · [`CheckRespecNPC`](#c_tradeskilluicheckrespecnpc) · [`ClearInventorySlotFilter`](#c_tradeskilluiclearinventoryslotfilter) · [`ClearPendingObliterateItem`](#c_tradeskilluiclearpendingobliterateitem) · [`ClearRecipeCategoryFilter`](#c_tradeskilluiclearrecipecategoryfilter) · [`ClearRecipeSourceTypeFilter`](#c_tradeskilluiclearrecipesourcetypefilter) · [`CloseObliterumForge`](#c_tradeskilluicloseobliterumforge) · [`CloseTradeSkill`](#c_tradeskilluiclosetradeskill) · [`ConfirmProfessionRespec`](#c_tradeskilluiconfirmprofessionrespec) · [`CraftEnchant`](#c_tradeskilluicraftenchant) · [`CraftRecipe`](#c_tradeskilluicraftrecipe) · [`CraftSalvage`](#c_tradeskilluicraftsalvage) · [`DoesRecraftingRecipeAcceptItem`](#c_tradeskilluidoesrecraftingrecipeacceptitem) · [`DropPendingObliterateItemFromCursor`](#c_tradeskilluidroppendingobliterateitemfromcursor) · [`GetAllFilterableInventorySlots`](#c_tradeskilluigetallfilterableinventoryslots) · [`GetAllFilterableInventorySlotsCount`](#c_tradeskilluigetallfilterableinventoryslotscount) · [`GetAllProfessionTradeSkillLines`](#c_tradeskilluigetallprofessiontradeskilllines) · [`GetAllRecipeIDs`](#c_tradeskilluigetallrecipeids) · [`GetBaseProfessionInfo`](#c_tradeskilluigetbaseprofessioninfo) · [`GetCategories`](#c_tradeskilluigetcategories) · [`GetCategoryInfo`](#c_tradeskilluigetcategoryinfo) · [`GetChildProfessionInfo`](#c_tradeskilluigetchildprofessioninfo) · [`GetChildProfessionInfos`](#c_tradeskilluigetchildprofessioninfos) · [`GetConcentrationCurrencyID`](#c_tradeskilluigetconcentrationcurrencyid) · [`GetCraftableCount`](#c_tradeskilluigetcraftablecount) · [`GetCraftingOperationInfo`](#c_tradeskilluigetcraftingoperationinfo) · [`GetCraftingOperationInfoForOrder`](#c_tradeskilluigetcraftingoperationinfofororder) · [`GetCraftingReagentBonusText`](#c_tradeskilluigetcraftingreagentbonustext) · [`GetCraftingTargetItems`](#c_tradeskilluigetcraftingtargetitems) · [`GetDependentReagents`](#c_tradeskilluigetdependentreagents) · [`GetEnchantItems`](#c_tradeskilluigetenchantitems) · [`GetFactionSpecificOutputItem`](#c_tradeskilluigetfactionspecificoutputitem) · [`GetFilterableInventorySlotName`](#c_tradeskilluigetfilterableinventoryslotname) · [`GetFilterableInventorySlots`](#c_tradeskilluigetfilterableinventoryslots) · [`GetFilteredRecipeIDs`](#c_tradeskilluigetfilteredrecipeids) · [`GetGatheringOperationInfo`](#c_tradeskilluigetgatheringoperationinfo) · [`GetHideUnownedFlags`](#c_tradeskilluigethideunownedflags) · [`GetItemCraftedQualityByItemInfo`](#c_tradeskilluigetitemcraftedqualitybyiteminfo) · [`GetItemCraftedQualityInfo`](#c_tradeskilluigetitemcraftedqualityinfo) · [`GetItemReagentQualityByItemInfo`](#c_tradeskilluigetitemreagentqualitybyiteminfo) · [`GetItemReagentQualityInfo`](#c_tradeskilluigetitemreagentqualityinfo) · [`GetItemSlotModifications`](#c_tradeskilluigetitemslotmodifications) · [`GetItemSlotModificationsForOrder`](#c_tradeskilluigetitemslotmodificationsfororder) · [`GetObliterateSpellID`](#c_tradeskilluigetobliteratespellid) · [`GetOnlyShowFirstCraftRecipes`](#c_tradeskilluigetonlyshowfirstcraftrecipes) · [`GetOnlyShowMakeableRecipes`](#c_tradeskilluigetonlyshowmakeablerecipes) · [`GetOnlyShowSkillUpRecipes`](#c_tradeskilluigetonlyshowskilluprecipes) · [`GetOriginalCraftRecipeID`](#c_tradeskilluigetoriginalcraftrecipeid) · [`GetPendingObliterateItemID`](#c_tradeskilluigetpendingobliterateitemid) · [`GetPendingObliterateItemLink`](#c_tradeskilluigetpendingobliterateitemlink) · [`GetProfessionByInventorySlot`](#c_tradeskilluigetprofessionbyinventoryslot) · [`GetProfessionChildSkillLineID`](#c_tradeskilluigetprofessionchildskilllineid) · [`GetProfessionForCursorItem`](#c_tradeskilluigetprofessionforcursoritem) · [`GetProfessionInfoByRecipeID`](#c_tradeskilluigetprofessioninfobyrecipeid) · [`GetProfessionInfoBySkillLineID`](#c_tradeskilluigetprofessioninfobyskilllineid) · [`GetProfessionInventorySlots`](#c_tradeskilluigetprofessioninventoryslots) · [`GetProfessionNameForSkillLineAbility`](#c_tradeskilluigetprofessionnameforskilllineability) · [`GetProfessionSkillLineID`](#c_tradeskilluigetprofessionskilllineid) · [`GetProfessionSlots`](#c_tradeskilluigetprofessionslots) · [`GetProfessionSpells`](#c_tradeskilluigetprofessionspells) · [`GetQualitiesForRecipe`](#c_tradeskilluigetqualitiesforrecipe) · [`GetReagentDifficultyText`](#c_tradeskilluigetreagentdifficultytext) · [`GetReagentSlotStatus`](#c_tradeskilluigetreagentslotstatus) · [`GetRecipeCooldown`](#c_tradeskilluigetrecipecooldown) · [`GetRecipeDescription`](#c_tradeskilluigetrecipedescription) · [`GetRecipeInfo`](#c_tradeskilluigetrecipeinfo) · [`GetRecipeInfoForSkillLineAbility`](#c_tradeskilluigetrecipeinfoforskilllineability) · [`GetRecipeItemLevelFilter`](#c_tradeskilluigetrecipeitemlevelfilter) · [`GetRecipeItemLink`](#c_tradeskilluigetrecipeitemlink) · [`GetRecipeItemNameFilter`](#c_tradeskilluigetrecipeitemnamefilter) · [`GetRecipeItemQualityInfo`](#c_tradeskilluigetrecipeitemqualityinfo) · [`GetRecipeLink`](#c_tradeskilluigetrecipelink) · [`GetRecipeOutputItemData`](#c_tradeskilluigetrecipeoutputitemdata) · [`GetRecipeQualityItemIDs`](#c_tradeskilluigetrecipequalityitemids) · [`GetRecipeQualityReagentLink`](#c_tradeskilluigetrecipequalityreagentlink) · [`GetRecipeRequirements`](#c_tradeskilluigetreciperequirements) · [`GetRecipeSchematic`](#c_tradeskilluigetrecipeschematic) · [`GetRecipeSourceText`](#c_tradeskilluigetrecipesourcetext) · [`GetRecipesTracked`](#c_tradeskilluigetrecipestracked) · [`GetRecraftItems`](#c_tradeskilluigetrecraftitems) · [`GetRecraftRemovalWarnings`](#c_tradeskilluigetrecraftremovalwarnings) · [`GetRemainingRecasts`](#c_tradeskilluigetremainingrecasts) · [`GetSalvagableItemIDs`](#c_tradeskilluigetsalvagableitemids) · [`GetShowLearned`](#c_tradeskilluigetshowlearned) · [`GetShowUnlearned`](#c_tradeskilluigetshowunlearned) · [`GetSkillLineForGear`](#c_tradeskilluigetskilllineforgear) · [`GetSourceTypeFilter`](#c_tradeskilluigetsourcetypefilter) · [`GetSubCategories`](#c_tradeskilluigetsubcategories) · [`GetTradeSkillDisplayName`](#c_tradeskilluigettradeskilldisplayname) · [`GetTradeSkillLineForRecipe`](#c_tradeskilluigettradeskilllineforrecipe) · [`GetTradeSkillListLink`](#c_tradeskilluigettradeskilllistlink) · [`GetTradeSkillTexture`](#c_tradeskilluigettradeskilltexture) · [`HasFavoriteOrderRecipes`](#c_tradeskilluihasfavoriteorderrecipes) · [`IsAnyRecipeFromSource`](#c_tradeskilluiisanyrecipefromsource) · [`IsDataSourceChanging`](#c_tradeskilluiisdatasourcechanging) · [`IsEnchantTargetValid`](#c_tradeskilluiisenchanttargetvalid) · [`IsGuildTradeSkillsEnabled`](#c_tradeskilluiisguildtradeskillsenabled) · [`IsInventorySlotFiltered`](#c_tradeskilluiisinventoryslotfiltered) · [`IsNearProfessionSpellFocus`](#c_tradeskilluiisnearprofessionspellfocus) · [`IsNPCCrafting`](#c_tradeskilluiisnpccrafting) · [`IsOriginalCraftRecipeLearned`](#c_tradeskilluiisoriginalcraftrecipelearned) · [`IsRecipeCategoryFiltered`](#c_tradeskilluiisrecipecategoryfiltered) · [`IsRecipeFavorite`](#c_tradeskilluiisrecipefavorite) · [`IsRecipeFirstCraft`](#c_tradeskilluiisrecipefirstcraft) · [`IsRecipeInBaseSkillLine`](#c_tradeskilluiisrecipeinbaseskillline) · [`IsRecipeInSkillLine`](#c_tradeskilluiisrecipeinskillline) · [`IsRecipeProfessionLearned`](#c_tradeskilluiisrecipeprofessionlearned) · [`IsRecipeRepeating`](#c_tradeskilluiisreciperepeating) · [`IsRecipeSearchInProgress`](#c_tradeskilluiisrecipesearchinprogress) · [`IsRecipeSourceTypeFiltered`](#c_tradeskilluiisrecipesourcetypefiltered) · [`IsRecipeTracked`](#c_tradeskilluiisrecipetracked) · [`IsRecraftItemEquipped`](#c_tradeskilluiisrecraftitemequipped) · [`IsRecraftReagentValid`](#c_tradeskilluiisrecraftreagentvalid) · [`IsRuneforging`](#c_tradeskilluiisruneforging) · [`IsTradeSkillGuild`](#c_tradeskilluiistradeskillguild) · [`IsTradeSkillGuildMember`](#c_tradeskilluiistradeskillguildmember) · [`IsTradeSkillLinked`](#c_tradeskilluiistradeskilllinked) · [`IsTradeSkillReady`](#c_tradeskilluiistradeskillready) · [`ObliterateItem`](#c_tradeskilluiobliterateitem) · [`OpenRecipe`](#c_tradeskilluiopenrecipe) · [`OpenTradeSkill`](#c_tradeskilluiopentradeskill) · [`RecraftLimitCategoryValid`](#c_tradeskilluirecraftlimitcategoryvalid) · [`RecraftRecipe`](#c_tradeskilluirecraftrecipe) · [`RecraftRecipeForOrder`](#c_tradeskilluirecraftrecipefororder) · [`SetInventorySlotFilter`](#c_tradeskilluisetinventoryslotfilter) · [`SetOnlyShowAvailableForOrders`](#c_tradeskilluisetonlyshowavailablefororders) · [`SetOnlyShowFirstCraftRecipes`](#c_tradeskilluisetonlyshowfirstcraftrecipes) · [`SetOnlyShowMakeableRecipes`](#c_tradeskilluisetonlyshowmakeablerecipes) · [`SetOnlyShowSkillUpRecipes`](#c_tradeskilluisetonlyshowskilluprecipes) · [`SetProfessionChildSkillLineID`](#c_tradeskilluisetprofessionchildskilllineid) · [`SetRecipeCategoryFilter`](#c_tradeskilluisetrecipecategoryfilter) · [`SetRecipeFavorite`](#c_tradeskilluisetrecipefavorite) · [`SetRecipeItemLevelFilter`](#c_tradeskilluisetrecipeitemlevelfilter) · [`SetRecipeItemNameFilter`](#c_tradeskilluisetrecipeitemnamefilter) · [`SetRecipeSourceTypeFilter`](#c_tradeskilluisetrecipesourcetypefilter) · [`SetRecipeTracked`](#c_tradeskilluisetrecipetracked) · [`SetShowLearned`](#c_tradeskilluisetshowlearned) · [`SetShowUnlearned`](#c_tradeskilluisetshowunlearned) · [`SetSourceTypeFilter`](#c_tradeskilluisetsourcetypefilter) · [`StopRecipeRepeat`](#c_tradeskilluistopreciperepeat)

**Events:** [`CRAFTING_DETAILS_UPDATE`](events-1.md#crafting_details_update) · [`NEW_RECIPE_LEARNED`](events-2.md#new_recipe_learned) · [`OBLITERUM_FORGE_PENDING_ITEM_CHANGED`](events-2.md#obliterum_forge_pending_item_changed) · [`OPEN_RECIPE_RESPONSE`](events-2.md#open_recipe_response) · [`PROFESSION_RESPEC_CONFIRMATION`](events-2.md#profession_respec_confirmation) · [`TRACKED_RECIPE_UPDATE`](events-2.md#tracked_recipe_update) · [`TRADE_SKILL_CLOSE`](events-2.md#trade_skill_close) · [`TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED`](events-2.md#trade_skill_crafting_reagent_bonus_text_updated) · [`TRADE_SKILL_CRAFT_BEGIN`](events-2.md#trade_skill_craft_begin) · [`TRADE_SKILL_CURRENCY_REWARD_RESULT`](events-2.md#trade_skill_currency_reward_result) · [`TRADE_SKILL_DATA_SOURCE_CHANGED`](events-2.md#trade_skill_data_source_changed) · [`TRADE_SKILL_DATA_SOURCE_CHANGING`](events-2.md#trade_skill_data_source_changing) · [`TRADE_SKILL_DETAILS_UPDATE`](events-2.md#trade_skill_details_update) · [`TRADE_SKILL_FAVORITES_CHANGED`](events-2.md#trade_skill_favorites_changed) · [`TRADE_SKILL_ITEM_CRAFTED_RESULT`](events-2.md#trade_skill_item_crafted_result) · [`TRADE_SKILL_ITEM_UPDATE`](events-2.md#trade_skill_item_update) · [`TRADE_SKILL_LIST_UPDATE`](events-2.md#trade_skill_list_update) · [`TRADE_SKILL_NAME_UPDATE`](events-2.md#trade_skill_name_update) · [`TRADE_SKILL_SHOW`](events-2.md#trade_skill_show) · [`UPDATE_TRADESKILL_CAST_STOPPED`](events-2.md#update_tradeskill_cast_stopped)

## Functions

### C_TradeSkillUI.AnyRecipeCategoriesFiltered

```lua
C_TradeSkillUI.AnyRecipeCategoriesFiltered(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.AreAnyInventorySlotsFiltered

```lua
C_TradeSkillUI.AreAnyInventorySlotsFiltered(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.CancelProfessionRespec

```lua
C_TradeSkillUI.CancelProfessionRespec()
```

### C_TradeSkillUI.CanObliterateCursorItem

```lua
C_TradeSkillUI.CanObliterateCursorItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.CanStoreEnchantInItem

```lua
canStore = C_TradeSkillUI.CanStoreEnchantInItem(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `canStore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.CanTradeSkillListLink

```lua
C_TradeSkillUI.CanTradeSkillListLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.CanTradeSkillShowCraftingUI

```lua
canShow = C_TradeSkillUI.CanTradeSkillShowCraftingUI(tradeSkillSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `tradeSkillSpellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canShow` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.CheckRespecNPC

```lua
canInteract = C_TradeSkillUI.CheckRespecNPC()
```

| Returns | Type | Notes |
|---|---|---|
| `canInteract` | `bool` |  |

### C_TradeSkillUI.ClearInventorySlotFilter

```lua
C_TradeSkillUI.ClearInventorySlotFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.ClearPendingObliterateItem

```lua
C_TradeSkillUI.ClearPendingObliterateItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.ClearRecipeCategoryFilter

```lua
C_TradeSkillUI.ClearRecipeCategoryFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.ClearRecipeSourceTypeFilter

```lua
C_TradeSkillUI.ClearRecipeSourceTypeFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.CloseObliterumForge

```lua
C_TradeSkillUI.CloseObliterumForge()
```

**Not in Blizzard's docs**

### C_TradeSkillUI.CloseTradeSkill

```lua
C_TradeSkillUI.CloseTradeSkill()
```

### C_TradeSkillUI.ConfirmProfessionRespec

```lua
C_TradeSkillUI.ConfirmProfessionRespec()
```

### C_TradeSkillUI.CraftEnchant

```lua
C_TradeSkillUI.CraftEnchant(recipeSpellID, numCasts, craftingReagents?, itemTarget?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `numCasts` | `number` | default `1` |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |
| `itemTarget` | `ItemLocation` (`ItemLocationMixin`) | optional |
| `applyConcentration` | `bool` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.CraftRecipe

```lua
C_TradeSkillUI.CraftRecipe(recipeSpellID, numCasts, craftingReagents?, recipeLevel?, orderID?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `numCasts` | `number` | default `1` |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |
| `recipeLevel` | `luaIndex` | optional |
| `orderID` | `BigUInteger` | optional |
| `applyConcentration` | `bool` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.CraftSalvage

```lua
C_TradeSkillUI.CraftSalvage(recipeSpellID, numCasts, itemTarget, craftingReagents?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `numCasts` | `number` | default `1` |
| `itemTarget` | `ItemLocation` (`ItemLocationMixin`) |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |
| `applyConcentration` | `bool` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.DoesRecraftingRecipeAcceptItem

```lua
result = C_TradeSkillUI.DoesRecraftingRecipeAcceptItem(itemLocation, recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.DropPendingObliterateItemFromCursor

```lua
C_TradeSkillUI.DropPendingObliterateItemFromCursor(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetAllFilterableInventorySlots

```lua
C_TradeSkillUI.GetAllFilterableInventorySlots(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetAllFilterableInventorySlotsCount

```lua
ret1 = C_TradeSkillUI.GetAllFilterableInventorySlotsCount()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_TradeSkillUI.GetAllProfessionTradeSkillLines

```lua
skillLineID = C_TradeSkillUI.GetAllProfessionTradeSkillLines()
```

| Returns | Type | Notes |
|---|---|---|
| `skillLineID` | `table`&lt;`number`&gt; |  |

### C_TradeSkillUI.GetAllRecipeIDs

```lua
C_TradeSkillUI.GetAllRecipeIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetBaseProfessionInfo

```lua
info = C_TradeSkillUI.GetBaseProfessionInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](types-2.md#professioninfo) |  |

### C_TradeSkillUI.GetCategories

```lua
C_TradeSkillUI.GetCategories()
```

**Not in Blizzard's docs**

### C_TradeSkillUI.GetCategoryInfo

```lua
C_TradeSkillUI.GetCategoryInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetChildProfessionInfo

```lua
info = C_TradeSkillUI.GetChildProfessionInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](types-2.md#professioninfo) |  |

### C_TradeSkillUI.GetChildProfessionInfos

```lua
infos = C_TradeSkillUI.GetChildProfessionInfos()
```

| Returns | Type | Notes |
|---|---|---|
| `infos` | `table`&lt;[`ProfessionInfo`](types-2.md#professioninfo)&gt; |  |

### C_TradeSkillUI.GetConcentrationCurrencyID

```lua
currencyType = C_TradeSkillUI.GetConcentrationCurrencyID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftableCount

```lua
numAvailable = C_TradeSkillUI.GetCraftableCount(recipeSpellID, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `recipeLevel` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `numAvailable` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftingOperationInfo

```lua
info? = C_TradeSkillUI.GetCraftingOperationInfo(recipeID, craftingReagents, allocationItemGUID?, applyConcentration)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; |  |
| `allocationItemGUID` | `WOWGUID` | optional |
| `applyConcentration` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CraftingOperationInfo`](types.md#craftingoperationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftingOperationInfoForOrder

```lua
info? = C_TradeSkillUI.GetCraftingOperationInfoForOrder(recipeID, craftingReagents, orderID, applyConcentration)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; |  |
| `orderID` | `BigUInteger` |  |
| `applyConcentration` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CraftingOperationInfo`](types.md#craftingoperationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftingReagentBonusText

```lua
bonusText = C_TradeSkillUI.GetCraftingReagentBonusText(recipeSpellID, craftingReagentIndex, craftingReagents, allocationItemGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `craftingReagentIndex` | `luaIndex` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; |  |
| `allocationItemGUID` | `WOWGUID` | optional |

| Returns | Type | Notes |
|---|---|---|
| `bonusText` | `table`&lt;`string`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftingTargetItems

```lua
items = C_TradeSkillUI.GetCraftingTargetItems(itemIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `itemIDs` | `table`&lt;`number`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `items` | `table`&lt;[`CraftingTargetItem`](types.md#craftingtargetitem)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetDependentReagents

```lua
reagents = C_TradeSkillUI.GetDependentReagents(reagent)
```

| Argument | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](types.md#craftingreagent) |  |

| Returns | Type | Notes |
|---|---|---|
| `reagents` | `table`&lt;[`CraftingReagent`](types.md#craftingreagent)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetEnchantItems

```lua
items = C_TradeSkillUI.GetEnchantItems(recipeID, craftingReagents?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |

| Returns | Type | Notes |
|---|---|---|
| `items` | `table`&lt;`WOWGUID`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetFactionSpecificOutputItem

```lua
itemID? = C_TradeSkillUI.GetFactionSpecificOutputItem(recipeSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetFilterableInventorySlotName

```lua
C_TradeSkillUI.GetFilterableInventorySlotName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetFilterableInventorySlots

```lua
C_TradeSkillUI.GetFilterableInventorySlots(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetFilteredRecipeIDs

```lua
recipeIDs = C_TradeSkillUI.GetFilteredRecipeIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `recipeIDs` | `number`[] |  |

**Not in Blizzard's docs**

### C_TradeSkillUI.GetGatheringOperationInfo

```lua
info? = C_TradeSkillUI.GetGatheringOperationInfo(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`GatheringOperationInfo`](types-2.md#gatheringoperationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetHideUnownedFlags

```lua
cannotModifyHideUnowned, alwaysShowUnowned = C_TradeSkillUI.GetHideUnownedFlags(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `cannotModifyHideUnowned` | `bool` |  |
| `alwaysShowUnowned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemCraftedQualityByItemInfo

```lua
quality? = C_TradeSkillUI.GetItemCraftedQualityByItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `quality` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemCraftedQualityInfo

```lua
info? = C_TradeSkillUI.GetItemCraftedQualityInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo`](types.md#craftingqualityinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemReagentQualityByItemInfo

```lua
quality? = C_TradeSkillUI.GetItemReagentQualityByItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `quality` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemReagentQualityInfo

```lua
info? = C_TradeSkillUI.GetItemReagentQualityInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo`](types.md#craftingqualityinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemSlotModifications

```lua
slotMods = C_TradeSkillUI.GetItemSlotModifications(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `slotMods` | `table`&lt;[`CraftingItemSlotModification`](types.md#craftingitemslotmodification)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemSlotModificationsForOrder

```lua
slotMods = C_TradeSkillUI.GetItemSlotModificationsForOrder(orderID)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |

| Returns | Type | Notes |
|---|---|---|
| `slotMods` | `table`&lt;[`CraftingItemSlotModification`](types.md#craftingitemslotmodification)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetObliterateSpellID

```lua
C_TradeSkillUI.GetObliterateSpellID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetOnlyShowFirstCraftRecipes

```lua
C_TradeSkillUI.GetOnlyShowFirstCraftRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetOnlyShowMakeableRecipes

```lua
C_TradeSkillUI.GetOnlyShowMakeableRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetOnlyShowSkillUpRecipes

```lua
C_TradeSkillUI.GetOnlyShowSkillUpRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetOriginalCraftRecipeID

```lua
recipeID?, skillLineAbilityID? = C_TradeSkillUI.GetOriginalCraftRecipeID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `recipeID` | `number` | nilable |
| `skillLineAbilityID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetPendingObliterateItemID

```lua
itemID? = C_TradeSkillUI.GetPendingObliterateItemID()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

**Not in Blizzard's docs**

### C_TradeSkillUI.GetPendingObliterateItemLink

```lua
C_TradeSkillUI.GetPendingObliterateItemLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetProfessionByInventorySlot

```lua
profession? = C_TradeSkillUI.GetProfessionByInventorySlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](types.md#enumprofession) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionChildSkillLineID

```lua
skillLineID = C_TradeSkillUI.GetProfessionChildSkillLineID()
```

| Returns | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

### C_TradeSkillUI.GetProfessionForCursorItem

```lua
profession? = C_TradeSkillUI.GetProfessionForCursorItem()
```

| Returns | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](types.md#enumprofession) | nilable |

### C_TradeSkillUI.GetProfessionInfoByRecipeID

```lua
info = C_TradeSkillUI.GetProfessionInfoByRecipeID(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](types-2.md#professioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionInfoBySkillLineID

```lua
info = C_TradeSkillUI.GetProfessionInfoBySkillLineID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](types-2.md#professioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionInventorySlots

```lua
invSlots = C_TradeSkillUI.GetProfessionInventorySlots()
```

| Returns | Type | Notes |
|---|---|---|
| `invSlots` | `table`&lt;`InventorySlots`&gt; |  |

### C_TradeSkillUI.GetProfessionNameForSkillLineAbility

```lua
professionNmae = C_TradeSkillUI.GetProfessionNameForSkillLineAbility(skillLineAbilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `professionNmae` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionSkillLineID

```lua
skillLineID = C_TradeSkillUI.GetProfessionSkillLineID(profession)
```

| Argument | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](types.md#enumprofession) |  |

| Returns | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionSlots

```lua
slots = C_TradeSkillUI.GetProfessionSlots(profession)
```

| Argument | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](types.md#enumprofession) |  |

| Returns | Type | Notes |
|---|---|---|
| `slots` | `table`&lt;`luaIndex`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionSpells

```lua
knownSpells = C_TradeSkillUI.GetProfessionSpells(professionID, skillLineID?)
```

| Argument | Type | Notes |
|---|---|---|
| `professionID` | `number` |  |
| `skillLineID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `knownSpells` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetQualitiesForRecipe

```lua
qualityIDs? = C_TradeSkillUI.GetQualitiesForRecipe(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `qualityIDs` | `table`&lt;`number`&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetReagentDifficultyText

```lua
bonusText = C_TradeSkillUI.GetReagentDifficultyText(craftingReagentIndex, craftingReagents)
```

| Argument | Type | Notes |
|---|---|---|
| `craftingReagentIndex` | `luaIndex` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `bonusText` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetReagentSlotStatus

```lua
locked, lockedReason = C_TradeSkillUI.GetReagentSlotStatus(mcrSlotID, recipeSpellID, skillLineAbilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `mcrSlotID` | `number` |  |
| `recipeSpellID` | `number` |  |
| `skillLineAbilityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |
| `lockedReason` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeCooldown

```lua
C_TradeSkillUI.GetRecipeCooldown(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetRecipeDescription

```lua
description = C_TradeSkillUI.GetRecipeDescription(recipeID, craftingReagents, allocationItemGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; |  |
| `allocationItemGUID` | `WOWGUID` | optional |

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeInfo

```lua
recipeInfo? = C_TradeSkillUI.GetRecipeInfo(recipeSpellID, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `recipeLevel` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `recipeInfo` | [`TradeSkillRecipeInfo`](types-2.md#tradeskillrecipeinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeInfoForSkillLineAbility

```lua
recipeInfo? = C_TradeSkillUI.GetRecipeInfoForSkillLineAbility(skillLineAbilityID, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |
| `recipeLevel` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `recipeInfo` | [`TradeSkillRecipeInfo`](types-2.md#tradeskillrecipeinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeItemLevelFilter

```lua
C_TradeSkillUI.GetRecipeItemLevelFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetRecipeItemLink

```lua
C_TradeSkillUI.GetRecipeItemLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetRecipeItemNameFilter

```lua
filter = C_TradeSkillUI.GetRecipeItemNameFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `filter` | `string` |  |

**Not in Blizzard's docs**

### C_TradeSkillUI.GetRecipeItemQualityInfo

```lua
info? = C_TradeSkillUI.GetRecipeItemQualityInfo(recipeID, quality)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `quality` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo`](types.md#craftingqualityinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeLink

```lua
C_TradeSkillUI.GetRecipeLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetRecipeOutputItemData

```lua
outputInfo = C_TradeSkillUI.GetRecipeOutputItemData(recipeSpellID, reagents?, allocationItemGUID?, overrideQualityID?, recraftOrderID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `reagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |
| `allocationItemGUID` | `WOWGUID` | optional |
| `overrideQualityID` | `number` | optional |
| `recraftOrderID` | `BigUInteger` | optional |

| Returns | Type | Notes |
|---|---|---|
| `outputInfo` | [`CraftingRecipeOutputInfo`](types.md#craftingrecipeoutputinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeQualityItemIDs

```lua
qualityItemIDs? = C_TradeSkillUI.GetRecipeQualityItemIDs(recipeSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `qualityItemIDs` | `table`&lt;`number`&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeQualityReagentLink

```lua
link = C_TradeSkillUI.GetRecipeQualityReagentLink(recipeID, dataSlotIndex, qualityIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `dataSlotIndex` | `luaIndex` |  |
| `qualityIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeRequirements

```lua
requirements = C_TradeSkillUI.GetRecipeRequirements(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `requirements` | `table`&lt;[`CraftingRecipeRequirement`](types.md#craftingreciperequirement)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeSchematic

```lua
schematic = C_TradeSkillUI.GetRecipeSchematic(recipeSpellID, isRecraft, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `isRecraft` | `bool` |  |
| `recipeLevel` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `schematic` | [`CraftingRecipeSchematic`](types.md#craftingrecipeschematic) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeSourceText

```lua
C_TradeSkillUI.GetRecipeSourceText(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetRecipesTracked

```lua
recipeIDs = C_TradeSkillUI.GetRecipesTracked(isRecraft)
```

| Argument | Type | Notes |
|---|---|---|
| `isRecraft` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `recipeIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecraftItems

```lua
items = C_TradeSkillUI.GetRecraftItems(recipeID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `items` | `table`&lt;`WOWGUID`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecraftRemovalWarnings

```lua
warnings = C_TradeSkillUI.GetRecraftRemovalWarnings(itemGUID, replacedReagents)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `replacedReagents` | `table`&lt;[`CraftingReagent`](types.md#craftingreagent)&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `warnings` | `table`&lt;`cstring`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRemainingRecasts

```lua
remaining = C_TradeSkillUI.GetRemainingRecasts()
```

| Returns | Type | Notes |
|---|---|---|
| `remaining` | `number` |  |

### C_TradeSkillUI.GetSalvagableItemIDs

```lua
itemIDs = C_TradeSkillUI.GetSalvagableItemIDs(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetShowLearned

```lua
flag = C_TradeSkillUI.GetShowLearned()
```

| Returns | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

### C_TradeSkillUI.GetShowUnlearned

```lua
flag = C_TradeSkillUI.GetShowUnlearned()
```

| Returns | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

### C_TradeSkillUI.GetSkillLineForGear

```lua
skillLineID? = C_TradeSkillUI.GetSkillLineForGear(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `skillLineID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetSourceTypeFilter

```lua
sourceTypeFilter = C_TradeSkillUI.GetSourceTypeFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `sourceTypeFilter` | `number` |  |

### C_TradeSkillUI.GetSubCategories

```lua
C_TradeSkillUI.GetSubCategories(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetTradeSkillDisplayName

```lua
professionDisplayName = C_TradeSkillUI.GetTradeSkillDisplayName(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `professionDisplayName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetTradeSkillLineForRecipe

```lua
C_TradeSkillUI.GetTradeSkillLineForRecipe(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetTradeSkillListLink

```lua
C_TradeSkillUI.GetTradeSkillListLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.GetTradeSkillTexture

```lua
tradeSkillTexture? = C_TradeSkillUI.GetTradeSkillTexture(tradeSkillID)
```

| Argument | Type | Notes |
|---|---|---|
| `tradeSkillID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `tradeSkillTexture` | `number` | nilable |

**Not in Blizzard's docs**

### C_TradeSkillUI.HasFavoriteOrderRecipes

```lua
hasFavorites = C_TradeSkillUI.HasFavoriteOrderRecipes()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_TradeSkillUI.IsAnyRecipeFromSource

```lua
C_TradeSkillUI.IsAnyRecipeFromSource(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsDataSourceChanging

```lua
C_TradeSkillUI.IsDataSourceChanging(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsEnchantTargetValid

```lua
valid = C_TradeSkillUI.IsEnchantTargetValid(recipeID, itemGUID, craftingReagents?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `itemGUID` | `WOWGUID` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsGuildTradeSkillsEnabled

```lua
enabled = C_TradeSkillUI.IsGuildTradeSkillsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_TradeSkillUI.IsInventorySlotFiltered

```lua
C_TradeSkillUI.IsInventorySlotFiltered(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsNearProfessionSpellFocus

```lua
nearFocus = C_TradeSkillUI.IsNearProfessionSpellFocus(profession)
```

| Argument | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](types.md#enumprofession) |  |

| Returns | Type | Notes |
|---|---|---|
| `nearFocus` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsNPCCrafting

```lua
result = C_TradeSkillUI.IsNPCCrafting()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_TradeSkillUI.IsOriginalCraftRecipeLearned

```lua
learned = C_TradeSkillUI.IsOriginalCraftRecipeLearned(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `learned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeCategoryFiltered

```lua
C_TradeSkillUI.IsRecipeCategoryFiltered(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsRecipeFavorite

```lua
C_TradeSkillUI.IsRecipeFavorite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsRecipeFirstCraft

```lua
result = C_TradeSkillUI.IsRecipeFirstCraft(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeInBaseSkillLine

```lua
result = C_TradeSkillUI.IsRecipeInBaseSkillLine(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeInSkillLine

```lua
result = C_TradeSkillUI.IsRecipeInSkillLine(recipeID, skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeProfessionLearned

```lua
recipeProfessionLearned = C_TradeSkillUI.IsRecipeProfessionLearned(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `recipeProfessionLearned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeRepeating

```lua
C_TradeSkillUI.IsRecipeRepeating(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsRecipeSearchInProgress

```lua
C_TradeSkillUI.IsRecipeSearchInProgress(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsRecipeSourceTypeFiltered

```lua
C_TradeSkillUI.IsRecipeSourceTypeFiltered(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsRecipeTracked

```lua
tracked = C_TradeSkillUI.IsRecipeTracked(recipeID, isRecraft)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `isRecraft` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `tracked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecraftItemEquipped

```lua
isEquipped = C_TradeSkillUI.IsRecraftItemEquipped(recraftItemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `recraftItemGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEquipped` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecraftReagentValid

```lua
valid = C_TradeSkillUI.IsRecraftReagentValid(itemGUID, reagent)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `reagent` | [`CraftingReagent`](types.md#craftingreagent) |  |

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRuneforging

```lua
result = C_TradeSkillUI.IsRuneforging()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_TradeSkillUI.IsTradeSkillGuild

```lua
value = C_TradeSkillUI.IsTradeSkillGuild()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### C_TradeSkillUI.IsTradeSkillGuildMember

```lua
C_TradeSkillUI.IsTradeSkillGuildMember(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsTradeSkillLinked

```lua
C_TradeSkillUI.IsTradeSkillLinked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.IsTradeSkillReady

```lua
ret1 = C_TradeSkillUI.IsTradeSkillReady()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### C_TradeSkillUI.ObliterateItem

```lua
C_TradeSkillUI.ObliterateItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.OpenRecipe

```lua
C_TradeSkillUI.OpenRecipe(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.OpenTradeSkill

```lua
opened = C_TradeSkillUI.OpenTradeSkill(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `opened` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.RecraftLimitCategoryValid

```lua
recraftValid = C_TradeSkillUI.RecraftLimitCategoryValid(reagent)
```

| Argument | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](types.md#craftingreagent) |  |

| Returns | Type | Notes |
|---|---|---|
| `recraftValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.RecraftRecipe

```lua
result = C_TradeSkillUI.RecraftRecipe(itemGUID, craftingReagents?, removedModifications?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |
| `removedModifications` | `table`&lt;[`CraftingItemSlotModification`](types.md#craftingitemslotmodification)&gt; | optional |
| `applyConcentration` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.RecraftRecipeForOrder

```lua
result = C_TradeSkillUI.RecraftRecipeForOrder(orderID, itemGUID, craftingReagents?, removedModifications?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `itemGUID` | `WOWGUID` |  |
| `craftingReagents` | `table`&lt;[`CraftingReagentInfo`](types.md#craftingreagentinfo)&gt; | optional |
| `removedModifications` | `table`&lt;[`CraftingItemSlotModification`](types.md#craftingitemslotmodification)&gt; | optional |
| `applyConcentration` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetInventorySlotFilter

```lua
C_TradeSkillUI.SetInventorySlotFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetOnlyShowAvailableForOrders

```lua
C_TradeSkillUI.SetOnlyShowAvailableForOrders(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetOnlyShowFirstCraftRecipes

```lua
C_TradeSkillUI.SetOnlyShowFirstCraftRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetOnlyShowMakeableRecipes

```lua
C_TradeSkillUI.SetOnlyShowMakeableRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetOnlyShowSkillUpRecipes

```lua
C_TradeSkillUI.SetOnlyShowSkillUpRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetProfessionChildSkillLineID

```lua
C_TradeSkillUI.SetProfessionChildSkillLineID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetRecipeCategoryFilter

```lua
C_TradeSkillUI.SetRecipeCategoryFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetRecipeFavorite

```lua
C_TradeSkillUI.SetRecipeFavorite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetRecipeItemLevelFilter

```lua
C_TradeSkillUI.SetRecipeItemLevelFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetRecipeItemNameFilter

```lua
C_TradeSkillUI.SetRecipeItemNameFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetRecipeSourceTypeFilter

```lua
C_TradeSkillUI.SetRecipeSourceTypeFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_TradeSkillUI.SetRecipeTracked

```lua
C_TradeSkillUI.SetRecipeTracked(recipeID, tracked, isRecraft)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `tracked` | `bool` |  |
| `isRecraft` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetShowLearned

```lua
C_TradeSkillUI.SetShowLearned(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetShowUnlearned

```lua
C_TradeSkillUI.SetShowUnlearned(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetSourceTypeFilter

```lua
C_TradeSkillUI.SetSourceTypeFilter(sourceTypeFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceTypeFilter` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.StopRecipeRepeat

```lua
C_TradeSkillUI.StopRecipeRepeat(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**
