# C_TransmogSets

[API index](README.md)

Namespace · 42 functions on WoW Forever, 42 documented by Blizzard

Blizzard system [TransmogrifySets](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogSetsDocumentation.lua)

**Functions:** [`ClearLatestSource`](#c_transmogsetsclearlatestsource) · [`ClearNewSource`](#c_transmogsetsclearnewsource) · [`ClearSetNewSourcesForSlot`](#c_transmogsetsclearsetnewsourcesforslot) · [`GetAllSets`](#c_transmogsetsgetallsets) · [`GetAllSourceIDs`](#c_transmogsetsgetallsourceids) · [`GetAvailableSets`](#c_transmogsetsgetavailablesets) · [`GetBaseSetID`](#c_transmogsetsgetbasesetid) · [`GetBaseSets`](#c_transmogsetsgetbasesets) · [`GetBaseSetsFilter`](#c_transmogsetsgetbasesetsfilter) · [`GetCameraIDs`](#c_transmogsetsgetcameraids) · [`GetFilteredBaseSetsCounts`](#c_transmogsetsgetfilteredbasesetscounts) · [`GetFullBaseSetsCounts`](#c_transmogsetsgetfullbasesetscounts) · [`GetIsFavorite`](#c_transmogsetsgetisfavorite) · [`GetLatestSource`](#c_transmogsetsgetlatestsource) · [`GetSetInfo`](#c_transmogsetsgetsetinfo) · [`GetSetNewSources`](#c_transmogsetsgetsetnewsources) · [`GetSetPrimaryAppearances`](#c_transmogsetsgetsetprimaryappearances) · [`GetSetsContainingSourceID`](#c_transmogsetsgetsetscontainingsourceid) · [`GetSetsFilter`](#c_transmogsetsgetsetsfilter) · [`GetSourceIDsForSlot`](#c_transmogsetsgetsourceidsforslot) · [`GetSourcesForSlot`](#c_transmogsetsgetsourcesforslot) · [`GetTransmogSetsClassFilter`](#c_transmogsetsgettransmogsetsclassfilter) · [`GetUsableSets`](#c_transmogsetsgetusablesets) · [`GetValidBaseSetsCountsForCharacter`](#c_transmogsetsgetvalidbasesetscountsforcharacter) · [`GetValidClassForSet`](#c_transmogsetsgetvalidclassforset) · [`GetVariantSets`](#c_transmogsetsgetvariantsets) · [`HasAnyValidSets`](#c_transmogsetshasanyvalidsets) · [`HasAvailableSets`](#c_transmogsetshasavailablesets) · [`HasUsableSets`](#c_transmogsetshasusablesets) · [`IsBaseSetCollected`](#c_transmogsetsisbasesetcollected) · [`IsNewSource`](#c_transmogsetsisnewsource) · [`IsSetVisible`](#c_transmogsetsissetvisible) · [`IsUsingDefaultBaseSetsFilters`](#c_transmogsetsisusingdefaultbasesetsfilters) · [`IsUsingDefaultSetsFilters`](#c_transmogsetsisusingdefaultsetsfilters) · [`SetBaseSetsFilter`](#c_transmogsetssetbasesetsfilter) · [`SetDefaultBaseSetsFilters`](#c_transmogsetssetdefaultbasesetsfilters) · [`SetDefaultSetsFilters`](#c_transmogsetssetdefaultsetsfilters) · [`SetHasNewSources`](#c_transmogsetssethasnewsources) · [`SetHasNewSourcesForSlot`](#c_transmogsetssethasnewsourcesforslot) · [`SetIsFavorite`](#c_transmogsetssetisfavorite) · [`SetSetsFilter`](#c_transmogsetssetsetsfilter) · [`SetTransmogSetsClassFilter`](#c_transmogsetssettransmogsetsclassfilter)

**Types:** [`TransmogSetInfo`](#transmogsetinfo) · [`TransmogSetPrimaryAppearanceInfo`](#transmogsetprimaryappearanceinfo)

## Functions

### C_TransmogSets.ClearLatestSource

```lua
C_TransmogSets.ClearLatestSource()
```

### C_TransmogSets.ClearNewSource

```lua
C_TransmogSets.ClearNewSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.ClearSetNewSourcesForSlot

```lua
C_TransmogSets.ClearSetNewSourcesForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetAllSets

```lua
sets = C_TransmogSets.GetAllSets()
```

| Returns | Type | Notes |
|---|---|---|
| `sets` | `table`&lt;[`TransmogSetInfo`](#transmogsetinfo)&gt; |  |

### C_TransmogSets.GetAllSourceIDs

```lua
sources = C_TransmogSets.GetAllSourceIDs(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sources` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetAvailableSets

```lua
sets = C_TransmogSets.GetAvailableSets()
```

| Returns | Type | Notes |
|---|---|---|
| `sets` | `table`&lt;[`TransmogSetInfo`](#transmogsetinfo)&gt; |  |

### C_TransmogSets.GetBaseSetID

```lua
baseTransmogSetID = C_TransmogSets.GetBaseSetID(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `baseTransmogSetID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetBaseSets

```lua
sets = C_TransmogSets.GetBaseSets()
```

| Returns | Type | Notes |
|---|---|---|
| `sets` | `table`&lt;[`TransmogSetInfo`](#transmogsetinfo)&gt; |  |

### C_TransmogSets.GetBaseSetsFilter

```lua
isChecked = C_TransmogSets.GetBaseSetsFilter(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetCameraIDs

```lua
detailsCameraID?, vendorCameraID? = C_TransmogSets.GetCameraIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `detailsCameraID` | `number` | nilable |
| `vendorCameraID` | `number` | nilable |

### C_TransmogSets.GetFilteredBaseSetsCounts

```lua
numCollected, numTotal = C_TransmogSets.GetFilteredBaseSetsCounts()
```

| Returns | Type | Notes |
|---|---|---|
| `numCollected` | `number` |  |
| `numTotal` | `number` |  |

### C_TransmogSets.GetFullBaseSetsCounts

```lua
numCollected, numTotal = C_TransmogSets.GetFullBaseSetsCounts()
```

| Returns | Type | Notes |
|---|---|---|
| `numCollected` | `number` |  |
| `numTotal` | `number` |  |

### C_TransmogSets.GetIsFavorite

```lua
isFavorite, isGroupFavorite = C_TransmogSets.GetIsFavorite(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |
| `isGroupFavorite` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetLatestSource

```lua
sourceID = C_TransmogSets.GetLatestSource()
```

| Returns | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

### C_TransmogSets.GetSetInfo

```lua
set = C_TransmogSets.GetSetInfo(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `set` | [`TransmogSetInfo`](#transmogsetinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSetNewSources

```lua
sourceIDs = C_TransmogSets.GetSetNewSources(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sourceIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSetPrimaryAppearances

```lua
apppearances = C_TransmogSets.GetSetPrimaryAppearances(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `apppearances` | `table`&lt;[`TransmogSetPrimaryAppearanceInfo`](#transmogsetprimaryappearanceinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSetsContainingSourceID

```lua
setIDs = C_TransmogSets.GetSetsContainingSourceID(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `setIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSetsFilter

```lua
isChecked = C_TransmogSets.GetSetsFilter(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSourceIDsForSlot

```lua
sources = C_TransmogSets.GetSourceIDsForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `sources` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSourcesForSlot

```lua
sources = C_TransmogSets.GetSourcesForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `sources` | `table`&lt;[`AppearanceSourceInfo`](types.md#appearancesourceinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetTransmogSetsClassFilter

```lua
classID = C_TransmogSets.GetTransmogSetsClassFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

### C_TransmogSets.GetUsableSets

```lua
sets = C_TransmogSets.GetUsableSets()
```

| Returns | Type | Notes |
|---|---|---|
| `sets` | `table`&lt;[`TransmogSetInfo`](#transmogsetinfo)&gt; |  |

### C_TransmogSets.GetValidBaseSetsCountsForCharacter

```lua
numCollected, numTotal = C_TransmogSets.GetValidBaseSetsCountsForCharacter()
```

| Returns | Type | Notes |
|---|---|---|
| `numCollected` | `number` |  |
| `numTotal` | `number` |  |

### C_TransmogSets.GetValidClassForSet

```lua
classID? = C_TransmogSets.GetValidClassForSet(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `classID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetVariantSets

```lua
sets = C_TransmogSets.GetVariantSets(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sets` | `table`&lt;[`TransmogSetInfo`](#transmogsetinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.HasAnyValidSets

```lua
hasAnyValidSets = C_TransmogSets.HasAnyValidSets()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAnyValidSets` | `bool` |  |

### C_TransmogSets.HasAvailableSets

```lua
hasAvailableSets = C_TransmogSets.HasAvailableSets()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAvailableSets` | `bool` |  |

### C_TransmogSets.HasUsableSets

```lua
hasUsableSets = C_TransmogSets.HasUsableSets()
```

| Returns | Type | Notes |
|---|---|---|
| `hasUsableSets` | `bool` |  |

### C_TransmogSets.IsBaseSetCollected

```lua
isCollected = C_TransmogSets.IsBaseSetCollected(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCollected` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.IsNewSource

```lua
isNew = C_TransmogSets.IsNewSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isNew` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.IsSetVisible

```lua
isVisible = C_TransmogSets.IsSetVisible(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.IsUsingDefaultBaseSetsFilters

```lua
isUsingDefaultBaseSetsFilters = C_TransmogSets.IsUsingDefaultBaseSetsFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingDefaultBaseSetsFilters` | `bool` |  |

### C_TransmogSets.IsUsingDefaultSetsFilters

```lua
isUsingDefaultSetsFilters = C_TransmogSets.IsUsingDefaultSetsFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingDefaultSetsFilters` | `bool` |  |

### C_TransmogSets.SetBaseSetsFilter

```lua
C_TransmogSets.SetBaseSetsFilter(index, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetDefaultBaseSetsFilters

```lua
C_TransmogSets.SetDefaultBaseSetsFilters()
```

### C_TransmogSets.SetDefaultSetsFilters

```lua
C_TransmogSets.SetDefaultSetsFilters()
```

### C_TransmogSets.SetHasNewSources

```lua
hasNewSources = C_TransmogSets.SetHasNewSources(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasNewSources` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetHasNewSourcesForSlot

```lua
hasNewSources = C_TransmogSets.SetHasNewSourcesForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasNewSources` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetIsFavorite

```lua
C_TransmogSets.SetIsFavorite(transmogSetID, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetSetsFilter

```lua
C_TransmogSets.SetSetsFilter(index, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetTransmogSetsClassFilter

```lua
C_TransmogSets.SetTransmogSetsClassFilter(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### TransmogSetInfo

Structure · from [TransmogrifySets](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogSetsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `setID` | `number` |  |
| `name` | `string` |  |
| `baseSetID` | `number` | nilable |
| `description` | `cstring` | nilable |
| `label` | `cstring` | nilable |
| `expansionID` | `number` |  |
| `patchID` | `number` |  |
| `uiOrder` | `number` |  |
| `classMask` | `number` |  |
| `hiddenUntilCollected` | `bool` |  |
| `requiredFaction` | `cstring` | nilable |
| `collected` | `bool` |  |
| `favorite` | `bool` |  |
| `limitedTimeSet` | `bool` |  |
| `validForCharacter` | `bool` |  |
| `grantAsPrecedingVariant` | `bool` |  |

### TransmogSetPrimaryAppearanceInfo

Structure · from [TransmogrifySets](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogSetsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |
| `collected` | `bool` |  |
