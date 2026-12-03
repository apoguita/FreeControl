# C_HousingBasicMode

[API index](README.md)

Namespace · 22 functions on WoW Forever, 22 documented by Blizzard

Blizzard system [HousingBasicModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBasicModeUIDocumentation.lua)

**Functions:** [`CancelActiveEditing`](#c_housingbasicmodecancelactiveediting) · [`CommitDecorMovement`](#c_housingbasicmodecommitdecormovement) · [`CommitHouseExteriorPosition`](#c_housingbasicmodecommithouseexteriorposition) · [`FinishPlacingNewDecor`](#c_housingbasicmodefinishplacingnewdecor) · [`GetHoveredDecorInfo`](#c_housingbasicmodegethovereddecorinfo) · [`GetSelectedDecorInfo`](#c_housingbasicmodegetselecteddecorinfo) · [`IsDecorSelected`](#c_housingbasicmodeisdecorselected) · [`IsFreePlaceEnabled`](#c_housingbasicmodeisfreeplaceenabled) · [`IsGridSnapEnabled`](#c_housingbasicmodeisgridsnapenabled) · [`IsGridVisible`](#c_housingbasicmodeisgridvisible) · [`IsHouseExteriorHovered`](#c_housingbasicmodeishouseexteriorhovered) · [`IsHouseExteriorSelected`](#c_housingbasicmodeishouseexteriorselected) · [`IsHoveringDecor`](#c_housingbasicmodeishoveringdecor) · [`IsPlacingNewDecor`](#c_housingbasicmodeisplacingnewdecor) · [`RemoveSelectedDecor`](#c_housingbasicmoderemoveselecteddecor) · [`RotateDecor`](#c_housingbasicmoderotatedecor) · [`RotateHouseExterior`](#c_housingbasicmoderotatehouseexterior) · [`SetFreePlaceEnabled`](#c_housingbasicmodesetfreeplaceenabled) · [`SetGridSnapEnabled`](#c_housingbasicmodesetgridsnapenabled) · [`SetGridVisible`](#c_housingbasicmodesetgridvisible) · [`StartPlacingNewDecor`](#c_housingbasicmodestartplacingnewdecor) · [`StartPlacingPreviewDecor`](#c_housingbasicmodestartplacingpreviewdecor)

**Events:** [`HOUSING_BASIC_MODE_HOVERED_TARGET_CHANGED`](events-1.md#housing_basic_mode_hovered_target_changed) · [`HOUSING_BASIC_MODE_PLACEMENT_FLAGS_UPDATED`](events-1.md#housing_basic_mode_placement_flags_updated) · [`HOUSING_BASIC_MODE_SELECTED_TARGET_CHANGED`](events-1.md#housing_basic_mode_selected_target_changed) · [`HOUSING_DECOR_FREE_PLACE_STATUS_CHANGED`](events-1.md#housing_decor_free_place_status_changed) · [`HOUSING_DECOR_GRID_SNAP_OCCURRED`](events-1.md#housing_decor_grid_snap_occurred) · [`HOUSING_DECOR_GRID_SNAP_STATUS_CHANGED`](events-1.md#housing_decor_grid_snap_status_changed)

**Types:** [`Enum.HousingBasicModeTargetType`](#enumhousingbasicmodetargettype)

## Functions

### C_HousingBasicMode.CancelActiveEditing

```lua
C_HousingBasicMode.CancelActiveEditing()
```

Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target; Un-placed decor will be returned to the house chest

### C_HousingBasicMode.CommitDecorMovement

```lua
C_HousingBasicMode.CommitDecorMovement()
```

Attempt to save the changes made to the currently selected decor instance

### C_HousingBasicMode.CommitHouseExteriorPosition

```lua
C_HousingBasicMode.CommitHouseExteriorPosition()
```

Attempt to save the changes made to the House Exterior's position within the plot

### C_HousingBasicMode.FinishPlacingNewDecor

```lua
C_HousingBasicMode.FinishPlacingNewDecor()
```

### C_HousingBasicMode.GetHoveredDecorInfo

```lua
info? = C_HousingBasicMode.GetHoveredDecorInfo()
```

Returns info for the placed decor instance currently being hovered, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingBasicMode.GetSelectedDecorInfo

```lua
info? = C_HousingBasicMode.GetSelectedDecorInfo()
```

Returns info for the decor instance that's currently selected, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingBasicMode.IsDecorSelected

```lua
hasSelectedDecor = C_HousingBasicMode.IsDecorSelected()
```

Returns true if a decor instance is currently selected and being dragged

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedDecor` | `bool` |  |

### C_HousingBasicMode.IsFreePlaceEnabled

```lua
freePlaceEnabled = C_HousingBasicMode.IsFreePlaceEnabled()
```

When free place is enabled, collision checks while dragging decor/the house exterior are ignored

| Returns | Type | Notes |
|---|---|---|
| `freePlaceEnabled` | `bool` |  |

### C_HousingBasicMode.IsGridSnapEnabled

```lua
isGridSnapEnabled = C_HousingBasicMode.IsGridSnapEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isGridSnapEnabled` | `bool` |  |

### C_HousingBasicMode.IsGridVisible

```lua
gridVisible = C_HousingBasicMode.IsGridVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

### C_HousingBasicMode.IsHouseExteriorHovered

```lua
isHouseExteriorHovered = C_HousingBasicMode.IsHouseExteriorHovered()
```

Returns true if the house's exterior is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHouseExteriorHovered` | `bool` |  |

### C_HousingBasicMode.IsHouseExteriorSelected

```lua
isHouseExteriorSelected = C_HousingBasicMode.IsHouseExteriorSelected()
```

Returns true if the house's exterior is currently selected and being moved

| Returns | Type | Notes |
|---|---|---|
| `isHouseExteriorSelected` | `bool` |  |

### C_HousingBasicMode.IsHoveringDecor

```lua
isHoveringDecor = C_HousingBasicMode.IsHoveringDecor()
```

Returns true if a placed decor instance is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingBasicMode.IsPlacingNewDecor

```lua
hasPendingDecor = C_HousingBasicMode.IsPlacingNewDecor()
```

| Returns | Type | Notes |
|---|---|---|
| `hasPendingDecor` | `bool` |  |

### C_HousingBasicMode.RemoveSelectedDecor

```lua
C_HousingBasicMode.RemoveSelectedDecor()
```

Attempt to return the currently selected decor instance back to the house chest

### C_HousingBasicMode.RotateDecor

```lua
C_HousingBasicMode.RotateDecor(rotDegrees)
```

Rotates the currently selected decor along a single axis; For wall decor, rotates such that the object stays flat against its current wall; For all other decor, rotates around the Z (vertical) axis

| Argument | Type | Notes |
|---|---|---|
| `rotDegrees` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.RotateHouseExterior

```lua
C_HousingBasicMode.RotateHouseExterior(rotDegrees)
```

Rotates the House Exterior around the Z (vertical) axis

| Argument | Type | Notes |
|---|---|---|
| `rotDegrees` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.SetFreePlaceEnabled

```lua
C_HousingBasicMode.SetFreePlaceEnabled(freePlaceEnabled)
```

Set whether free place is enabled; When free place is enabled, collision checks while dragging decor/the house exterior are ignored

| Argument | Type | Notes |
|---|---|---|
| `freePlaceEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.SetGridSnapEnabled

```lua
C_HousingBasicMode.SetGridSnapEnabled(isGridSnapEnabled)
```

| Argument | Type | Notes |
|---|---|---|
| `isGridSnapEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.SetGridVisible

```lua
C_HousingBasicMode.SetGridVisible(gridVisible)
```

| Argument | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.StartPlacingNewDecor

```lua
C_HousingBasicMode.StartPlacingNewDecor(catalogEntryVariantID)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogEntryVariantID` | [`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.StartPlacingPreviewDecor

```lua
C_HousingBasicMode.StartPlacingPreviewDecor(decorRecordID, bundleCatalogShopProductID?)
```

| Argument | Type | Notes |
|---|---|---|
| `decorRecordID` | `number` |  |
| `bundleCatalogShopProductID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.HousingBasicModeTargetType

Enumeration · from [HousingBasicModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBasicModeUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Decor` | `1` |  |
| `House` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2
