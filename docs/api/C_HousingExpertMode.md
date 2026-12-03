# C_HousingExpertMode

[API index](README.md)

Namespace · 18 functions on WoW Forever, 18 documented by Blizzard

Blizzard system [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua)

**Functions:** [`CancelActiveEditing`](#c_housingexpertmodecancelactiveediting) · [`CommitDecorMovement`](#c_housingexpertmodecommitdecormovement) · [`CommitHouseExteriorPosition`](#c_housingexpertmodecommithouseexteriorposition) · [`GetHoveredDecorInfo`](#c_housingexpertmodegethovereddecorinfo) · [`GetPrecisionSubmode`](#c_housingexpertmodegetprecisionsubmode) · [`GetPrecisionSubmodeRestriction`](#c_housingexpertmodegetprecisionsubmoderestriction) · [`GetSelectedDecorInfo`](#c_housingexpertmodegetselecteddecorinfo) · [`IsDecorSelected`](#c_housingexpertmodeisdecorselected) · [`IsGridVisible`](#c_housingexpertmodeisgridvisible) · [`IsHouseExteriorHovered`](#c_housingexpertmodeishouseexteriorhovered) · [`IsHouseExteriorSelected`](#c_housingexpertmodeishouseexteriorselected) · [`IsHoveringDecor`](#c_housingexpertmodeishoveringdecor) · [`RemoveSelectedDecor`](#c_housingexpertmoderemoveselecteddecor) · [`ResetPrecisionChanges`](#c_housingexpertmoderesetprecisionchanges) · [`SelectNextRotationAxis`](#c_housingexpertmodeselectnextrotationaxis) · [`SetGridVisible`](#c_housingexpertmodesetgridvisible) · [`SetPrecisionIncrementingActive`](#c_housingexpertmodesetprecisionincrementingactive) · [`SetPrecisionSubmode`](#c_housingexpertmodesetprecisionsubmode)

**Events:** [`HOUSING_DECOR_PRECISION_MANIPULATION_EVENT`](events-1.md#housing_decor_precision_manipulation_event) · [`HOUSING_DECOR_PRECISION_MANIPULATION_STATUS_CHANGED`](events-1.md#housing_decor_precision_manipulation_status_changed) · [`HOUSING_DECOR_PRECISION_SUBMODE_CHANGED`](events-1.md#housing_decor_precision_submode_changed) · [`HOUSING_EXPERT_MODE_HOVERED_TARGET_CHANGED`](events-1.md#housing_expert_mode_hovered_target_changed) · [`HOUSING_EXPERT_MODE_PLACEMENT_FLAGS_UPDATED`](events-1.md#housing_expert_mode_placement_flags_updated) · [`HOUSING_EXPERT_MODE_SELECTED_TARGET_CHANGED`](events-1.md#housing_expert_mode_selected_target_changed)

**Types:** [`Enum.HousingExpertModeTargetType`](#enumhousingexpertmodetargettype) · [`Enum.HousingExpertSubmodeRestriction`](#enumhousingexpertsubmoderestriction) · [`Enum.HousingIncrementType`](#enumhousingincrementtype) · [`Enum.HousingPrecisionSubmode`](#enumhousingprecisionsubmode)

## Functions

### C_HousingExpertMode.CancelActiveEditing

```lua
C_HousingExpertMode.CancelActiveEditing()
```

Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target; Will not reset any already-applied changes

### C_HousingExpertMode.CommitDecorMovement

```lua
C_HousingExpertMode.CommitDecorMovement()
```

Attempt to save the changes made to the currently selected decor instance

### C_HousingExpertMode.CommitHouseExteriorPosition

```lua
C_HousingExpertMode.CommitHouseExteriorPosition()
```

Attempt to save the changes made to the House Exterior's position within the plot

### C_HousingExpertMode.GetHoveredDecorInfo

```lua
info? = C_HousingExpertMode.GetHoveredDecorInfo()
```

Returns info for the placed decor instance currently being hovered, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingExpertMode.GetPrecisionSubmode

```lua
activeSubMode? = C_HousingExpertMode.GetPrecisionSubmode()
```

Returns the currently active Expert submode, if there is one

| Returns | Type | Notes |
|---|---|---|
| `activeSubMode` | [`HousingPrecisionSubmode`](#enumhousingprecisionsubmode) | nilable |

### C_HousingExpertMode.GetPrecisionSubmodeRestriction

```lua
restriction = C_HousingExpertMode.GetPrecisionSubmodeRestriction(subMode)
```

Returns the type of restriction currently active on the submode; Will return HousingExpertSubmodeRestriction:None if submode is not currently restricted

| Argument | Type | Notes |
|---|---|---|
| `subMode` | [`HousingPrecisionSubmode`](#enumhousingprecisionsubmode) |  |

| Returns | Type | Notes |
|---|---|---|
| `restriction` | [`HousingExpertSubmodeRestriction`](#enumhousingexpertsubmoderestriction) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingExpertMode.GetSelectedDecorInfo

```lua
info? = C_HousingExpertMode.GetSelectedDecorInfo()
```

Returns info for the placed decor instance that's currently selected, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingExpertMode.IsDecorSelected

```lua
hasSelectedDecor = C_HousingExpertMode.IsDecorSelected()
```

Returns true if a placed decor instance is currently selected

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedDecor` | `bool` |  |

### C_HousingExpertMode.IsGridVisible

```lua
gridVisible = C_HousingExpertMode.IsGridVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

### C_HousingExpertMode.IsHouseExteriorHovered

```lua
isHouseExteriorHovered = C_HousingExpertMode.IsHouseExteriorHovered()
```

Returns true if the house's exterior is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHouseExteriorHovered` | `bool` |  |

### C_HousingExpertMode.IsHouseExteriorSelected

```lua
isHouseExteriorSelected = C_HousingExpertMode.IsHouseExteriorSelected()
```

Returns true if the house's exterior is currently selected

| Returns | Type | Notes |
|---|---|---|
| `isHouseExteriorSelected` | `bool` |  |

### C_HousingExpertMode.IsHoveringDecor

```lua
isHoveringDecor = C_HousingExpertMode.IsHoveringDecor()
```

Returns true if a placed decor instance is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingExpertMode.RemoveSelectedDecor

```lua
C_HousingExpertMode.RemoveSelectedDecor()
```

Attempt to return the currently selected decor instance back to the house chest

### C_HousingExpertMode.ResetPrecisionChanges

```lua
C_HousingExpertMode.ResetPrecisionChanges(activeSubmodeOnly)
```

Reset the selected target's transform back to default values; This is NOT an undo, meaning it will completely reset the transform value to default, NOT just recently-made changes

| Argument | Type | Notes |
|---|---|---|
| `activeSubmodeOnly` | `bool` | If true, only transform values associated with the currently active submode with be reset (ex: in Scale submode, only target's scale will be reset); If false, all transform values will be reset |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingExpertMode.SelectNextRotationAxis

```lua
C_HousingExpertMode.SelectNextRotationAxis()
```

In the rotation submode, swaps the selected axis to the next available one, in order of X -&gt; Y -&gt; Z (wrapping back around to X again, etc); If no axis is selected, selects the first available one, also in that order

### C_HousingExpertMode.SetGridVisible

```lua
C_HousingExpertMode.SetGridVisible(gridVisible)
```

| Argument | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingExpertMode.SetPrecisionIncrementingActive

```lua
C_HousingExpertMode.SetPrecisionIncrementingActive(incrementType, active)
```

Sets a specific type of incremental change active or inactive; Whilever that type is active and target stays selected, incremental changes of that type will continue to be made every frame

| Argument | Type | Notes |
|---|---|---|
| `incrementType` | [`HousingIncrementType`](#enumhousingincrementtype) |  |
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingExpertMode.SetPrecisionSubmode

```lua
C_HousingExpertMode.SetPrecisionSubmode(subMode)
```

Activate a specific Expert submode

| Argument | Type | Notes |
|---|---|---|
| `subMode` | [`HousingPrecisionSubmode`](#enumhousingprecisionsubmode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.HousingExpertModeTargetType

Enumeration · from [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Decor` | `1` |  |
| `House` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.HousingExpertSubmodeRestriction

Enumeration · from [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `NotInExpertMode` | `1` |  |
| `NoHouseExteriorScale` | `2` |  |
| `NoWMOScale` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.HousingIncrementType

Enumeration · from [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Left` | `1` |  |
| `Right` | `2` |  |
| `Forward` | `4` |  |
| `Back` | `8` |  |
| `Up` | `16` |  |
| `Down` | `32` |  |
| `RotateLeft` | `64` |  |
| `RotateRight` | `128` |  |
| `ScaleUp` | `256` |  |
| `ScaleDown` | `512` |  |

NumValues 10, MinValue 1, MaxValue 512

### Enum.HousingPrecisionSubmode

Enumeration · from [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Translate` | `0` |  |
| `Rotate` | `1` |  |
| `Scale` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2
