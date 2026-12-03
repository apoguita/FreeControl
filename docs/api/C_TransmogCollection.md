# C_TransmogCollection

[API index](README.md)

Namespace · 84 functions on WoW Forever, 84 documented by Blizzard

Blizzard system [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

**Functions:** [`AccountCanCollectSource`](#c_transmogcollectionaccountcancollectsource) · [`AreAllCollectionTypeFiltersChecked`](#c_transmogcollectionareallcollectiontypefilterschecked) · [`AreAllSourceTypeFiltersChecked`](#c_transmogcollectionareallsourcetypefilterschecked) · [`CanAppearanceHaveIllusion`](#c_transmogcollectioncanappearancehaveillusion) · [`ClearNewAppearance`](#c_transmogcollectionclearnewappearance) · [`ClearSearch`](#c_transmogcollectionclearsearch) · [`DeleteCustomSet`](#c_transmogcollectiondeletecustomset) · [`EndSearch`](#c_transmogcollectionendsearch) · [`GetAllAppearanceSources`](#c_transmogcollectiongetallappearancesources) · [`GetAllFactionsShown`](#c_transmogcollectiongetallfactionsshown) · [`GetAllRacesShown`](#c_transmogcollectiongetallracesshown) · [`GetAppearanceCameraID`](#c_transmogcollectiongetappearancecameraid) · [`GetAppearanceCameraIDBySource`](#c_transmogcollectiongetappearancecameraidbysource) · [`GetAppearanceInfoBySource`](#c_transmogcollectiongetappearanceinfobysource) · [`GetAppearanceSourceDrops`](#c_transmogcollectiongetappearancesourcedrops) · [`GetAppearanceSourceInfo`](#c_transmogcollectiongetappearancesourceinfo) · [`GetAppearanceSources`](#c_transmogcollectiongetappearancesources) · [`GetArtifactAppearanceStrings`](#c_transmogcollectiongetartifactappearancestrings) · [`GetCategoryAppearances`](#c_transmogcollectiongetcategoryappearances) · [`GetCategoryCollectedCount`](#c_transmogcollectiongetcategorycollectedcount) · [`GetCategoryForItem`](#c_transmogcollectiongetcategoryforitem) · [`GetCategoryInfo`](#c_transmogcollectiongetcategoryinfo) · [`GetCategoryTotal`](#c_transmogcollectiongetcategorytotal) · [`GetClassFilter`](#c_transmogcollectiongetclassfilter) · [`GetCollectedShown`](#c_transmogcollectiongetcollectedshown) · [`GetCustomSetHyperlinkFromItemTransmogInfoList`](#c_transmogcollectiongetcustomsethyperlinkfromitemtransmoginfolist) · [`GetCustomSetInfo`](#c_transmogcollectiongetcustomsetinfo) · [`GetCustomSetItemTransmogInfoList`](#c_transmogcollectiongetcustomsetitemtransmoginfolist) · [`GetCustomSets`](#c_transmogcollectiongetcustomsets) · [`GetFallbackWeaponAppearance`](#c_transmogcollectiongetfallbackweaponappearance) · [`GetFilteredCategoryCollectedCount`](#c_transmogcollectiongetfilteredcategorycollectedcount) · [`GetFilteredCategoryTotal`](#c_transmogcollectiongetfilteredcategorytotal) · [`GetIllusionInfo`](#c_transmogcollectiongetillusioninfo) · [`GetIllusions`](#c_transmogcollectiongetillusions) · [`GetIllusionStrings`](#c_transmogcollectiongetillusionstrings) · [`GetInspectItemTransmogInfoList`](#c_transmogcollectiongetinspectitemtransmoginfolist) · [`GetIsAppearanceFavorite`](#c_transmogcollectiongetisappearancefavorite) · [`GetItemInfo`](#c_transmogcollectiongetiteminfo) · [`GetItemTransmogInfoListFromCustomSetHyperlink`](#c_transmogcollectiongetitemtransmoginfolistfromcustomsethyperlink) · [`GetLatestAppearance`](#c_transmogcollectiongetlatestappearance) · [`GetNumMaxCustomSets`](#c_transmogcollectiongetnummaxcustomsets) · [`GetNumTransmogSources`](#c_transmogcollectiongetnumtransmogsources) · [`GetPairedArtifactAppearance`](#c_transmogcollectiongetpairedartifactappearance) · [`GetSourceIcon`](#c_transmogcollectiongetsourceicon) · [`GetSourceInfo`](#c_transmogcollectiongetsourceinfo) · [`GetSourceItemID`](#c_transmogcollectiongetsourceitemid) · [`GetSourceRequiredHoliday`](#c_transmogcollectiongetsourcerequiredholiday) · [`GetUncollectedShown`](#c_transmogcollectiongetuncollectedshown) · [`GetValidAppearanceSourcesForClass`](#c_transmogcollectiongetvalidappearancesourcesforclass) · [`HasAnyAppearance`](#c_transmogcollectionhasanyappearance) · [`HasFavorites`](#c_transmogcollectionhasfavorites) · [`IsAppearanceHiddenVisual`](#c_transmogcollectionisappearancehiddenvisual) · [`IsCategoryValidForItem`](#c_transmogcollectioniscategoryvalidforitem) · [`IsNewAppearance`](#c_transmogcollectionisnewappearance) · [`IsSearchDBLoading`](#c_transmogcollectionissearchdbloading) · [`IsSearchInProgress`](#c_transmogcollectionissearchinprogress) · [`IsSourceTypeFilterChecked`](#c_transmogcollectionissourcetypefilterchecked) · [`IsSpellItemEnchantmentHiddenVisual`](#c_transmogcollectionisspellitemenchantmenthiddenvisual) · [`IsUsingDefaultFilters`](#c_transmogcollectionisusingdefaultfilters) · [`IsValidCustomSetName`](#c_transmogcollectionisvalidcustomsetname) · [`IsValidTransmogSource`](#c_transmogcollectionisvalidtransmogsource) · [`ModifyCustomSet`](#c_transmogcollectionmodifycustomset) · [`NewCustomSet`](#c_transmogcollectionnewcustomset) · [`PlayerCanCollectSource`](#c_transmogcollectionplayercancollectsource) · [`PlayerHasTransmog`](#c_transmogcollectionplayerhastransmog) · [`PlayerHasTransmogByItemInfo`](#c_transmogcollectionplayerhastransmogbyiteminfo) · [`PlayerHasTransmogItemModifiedAppearance`](#c_transmogcollectionplayerhastransmogitemmodifiedappearance) · [`PlayerKnowsSource`](#c_transmogcollectionplayerknowssource) · [`RenameCustomSet`](#c_transmogcollectionrenamecustomset) · [`SearchProgress`](#c_transmogcollectionsearchprogress) · [`SearchSize`](#c_transmogcollectionsearchsize) · [`SetAllCollectionTypeFilters`](#c_transmogcollectionsetallcollectiontypefilters) · [`SetAllFactionsShown`](#c_transmogcollectionsetallfactionsshown) · [`SetAllRacesShown`](#c_transmogcollectionsetallracesshown) · [`SetAllSourceTypeFilters`](#c_transmogcollectionsetallsourcetypefilters) · [`SetClassFilter`](#c_transmogcollectionsetclassfilter) · [`SetCollectedShown`](#c_transmogcollectionsetcollectedshown) · [`SetDefaultFilters`](#c_transmogcollectionsetdefaultfilters) · [`SetIsAppearanceFavorite`](#c_transmogcollectionsetisappearancefavorite) · [`SetSearch`](#c_transmogcollectionsetsearch) · [`SetSearchAndFilterCategory`](#c_transmogcollectionsetsearchandfiltercategory) · [`SetSourceTypeFilter`](#c_transmogcollectionsetsourcetypefilter) · [`SetUncollectedShown`](#c_transmogcollectionsetuncollectedshown) · [`UpdateUsableAppearances`](#c_transmogcollectionupdateusableappearances)

**Types:** [`Enum.TransmogCameraVariation`](#enumtransmogcameravariation) · [`TransmogAppearanceInfoBySourceData`](#transmogappearanceinfobysourcedata) · [`TransmogAppearanceJournalEncounterInfo`](#transmogappearancejournalencounterinfo) · [`TransmogAppearanceSourceInfoData`](#transmogappearancesourceinfodata) · [`TransmogCategoryAppearanceInfo`](#transmogcategoryappearanceinfo) · [`TransmogCategoryInfo`](#transmogcategoryinfo) · [`TransmogCustomSetInfo`](#transmogcustomsetinfo) · [`TransmogIllusionInfo`](#transmogillusioninfo)

## Functions

### C_TransmogCollection.AccountCanCollectSource

```lua
hasItemData, canCollect = C_TransmogCollection.AccountCanCollectSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasItemData` | `bool` |  |
| `canCollect` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.AreAllCollectionTypeFiltersChecked

```lua
areAllCollectionTypeFiltersChecked = C_TransmogCollection.AreAllCollectionTypeFiltersChecked()
```

| Returns | Type | Notes |
|---|---|---|
| `areAllCollectionTypeFiltersChecked` | `bool` |  |

### C_TransmogCollection.AreAllSourceTypeFiltersChecked

```lua
areAllSourceTypeFiltersChecked = C_TransmogCollection.AreAllSourceTypeFiltersChecked()
```

| Returns | Type | Notes |
|---|---|---|
| `areAllSourceTypeFiltersChecked` | `bool` |  |

### C_TransmogCollection.CanAppearanceHaveIllusion

```lua
canHaveIllusion = C_TransmogCollection.CanAppearanceHaveIllusion(appearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canHaveIllusion` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.ClearNewAppearance

```lua
C_TransmogCollection.ClearNewAppearance(visualID)
```

| Argument | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.ClearSearch

```lua
completed = C_TransmogCollection.ClearSearch(searchType)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](types-2.md#enumtransmogsearchtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `completed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.DeleteCustomSet

```lua
C_TransmogCollection.DeleteCustomSet(customSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.EndSearch

```lua
C_TransmogCollection.EndSearch()
```

### C_TransmogCollection.GetAllAppearanceSources

```lua
itemModifiedAppearanceIDs = C_TransmogCollection.GetAllAppearanceSources(itemAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAllFactionsShown

```lua
shown = C_TransmogCollection.GetAllFactionsShown()
```

| Returns | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_TransmogCollection.GetAllRacesShown

```lua
shown = C_TransmogCollection.GetAllRacesShown()
```

| Returns | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_TransmogCollection.GetAppearanceCameraID

```lua
cameraID = C_TransmogCollection.GetAppearanceCameraID(itemAppearanceID, variation?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `variation` | [`TransmogCameraVariation`](#enumtransmogcameravariation) | optional |

| Returns | Type | Notes |
|---|---|---|
| `cameraID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceCameraIDBySource

```lua
cameraID = C_TransmogCollection.GetAppearanceCameraIDBySource(itemModifiedAppearanceID, variation?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |
| `variation` | [`TransmogCameraVariation`](#enumtransmogcameravariation) | optional |

| Returns | Type | Notes |
|---|---|---|
| `cameraID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceInfoBySource

```lua
info = C_TransmogCollection.GetAppearanceInfoBySource(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`TransmogAppearanceInfoBySourceData`](#transmogappearanceinfobysourcedata) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceSourceDrops

```lua
encounterInfo = C_TransmogCollection.GetAppearanceSourceDrops(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `encounterInfo` | `table`&lt;[`TransmogAppearanceJournalEncounterInfo`](#transmogappearancejournalencounterinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceSourceInfo

```lua
info = C_TransmogCollection.GetAppearanceSourceInfo(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`TransmogAppearanceSourceInfoData`](#transmogappearancesourceinfodata) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceSources

```lua
sources = C_TransmogCollection.GetAppearanceSources(appearanceID, categoryType?, transmogLocation?)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |
| `categoryType` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) | optional |
| `transmogLocation` | `TransmogLocation` (`TransmogLocationMixin`) | optional |

| Returns | Type | Notes |
|---|---|---|
| `sources` | `table`&lt;[`AppearanceSourceInfo`](types.md#appearancesourceinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetArtifactAppearanceStrings

```lua
name, hyperlink = C_TransmogCollection.GetArtifactAppearanceStrings(appearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `hyperlink` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryAppearances

```lua
appearances = C_TransmogCollection.GetCategoryAppearances(category, transmogLocation?, option?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |
| `transmogLocation` | `TransmogLocation` (`TransmogLocationMixin`) | optional |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) | optional |

| Returns | Type | Notes |
|---|---|---|
| `appearances` | `table`&lt;[`TransmogCategoryAppearanceInfo`](#transmogcategoryappearanceinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryCollectedCount

```lua
count = C_TransmogCollection.GetCategoryCollectedCount(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryForItem

```lua
collectionCategory = C_TransmogCollection.GetCategoryForItem(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `collectionCategory` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryInfo

```lua
name, isWeapon, canHaveIllusions, canMainHand, canOffHand, canRanged = C_TransmogCollection.GetCategoryInfo(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isWeapon` | `bool` | default `false` |
| `canHaveIllusions` | `bool` | default `false` |
| `canMainHand` | `bool` | default `false` |
| `canOffHand` | `bool` | default `false` |
| `canRanged` | `bool` | default `false` |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryTotal

```lua
total = C_TransmogCollection.GetCategoryTotal(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `total` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetClassFilter

```lua
classID = C_TransmogCollection.GetClassFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

### C_TransmogCollection.GetCollectedShown

```lua
shown = C_TransmogCollection.GetCollectedShown()
```

| Returns | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_TransmogCollection.GetCustomSetHyperlinkFromItemTransmogInfoList

```lua
hyperlink = C_TransmogCollection.GetCustomSetHyperlinkFromItemTransmogInfoList(itemTransmogInfoList)
```

| Argument | Type | Notes |
|---|---|---|
| `itemTransmogInfoList` | `table`&lt;`ItemTransmogInfo`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCustomSetInfo

```lua
name, icon = C_TransmogCollection.GetCustomSetInfo(customSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCustomSetItemTransmogInfoList

```lua
list = C_TransmogCollection.GetCustomSetItemTransmogInfoList(customSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `list` | `table`&lt;`ItemTransmogInfo`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCustomSets

```lua
customSetID = C_TransmogCollection.GetCustomSets()
```

| Returns | Type | Notes |
|---|---|---|
| `customSetID` | `table`&lt;`number`&gt; |  |

### C_TransmogCollection.GetFallbackWeaponAppearance

```lua
appearanceID? = C_TransmogCollection.GetFallbackWeaponAppearance()
```

| Returns | Type | Notes |
|---|---|---|
| `appearanceID` | `number` | nilable |

### C_TransmogCollection.GetFilteredCategoryCollectedCount

```lua
count = C_TransmogCollection.GetFilteredCategoryCollectedCount(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetFilteredCategoryTotal

```lua
total = C_TransmogCollection.GetFilteredCategoryTotal(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `total` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetIllusionInfo

```lua
info = C_TransmogCollection.GetIllusionInfo(illusionID)
```

| Argument | Type | Notes |
|---|---|---|
| `illusionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`TransmogIllusionInfo`](#transmogillusioninfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetIllusions

```lua
illusions = C_TransmogCollection.GetIllusions(category?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `illusions` | `table`&lt;[`TransmogIllusionInfo`](#transmogillusioninfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetIllusionStrings

```lua
name, hyperlink, sourceText? = C_TransmogCollection.GetIllusionStrings(illusionID)
```

| Argument | Type | Notes |
|---|---|---|
| `illusionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `hyperlink` | `string` |  |
| `sourceText` | `string` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetInspectItemTransmogInfoList

```lua
list = C_TransmogCollection.GetInspectItemTransmogInfoList()
```

| Returns | Type | Notes |
|---|---|---|
| `list` | `table`&lt;`ItemTransmogInfo`&gt; |  |

Flags: `MayReturnNothing`

### C_TransmogCollection.GetIsAppearanceFavorite

```lua
isFavorite = C_TransmogCollection.GetIsAppearanceFavorite(itemAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetItemInfo

```lua
itemAppearanceID, itemModifiedAppearanceID = C_TransmogCollection.GetItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetItemTransmogInfoListFromCustomSetHyperlink

```lua
list = C_TransmogCollection.GetItemTransmogInfoListFromCustomSetHyperlink(hyperlink)
```

| Argument | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `list` | `table`&lt;`ItemTransmogInfo`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetLatestAppearance

```lua
visualID, category = C_TransmogCollection.GetLatestAppearance()
```

| Returns | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

Flags: `MayReturnNothing`

### C_TransmogCollection.GetNumMaxCustomSets

```lua
maxCustomSets = C_TransmogCollection.GetNumMaxCustomSets()
```

| Returns | Type | Notes |
|---|---|---|
| `maxCustomSets` | `number` |  |

### C_TransmogCollection.GetNumTransmogSources

```lua
count = C_TransmogCollection.GetNumTransmogSources()
```

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### C_TransmogCollection.GetPairedArtifactAppearance

```lua
pairedItemModifiedAppearanceID = C_TransmogCollection.GetPairedArtifactAppearance(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `pairedItemModifiedAppearanceID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetSourceIcon

```lua
icon = C_TransmogCollection.GetSourceIcon(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `icon` | `fileID` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetSourceInfo

```lua
sourceInfo = C_TransmogCollection.GetSourceInfo(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sourceInfo` | [`AppearanceSourceInfo`](types.md#appearancesourceinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetSourceItemID

```lua
itemID = C_TransmogCollection.GetSourceItemID(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetSourceRequiredHoliday

```lua
holidayName = C_TransmogCollection.GetSourceRequiredHoliday(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `holidayName` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetUncollectedShown

```lua
shown = C_TransmogCollection.GetUncollectedShown()
```

| Returns | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_TransmogCollection.GetValidAppearanceSourcesForClass

```lua
sources = C_TransmogCollection.GetValidAppearanceSourcesForClass(appearanceID, classID, categoryType?, transmogLocation?)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |
| `classID` | `number` |  |
| `categoryType` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) | optional |
| `transmogLocation` | `TransmogLocation` (`TransmogLocationMixin`) | optional |

| Returns | Type | Notes |
|---|---|---|
| `sources` | `table`&lt;[`AppearanceSourceInfo`](types.md#appearancesourceinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.HasAnyAppearance

```lua
hasAnyAppearance = C_TransmogCollection.HasAnyAppearance()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAnyAppearance` | `bool` |  |

### C_TransmogCollection.HasFavorites

```lua
hasFavorites = C_TransmogCollection.HasFavorites()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_TransmogCollection.IsAppearanceHiddenVisual

```lua
isHiddenVisual = C_TransmogCollection.IsAppearanceHiddenVisual(appearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHiddenVisual` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsCategoryValidForItem

```lua
isValid = C_TransmogCollection.IsCategoryValidForItem(category, itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsNewAppearance

```lua
isNew = C_TransmogCollection.IsNewAppearance(visualID)
```

| Argument | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isNew` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsSearchDBLoading

```lua
isLoading = C_TransmogCollection.IsSearchDBLoading()
```

| Returns | Type | Notes |
|---|---|---|
| `isLoading` | `bool` |  |

### C_TransmogCollection.IsSearchInProgress

```lua
inProgress = C_TransmogCollection.IsSearchInProgress(searchType)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](types-2.md#enumtransmogsearchtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `inProgress` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsSourceTypeFilterChecked

```lua
checked = C_TransmogCollection.IsSourceTypeFilterChecked(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsSpellItemEnchantmentHiddenVisual

```lua
isHiddenVisual = C_TransmogCollection.IsSpellItemEnchantmentHiddenVisual(spellItemEnchantmentID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellItemEnchantmentID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHiddenVisual` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsUsingDefaultFilters

```lua
isUsingDefaultFilters = C_TransmogCollection.IsUsingDefaultFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_TransmogCollection.IsValidCustomSetName

```lua
isApproved = C_TransmogCollection.IsValidCustomSetName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsValidTransmogSource

```lua
valid = C_TransmogCollection.IsValidTransmogSource(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | [`TransmogSource`](types-2.md#enumtransmogsource) |  |

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.ModifyCustomSet

```lua
C_TransmogCollection.ModifyCustomSet(customSetID, itemTransmogInfoList)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |
| `itemTransmogInfoList` | `table`&lt;`ItemTransmogInfo`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.NewCustomSet

```lua
customSetID? = C_TransmogCollection.NewCustomSet(name, icon, itemTransmogInfoList)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |
| `itemTransmogInfoList` | `table`&lt;`ItemTransmogInfo`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `customSetID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerCanCollectSource

```lua
hasItemData, canCollect = C_TransmogCollection.PlayerCanCollectSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasItemData` | `bool` |  |
| `canCollect` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerHasTransmog

```lua
hasTransmog = C_TransmogCollection.PlayerHasTransmog(itemID, itemAppearanceModID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemAppearanceModID` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `hasTransmog` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerHasTransmogByItemInfo

```lua
hasTransmog = C_TransmogCollection.PlayerHasTransmogByItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasTransmog` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerHasTransmogItemModifiedAppearance

```lua
hasTransmog = C_TransmogCollection.PlayerHasTransmogItemModifiedAppearance(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasTransmog` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerKnowsSource

```lua
isKnown = C_TransmogCollection.PlayerKnowsSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isKnown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.RenameCustomSet

```lua
C_TransmogCollection.RenameCustomSet(customSetID, name)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SearchProgress

```lua
progress = C_TransmogCollection.SearchProgress(searchType)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](types-2.md#enumtransmogsearchtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SearchSize

```lua
size = C_TransmogCollection.SearchSize(searchType)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](types-2.md#enumtransmogsearchtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `size` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetAllCollectionTypeFilters

```lua
C_TransmogCollection.SetAllCollectionTypeFilters(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetAllFactionsShown

```lua
C_TransmogCollection.SetAllFactionsShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetAllRacesShown

```lua
C_TransmogCollection.SetAllRacesShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetAllSourceTypeFilters

```lua
C_TransmogCollection.SetAllSourceTypeFilters(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetClassFilter

```lua
C_TransmogCollection.SetClassFilter(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetCollectedShown

```lua
C_TransmogCollection.SetCollectedShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetDefaultFilters

```lua
C_TransmogCollection.SetDefaultFilters()
```

### C_TransmogCollection.SetIsAppearanceFavorite

```lua
C_TransmogCollection.SetIsAppearanceFavorite(itemAppearanceID, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetSearch

```lua
completed = C_TransmogCollection.SetSearch(searchType, searchText)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](types-2.md#enumtransmogsearchtype) |  |
| `searchText` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `completed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetSearchAndFilterCategory

```lua
C_TransmogCollection.SetSearchAndFilterCategory(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetSourceTypeFilter

```lua
C_TransmogCollection.SetSourceTypeFilter(index, checked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetUncollectedShown

```lua
C_TransmogCollection.SetUncollectedShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.UpdateUsableAppearances

```lua
C_TransmogCollection.UpdateUsableAppearances()
```

## Types

### Enum.TransmogCameraVariation

Enumeration · from [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `RightShoulder` | `1` |  |
| `CloakBackpack` | `1` |  |

NumValues 3, MinValue 0, MaxValue 1

### TransmogAppearanceInfoBySourceData

Structure · from [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |
| `appearanceIsCollected` | `bool` |  |
| `sourceIsCollected` | `bool` |  |
| `sourceIsCollectedPermanent` | `bool` |  |
| `sourceIsCollectedConditional` | `bool` |  |
| `meetsTransmogPlayerCondition` | `bool` |  |
| `appearanceHasAnyNonLevelRequirements` | `bool` |  |
| `appearanceMeetsNonLevelRequirements` | `bool` |  |
| `appearanceIsUsable` | `bool` |  |
| `appearanceNumSources` | `number` |  |
| `sourceIsKnown` | `bool` |  |
| `canDisplayOnPlayer` | `bool` |  |
| `isAnySourceValidForPlayer` | `bool` |  |

### TransmogAppearanceJournalEncounterInfo

Structure · from [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `instance` | `string` |  |
| `instanceType` | `number` |  |
| `tiers` | `table`&lt;`string`&gt; |  |
| `encounter` | `string` |  |
| `difficulties` | `table`&lt;`string`&gt; |  |

### TransmogAppearanceSourceInfoData

Structure · from [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |
| `itemAppearanceID` | `number` |  |
| `canHaveIllusion` | `bool` |  |
| `icon` | `fileID` |  |
| `isCollected` | `bool` |  |
| `itemLink` | `string` |  |
| `transmoglink` | `string` |  |
| `sourceType` | `luaIndex` | nilable |
| `itemSubclass` | `number` |  |
| `ignoreModelAttachmentChecksForIllusion` | `bool` |  |

### TransmogCategoryAppearanceInfo

Structure · from [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `isCollected` | `bool` |  |
| `isFavorite` | `bool` |  |
| `isHideVisual` | `bool` |  |
| `canDisplayOnPlayer` | `bool` |  |
| `uiOrder` | `number` |  |
| `exclusions` | `number` |  |
| `isUsable` | `bool` |  |
| `hasRequiredHoliday` | `bool` |  |
| `hasActiveRequiredHoliday` | `bool` |  |
| `minIlvl` | `number` |  |
| `isValidForEquippedItem` | `bool` |  |
| `alwaysShowItem` | `bool` | nilable; For internal testing only |

### TransmogCategoryInfo

Structure · from [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isWeapon` | `bool` | default `false` |
| `canHaveIllusions` | `bool` | default `false` |
| `canMainHand` | `bool` | default `false` |
| `canOffHand` | `bool` | default `false` |
| `canRanged` | `bool` | default `false` |

### TransmogCustomSetInfo

Structure · from [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

### TransmogIllusionInfo

Structure · from [TransmogrifyCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogItemsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `sourceID` | `number` |  |
| `icon` | `fileID` |  |
| `isCollected` | `bool` |  |
| `isUsable` | `bool` |  |
| `isHideVisual` | `bool` |  |
