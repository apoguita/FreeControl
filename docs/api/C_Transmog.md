# C_Transmog

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua)

**Functions:** [`CanHaveSecondaryAppearanceForSlotID`](#c_transmogcanhavesecondaryappearanceforslotid) · [`ExtractTransmogIDList`](#c_transmogextracttransmogidlist) · [`GetAllSetAppearancesByID`](#c_transmoggetallsetappearancesbyid) · [`GetItemIDForSource`](#c_transmoggetitemidforsource) · [`GetSlotForInventoryType`](#c_transmoggetslotforinventorytype) · [`GetSlotVisualInfo`](#c_transmoggetslotvisualinfo) · [`IsAtTransmogNPC`](#c_transmogisattransmognpc)

**Events:** [`TRANSMOGRIFY_CLOSE`](events-2.md#transmogrify_close) · [`TRANSMOGRIFY_ITEM_UPDATE`](events-2.md#transmogrify_item_update) · [`TRANSMOGRIFY_OPEN`](events-2.md#transmogrify_open) · [`TRANSMOGRIFY_SUCCESS`](events-2.md#transmogrify_success) · [`TRANSMOGRIFY_UPDATE`](events-2.md#transmogrify_update) · [`TRANSMOG_COLLECTION_CAMERA_UPDATE`](events-2.md#transmog_collection_camera_update) · [`TRANSMOG_COLLECTION_ITEM_FAVORITE_UPDATE`](events-2.md#transmog_collection_item_favorite_update) · [`TRANSMOG_COLLECTION_ITEM_UPDATE`](events-2.md#transmog_collection_item_update) · [`TRANSMOG_COLLECTION_SOURCE_ADDED`](events-2.md#transmog_collection_source_added) · [`TRANSMOG_COLLECTION_SOURCE_REMOVED`](events-2.md#transmog_collection_source_removed) · [`TRANSMOG_COLLECTION_UPDATED`](events-2.md#transmog_collection_updated) · [`TRANSMOG_COSMETIC_COLLECTION_SOURCE_ADDED`](events-2.md#transmog_cosmetic_collection_source_added) · [`TRANSMOG_SEARCH_UPDATED`](events-2.md#transmog_search_updated) · [`TRANSMOG_SETS_UPDATE_FAVORITE`](events-2.md#transmog_sets_update_favorite) · [`TRANSMOG_SOURCE_COLLECTABILITY_UPDATE`](events-2.md#transmog_source_collectability_update)

**Types:** [`Enum.TransmogPendingType`](#enumtransmogpendingtype) · [`TransmogApplyWarningInfo`](#transmogapplywarninginfo) · [`TransmogSetItemInfo`](#transmogsetiteminfo) · [`TransmogSlotInfo`](#transmogslotinfo) · [`TransmogSlotVisualInfo`](#transmogslotvisualinfo)

## Functions

### C_Transmog.CanHaveSecondaryAppearanceForSlotID

```lua
canHaveSecondaryAppearance = C_Transmog.CanHaveSecondaryAppearanceForSlotID(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `canHaveSecondaryAppearance` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Transmog.ExtractTransmogIDList

```lua
transmogIDList = C_Transmog.ExtractTransmogIDList(input)
```

| Argument | Type | Notes |
|---|---|---|
| `input` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `transmogIDList` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Transmog.GetAllSetAppearancesByID

```lua
setItems? = C_Transmog.GetAllSetAppearancesByID(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `setItems` | `table`&lt;[`TransmogSetItemInfo`](#transmogsetiteminfo)&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Transmog.GetItemIDForSource

```lua
itemID? = C_Transmog.GetItemIDForSource(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Transmog.GetSlotForInventoryType

```lua
slot = C_Transmog.GetSlotForInventoryType(inventoryType)
```

| Argument | Type | Notes |
|---|---|---|
| `inventoryType` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Transmog.GetSlotVisualInfo

```lua
slotVisualInfo = C_Transmog.GetSlotVisualInfo(transmogLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogLocation` | `TransmogLocation` (`TransmogLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `slotVisualInfo` | [`TransmogSlotVisualInfo`](#transmogslotvisualinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Transmog.IsAtTransmogNPC

```lua
isAtNPC = C_Transmog.IsAtTransmogNPC()
```

| Returns | Type | Notes |
|---|---|---|
| `isAtNPC` | `bool` |  |

## Types

### Enum.TransmogPendingType

Enumeration · from [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Apply` | `0` |  |
| `Revert` | `1` |  |
| `ToggleOn` | `2` |  |
| `ToggleOff` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### TransmogApplyWarningInfo

Structure · from [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |
| `text` | `string` |  |

### TransmogSetItemInfo

Structure · from [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `invSlot` | `number` |  |
| `invType` | `string` |  |

### TransmogSlotInfo

Structure · from [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isTransmogrified` | `bool` |  |
| `hasPending` | `bool` |  |
| `isPendingCollected` | `bool` |  |
| `canTransmogrify` | `bool` |  |
| `cannotTransmogrifyReason` | `number` |  |
| `hasUndo` | `bool` |  |
| `isHideVisual` | `bool` |  |
| `texture` | `fileID` | nilable |

### TransmogSlotVisualInfo

Structure · from [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `baseSourceID` | `number` |  |
| `baseVisualID` | `number` |  |
| `appliedSourceID` | `number` |  |
| `appliedVisualID` | `number` |  |
| `pendingSourceID` | `number` |  |
| `pendingVisualID` | `number` |  |
| `hasUndo` | `bool` |  |
| `isHideVisual` | `bool` |  |
| `itemSubclass` | `number` |  |
