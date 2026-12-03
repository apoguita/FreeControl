# C_HousingDecor

[API index](README.md)

Namespace · 38 functions on WoW Forever, 35 documented by Blizzard

Blizzard system [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua)

**Functions:** [`AnyDecorPlacedInRoom`](#c_housingdecoranydecorplacedinroom) · [`CancelActiveEditing`](#c_housingdecorcancelactiveediting) · [`CommitDecorMovement`](#c_housingdecorcommitdecormovement) · [`EnterPreviewState`](#c_housingdecorenterpreviewstate) · [`ExitPreviewState`](#c_housingdecorexitpreviewstate) · [`GetAllMaxPlacementBudgets`](#c_housingdecorgetallmaxplacementbudgets) · [`GetAllPlacedDecor`](#c_housingdecorgetallplaceddecor) · [`GetAllSpentPlacementBudgets`](#c_housingdecorgetallspentplacementbudgets) · [`GetDecorAssignedPetName`](#c_housingdecorgetdecorassignedpetname) · [`GetDecorCanAttachPet`](#c_housingdecorgetdecorcanattachpet) · [`GetDecorDebugInfoForGUID`](#c_housingdecorgetdecordebuginfoforguid) · [`GetDecorHyperlink`](#c_housingdecorgetdecorhyperlink) · [`GetDecorIcon`](#c_housingdecorgetdecoricon) · [`GetDecorInstanceInfoForGUID`](#c_housingdecorgetdecorinstanceinfoforguid) · [`GetDecorName`](#c_housingdecorgetdecorname) · [`GetHoveredDecorDebugInfo`](#c_housingdecorgethovereddecordebuginfo) · [`GetHoveredDecorInfo`](#c_housingdecorgethovereddecorinfo) · [`GetMaxPetPlacementBudget`](#c_housingdecorgetmaxpetplacementbudget) · [`GetMaxPlacementBudget`](#c_housingdecorgetmaxplacementbudget) · [`GetNumDecorPlaced`](#c_housingdecorgetnumdecorplaced) · [`GetNumPreviewDecor`](#c_housingdecorgetnumpreviewdecor) · [`GetSelectedDecorDebugInfo`](#c_housingdecorgetselecteddecordebuginfo) · [`GetSelectedDecorInfo`](#c_housingdecorgetselecteddecorinfo) · [`GetSpentPetPlacementBudget`](#c_housingdecorgetspentpetplacementbudget) · [`GetSpentPlacementBudget`](#c_housingdecorgetspentplacementbudget) · [`HasMaxPlacementBudget`](#c_housingdecorhasmaxplacementbudget) · [`IsDecorSelected`](#c_housingdecorisdecorselected) · [`IsGridVisible`](#c_housingdecorisgridvisible) · [`IsHouseExteriorDoorHovered`](#c_housingdecorishouseexteriordoorhovered) · [`IsHouseExteriorHovered`](#c_housingdecorishouseexteriorhovered) · [`IsHoveringDecor`](#c_housingdecorishoveringdecor) · [`IsModeDisabledForPreviewState`](#c_housingdecorismodedisabledforpreviewstate) · [`IsPreviewState`](#c_housingdecorispreviewstate) · [`RemovePlacedDecorEntry`](#c_housingdecorremoveplaceddecorentry) · [`RemoveSelectedDecor`](#c_housingdecorremoveselecteddecor) · [`SetGridVisible`](#c_housingdecorsetgridvisible) · [`SetPlacedDecorEntryHovered`](#c_housingdecorsetplaceddecorentryhovered) · [`SetPlacedDecorEntrySelected`](#c_housingdecorsetplaceddecorentryselected)

**Events:** [`HOUSE_DECOR_ADDED_TO_CHEST`](events-1.md#house_decor_added_to_chest) · [`HOUSE_EXTERIOR_POSITION_FAILURE`](events-1.md#house_exterior_position_failure) · [`HOUSE_EXTERIOR_POSITION_SUCCESS`](events-1.md#house_exterior_position_success) · [`HOUSING_DECOR_GRID_VISIBILITY_STATUS_CHANGED`](events-1.md#housing_decor_grid_visibility_status_changed) · [`HOUSING_DECOR_PLACE_FAILURE`](events-1.md#housing_decor_place_failure) · [`HOUSING_DECOR_PLACE_SUCCESS`](events-1.md#housing_decor_place_success) · [`HOUSING_DECOR_PREVIEW_STATE_CHANGED`](events-1.md#housing_decor_preview_state_changed) · [`HOUSING_DECOR_REMOVED`](events-1.md#housing_decor_removed) · [`HOUSING_DECOR_SELECT_RESPONSE`](events-1.md#housing_decor_select_response) · [`HOUSING_NEW_DECOR_PLACE_COMPLETE`](events-1.md#housing_new_decor_place_complete) · [`HOUSING_NUM_DECOR_PLACED_CHANGED`](events-2.md#housing_num_decor_placed_changed)

**Types:** [`Enum.LightRadiusIndicatorType`](#enumlightradiusindicatortype) · [`HousingDecorInstanceListEntry`](#housingdecorinstancelistentry)

## Functions

### C_HousingDecor.AnyDecorPlacedInRoom

```lua
isPlaced = C_HousingDecor.AnyDecorPlacedInRoom(roomGUID)
```

Returns true if any decor objects are placed in a given room

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPlaced` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.CancelActiveEditing

```lua
C_HousingDecor.CancelActiveEditing()
```

Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target

### C_HousingDecor.CommitDecorMovement

```lua
C_HousingDecor.CommitDecorMovement()
```

Attempt to save the changes made to the currently selected decor instance

### C_HousingDecor.EnterPreviewState

```lua
C_HousingDecor.EnterPreviewState()
```

### C_HousingDecor.ExitPreviewState

```lua
C_HousingDecor.ExitPreviewState()
```

### C_HousingDecor.GetAllMaxPlacementBudgets

```lua
interiorMaxBudgets?, exteriorMaxBudgets? = C_HousingDecor.GetAllMaxPlacementBudgets()
```

Returns the interior and exterior max decor placement budgets for the current owned house interior or plot; Can be increased via house level

| Returns | Type | Notes |
|---|---|---|
| `interiorMaxBudgets` | `table`&lt;[`HousingBudgetType`](types.md#enumhousingbudgettype), `number`&gt; | nilable; Map of budget type to max budget amount; Will be nil if not in an owned House or Plot |
| `exteriorMaxBudgets` | `table`&lt;[`HousingBudgetType`](types.md#enumhousingbudgettype), `number`&gt; | nilable; Map of budget type to max budget amount; Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetAllPlacedDecor

```lua
placedDecor = C_HousingDecor.GetAllPlacedDecor()
```

Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked &amp; opened up in the future

| Returns | Type | Notes |
|---|---|---|
| `placedDecor` | `table`&lt;[`HousingDecorInstanceListEntry`](#housingdecorinstancelistentry)&gt; |  |

Flags: `HasRestrictions`

### C_HousingDecor.GetAllSpentPlacementBudgets

```lua
interiorSpentBudgets?, exteriorSpentBudgets? = C_HousingDecor.GetAllSpentPlacementBudgets()
```

Returns how much of the interior and exterior placement budgets for the current owned house interior or plot's decor budget have been spent

| Returns | Type | Notes |
|---|---|---|
| `interiorSpentBudgets` | `table`&lt;[`HousingBudgetType`](types.md#enumhousingbudgettype), `number`&gt; | nilable; Map of budget type to spent budget amount; Will be nil if not in an owned House or Plot |
| `exteriorSpentBudgets` | `table`&lt;[`HousingBudgetType`](types.md#enumhousingbudgettype), `number`&gt; | nilable; Map of budget type to spent budget amount; Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetDecorAssignedPetName

```lua
name? = C_HousingDecor.GetDecorAssignedPetName(decorGUID)
```

Returns pet name for the placed decor instance associated with the passed Decor GUID, if there is one

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorCanAttachPet

```lua
canAttachPet = C_HousingDecor.GetDecorCanAttachPet(decorID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canAttachPet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorDebugInfoForGUID

```lua
C_HousingDecor.GetDecorDebugInfoForGUID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_HousingDecor.GetDecorHyperlink

```lua
hyperLink = C_HousingDecor.GetDecorHyperlink(decorID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hyperLink` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorIcon

```lua
icon = C_HousingDecor.GetDecorIcon(decorID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `icon` | `fileID` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorInstanceInfoForGUID

```lua
info? = C_HousingDecor.GetDecorInstanceInfoForGUID(decorGUID)
```

Returns info for the placed decor instance associated with the passed Decor GUID, if there is one

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorName

```lua
name = C_HousingDecor.GetDecorName(decorID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetHoveredDecorDebugInfo

```lua
C_HousingDecor.GetHoveredDecorDebugInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_HousingDecor.GetHoveredDecorInfo

```lua
info? = C_HousingDecor.GetHoveredDecorInfo()
```

Returns info for the placed decor instance currently being hovered, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingDecor.GetMaxPetPlacementBudget

```lua
maxBudget? = C_HousingDecor.GetMaxPetPlacementBudget()
```

Returns the max pet decor placement budget for the current owned house interior or plot

| Returns | Type | Notes |
|---|---|---|
| `maxBudget` | `number` | nilable; Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetMaxPlacementBudget

```lua
maxBudget? = C_HousingDecor.GetMaxPlacementBudget()
```

Returns the max decor placement budget for the current owned house interior or plot; Can be increased via house level

| Returns | Type | Notes |
|---|---|---|
| `maxBudget` | `number` | nilable; Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetNumDecorPlaced

```lua
numPlaced = C_HousingDecor.GetNumDecorPlaced()
```

Returns the number of individual decor objects placed in the current house or plot; This is NOT the value used in placement budget calculations, see GetSpentPlacementBudget for that

| Returns | Type | Notes |
|---|---|---|
| `numPlaced` | `number` |  |

### C_HousingDecor.GetNumPreviewDecor

```lua
numDecor = C_HousingDecor.GetNumPreviewDecor()
```

| Returns | Type | Notes |
|---|---|---|
| `numDecor` | `number` |  |

### C_HousingDecor.GetSelectedDecorDebugInfo

```lua
C_HousingDecor.GetSelectedDecorDebugInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_HousingDecor.GetSelectedDecorInfo

```lua
info? = C_HousingDecor.GetSelectedDecorInfo()
```

Returns info for the placed decor instance that's currently selected, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingDecor.GetSpentPetPlacementBudget

```lua
totalCost? = C_HousingDecor.GetSpentPetPlacementBudget()
```

Returns how much of the current owned house interior or plot's pet decor placement budget has been spent

| Returns | Type | Notes |
|---|---|---|
| `totalCost` | `number` | nilable; Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetSpentPlacementBudget

```lua
totalCost? = C_HousingDecor.GetSpentPlacementBudget()
```

Returns how much of the current owned house interior or plot's decor placement budget has been spent; Different kinds of decor take up different budget amounts, so this value isn't an individual decor count, see GetNumDecorPlaced for that

| Returns | Type | Notes |
|---|---|---|
| `totalCost` | `number` | nilable; Will be nil if not in an owned House or Plot |

### C_HousingDecor.HasMaxPlacementBudget

```lua
hasMaxBudget = C_HousingDecor.HasMaxPlacementBudget()
```

Returns whether there's a max decor placement budget available and active for the current player, in the current house interior or plot

| Returns | Type | Notes |
|---|---|---|
| `hasMaxBudget` | `bool` |  |

### C_HousingDecor.IsDecorSelected

```lua
hasSelectedDecor = C_HousingDecor.IsDecorSelected()
```

Returns true if a placed decor instance is currently selected

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedDecor` | `bool` |  |

### C_HousingDecor.IsGridVisible

```lua
gridVisible = C_HousingDecor.IsGridVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

### C_HousingDecor.IsHouseExteriorDoorHovered

```lua
isHouseExteriorDoorHovered = C_HousingDecor.IsHouseExteriorDoorHovered()
```

Returns true if the entry door of the house's exterior is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHouseExteriorDoorHovered` | `bool` |  |

### C_HousingDecor.IsHouseExteriorHovered

```lua
isHouseExteriorHovered = C_HousingDecor.IsHouseExteriorHovered()
```

Returns true if the house's exterior is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHouseExteriorHovered` | `bool` |  |

### C_HousingDecor.IsHoveringDecor

```lua
isHoveringDecor = C_HousingDecor.IsHoveringDecor()
```

Returns true if a placed decor instance is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingDecor.IsModeDisabledForPreviewState

```lua
isModeDisabled = C_HousingDecor.IsModeDisabledForPreviewState(mode)
```

| Argument | Type | Notes |
|---|---|---|
| `mode` | [`HouseEditorMode`](types.md#enumhouseeditormode) |  |

| Returns | Type | Notes |
|---|---|---|
| `isModeDisabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.IsPreviewState

```lua
isPreviewState = C_HousingDecor.IsPreviewState()
```

| Returns | Type | Notes |
|---|---|---|
| `isPreviewState` | `bool` |  |

### C_HousingDecor.RemovePlacedDecorEntry

```lua
C_HousingDecor.RemovePlacedDecorEntry(decorGUID)
```

Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked &amp; opened up in the future

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.RemoveSelectedDecor

```lua
C_HousingDecor.RemoveSelectedDecor()
```

Attempt to return the currently selected decor instance back to the house chest

### C_HousingDecor.SetGridVisible

```lua
C_HousingDecor.SetGridVisible(gridVisible)
```

| Argument | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.SetPlacedDecorEntryHovered

```lua
C_HousingDecor.SetPlacedDecorEntryHovered(decorGUID, hovered)
```

Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked &amp; opened up in the future

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `hovered` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.SetPlacedDecorEntrySelected

```lua
C_HousingDecor.SetPlacedDecorEntrySelected(decorGUID, selected)
```

Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked &amp; opened up in the future

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `selected` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.LightRadiusIndicatorType

Enumeration · from [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Always` | `0` |  |
| `Overlap` | `1` |  |
| `Never` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### HousingDecorInstanceListEntry

Structure · from [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua)

Smaller structs with the minimum fields from HousingDecorInstanceInfo needed to identify/display a slim list of placed decor

| Field | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `name` | `cstring` |  |
