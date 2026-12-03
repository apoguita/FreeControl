# C_CatalogShop

[API index](README.md)

Namespace · 38 functions on WoW Forever, 38 documented by Blizzard

Blizzard system [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

**Functions:** [`BulkPurchaseProducts`](#c_catalogshopbulkpurchaseproducts) · [`BulkRefundDecors`](#c_catalogshopbulkrefunddecors) · [`CloseCatalogShopInteraction`](#c_catalogshopclosecatalogshopinteraction) · [`ConfirmHousingPurchase`](#c_catalogshopconfirmhousingpurchase) · [`FindBestCurrencyProductForNeededAmount`](#c_catalogshopfindbestcurrencyproductforneededamount) · [`GetAvailableCategoryIDs`](#c_catalogshopgetavailablecategoryids) · [`GetAvailableTransmogRaceInfos`](#c_catalogshopgetavailabletransmograceinfos) · [`GetCatalogShopProductDisplayInfo`](#c_catalogshopgetcatalogshopproductdisplayinfo) · [`GetCategoryInfo`](#c_catalogshopgetcategoryinfo) · [`GetCategorySectionInfo`](#c_catalogshopgetcategorysectioninfo) · [`GetFailureInfo`](#c_catalogshopgetfailureinfo) · [`GetFirstCategoryByProductID`](#c_catalogshopgetfirstcategorybyproductid) · [`GetNewProducts`](#c_catalogshopgetnewproducts) · [`GetProductAvailabilityTimeRemainingSecs`](#c_catalogshopgetproductavailabilitytimeremainingsecs) · [`GetProductIDsForBundle`](#c_catalogshopgetproductidsforbundle) · [`GetProductIDsForCategory`](#c_catalogshopgetproductidsforcategory) · [`GetProductIDsForCategorySection`](#c_catalogshopgetproductidsforcategorysection) · [`GetProductInfo`](#c_catalogshopgetproductinfo) · [`GetProductSortOrder`](#c_catalogshopgetproductsortorder) · [`GetRefundableDecors`](#c_catalogshopgetrefundabledecors) · [`GetSectionIDsForCategory`](#c_catalogshopgetsectionidsforcategory) · [`GetSpellVisualInfoForMount`](#c_catalogshopgetspellvisualinfoformount) · [`GetVCProductInfos`](#c_catalogshopgetvcproductinfos) · [`GetVirtualCurrencyBalance`](#c_catalogshopgetvirtualcurrencybalance) · [`HasNewProducts`](#c_catalogshophasnewproducts) · [`IsProductIncludedInAnyBundle`](#c_catalogshopisproductincludedinanybundle) · [`IsShop2Enabled`](#c_catalogshopisshop2enabled) · [`OnLegalDisclaimerClicked`](#c_catalogshoponlegaldisclaimerclicked) · [`OnLegalPersonalizedOptOutClicked`](#c_catalogshoponlegalpersonalizedoptoutclicked) · [`OpenCatalogShopInteractionFromHouse`](#c_catalogshopopencatalogshopinteractionfromhouse) · [`OpenCatalogShopInteractionFromShop`](#c_catalogshopopencatalogshopinteractionfromshop) · [`ProductDisplayedTelemetry`](#c_catalogshopproductdisplayedtelemetry) · [`ProductSelectedTelemetry`](#c_catalogshopproductselectedtelemetry) · [`PurchaseProduct`](#c_catalogshoppurchaseproduct) · [`RefreshRefundableDecors`](#c_catalogshoprefreshrefundabledecors) · [`RefreshVirtualCurrencyBalance`](#c_catalogshoprefreshvirtualcurrencybalance) · [`ShouldShowHousingWarning`](#c_catalogshopshouldshowhousingwarning) · [`StartHousingVCPurchaseConfirmation`](#c_catalogshopstarthousingvcpurchaseconfirmation)

**Events:** [`BULK_PURCHASE_RESULT_RECEIVED`](events-1.md#bulk_purchase_result_received) · [`BULK_REFUND_RESULT_RECEIVED`](events-1.md#bulk_refund_result_received) · [`CATALOG_SHOP_ADD_PENDING_PRODUCT`](events-1.md#catalog_shop_add_pending_product) · [`CATALOG_SHOP_DATA_REFRESH`](events-1.md#catalog_shop_data_refresh) · [`CATALOG_SHOP_DISABLED`](events-1.md#catalog_shop_disabled) · [`CATALOG_SHOP_FETCH_FAILURE`](events-1.md#catalog_shop_fetch_failure) · [`CATALOG_SHOP_FETCH_SUCCESS`](events-1.md#catalog_shop_fetch_success) · [`CATALOG_SHOP_OPEN_SIMPLE_CHECKOUT`](events-1.md#catalog_shop_open_simple_checkout) · [`CATALOG_SHOP_PURCHASE_SUCCESS`](events-1.md#catalog_shop_purchase_success) · [`CATALOG_SHOP_REBUILD_SCROLL_BOX`](events-1.md#catalog_shop_rebuild_scroll_box) · [`CATALOG_SHOP_REFUNDABLE_DECORS_UPDATED`](events-1.md#catalog_shop_refundable_decors_updated) · [`CATALOG_SHOP_REMOVE_PENDING_PRODUCT`](events-1.md#catalog_shop_remove_pending_product) · [`CATALOG_SHOP_RESULT_ERROR`](events-1.md#catalog_shop_result_error) · [`CATALOG_SHOP_SPECIFIC_PRODUCT_REFRESH`](events-1.md#catalog_shop_specific_product_refresh) · [`CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE`](events-1.md#catalog_shop_virtual_currency_balance_update) · [`CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE_FAILURE`](events-1.md#catalog_shop_virtual_currency_balance_update_failure) · [`SET_SEEN_PRODUCTS`](events-2.md#set_seen_products) · [`SHOW_NEW_PRODUCT_NOTIFICATION`](events-2.md#show_new_product_notification)

**Types:** [`AvailableRaceInfo`](#availableraceinfo) · [`BulkPurchaseIndividualProductResult`](#bulkpurchaseindividualproductresult) · [`CatalogShopBundleChildInfo`](#catalogshopbundlechildinfo) · [`CatalogShopCategoryInfo`](#catalogshopcategoryinfo) · [`CatalogShopProductDisplayInfo`](#catalogshopproductdisplayinfo) · [`CatalogShopProductInfo`](#catalogshopproductinfo) · [`CatalogShopSectionInfo`](#catalogshopsectioninfo) · [`CatalogShopSpellVisualInfo`](#catalogshopspellvisualinfo) · [`CatalogShopSubItemInfo`](#catalogshopsubiteminfo) · [`CatalogShopVCProductInfo`](#catalogshopvcproductinfo) · [`CatalogShopVirtualCurrency`](#catalogshopvirtualcurrency) · [`DecorQuantity`](#decorquantity) · [`RefundableDecorInfo`](#refundabledecorinfo)

## Functions

### C_CatalogShop.BulkPurchaseProducts

```lua
canPurchaseProducts = C_CatalogShop.BulkPurchaseProducts(productIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `productIDs` | `table`&lt;`number`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `canPurchaseProducts` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.BulkRefundDecors

```lua
C_CatalogShop.BulkRefundDecors(decorGUIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `decorGUIDs` | `table`&lt;`WOWGUID`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.CloseCatalogShopInteraction

```lua
C_CatalogShop.CloseCatalogShopInteraction()
```

### C_CatalogShop.ConfirmHousingPurchase

```lua
C_CatalogShop.ConfirmHousingPurchase(productIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `productIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.FindBestCurrencyProductForNeededAmount

```lua
vcProductID? = C_CatalogShop.FindBestCurrencyProductForNeededAmount(vcCurrencyCode, amountNeeded)
```

| Argument | Type | Notes |
|---|---|---|
| `vcCurrencyCode` | `string` |  |
| `amountNeeded` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `vcProductID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetAvailableCategoryIDs

```lua
categoryIDs = C_CatalogShop.GetAvailableCategoryIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `categoryIDs` | `table`&lt;`number`&gt; |  |

### C_CatalogShop.GetAvailableTransmogRaceInfos

```lua
raceIDs = C_CatalogShop.GetAvailableTransmogRaceInfos()
```

| Returns | Type | Notes |
|---|---|---|
| `raceIDs` | `table`&lt;[`AvailableRaceInfo`](#availableraceinfo)&gt; |  |

### C_CatalogShop.GetCatalogShopProductDisplayInfo

```lua
item = C_CatalogShop.GetCatalogShopProductDisplayInfo(catalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `item` | [`CatalogShopProductDisplayInfo`](#catalogshopproductdisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetCategoryInfo

```lua
categoryInfo = C_CatalogShop.GetCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryInfo` | [`CatalogShopCategoryInfo`](#catalogshopcategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetCategorySectionInfo

```lua
sectionInfo = C_CatalogShop.GetCategorySectionInfo(categoryID, sectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `sectionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sectionInfo` | [`CatalogShopSectionInfo`](#catalogshopsectioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetFailureInfo

```lua
errorResultEnum?, errorResultRaw? = C_CatalogShop.GetFailureInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `errorResultEnum` | `StoreError` | nilable |
| `errorResultRaw` | `number` | nilable |

### C_CatalogShop.GetFirstCategoryByProductID

```lua
categoryInfo? = C_CatalogShop.GetFirstCategoryByProductID(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryInfo` | [`CatalogShopCategoryInfo`](#catalogshopcategoryinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetNewProducts

```lua
newProducts = C_CatalogShop.GetNewProducts()
```

| Returns | Type | Notes |
|---|---|---|
| `newProducts` | `table`&lt;`number`&gt; |  |

### C_CatalogShop.GetProductAvailabilityTimeRemainingSecs

```lua
timeRemainingSecs? = C_CatalogShop.GetProductAvailabilityTimeRemainingSecs(catalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `timeRemainingSecs` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductIDsForBundle

```lua
childIDs = C_CatalogShop.GetProductIDsForBundle(bundleProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `bundleProductID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `childIDs` | `table`&lt;[`CatalogShopBundleChildInfo`](#catalogshopbundlechildinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductIDsForCategory

```lua
productIDs = C_CatalogShop.GetProductIDsForCategory(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `productIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductIDsForCategorySection

```lua
productIDs = C_CatalogShop.GetProductIDsForCategorySection(categoryID, sectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `sectionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `productIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductInfo

```lua
productInfo? = C_CatalogShop.GetProductInfo(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `productInfo` | [`CatalogShopProductInfo`](#catalogshopproductinfo) | nilable |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductSortOrder

```lua
sortOrder? = C_CatalogShop.GetProductSortOrder(categoryID, sectionID, productID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `sectionID` | `number` |  |
| `productID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sortOrder` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetRefundableDecors

```lua
refundableDecorInfos, minTimeRemainingSeconds = C_CatalogShop.GetRefundableDecors(productIdFilterOpt?)
```

| Argument | Type | Notes |
|---|---|---|
| `productIdFilterOpt` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `refundableDecorInfos` | `table`&lt;[`RefundableDecorInfo`](#refundabledecorinfo)&gt; |  |
| `minTimeRemainingSeconds` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetSectionIDsForCategory

```lua
sectionIDs = C_CatalogShop.GetSectionIDsForCategory(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sectionIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetSpellVisualInfoForMount

```lua
spellVisualInfo = C_CatalogShop.GetSpellVisualInfoForMount(spellVisualID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellVisualID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellVisualInfo` | [`CatalogShopSpellVisualInfo`](#catalogshopspellvisualinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetVCProductInfos

```lua
vcProductInfos = C_CatalogShop.GetVCProductInfos()
```

| Returns | Type | Notes |
|---|---|---|
| `vcProductInfos` | `table`&lt;[`CatalogShopVCProductInfo`](#catalogshopvcproductinfo)&gt; |  |

### C_CatalogShop.GetVirtualCurrencyBalance

```lua
balance? = C_CatalogShop.GetVirtualCurrencyBalance(currencyCode)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyCode` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `balance` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.HasNewProducts

```lua
hasNewProducts = C_CatalogShop.HasNewProducts()
```

| Returns | Type | Notes |
|---|---|---|
| `hasNewProducts` | `bool` |  |

### C_CatalogShop.IsProductIncludedInAnyBundle

```lua
isIncludedInAnyBundle = C_CatalogShop.IsProductIncludedInAnyBundle(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isIncludedInAnyBundle` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.IsShop2Enabled

```lua
value? = C_CatalogShop.IsShop2Enabled()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `bool` | nilable |

### C_CatalogShop.OnLegalDisclaimerClicked

```lua
C_CatalogShop.OnLegalDisclaimerClicked(catalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.OnLegalPersonalizedOptOutClicked

```lua
C_CatalogShop.OnLegalPersonalizedOptOutClicked()
```

### C_CatalogShop.OpenCatalogShopInteractionFromHouse

```lua
shoppingSessionUUIDStr = C_CatalogShop.OpenCatalogShopInteractionFromHouse()
```

| Returns | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string` |  |

### C_CatalogShop.OpenCatalogShopInteractionFromShop

```lua
shoppingSessionUUIDStr = C_CatalogShop.OpenCatalogShopInteractionFromShop()
```

| Returns | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string` |  |

### C_CatalogShop.ProductDisplayedTelemetry

```lua
C_CatalogShop.ProductDisplayedTelemetry(categoryId, sectionId, catalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryId` | `number` |  |
| `sectionId` | `number` |  |
| `catalogShopProductID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.ProductSelectedTelemetry

```lua
C_CatalogShop.ProductSelectedTelemetry(categoryId, sectionId, catalogShopProductID, wasCodeSelection)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryId` | `number` |  |
| `sectionId` | `number` |  |
| `catalogShopProductID` | `number` |  |
| `wasCodeSelection` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.PurchaseProduct

```lua
canPurchase = C_CatalogShop.PurchaseProduct(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canPurchase` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.RefreshRefundableDecors

```lua
C_CatalogShop.RefreshRefundableDecors()
```

### C_CatalogShop.RefreshVirtualCurrencyBalance

```lua
C_CatalogShop.RefreshVirtualCurrencyBalance(currencyCode)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyCode` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.ShouldShowHousingWarning

```lua
shouldShowHousingWarning = C_CatalogShop.ShouldShowHousingWarning()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldShowHousingWarning` | `bool` |  |

### C_CatalogShop.StartHousingVCPurchaseConfirmation

```lua
C_CatalogShop.StartHousingVCPurchaseConfirmation(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AvailableRaceInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |
| `displayName` | `string` |  |

### BulkPurchaseIndividualProductResult

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `recordId` | `number` |  |
| `parentProductId` | `number` | nilable |
| `entitlementId` | `string` |  |
| `externalTransactionId` | `string` |  |
| `status` | [`SimpleOrderStatus`](types-2.md#enumsimpleorderstatus) |  |

### CatalogShopBundleChildInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `childProductID` | `number` |  |
| `displayOrder` | `number` |  |
| `quantityInBundle` | `number` |  |

### CatalogShopCategoryInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `displayName` | `string` |  |
| `iconTexture` | `string` |  |
| `linkTag` | `string` |  |
| `isDisabled` | `bool` |  |
| `showPersistentRefundButton` | `bool` |  |

### CatalogShopProductDisplayInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `defaultPreviewModelSceneID` | `number` |  |
| `defaultCardModelSceneID` | `number` |  |
| `defaultWideCardModelSceneID` | `number` |  |
| `itemID` | `number` |  |
| `overridePreviewModelSceneID` | `number` | nilable |
| `overrideCardModelSceneID` | `number` | nilable |
| `overrideWideCardModelSceneID` | `number` | nilable |
| `creatureDisplayInfoIDs` | `table`&lt;`number`&gt; |  |
| `spellVisualIDs` | `table`&lt;`number`&gt; |  |
| `mainHandItemModifiedAppearanceID` | `number` | nilable |
| `offHandItemModifiedAppearanceID` | `number` | nilable |
| `itemModifiedAppearanceIDs` | `table`&lt;`number`&gt; |  |
| `iconFileDataID` | `number` | nilable |
| `iconTextureKit` | `textureKit` | nilable |
| `productType` | `string` | nilable |
| `itemDescription` | `string` | nilable |
| `hasUnknownLicense` | `bool` |  |
| `productPMTURL` | `string` | nilable |
| `additionalProductPMTURLs` | `table`&lt;`string`&gt; |  |
| `otherProductImageAtlasName` | `string` | nilable |
| `otherProductGameTitleBaseTag` | `string` | nilable |
| `otherProductGameType` | `string` | nilable |
| `customLoopingSoundStart` | `number` | nilable |
| `customLoopingSoundMiddle` | `number` | nilable |
| `customLoopingSoundEnd` | `number` | nilable |
| `specialActorID_1` | `string` | nilable |
| `specialActorID_2` | `string` | nilable |
| `specialActorID_3` | `string` | nilable |
| `specialActorID_4` | `string` | nilable |
| `specialActorID_5` | `string` | nilable |
| `gameFlavorID` | `number` | nilable |
| `decorFileDataID` | `number` | nilable |
| `quantity` | `number` | nilable |
| `houseTextureAtlas` | `textureAtlas` | nilable |

### CatalogShopProductInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |
| `name` | `string` |  |
| `type` | `string` | nilable |
| `description` | `string` |  |
| `iconTexture` | `string` |  |
| `isFullyOwned` | `bool` |  |
| `isPurchasePending` | `bool` |  |
| `refundable` | `bool` |  |
| `price` | `string` |  |
| `originalPrice` | `string` |  |
| `discountPercentage` | `number` |  |
| `itemID` | `number` |  |
| `mountID` | `number` |  |
| `mountTypeName` | `string` |  |
| `speciesID` | `number` |  |
| `transmogSetID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `subItems` | `table`&lt;[`CatalogShopSubItemInfo`](#catalogshopsubiteminfo)&gt; |  |
| `subItemsLoaded` | `bool` |  |
| `backgroundTexture` | `string` |  |
| `foregroundTexture` | `string` | nilable |
| `smallCardBGTexture` | `string` | nilable |
| `smallCardFGTexture` | `string` | nilable |
| `wideCardBGTexture` | `string` | nilable |
| `wideCardFGTexture` | `string` | nilable |
| `previewIconTexture` | `string` | nilable |
| `optionalWideCardBackgroundTexture` | `string` | nilable |
| `isBundle` | `bool` |  |
| `bundleChildrenSize` | `number` |  |
| `licenseTermType` | `number` |  |
| `licenseTermDuration` | `number` |  |
| `virtualCurrencies` | `table`&lt;[`CatalogShopVirtualCurrency`](#catalogshopvirtualcurrency)&gt; |  |
| `isHidden` | `bool` |  |
| `isMystery` | `bool` |  |
| `hasPendingOrders` | `bool` |  |
| `numBundleDetailCards` | `number` |  |
| `isDynamicallyDiscounted` | `bool` |  |
| `shouldShowOriginalPrice` | `bool` |  |
| `wideCardBGOverrideProductURL` | `string` | nilable |
| `previewBGOverrideProductURL` | `string` | nilable |
| `previewSmallBGOverrideProductURL` | `string` | nilable |
| `decorQuantity` | [`DecorQuantity`](#decorquantity) | nilable |
| `isVCProduct` | `bool` |  |
| `containsHousingItem` | `bool` |  |
| `deferredGameTimeDays` | `number` |  |

### CatalogShopSectionInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `displayName` | `string` |  |
| `parentCatalogShopCategoryInfoID` | `number` | nilable |
| `cardType` | `string` | nilable |
| `scrollGridSize` | `number` | nilable |
| `shouldShowRecommendationOptOutDisclaimer` | `bool` |  |

### CatalogShopSpellVisualInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `animID` | `number` | nilable |
| `spellVisualKitID` | `number` | nilable |

### CatalogShopSubItemInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `itemID` | `number` |  |
| `itemAppearanceID` | `number` |  |
| `invType` | `string` |  |
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |

### CatalogShopVCProductInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `vcProductID` | `number` |  |

### CatalogShopVirtualCurrency

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `amount` | `number` |  |
| `currencyCode` | `string` |  |

### DecorQuantity

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `placedQuantity` | `number` |  |
| `storedQuantity` | `number` |  |

### RefundableDecorInfo

Structure · from [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `timeRemainingSeconds` | `time_t` |  |
| `name` | `string` |  |
| `price` | `string` |  |
