# C_BarberShop

[API index](README.md)

Namespace · 29 functions on WoW Forever, 29 documented by Blizzard

Blizzard system [BarberShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BarberShopDocumentation.lua)

**Functions:** [`ApplyCustomizationChoices`](#c_barbershopapplycustomizationchoices) · [`Cancel`](#c_barbershopcancel) · [`ClearPreviewChoices`](#c_barbershopclearpreviewchoices) · [`GetAvailableCustomizations`](#c_barbershopgetavailablecustomizations) · [`GetCurrentCameraZoom`](#c_barbershopgetcurrentcamerazoom) · [`GetCurrentCharacterData`](#c_barbershopgetcurrentcharacterdata) · [`GetCurrentCost`](#c_barbershopgetcurrentcost) · [`GetViewingChrModel`](#c_barbershopgetviewingchrmodel) · [`HasAlteredForm`](#c_barbershophasalteredform) · [`HasAnyChanges`](#c_barbershophasanychanges) · [`HasCustomizationFeature`](#c_barbershophascustomizationfeature) · [`IsViewingAlteredForm`](#c_barbershopisviewingalteredform) · [`MarkCustomizationChoiceAsSeen`](#c_barbershopmarkcustomizationchoiceasseen) · [`MarkCustomizationOptionAsSeen`](#c_barbershopmarkcustomizationoptionasseen) · [`PreviewCustomizationChoice`](#c_barbershoppreviewcustomizationchoice) · [`RandomizeCustomizationChoices`](#c_barbershoprandomizecustomizationchoices) · [`ResetCameraRotation`](#c_barbershopresetcamerarotation) · [`ResetCustomizationChoices`](#c_barbershopresetcustomizationchoices) · [`RotateCamera`](#c_barbershoprotatecamera) · [`SaveSeenChoices`](#c_barbershopsaveseenchoices) · [`SetCameraDistanceOffset`](#c_barbershopsetcameradistanceoffset) · [`SetCameraZoomLevel`](#c_barbershopsetcamerazoomlevel) · [`SetCustomizationChoice`](#c_barbershopsetcustomizationchoice) · [`SetModelDressState`](#c_barbershopsetmodeldressstate) · [`SetSelectedSex`](#c_barbershopsetselectedsex) · [`SetViewingAlteredForm`](#c_barbershopsetviewingalteredform) · [`SetViewingChrModel`](#c_barbershopsetviewingchrmodel) · [`SetViewingShapeshiftForm`](#c_barbershopsetviewingshapeshiftform) · [`ZoomCamera`](#c_barbershopzoomcamera)

**Events:** [`BARBER_SHOP_APPEARANCE_APPLIED`](events-1.md#barber_shop_appearance_applied) · [`BARBER_SHOP_CAMERA_VALUES_UPDATED`](events-1.md#barber_shop_camera_values_updated) · [`BARBER_SHOP_CLOSE`](events-1.md#barber_shop_close) · [`BARBER_SHOP_COST_UPDATE`](events-1.md#barber_shop_cost_update) · [`BARBER_SHOP_FORCE_CUSTOMIZATIONS_UPDATE`](events-1.md#barber_shop_force_customizations_update) · [`BARBER_SHOP_OPEN`](events-1.md#barber_shop_open) · [`BARBER_SHOP_RESULT`](events-1.md#barber_shop_result)

## Functions

### C_BarberShop.ApplyCustomizationChoices

```lua
success = C_BarberShop.ApplyCustomizationChoices()
```

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### C_BarberShop.Cancel

```lua
C_BarberShop.Cancel()
```

### C_BarberShop.ClearPreviewChoices

```lua
C_BarberShop.ClearPreviewChoices(clearSavedChoices)
```

| Argument | Type | Notes |
|---|---|---|
| `clearSavedChoices` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.GetAvailableCustomizations

```lua
categories = C_BarberShop.GetAvailableCustomizations()
```

| Returns | Type | Notes |
|---|---|---|
| `categories` | `table`&lt;[`CharCustomizationCategory`](types.md#charcustomizationcategory)&gt; |  |

Flags: `MayReturnNothing`

### C_BarberShop.GetCurrentCameraZoom

```lua
zoomLevel = C_BarberShop.GetCurrentCameraZoom()
```

| Returns | Type | Notes |
|---|---|---|
| `zoomLevel` | `number` |  |

### C_BarberShop.GetCurrentCharacterData

```lua
characterData = C_BarberShop.GetCurrentCharacterData()
```

| Returns | Type | Notes |
|---|---|---|
| `characterData` | [`PlayerInfoCharacterData`](types-2.md#playerinfocharacterdata) |  |

Flags: `MayReturnNothing`

### C_BarberShop.GetCurrentCost

```lua
cost = C_BarberShop.GetCurrentCost()
```

| Returns | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_BarberShop.GetViewingChrModel

```lua
chrModelID? = C_BarberShop.GetViewingChrModel()
```

| Returns | Type | Notes |
|---|---|---|
| `chrModelID` | `number` | nilable |

### C_BarberShop.HasAlteredForm

```lua
hasAlteredForm = C_BarberShop.HasAlteredForm()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAlteredForm` | `bool` |  |

### C_BarberShop.HasAnyChanges

```lua
hasChanges = C_BarberShop.HasAnyChanges()
```

| Returns | Type | Notes |
|---|---|---|
| `hasChanges` | `bool` |  |

### C_BarberShop.HasCustomizationFeature

```lua
hasCustomizationFeature = C_BarberShop.HasCustomizationFeature(featureMask)
```

| Argument | Type | Notes |
|---|---|---|
| `featureMask` | [`ChrModelFeatureFlags`](types.md#enumchrmodelfeatureflags) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasCustomizationFeature` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.IsViewingAlteredForm

```lua
isViewingAlteredForm = C_BarberShop.IsViewingAlteredForm()
```

| Returns | Type | Notes |
|---|---|---|
| `isViewingAlteredForm` | `bool` |  |

### C_BarberShop.MarkCustomizationChoiceAsSeen

```lua
C_BarberShop.MarkCustomizationChoiceAsSeen(choiceID)
```

| Argument | Type | Notes |
|---|---|---|
| `choiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.MarkCustomizationOptionAsSeen

```lua
C_BarberShop.MarkCustomizationOptionAsSeen(optionID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.PreviewCustomizationChoice

```lua
C_BarberShop.PreviewCustomizationChoice(optionID, choiceID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |
| `choiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.RandomizeCustomizationChoices

```lua
C_BarberShop.RandomizeCustomizationChoices()
```

### C_BarberShop.ResetCameraRotation

```lua
C_BarberShop.ResetCameraRotation()
```

### C_BarberShop.ResetCustomizationChoices

```lua
C_BarberShop.ResetCustomizationChoices()
```

### C_BarberShop.RotateCamera

```lua
C_BarberShop.RotateCamera(diffDegrees)
```

| Argument | Type | Notes |
|---|---|---|
| `diffDegrees` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SaveSeenChoices

```lua
C_BarberShop.SaveSeenChoices()
```

### C_BarberShop.SetCameraDistanceOffset

```lua
C_BarberShop.SetCameraDistanceOffset(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetCameraZoomLevel

```lua
C_BarberShop.SetCameraZoomLevel(zoomLevel, keepCustomZoom?)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomLevel` | `number` |  |
| `keepCustomZoom` | `bool` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetCustomizationChoice

```lua
C_BarberShop.SetCustomizationChoice(optionID, choiceID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |
| `choiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetModelDressState

```lua
C_BarberShop.SetModelDressState(dressedState)
```

| Argument | Type | Notes |
|---|---|---|
| `dressedState` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetSelectedSex

```lua
C_BarberShop.SetSelectedSex(sex)
```

| Argument | Type | Notes |
|---|---|---|
| `sex` | [`UnitSex`](types-2.md#enumunitsex) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetViewingAlteredForm

```lua
C_BarberShop.SetViewingAlteredForm(isViewingAlteredForm)
```

| Argument | Type | Notes |
|---|---|---|
| `isViewingAlteredForm` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetViewingChrModel

```lua
C_BarberShop.SetViewingChrModel(chrModelID?, spellShapeshiftFormID?)
```

| Argument | Type | Notes |
|---|---|---|
| `chrModelID` | `number` | optional |
| `spellShapeshiftFormID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.SetViewingShapeshiftForm

```lua
C_BarberShop.SetViewingShapeshiftForm(shapeshiftFormID?)
```

| Argument | Type | Notes |
|---|---|---|
| `shapeshiftFormID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BarberShop.ZoomCamera

```lua
C_BarberShop.ZoomCamera(zoomAmount)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomAmount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
