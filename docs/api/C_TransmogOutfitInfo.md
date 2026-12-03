# C_TransmogOutfitInfo

[API index](README.md)

Namespace · 67 functions on WoW Forever, 67 documented by Blizzard

Blizzard system [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

**Functions:** [`AddNewOutfit`](#c_transmogoutfitinfoaddnewoutfit) · [`CanPlayerTransmogSlot`](#c_transmogoutfitinfocanplayertransmogslot) · [`ChangeDisplayedOutfit`](#c_transmogoutfitinfochangedisplayedoutfit) · [`ChangeToOutfit`](#c_transmogoutfitinfochangetooutfit) · [`ChangeViewedOutfit`](#c_transmogoutfitinfochangeviewedoutfit) · [`ClearAllPendingSituations`](#c_transmogoutfitinfoclearallpendingsituations) · [`ClearAllPendingTransmogs`](#c_transmogoutfitinfoclearallpendingtransmogs) · [`ClearDisplayedOutfit`](#c_transmogoutfitinfocleardisplayedoutfit) · [`ClearOutfit`](#c_transmogoutfitinfoclearoutfit) · [`CommitAndApplyAllPending`](#c_transmogoutfitinfocommitandapplyallpending) · [`CommitOutfitInfo`](#c_transmogoutfitinfocommitoutfitinfo) · [`CommitPendingSituations`](#c_transmogoutfitinfocommitpendingsituations) · [`GetActiveOutfitID`](#c_transmogoutfitinfogetactiveoutfitid) · [`GetAllSlotLocationInfo`](#c_transmogoutfitinfogetallslotlocationinfo) · [`GetAllTransmogOutfitOptionSheatheCategoryInfo`](#c_transmogoutfitinfogetalltransmogoutfitoptionsheathecategoryinfo) · [`GetCollectionInfoForSlotAndOption`](#c_transmogoutfitinfogetcollectioninfoforslotandoption) · [`GetCurrentlyViewedOutfitID`](#c_transmogoutfitinfogetcurrentlyviewedoutfitid) · [`GetEquippedSlotOptionFromTransmogSlot`](#c_transmogoutfitinfogetequippedslotoptionfromtransmogslot) · [`GetIllusionDefaultIMAIDForCollectionType`](#c_transmogoutfitinfogetillusiondefaultimaidforcollectiontype) · [`GetItemModifiedAppearanceEffectiveCategory`](#c_transmogoutfitinfogetitemmodifiedappearanceeffectivecategory) · [`GetLinkedSlotInfo`](#c_transmogoutfitinfogetlinkedslotinfo) · [`GetMaxNumberOfTotalOutfitsForSource`](#c_transmogoutfitinfogetmaxnumberoftotaloutfitsforsource) · [`GetMaxNumberOfUsableOutfits`](#c_transmogoutfitinfogetmaxnumberofusableoutfits) · [`GetNextOutfitCost`](#c_transmogoutfitinfogetnextoutfitcost) · [`GetNumberOfOutfitsUnlockedForSource`](#c_transmogoutfitinfogetnumberofoutfitsunlockedforsource) · [`GetOptionsForSlot`](#c_transmogoutfitinfogetoptionsforslot) · [`GetOutfitInfo`](#c_transmogoutfitinfogetoutfitinfo) · [`GetOutfitInfoByName`](#c_transmogoutfitinfogetoutfitinfobyname) · [`GetOutfitInfoByPlayerFacingIndex`](#c_transmogoutfitinfogetoutfitinfobyplayerfacingindex) · [`GetOutfitsInfo`](#c_transmogoutfitinfogetoutfitsinfo) · [`GetOutfitSituation`](#c_transmogoutfitinfogetoutfitsituation) · [`GetOutfitSituationsEnabled`](#c_transmogoutfitinfogetoutfitsituationsenabled) · [`GetPendingTransmogCost`](#c_transmogoutfitinfogetpendingtransmogcost) · [`GetSecondarySlotState`](#c_transmogoutfitinfogetsecondaryslotstate) · [`GetSetSourcesForSlot`](#c_transmogoutfitinfogetsetsourcesforslot) · [`GetSlotGroupInfo`](#c_transmogoutfitinfogetslotgroupinfo) · [`GetSourceIDsForSlot`](#c_transmogoutfitinfogetsourceidsforslot) · [`GetTransmogOutfitSlotForInventoryType`](#c_transmogoutfitinfogettransmogoutfitslotforinventorytype) · [`GetTransmogOutfitSlotFromInventorySlot`](#c_transmogoutfitinfogettransmogoutfitslotfrominventoryslot) · [`GetUISituationCategoriesAndOptions`](#c_transmogoutfitinfogetuisituationcategoriesandoptions) · [`GetUnassignedAtlasForSlot`](#c_transmogoutfitinfogetunassignedatlasforslot) · [`GetUnassignedDisplayAtlasForSlot`](#c_transmogoutfitinfogetunassigneddisplayatlasforslot) · [`GetViewedOutfitSlotInfo`](#c_transmogoutfitinfogetviewedoutfitslotinfo) · [`HasPendingOutfitSituations`](#c_transmogoutfitinfohaspendingoutfitsituations) · [`HasPendingOutfitTransmogs`](#c_transmogoutfitinfohaspendingoutfittransmogs) · [`InTransmogEvent`](#c_transmogoutfitinfointransmogevent) · [`IsEquippedGearOutfitDisplayed`](#c_transmogoutfitinfoisequippedgearoutfitdisplayed) · [`IsEquippedGearOutfitLocked`](#c_transmogoutfitinfoisequippedgearoutfitlocked) · [`IsLockedOutfit`](#c_transmogoutfitinfoislockedoutfit) · [`IsSlotWeaponSlot`](#c_transmogoutfitinfoisslotweaponslot) · [`IsTransmogEnabled`](#c_transmogoutfitinfoistransmogenabled) · [`IsUsableDiscountAvailable`](#c_transmogoutfitinfoisusablediscountavailable) · [`IsValidTransmogOutfitName`](#c_transmogoutfitinfoisvalidtransmogoutfitname) · [`PickupOutfit`](#c_transmogoutfitinfopickupoutfit) · [`ResetOutfitSituations`](#c_transmogoutfitinforesetoutfitsituations) · [`RevertPendingTransmog`](#c_transmogoutfitinforevertpendingtransmog) · [`SetOutfitSituationsEnabled`](#c_transmogoutfitinfosetoutfitsituationsenabled) · [`SetOutfitToCustomSet`](#c_transmogoutfitinfosetoutfittocustomset) · [`SetOutfitToOutfit`](#c_transmogoutfitinfosetoutfittooutfit) · [`SetOutfitToSet`](#c_transmogoutfitinfosetoutfittoset) · [`SetPendingTransmog`](#c_transmogoutfitinfosetpendingtransmog) · [`SetPendingTransmogSheatheCategory`](#c_transmogoutfitinfosetpendingtransmogsheathecategory) · [`SetSecondarySlotState`](#c_transmogoutfitinfosetsecondaryslotstate) · [`SetViewedOptionForSlot`](#c_transmogoutfitinfosetviewedoptionforslot) · [`SlotHasSecondary`](#c_transmogoutfitinfoslothassecondary) · [`TransmogEventActive`](#c_transmogoutfitinfotransmogeventactive) · [`UpdatePendingSituation`](#c_transmogoutfitinfoupdatependingsituation)

**Events:** [`TRANSMOG_DISPLAYED_OUTFIT_CHANGED`](events-2.md#transmog_displayed_outfit_changed) · [`TRANSMOG_OUTFITS_CHANGED`](events-2.md#transmog_outfits_changed) · [`VIEWED_TRANSMOG_OUTFIT_CHANGED`](events-2.md#viewed_transmog_outfit_changed) · [`VIEWED_TRANSMOG_OUTFIT_SECONDARY_SLOTS_CHANGED`](events-2.md#viewed_transmog_outfit_secondary_slots_changed) · [`VIEWED_TRANSMOG_OUTFIT_SITUATIONS_CHANGED`](events-2.md#viewed_transmog_outfit_situations_changed) · [`VIEWED_TRANSMOG_OUTFIT_SLOT_OPTION_CHANGED`](events-2.md#viewed_transmog_outfit_slot_option_changed) · [`VIEWED_TRANSMOG_OUTFIT_SLOT_REFRESH`](events-2.md#viewed_transmog_outfit_slot_refresh) · [`VIEWED_TRANSMOG_OUTFIT_SLOT_SAVE_SUCCESS`](events-2.md#viewed_transmog_outfit_slot_save_success)

**Types:** [`TransmogOutfitCollectionInfo`](#transmogoutfitcollectioninfo) · [`TransmogOutfitEntryInfo`](#transmogoutfitentryinfo) · [`TransmogOutfitLinkedSlotInfo`](#transmogoutfitlinkedslotinfo) · [`TransmogOutfitOptionInfo`](#transmogoutfitoptioninfo) · [`TransmogOutfitOptionSheatheCategoryInfo`](#transmogoutfitoptionsheathecategoryinfo) · [`TransmogOutfitSlotGroup`](#transmogoutfitslotgroup) · [`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo) · [`TransmogSituationCategory`](#transmogsituationcategory) · [`TransmogSituationGroup`](#transmogsituationgroup) · [`TransmogSituationOption`](#transmogsituationoption) · [`TransmogSituationOptionData`](#transmogsituationoptiondata) · [`ViewedTransmogOutfitSlotInfo`](#viewedtransmogoutfitslotinfo)

## Functions

### C_TransmogOutfitInfo.AddNewOutfit

```lua
C_TransmogOutfitInfo.AddNewOutfit(name, icon)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.CanPlayerTransmogSlot

```lua
valid = C_TransmogOutfitInfo.CanPlayerTransmogSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ChangeDisplayedOutfit

```lua
C_TransmogOutfitInfo.ChangeDisplayedOutfit(outfitID, trigger, toggleLock, allowRemoveOutfit)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |
| `trigger` | [`TransmogSituationTrigger`](types-2.md#enumtransmogsituationtrigger) |  |
| `toggleLock` | `bool` |  |
| `allowRemoveOutfit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ChangeToOutfit

```lua
C_TransmogOutfitInfo.ChangeToOutfit(playerFacingOutfitIndex, allowRemoveOutfit)
```

| Argument | Type | Notes |
|---|---|---|
| `playerFacingOutfitIndex` | `number` |  |
| `allowRemoveOutfit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ChangeViewedOutfit

```lua
C_TransmogOutfitInfo.ChangeViewedOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ClearAllPendingSituations

```lua
C_TransmogOutfitInfo.ClearAllPendingSituations()
```

### C_TransmogOutfitInfo.ClearAllPendingTransmogs

```lua
C_TransmogOutfitInfo.ClearAllPendingTransmogs()
```

### C_TransmogOutfitInfo.ClearDisplayedOutfit

```lua
C_TransmogOutfitInfo.ClearDisplayedOutfit(trigger, toggleLock)
```

| Argument | Type | Notes |
|---|---|---|
| `trigger` | [`TransmogSituationTrigger`](types-2.md#enumtransmogsituationtrigger) |  |
| `toggleLock` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ClearOutfit

```lua
C_TransmogOutfitInfo.ClearOutfit()
```

### C_TransmogOutfitInfo.CommitAndApplyAllPending

```lua
C_TransmogOutfitInfo.CommitAndApplyAllPending(useAvailableDiscount)
```

| Argument | Type | Notes |
|---|---|---|
| `useAvailableDiscount` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.CommitOutfitInfo

```lua
C_TransmogOutfitInfo.CommitOutfitInfo(outfitID, name, icon)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.CommitPendingSituations

```lua
C_TransmogOutfitInfo.CommitPendingSituations()
```

### C_TransmogOutfitInfo.GetActiveOutfitID

```lua
outfitID = C_TransmogOutfitInfo.GetActiveOutfitID()
```

| Returns | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

### C_TransmogOutfitInfo.GetAllSlotLocationInfo

```lua
appearanceSlotInfo, illusionSlotInfo = C_TransmogOutfitInfo.GetAllSlotLocationInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `appearanceSlotInfo` | `table`&lt;[`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo)&gt; |  |
| `illusionSlotInfo` | `table`&lt;[`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetAllTransmogOutfitOptionSheatheCategoryInfo

```lua
categoryInfo = C_TransmogOutfitInfo.GetAllTransmogOutfitOptionSheatheCategoryInfo(imaID)
```

| Argument | Type | Notes |
|---|---|---|
| `imaID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryInfo` | `table`&lt;[`TransmogOutfitOptionSheatheCategoryInfo`](#transmogoutfitoptionsheathecategoryinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetCollectionInfoForSlotAndOption

```lua
collectionInfo = C_TransmogOutfitInfo.GetCollectionInfoForSlotAndOption(slot, option, collectionType)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |
| `collectionType` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `collectionInfo` | [`TransmogOutfitCollectionInfo`](#transmogoutfitcollectioninfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetCurrentlyViewedOutfitID

```lua
outfitID = C_TransmogOutfitInfo.GetCurrentlyViewedOutfitID()
```

| Returns | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

### C_TransmogOutfitInfo.GetEquippedSlotOptionFromTransmogSlot

```lua
option = C_TransmogOutfitInfo.GetEquippedSlotOptionFromTransmogSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetIllusionDefaultIMAIDForCollectionType

```lua
imaID = C_TransmogOutfitInfo.GetIllusionDefaultIMAIDForCollectionType(collectionType)
```

| Argument | Type | Notes |
|---|---|---|
| `collectionType` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `imaID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetItemModifiedAppearanceEffectiveCategory

```lua
categoryID = C_TransmogOutfitInfo.GetItemModifiedAppearanceEffectiveCategory(imaID)
```

| Argument | Type | Notes |
|---|---|---|
| `imaID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryID` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetLinkedSlotInfo

```lua
linkedSlotInfo = C_TransmogOutfitInfo.GetLinkedSlotInfo(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `linkedSlotInfo` | [`TransmogOutfitLinkedSlotInfo`](#transmogoutfitlinkedslotinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetMaxNumberOfTotalOutfitsForSource

```lua
maxOutfitCount = C_TransmogOutfitInfo.GetMaxNumberOfTotalOutfitsForSource(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | [`TransmogOutfitEntrySource`](types-2.md#enumtransmogoutfitentrysource) |  |

| Returns | Type | Notes |
|---|---|---|
| `maxOutfitCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetMaxNumberOfUsableOutfits

```lua
maxOutfitCount = C_TransmogOutfitInfo.GetMaxNumberOfUsableOutfits()
```

| Returns | Type | Notes |
|---|---|---|
| `maxOutfitCount` | `number` |  |

### C_TransmogOutfitInfo.GetNextOutfitCost

```lua
outfitCost = C_TransmogOutfitInfo.GetNextOutfitCost()
```

| Returns | Type | Notes |
|---|---|---|
| `outfitCost` | `BigUInteger` |  |

### C_TransmogOutfitInfo.GetNumberOfOutfitsUnlockedForSource

```lua
unlockedOutfitCount = C_TransmogOutfitInfo.GetNumberOfOutfitsUnlockedForSource(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | [`TransmogOutfitEntrySource`](types-2.md#enumtransmogoutfitentrysource) |  |

| Returns | Type | Notes |
|---|---|---|
| `unlockedOutfitCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOptionsForSlot

```lua
options, artifactOptions? = C_TransmogOutfitInfo.GetOptionsForSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `options` | `table`&lt;[`TransmogOutfitOptionInfo`](#transmogoutfitoptioninfo)&gt; |  |
| `artifactOptions` | `table`&lt;[`TransmogOutfitOptionInfo`](#transmogoutfitoptioninfo)&gt; | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitInfo

```lua
outfitInfo = C_TransmogOutfitInfo.GetOutfitInfo(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `outfitInfo` | [`TransmogOutfitEntryInfo`](#transmogoutfitentryinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitInfoByName

```lua
outfitInfo = C_TransmogOutfitInfo.GetOutfitInfoByName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | Case-insensitive outfit name to search for. If multiple exist with the same name, it is unspecified which outfit will be returned. |

| Returns | Type | Notes |
|---|---|---|
| `outfitInfo` | [`TransmogOutfitEntryInfo`](#transmogoutfitentryinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitInfoByPlayerFacingIndex

```lua
outfitInfo = C_TransmogOutfitInfo.GetOutfitInfoByPlayerFacingIndex(playerFacingOutfitIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `playerFacingOutfitIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `outfitInfo` | [`TransmogOutfitEntryInfo`](#transmogoutfitentryinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitsInfo

```lua
outfitsInfo = C_TransmogOutfitInfo.GetOutfitsInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `outfitsInfo` | `table`&lt;[`TransmogOutfitEntryInfo`](#transmogoutfitentryinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetOutfitSituation

```lua
value = C_TransmogOutfitInfo.GetOutfitSituation(option)
```

| Argument | Type | Notes |
|---|---|---|
| `option` | [`TransmogSituationOption`](#transmogsituationoption) |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitSituationsEnabled

```lua
enabled = C_TransmogOutfitInfo.GetOutfitSituationsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_TransmogOutfitInfo.GetPendingTransmogCost

```lua
cost, modifierFlags = C_TransmogOutfitInfo.GetPendingTransmogCost()
```

| Returns | Type | Notes |
|---|---|---|
| `cost` | `BigUInteger` |  |
| `modifierFlags` | `number` |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetSecondarySlotState

```lua
state = C_TransmogOutfitInfo.GetSecondarySlotState(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `state` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetSetSourcesForSlot

```lua
sources = C_TransmogOutfitInfo.GetSetSourcesForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `sources` | `table`&lt;[`AppearanceSourceInfo`](types.md#appearancesourceinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetSlotGroupInfo

```lua
slotGroups = C_TransmogOutfitInfo.GetSlotGroupInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `slotGroups` | `table`&lt;[`TransmogOutfitSlotGroup`](#transmogoutfitslotgroup)&gt; |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetSourceIDsForSlot

```lua
sources = C_TransmogOutfitInfo.GetSourceIDsForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `sources` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetTransmogOutfitSlotForInventoryType

```lua
slot = C_TransmogOutfitInfo.GetTransmogOutfitSlotForInventoryType(inventoryType)
```

| Argument | Type | Notes |
|---|---|---|
| `inventoryType` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetTransmogOutfitSlotFromInventorySlot

```lua
slot = C_TransmogOutfitInfo.GetTransmogOutfitSlotFromInventorySlot(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | `InventorySlots` |  |

| Returns | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetUISituationCategoriesAndOptions

```lua
categoryData = C_TransmogOutfitInfo.GetUISituationCategoriesAndOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `categoryData` | `table`&lt;[`TransmogSituationCategory`](#transmogsituationcategory)&gt; |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetUnassignedAtlasForSlot

```lua
atlas = C_TransmogOutfitInfo.GetUnassignedAtlasForSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetUnassignedDisplayAtlasForSlot

```lua
atlas = C_TransmogOutfitInfo.GetUnassignedDisplayAtlasForSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetViewedOutfitSlotInfo

```lua
slotInfo = C_TransmogOutfitInfo.GetViewedOutfitSlotInfo(slot, type, option)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `type` | [`TransmogType`](types-2.md#enumtransmogtype) |  |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |

| Returns | Type | Notes |
|---|---|---|
| `slotInfo` | [`ViewedTransmogOutfitSlotInfo`](#viewedtransmogoutfitslotinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.HasPendingOutfitSituations

```lua
hasPending = C_TransmogOutfitInfo.HasPendingOutfitSituations()
```

| Returns | Type | Notes |
|---|---|---|
| `hasPending` | `bool` |  |

### C_TransmogOutfitInfo.HasPendingOutfitTransmogs

```lua
hasPending = C_TransmogOutfitInfo.HasPendingOutfitTransmogs()
```

| Returns | Type | Notes |
|---|---|---|
| `hasPending` | `bool` |  |

### C_TransmogOutfitInfo.InTransmogEvent

```lua
inTransmogEvent = C_TransmogOutfitInfo.InTransmogEvent()
```

| Returns | Type | Notes |
|---|---|---|
| `inTransmogEvent` | `bool` |  |

### C_TransmogOutfitInfo.IsEquippedGearOutfitDisplayed

```lua
isDisplayed = C_TransmogOutfitInfo.IsEquippedGearOutfitDisplayed()
```

| Returns | Type | Notes |
|---|---|---|
| `isDisplayed` | `bool` |  |

### C_TransmogOutfitInfo.IsEquippedGearOutfitLocked

```lua
isLocked = C_TransmogOutfitInfo.IsEquippedGearOutfitLocked()
```

| Returns | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

### C_TransmogOutfitInfo.IsLockedOutfit

```lua
isLocked = C_TransmogOutfitInfo.IsLockedOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.IsSlotWeaponSlot

```lua
isWeaponSlot = C_TransmogOutfitInfo.IsSlotWeaponSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `isWeaponSlot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.IsTransmogEnabled

```lua
enabled = C_TransmogOutfitInfo.IsTransmogEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_TransmogOutfitInfo.IsUsableDiscountAvailable

```lua
isAvailable = C_TransmogOutfitInfo.IsUsableDiscountAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_TransmogOutfitInfo.IsValidTransmogOutfitName

```lua
isApproved = C_TransmogOutfitInfo.IsValidTransmogOutfitName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.PickupOutfit

```lua
C_TransmogOutfitInfo.PickupOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ResetOutfitSituations

```lua
C_TransmogOutfitInfo.ResetOutfitSituations()
```

### C_TransmogOutfitInfo.RevertPendingTransmog

```lua
C_TransmogOutfitInfo.RevertPendingTransmog(slot, type, option)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `type` | [`TransmogType`](types-2.md#enumtransmogtype) |  |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetOutfitSituationsEnabled

```lua
C_TransmogOutfitInfo.SetOutfitSituationsEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetOutfitToCustomSet

```lua
C_TransmogOutfitInfo.SetOutfitToCustomSet(transmogCustomSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogCustomSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetOutfitToOutfit

```lua
C_TransmogOutfitInfo.SetOutfitToOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetOutfitToSet

```lua
C_TransmogOutfitInfo.SetOutfitToSet(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetPendingTransmog

```lua
C_TransmogOutfitInfo.SetPendingTransmog(slot, type, option, transmogID, displayType)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `type` | [`TransmogType`](types-2.md#enumtransmogtype) |  |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |
| `transmogID` | `number` |  |
| `displayType` | [`TransmogOutfitDisplayType`](types-2.md#enumtransmogoutfitdisplaytype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetPendingTransmogSheatheCategory

```lua
C_TransmogOutfitInfo.SetPendingTransmogSheatheCategory(slot, option, category)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |
| `category` | [`TransmogOutfitSlotOptionSheatheCategory`](types-2.md#enumtransmogoutfitslotoptionsheathecategory) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetSecondarySlotState

```lua
C_TransmogOutfitInfo.SetSecondarySlotState(slot, state)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `state` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetViewedOptionForSlot

```lua
C_TransmogOutfitInfo.SetViewedOptionForSlot(slot, option)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SlotHasSecondary

```lua
hasSecondary = C_TransmogOutfitInfo.SlotHasSecondary(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSecondary` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.TransmogEventActive

```lua
transmogEventActive = C_TransmogOutfitInfo.TransmogEventActive()
```

| Returns | Type | Notes |
|---|---|---|
| `transmogEventActive` | `bool` |  |

### C_TransmogOutfitInfo.UpdatePendingSituation

```lua
C_TransmogOutfitInfo.UpdatePendingSituation(option, value)
```

| Argument | Type | Notes |
|---|---|---|
| `option` | [`TransmogSituationOption`](#transmogsituationoption) |  |
| `value` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

## Types

### TransmogOutfitCollectionInfo

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isWeapon` | `bool` |  |
| `canHaveIllusions` | `bool` |  |

### TransmogOutfitEntryInfo

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |
| `name` | `string` |  |
| `situationCategories` | `table`&lt;`cstring`&gt; |  |
| `icon` | `fileID` |  |
| `isEventOutfit` | `bool` |  |
| `isDisabled` | `bool` |  |
| `playerFacingOutfitIndex` | `number` |  |

### TransmogOutfitLinkedSlotInfo

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `primarySlotInfo` | [`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo) |  |
| `secondarySlotInfo` | [`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo) |  |

### TransmogOutfitOptionInfo

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |
| `name` | `cstring` |  |
| `enabled` | `bool` |  |

### TransmogOutfitOptionSheatheCategoryInfo

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `sheatheCategory` | [`TransmogOutfitSlotOptionSheatheCategory`](types-2.md#enumtransmogoutfitslotoptionsheathecategory) |  |
| `categoryName` | `cstring` |  |

### TransmogOutfitSlotGroup

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `position` | [`TransmogOutfitSlotPosition`](types-2.md#enumtransmogoutfitslotposition) |  |
| `appearanceSlotInfo` | `table`&lt;[`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo)&gt; |  |
| `illusionSlotInfo` | `table`&lt;[`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo)&gt; |  |

### TransmogOutfitSlotInfo

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `type` | [`TransmogType`](types-2.md#enumtransmogtype) |  |
| `collectionType` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) |  |
| `slotName` | `cstring` |  |
| `isSecondary` | `bool` |  |

### TransmogSituationCategory

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `triggerID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `isRadioButton` | `bool` |  |
| `groupData` | `table`&lt;[`TransmogSituationGroup`](#transmogsituationgroup)&gt; |  |

### TransmogSituationGroup

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `secondaryID` | `number` |  |
| `optionData` | `table`&lt;[`TransmogSituationOptionData`](#transmogsituationoptiondata)&gt; |  |

### TransmogSituationOption

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `situationID` | `number` |  |
| `specID` | `number` |  |
| `loadoutID` | `number` |  |
| `equipmentSetID` | `number` |  |

### TransmogSituationOptionData

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `bool` |  |
| `option` | [`TransmogSituationOption`](#transmogsituationoption) |  |

### ViewedTransmogOutfitSlotInfo

Structure · from [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `transmogID` | `number` |  |
| `displayType` | [`TransmogOutfitDisplayType`](types-2.md#enumtransmogoutfitdisplaytype) |  |
| `isTransmogrified` | `bool` |  |
| `hasPending` | `bool` |  |
| `isPendingCollected` | `bool` |  |
| `canTransmogrify` | `bool` |  |
| `warning` | [`TransmogOutfitSlotWarning`](types-2.md#enumtransmogoutfitslotwarning) |  |
| `warningText` | `cstring` |  |
| `error` | [`TransmogOutfitSlotError`](types-2.md#enumtransmogoutfitsloterror) |  |
| `errorText` | `cstring` |  |
| `texture` | `fileID` | nilable |
| `sheatheCategory` | [`TransmogOutfitSlotOptionSheatheCategory`](types-2.md#enumtransmogoutfitslotoptionsheathecategory) |  |
