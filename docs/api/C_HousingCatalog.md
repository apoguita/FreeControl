# C_HousingCatalog

[API index](README.md)

Namespace · 36 functions on WoW Forever, 34 documented by Blizzard

Blizzard system [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

**Functions:** [`CanDestroyEntry`](#c_housingcatalogcandestroyentry) · [`CreateCatalogSearcher`](#c_housingcatalogcreatecatalogsearcher) · [`DeletePreviewCartDecor`](#c_housingcatalogdeletepreviewcartdecor) · [`DestroyEntry`](#c_housingcatalogdestroyentry) · [`GetAllFilterTagGroups`](#c_housingcataloggetallfiltertaggroups) · [`GetAllVariantInfosForEntry`](#c_housingcataloggetallvariantinfosforentry) · [`GetBundleInfo`](#c_housingcataloggetbundleinfo) · [`GetCartSizeLimit`](#c_housingcataloggetcartsizelimit) · [`GetCatalogCategoryAndSubcategoryNames`](#c_housingcataloggetcatalogcategoryandsubcategorynames) · [`GetCatalogCategoryInfo`](#c_housingcataloggetcatalogcategoryinfo) · [`GetCatalogEntryDebugInfoForID`](#c_housingcataloggetcatalogentrydebuginfoforid) · [`GetCatalogEntryInfo`](#c_housingcataloggetcatalogentryinfo) · [`GetCatalogEntryInfoByItem`](#c_housingcataloggetcatalogentryinfobyitem) · [`GetCatalogEntryInfoByRecordID`](#c_housingcataloggetcatalogentryinfobyrecordid) · [`GetCatalogEntryRefundTimeStampByRecordID`](#c_housingcataloggetcatalogentryrefundtimestampbyrecordid) · [`GetCatalogEntryVariantInfo`](#c_housingcataloggetcatalogentryvariantinfo) · [`GetCatalogSubcategoryInfo`](#c_housingcataloggetcatalogsubcategoryinfo) · [`GetDecorMaxOwnedCount`](#c_housingcataloggetdecormaxownedcount) · [`GetDecorTotalOwnedCount`](#c_housingcataloggetdecortotalownedcount) · [`GetDestroyableInstanceCount`](#c_housingcataloggetdestroyableinstancecount) · [`GetFeaturedBundles`](#c_housingcataloggetfeaturedbundles) · [`GetFeaturedSmallProducts`](#c_housingcataloggetfeaturedsmallproducts) · [`GetMarketInfoForDecor`](#c_housingcataloggetmarketinfofordecor) · [`HasFeaturedEntries`](#c_housingcataloghasfeaturedentries) · [`HousingMarketActionAddToCart`](#c_housingcataloghousingmarketactionaddtocart) · [`HousingMarketActionClearCart`](#c_housingcataloghousingmarketactionclearcart) · [`HousingMarketActionRemoveFromCart`](#c_housingcataloghousingmarketactionremovefromcart) · [`HousingMarketActionViewBundle`](#c_housingcataloghousingmarketactionviewbundle) · [`HousingMarketActionViewInStore`](#c_housingcataloghousingmarketactionviewinstore) · [`IsPreviewCartItemShown`](#c_housingcatalogispreviewcartitemshown) · [`PromotePreviewDecor`](#c_housingcatalogpromotepreviewdecor) · [`RequestHousingMarketInfoRefresh`](#c_housingcatalogrequesthousingmarketinforefresh) · [`RequestHousingMarketRefundInfo`](#c_housingcatalogrequesthousingmarketrefundinfo) · [`SearchCatalogCategories`](#c_housingcatalogsearchcatalogcategories) · [`SearchCatalogSubcategories`](#c_housingcatalogsearchcatalogsubcategories) · [`SetPreviewCartItemShown`](#c_housingcatalogsetpreviewcartitemshown)

**Events:** [`HOUSING_CATALOG_CATEGORY_UPDATED`](events-1.md#housing_catalog_category_updated) · [`HOUSING_CATALOG_SUBCATEGORY_UPDATED`](events-1.md#housing_catalog_subcategory_updated) · [`HOUSING_DECOR_ADD_TO_PREVIEW_LIST`](events-1.md#housing_decor_add_to_preview_list) · [`HOUSING_DECOR_PREVIEW_LIST_REMOVE_FROM_WORLD`](events-1.md#housing_decor_preview_list_remove_from_world) · [`HOUSING_DECOR_PREVIEW_LIST_UPDATED`](events-1.md#housing_decor_preview_list_updated) · [`HOUSING_REFUND_LIST_UPDATED`](events-2.md#housing_refund_list_updated) · [`HOUSING_STORAGE_ENTRY_UPDATED`](events-2.md#housing_storage_entry_updated) · [`HOUSING_STORAGE_UPDATED`](events-2.md#housing_storage_updated)

**Types:** [`HousingBundleDecorEntryInfo`](#housingbundledecorentryinfo) · [`HousingBundleInfo`](#housingbundleinfo) · [`HousingCatalogCategoryInfo`](#housingcatalogcategoryinfo) · [`HousingCatalogEntryInfo`](#housingcatalogentryinfo) · [`HousingCatalogEntryVariantInfo`](#housingcatalogentryvariantinfo) · [`HousingCatalogSubcategoryInfo`](#housingcatalogsubcategoryinfo) · [`HousingCategorySearchInfo`](#housingcategorysearchinfo) · [`HousingFeaturedSmallProductInfo`](#housingfeaturedsmallproductinfo) · [`HousingMarketInfo`](#housingmarketinfo) · [`HousingPreviewItemData`](#housingpreviewitemdata)

## Functions

### C_HousingCatalog.CanDestroyEntry

```lua
canDelete = C_HousingCatalog.CanDestroyEntry(entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryID` | [`HousingCatalogEntryID`](types-2.md#housingcatalogentryid) |  |

| Returns | Type | Notes |
|---|---|---|
| `canDelete` | `boolean` |  |

**Not in Blizzard's docs**

### C_HousingCatalog.CreateCatalogSearcher

```lua
searcher = C_HousingCatalog.CreateCatalogSearcher()
```

Creates a new instance of a HousingCatalog searcher; This can be used to asynchronously search/filter the HousingCatalog without affecting/being restricted by the filter state of other Housing Catalog UI displays

| Returns | Type | Notes |
|---|---|---|
| `searcher` | `HousingCatalogSearcher` |  |

### C_HousingCatalog.DeletePreviewCartDecor

```lua
C_HousingCatalog.DeletePreviewCartDecor(decorGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.DestroyEntry

```lua
C_HousingCatalog.DestroyEntry(entryVariantID, destroyAll)
```

Attempt to delete the entry from storage

| Argument | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid) |  |
| `destroyAll` | `bool` | If true, deletes all entries within the stack; If false, will only delete one |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetAllFilterTagGroups

```lua
filterTagGroups = C_HousingCatalog.GetAllFilterTagGroups()
```

| Returns | Type | Notes |
|---|---|---|
| `filterTagGroups` | `table`&lt;[`HousingCatalogFilterTagGroupInfo`](types-2.md#housingcatalogfiltertaggroupinfo)&gt; |  |

### C_HousingCatalog.GetAllVariantInfosForEntry

```lua
variantInfos = C_HousingCatalog.GetAllVariantInfosForEntry(entryID)
```

Returns variant info for all variants of a given catalog entry; Variants represent different visual modifications of the same base entry (ex: dyed versions)

| Argument | Type | Notes |
|---|---|---|
| `entryID` | [`HousingCatalogEntryID`](types-2.md#housingcatalogentryid) |  |

| Returns | Type | Notes |
|---|---|---|
| `variantInfos` | `table`&lt;[`HousingCatalogEntryVariantInfo`](#housingcatalogentryvariantinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetBundleInfo

```lua
bundleInfo? = C_HousingCatalog.GetBundleInfo(bundleCatalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `bundleCatalogShopProductID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `bundleInfo` | [`HousingBundleInfo`](#housingbundleinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCartSizeLimit

```lua
cartSizeLimit = C_HousingCatalog.GetCartSizeLimit()
```

| Returns | Type | Notes |
|---|---|---|
| `cartSizeLimit` | `number` |  |

### C_HousingCatalog.GetCatalogCategoryAndSubcategoryNames

```lua
categoryName, subcategoryName = C_HousingCatalog.GetCatalogCategoryAndSubcategoryNames(subcategoryID)
```

If found, returns the names of the parent category and the specified subcategory

| Argument | Type | Notes |
|---|---|---|
| `subcategoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryName` | `string` |  |
| `subcategoryName` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogCategoryInfo

```lua
info? = C_HousingCatalog.GetCatalogCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogCategoryInfo`](#housingcatalogcategoryinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryDebugInfoForID

```lua
C_HousingCatalog.GetCatalogEntryDebugInfoForID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_HousingCatalog.GetCatalogEntryInfo

```lua
info? = C_HousingCatalog.GetCatalogEntryInfo(entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryID` | [`HousingCatalogEntryID`](types-2.md#housingcatalogentryid) |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogEntryInfo`](#housingcatalogentryinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryInfoByItem

```lua
info? = C_HousingCatalog.GetCatalogEntryInfoByItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` | ItemID, name, or link of an item that grants/corresponds to a particular type of housing catalog object (ex: decor) |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogEntryInfo`](#housingcatalogentryinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryInfoByRecordID

```lua
info? = C_HousingCatalog.GetCatalogEntryInfoByRecordID(entryType, recordID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryType` | [`HousingCatalogEntryType`](types.md#enumhousingcatalogentrytype) |  |
| `recordID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogEntryInfo`](#housingcatalogentryinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryRefundTimeStampByRecordID

```lua
refundTimeStamp? = C_HousingCatalog.GetCatalogEntryRefundTimeStampByRecordID(entryType, recordID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryType` | [`HousingCatalogEntryType`](types.md#enumhousingcatalogentrytype) |  |
| `recordID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `refundTimeStamp` | `time_t` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryVariantInfo

```lua
info? = C_HousingCatalog.GetCatalogEntryVariantInfo(entryVariantID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid) |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogEntryVariantInfo`](#housingcatalogentryvariantinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogSubcategoryInfo

```lua
info? = C_HousingCatalog.GetCatalogSubcategoryInfo(subcategoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `subcategoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogSubcategoryInfo`](#housingcatalogsubcategoryinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetDecorMaxOwnedCount

```lua
maxOwnedCount = C_HousingCatalog.GetDecorMaxOwnedCount()
```

Returns the maximum total number of decor that can be in storage/in the house chest; Note that not all decor entries in storage count towards this limit (see GetDecorTotalOwnedCount)

| Returns | Type | Notes |
|---|---|---|
| `maxOwnedCount` | `number` |  |

### C_HousingCatalog.GetDecorTotalOwnedCount

```lua
totalOwnedCount, exemptDecorCount = C_HousingCatalog.GetDecorTotalOwnedCount()
```

| Returns | Type | Notes |
|---|---|---|
| `totalOwnedCount` | `number` | The total number of owned decor in storage, including both exempt and non-exempt decor |
| `exemptDecorCount` | `number` | The number of decor that do not count against the max storage limit |

### C_HousingCatalog.GetDestroyableInstanceCount

```lua
destroyableInstanceCount = C_HousingCatalog.GetDestroyableInstanceCount(entryVariantID)
```

Returns the number of instances that can be to be destroyed in storage; These instances count towards the max storage limit

| Argument | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid) |  |

| Returns | Type | Notes |
|---|---|---|
| `destroyableInstanceCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetFeaturedBundles

```lua
bundleInfos = C_HousingCatalog.GetFeaturedBundles()
```

| Returns | Type | Notes |
|---|---|---|
| `bundleInfos` | `table`&lt;[`HousingBundleInfo`](#housingbundleinfo)&gt; |  |

### C_HousingCatalog.GetFeaturedSmallProducts

```lua
infos = C_HousingCatalog.GetFeaturedSmallProducts()
```

| Returns | Type | Notes |
|---|---|---|
| `infos` | `table`&lt;[`HousingFeaturedSmallProductInfo`](#housingfeaturedsmallproductinfo)&gt; |  |

### C_HousingCatalog.GetMarketInfoForDecor

```lua
marketInfo? = C_HousingCatalog.GetMarketInfoForDecor(decorID)
```

Returns market info for a specific decor. This is decor-only for now but should be extended to support entry type and recordID generically

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `marketInfo` | [`HousingMarketInfo`](#housingmarketinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.HasFeaturedEntries

```lua
hasEntries = C_HousingCatalog.HasFeaturedEntries()
```

| Returns | Type | Notes |
|---|---|---|
| `hasEntries` | `bool` |  |

### C_HousingCatalog.HousingMarketActionAddToCart

```lua
C_HousingCatalog.HousingMarketActionAddToCart(productID, withPreview)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |
| `withPreview` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.HousingMarketActionClearCart

```lua
C_HousingCatalog.HousingMarketActionClearCart()
```

Flags: `HasRestrictions`

### C_HousingCatalog.HousingMarketActionRemoveFromCart

```lua
C_HousingCatalog.HousingMarketActionRemoveFromCart(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.HousingMarketActionViewBundle

```lua
C_HousingCatalog.HousingMarketActionViewBundle(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.HousingMarketActionViewInStore

```lua
C_HousingCatalog.HousingMarketActionViewInStore(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.IsPreviewCartItemShown

```lua
isShown = C_HousingCatalog.IsPreviewCartItemShown(decorGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.PromotePreviewDecor

```lua
success = C_HousingCatalog.PromotePreviewDecor(decorID, previewDecorGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |
| `previewDecorGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.RequestHousingMarketInfoRefresh

```lua
C_HousingCatalog.RequestHousingMarketInfoRefresh()
```

### C_HousingCatalog.RequestHousingMarketRefundInfo

```lua
C_HousingCatalog.RequestHousingMarketRefundInfo()
```

### C_HousingCatalog.SearchCatalogCategories

```lua
categoryIDs = C_HousingCatalog.SearchCatalogCategories(searchParams)
```

| Argument | Type | Notes |
|---|---|---|
| `searchParams` | [`HousingCategorySearchInfo`](#housingcategorysearchinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.SearchCatalogSubcategories

```lua
subcategoryIDs = C_HousingCatalog.SearchCatalogSubcategories(searchParams)
```

| Argument | Type | Notes |
|---|---|---|
| `searchParams` | [`HousingCategorySearchInfo`](#housingcategorysearchinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `subcategoryIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.SetPreviewCartItemShown

```lua
C_HousingCatalog.SetPreviewCartItemShown(decorGUID, shown)
```

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### HousingBundleDecorEntryInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |
| `quantity` | `number` |  |

### HousingBundleInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `productID` | `number` |  |
| `price` | `number` |  |
| `originalPrice` | `number` | nilable |
| `nonDecorProducts` | `table`&lt;`number`&gt; |  |
| `decorEntries` | `table`&lt;[`HousingBundleDecorEntryInfo`](#housingbundledecorentryinfo)&gt; |  |
| `canPreview` | `bool` | default `true`; Bundles containing non-decor items cannot be previewed |

### HousingCatalogCategoryInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `orderIndex` | `number` |  |
| `name` | `cstring` | nilable |
| `icon` | `textureAtlas` | nilable |
| `subcategoryIDs` | `table`&lt;`number`&gt; |  |
| `anyStoredEntries` | `bool` | True if the player owns anything that falls under this category |

### HousingCatalogEntryInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

Base information about an object in the Catalog; For info for a specific owned stack of this object, see HousingCatalogEntryVariantInfo

| Field | Type | Notes |
|---|---|---|
| `recordID` | `number` |  |
| `entryType` | [`HousingCatalogEntryType`](types.md#enumhousingcatalogentrytype) |  |
| `itemID` | `number` | nilable |
| `name` | `cstring` |  |
| `asset` | `ModelAsset` | nilable; 3D model asset for displaying in the UI; May be nil if the entry doesn't have a model, or has one that isn't supported by UI model scenes |
| `iconTexture` | `FileAsset` | nilable; Entry icon in the form of a texture file; Catalog entries should have either this OR an iconAtlas set |
| `iconAtlas` | `textureAtlas` | nilable; Entry icon in the form a texture atlas element; Catalog entries should have either this OR an iconTexture set |
| `uiModelSceneID` | `number` | nilable; Specific UI model scene ID to use when previewing this entry's 3D model; If not set, the default catalog model scene is used |
| `categoryIDs` | `table`&lt;`number`&gt; |  |
| `subcategoryIDs` | `table`&lt;`number`&gt; |  |
| `dataTagsByID` | `LuaValueVariant` | Simple localized 'tag' strings that are primarily used for things like categorization and filtering |
| `size` | [`HousingCatalogEntrySize`](types.md#enumhousingcatalogentrysize) |  |
| `placementCost` | `number` | How much of the applicable budget placing this entry would cost (if any) |
| `totalNumStored` | `number` | The total number of instances of this entry that exist in storage across all variants; Does not include unredeemed instances (see remainingRedeemable) |
| `remainingRedeemable` | `number` | The number of unredeemed instances of this entry that exist in storage; Some auto-awarded housing objects are granted in this 'lazily-instantiated' way, and will be 'redeemed' on first being placed |
| `totalNumPlaced` | `number` | The total number of instances of this entry that have been placed across all of the player's houses and plots, across all variants |
| `destroyableInstanceCount` | `number` | The number of instances that can be destroyed for this entry. |
| `isUniqueTrophy` | `bool` | This decor is flagged to display as a unique trophy item. |
| `isAllowedOutdoors` | `bool` | True if this entry is something that is allowed to be placed outside, within a plot |
| `isAllowedIndoors` | `bool` | True if this entry is something that is allowed to be placed indoors, within a house interior |
| `canCustomize` | `bool` | True if this entry is something that can be customized; Kinds of customization vary depending on the entry type |
| `isPrefab` | `bool` |  |
| `quality` | [`ItemQuality`](types.md#enumitemquality) | nilable |
| `firstAcquisitionBonus` | `number` | House XP that can be gained upon acquiring this entry for the first time |
| `sourceText` | `cstring` | Describes specific sources this entry may be gained from; Faction-specific sources may or may not be included based on the current player's faction |

### HousingCatalogEntryVariantInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

Represents a single stack of instances of an object in the Catalog, that are all of a specific variation; For example, a stack of undyed chairs, or blue-dyed tables

| Field | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid) |  |
| `numStored` | `number` | The number of instances of this specific variant that exist in storage |
| `dyeSlots` | `table`&lt;[`HousingDecorDyeSlot`](types-2.md#housingdecordyeslot)&gt; | Dye slot information for this variant; Empty for entries that can't be dyed |

### HousingCatalogSubcategoryInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `orderIndex` | `number` |  |
| `parentCategoryID` | `number` |  |
| `name` | `cstring` | nilable |
| `icon` | `textureAtlas` | nilable |
| `anyStoredEntries` | `bool` | True if the player owns anything that falls under this subcategory |

### HousingCategorySearchInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `withStoredEntriesOnly` | `bool` | default `false`; If true, search will only return categories/subcategories that the player has something stored under |
| `includeFeaturedCategory` | `bool` | default `false` |
| `editorModeContext` | [`HouseEditorMode`](types.md#enumhouseeditormode) | nilable; If set, will restrict results to only categories associated with/used by this Editor Mode |

### HousingFeaturedSmallProductInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid) | nilable |
| `productID` | `number` |  |
| `price` | `number` |  |
| `originalPrice` | `number` | nilable |
| `canPreview` | `bool` |  |

### HousingMarketInfo

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `price` | `number` |  |
| `productID` | `number` |  |
| `bundleIDs` | `table`&lt;`number`&gt; |  |

### HousingPreviewItemData

Structure · from [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` | nilable |
| `productID` | `number` | nilable |
| `bundleCatalogShopProductID` | `number` | nilable |
| `isBundleParent` | `bool` |  |
| `isBundleChild` | `bool` |  |
| `id` | `number` |  |
| `decorID` | `number` |  |
| `name` | `string` |  |
| `icon` | `number` |  |
| `price` | `number` |  |
| `salePrice` | `number` | nilable |
