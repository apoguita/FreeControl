# Widget and object methods (Blizzard docs, unverified on Forever) (part 1 of 2)

[API index](README.md) · Parts: **1** · [2](widgets-2.md)

Methods of widgets (frames, textures, ...) and other script objects, from Blizzard's docs. **Not checked against Forever:** wowless's Forever function list covers global and namespaced functions only, so treat this page as a guide and test a method in game before relying on it. The 'Not in Blizzard's docs' note does not apply here.

## AbbreviateConfigAPI

Source: [AbbreviateConfigAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AbbreviateConfigAPIDocumentation.lua) · ObjectType `Userdata`

### AbbreviateConfigAPI:GetAbbreviateNumberData

```lua
data = AbbreviateConfigAPI:GetAbbreviateNumberData()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `table`&lt;[`NumberAbbreviationBreakpoint`](types-2.md#numberabbreviationbreakpoint)&gt; |  |

### AbbreviateConfigAPI:SetAbbreviateNumberData

```lua
AbbreviateConfigAPI:SetAbbreviateNumberData(data)
```

| Argument | Type | Notes |
|---|---|---|
| `data` | `table`&lt;[`NumberAbbreviationBreakpoint`](types-2.md#numberabbreviationbreakpoint)&gt; |  |

Flags: `RequiresRestrictedAbbreviationBreakpoints` `SecretArguments=NotAllowed`

## AbbreviatedNumberFormatterAPI

Source: [AbbreviatedNumberFormatterAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AbbreviatedNumberFormatterAPIDocumentation.lua) · ObjectType `Userdata`

### AbbreviatedNumberFormatterAPI:AddBreakpoint

```lua
AbbreviatedNumberFormatterAPI:AddBreakpoint(breakpoint)
```

Adds a new breakpoint to the formatter.

| Argument | Type | Notes |
|---|---|---|
| `breakpoint` | [`NumberAbbreviationBreakpoint`](types-2.md#numberabbreviationbreakpoint) |  |

Flags: `RequiresValidAbbreviationBreakpoints` `SecretArguments=AllowedWhenUntainted`

### AbbreviatedNumberFormatterAPI:ClearBreakpoints

```lua
AbbreviatedNumberFormatterAPI:ClearBreakpoints()
```

Removes all configured breakpoints from the formatter.

### AbbreviatedNumberFormatterAPI:Copy

```lua
copy = AbbreviatedNumberFormatterAPI:Copy()
```

Returns a new copy of this formatter.

| Returns | Type | Notes |
|---|---|---|
| `copy` | `AbbreviatedNumberFormatter` |  |

Flags: `ReturnsNeverSecret`

### AbbreviatedNumberFormatterAPI:GetBreakpoints

```lua
breakpoints = AbbreviatedNumberFormatterAPI:GetBreakpoints()
```

Returns a list of all configured breakpoints on this formatter.

| Returns | Type | Notes |
|---|---|---|
| `breakpoints` | `table`&lt;[`NumberAbbreviationBreakpoint`](types-2.md#numberabbreviationbreakpoint)&gt; |  |

### AbbreviatedNumberFormatterAPI:ResetBreakpoints

```lua
AbbreviatedNumberFormatterAPI:ResetBreakpoints()
```

Removes all configured breakpoints from the formatter and replaces them with appropriate defaults for the client locale.

### AbbreviatedNumberFormatterAPI:SetBreakpoints

```lua
AbbreviatedNumberFormatterAPI:SetBreakpoints(breakpoints)
```

Replaces all breakpoints on the formatter.

| Argument | Type | Notes |
|---|---|---|
| `breakpoints` | `table`&lt;[`NumberAbbreviationBreakpoint`](types-2.md#numberabbreviationbreakpoint)&gt; |  |

Flags: `RequiresValidAbbreviationBreakpoints` `SecretArguments=AllowedWhenUntainted`

## DurationTextBindingObjectAPI

Source: [DurationTextBindingObjectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DurationTextBindingObjectAPIDocumentation.lua) · ObjectType `Userdata`

### DurationTextBindingObjectAPI:Assign

```lua
DurationTextBindingObjectAPI:Assign(other)
```

Copies another duration text binding and assigns it to this one.

| Argument | Type | Notes |
|---|---|---|
| `other` | `DurationTextBinding` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:CanFormatText

```lua
canFormatText = DurationTextBindingObjectAPI:CanFormatText()
```

Returns true if this binding has enough configuration to produce formatted text.

| Returns | Type | Notes |
|---|---|---|
| `canFormatText` | `bool` |  |

### DurationTextBindingObjectAPI:CanUpdateFontString

```lua
canUpdateText = DurationTextBindingObjectAPI:CanUpdateFontString()
```

Returns true if this binding has enough configuration to update its font string with formatted text.

| Returns | Type | Notes |
|---|---|---|
| `canUpdateText` | `bool` |  |

### DurationTextBindingObjectAPI:ClearTextColorCurve

```lua
DurationTextBindingObjectAPI:ClearTextColorCurve()
```

Clears the text color curve used by this binding.

### DurationTextBindingObjectAPI:Copy

```lua
copy = DurationTextBindingObjectAPI:Copy()
```

Returns a copy of this duration text binding.

| Returns | Type | Notes |
|---|---|---|
| `copy` | `DurationTextBinding` |  |

Flags: `ReturnsNeverSecret`

### DurationTextBindingObjectAPI:Disable

```lua
DurationTextBindingObjectAPI:Disable()
```

Disables automatic updates for this duration text binding.

### DurationTextBindingObjectAPI:Enable

```lua
DurationTextBindingObjectAPI:Enable()
```

Enables automatic updates for this duration text binding.

### DurationTextBindingObjectAPI:GetDuration

```lua
duration? = DurationTextBindingObjectAPI:GetDuration()
```

Returns the duration object used by this duration text binding.

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` | nilable |

### DurationTextBindingObjectAPI:GetExpiredText

```lua
text? = DurationTextBindingObjectAPI:GetExpiredText()
```

Returns the text shown when the duration has fully expired.

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` | nilable |

### DurationTextBindingObjectAPI:GetFontString

```lua
fontString? = DurationTextBindingObjectAPI:GetFontString()
```

Returns the font string updated by this duration text binding.

| Returns | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` | nilable |

### DurationTextBindingObjectAPI:GetFormattedText

```lua
text = DurationTextBindingObjectAPI:GetFormattedText()
```

Returns the text that would currently be assigned to the configured font string.

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` | `ConditionalSecret` |

### DurationTextBindingObjectAPI:GetFormattedTextColor

```lua
color = DurationTextBindingObjectAPI:GetFormattedTextColor()
```

Returns the text color that would currently be assigned to the configured font string.

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) | `ConditionalSecret` |

Flags: `MayReturnNothing`

### DurationTextBindingObjectAPI:GetTextColorCurve

```lua
curve, property = DurationTextBindingObjectAPI:GetTextColorCurve()
```

Returns the text color curve used by this binding.

| Returns | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |
| `property` | [`DurationTextBindingProperty`](types.md#enumdurationtextbindingproperty) |  |

Flags: `MayReturnNothing`

### DurationTextBindingObjectAPI:GetTimeModifier

```lua
modifier = DurationTextBindingObjectAPI:GetTimeModifier()
```

Returns the time modifier used when sampling duration values for this binding.

| Returns | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) |  |

### DurationTextBindingObjectAPI:GetUpdateInterval

```lua
updateInterval = DurationTextBindingObjectAPI:GetUpdateInterval()
```

Returns the minimum number of seconds between automatic text updates. A value of zero updates every game tick.

| Returns | Type | Notes |
|---|---|---|
| `updateInterval` | `number` |  |

### DurationTextBindingObjectAPI:GetZeroDurationText

```lua
text? = DurationTextBindingObjectAPI:GetZeroDurationText()
```

Returns the text shown when the duration is not configured, or represents a zero-duration time span.

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` | nilable |

### DurationTextBindingObjectAPI:HasSecretValues

```lua
hasSecretValues = DurationTextBindingObjectAPI:HasSecretValues()
```

Returns true if the duration text binding has been configured with any secret values.

| Returns | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `ReturnsNeverSecret`

### DurationTextBindingObjectAPI:IsEnabled

```lua
enabled = DurationTextBindingObjectAPI:IsEnabled()
```

Returns true if this duration text binding updates its font string automatically.

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### DurationTextBindingObjectAPI:SetDuration

```lua
DurationTextBindingObjectAPI:SetDuration(duration)
```

Configures the duration object used by this duration text binding.

| Argument | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetEnabled

```lua
DurationTextBindingObjectAPI:SetEnabled(enabled)
```

Configures whether this duration text binding updates its font string automatically.

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetExpiredText

```lua
DurationTextBindingObjectAPI:SetExpiredText(text?)
```

Configures the text shown when the duration has fully expired.

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetFontString

```lua
DurationTextBindingObjectAPI:SetFontString(fontString)
```

Configures the font string updated by this duration text binding.

| Argument | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetFormatter

```lua
DurationTextBindingObjectAPI:SetFormatter(formatter)
```

Configures the text format used by this duration text binding to display the remaining duration using the supplied formatter.

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetTextColorCurve

```lua
DurationTextBindingObjectAPI:SetTextColorCurve(curve, property)
```

Configures this duration text binding to adjust fontstring text color by evaluating a duration property through a curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |
| `property` | [`DurationTextBindingProperty`](types.md#enumdurationtextbindingproperty) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetTextFormat

```lua
DurationTextBindingObjectAPI:SetTextFormat(formatString, components)
```

Configures the text format used by this duration text binding. The format string may contain '{}' placeholders, each of which is substituted by the corresponding component in the supplied array.

| Argument | Type | Notes |
|---|---|---|
| `formatString` | `stringView` |  |
| `components` | `table`&lt;[`DurationTextBindingFormatComponent`](types.md#durationtextbindingformatcomponent)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetTimeModifier

```lua
DurationTextBindingObjectAPI:SetTimeModifier(modifier)
```

Configures the time modifier used when sampling duration values for this binding.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetToDefaults

```lua
DurationTextBindingObjectAPI:SetToDefaults()
```

Resets this duration text binding to its default state, clearing the configured font string, duration, format, formatter, and fallback text.

### DurationTextBindingObjectAPI:SetUpdateInterval

```lua
DurationTextBindingObjectAPI:SetUpdateInterval(updateInterval)
```

Configures the minimum number of seconds between automatic text updates. A value of zero updates every game tick.

| Argument | Type | Notes |
|---|---|---|
| `updateInterval` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:SetZeroDurationText

```lua
DurationTextBindingObjectAPI:SetZeroDurationText(text?)
```

Configures the text shown when the duration is not configured, or represents a zero-duration time span.

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### DurationTextBindingObjectAPI:UpdateFontString

```lua
DurationTextBindingObjectAPI:UpdateFontString()
```

Immediately updates the configured font string from the current duration state.

## FrameAPIArchaeologyDigSiteFrame

Source: [FrameAPIArchaeologyDigSiteFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIArchaeologyDigsiteDocumentation.lua)

## FrameAPIBlob

Source: [FrameAPIBlob](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIBlobDocumentation.lua)

### FrameAPIBlob:DrawAll

```lua
FrameAPIBlob:DrawAll()
```

### FrameAPIBlob:DrawBlob

```lua
FrameAPIBlob:DrawBlob(questID, draw)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `draw` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:DrawNone

```lua
FrameAPIBlob:DrawNone()
```

### FrameAPIBlob:EnableMerging

```lua
FrameAPIBlob:EnableMerging(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:EnableSmoothing

```lua
FrameAPIBlob:EnableSmoothing(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:GetMapID

```lua
uiMapID = FrameAPIBlob:GetMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

### FrameAPIBlob:SetBorderAlpha

```lua
FrameAPIBlob:SetBorderAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:SetBorderScalar

```lua
FrameAPIBlob:SetBorderScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:SetBorderTexture

```lua
FrameAPIBlob:SetBorderTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:SetFillAlpha

```lua
FrameAPIBlob:SetFillAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:SetFillTexture

```lua
FrameAPIBlob:SetFillTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:SetMapID

```lua
FrameAPIBlob:SetMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:SetMergeThreshold

```lua
FrameAPIBlob:SetMergeThreshold(threshold)
```

| Argument | Type | Notes |
|---|---|---|
| `threshold` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIBlob:SetNumSplinePoints

```lua
FrameAPIBlob:SetNumSplinePoints(numSplinePoints)
```

| Argument | Type | Notes |
|---|---|---|
| `numSplinePoints` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPICharacterModelBase

Source: [FrameAPICharacterModelBase](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPICharacterModelBaseDocumentation.lua)

### FrameAPICharacterModelBase:ApplySpellVisualKit

```lua
FrameAPICharacterModelBase:ApplySpellVisualKit(spellVisualKitID, oneShot)
```

| Argument | Type | Notes |
|---|---|---|
| `spellVisualKitID` | `number` |  |
| `oneShot` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:CanSetUnit

```lua
FrameAPICharacterModelBase:CanSetUnit(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:FreezeAnimation

```lua
FrameAPICharacterModelBase:FreezeAnimation(anim, variation, frame)
```

| Argument | Type | Notes |
|---|---|---|
| `anim` | `AnimationDataEnum` |  |
| `variation` | `number` |  |
| `frame` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:GetDisplayInfo

```lua
displayID = FrameAPICharacterModelBase:GetDisplayInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `displayID` | `number` |  |

### FrameAPICharacterModelBase:GetDoBlend

```lua
doBlend = FrameAPICharacterModelBase:GetDoBlend()
```

| Returns | Type | Notes |
|---|---|---|
| `doBlend` | `bool` |  |

### FrameAPICharacterModelBase:GetKeepModelOnHide

```lua
keepModelOnHide = FrameAPICharacterModelBase:GetKeepModelOnHide()
```

| Returns | Type | Notes |
|---|---|---|
| `keepModelOnHide` | `bool` |  |

### FrameAPICharacterModelBase:HasAnimation

```lua
hasAnimation = FrameAPICharacterModelBase:HasAnimation(anim)
```

| Argument | Type | Notes |
|---|---|---|
| `anim` | `AnimationDataEnum` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasAnimation` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:PlayAnimKit

```lua
FrameAPICharacterModelBase:PlayAnimKit(animKit, loop)
```

| Argument | Type | Notes |
|---|---|---|
| `animKit` | `number` |  |
| `loop` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:RefreshCamera

```lua
FrameAPICharacterModelBase:RefreshCamera()
```

### FrameAPICharacterModelBase:RefreshUnit

```lua
FrameAPICharacterModelBase:RefreshUnit()
```

### FrameAPICharacterModelBase:SetAnimation

```lua
FrameAPICharacterModelBase:SetAnimation(anim, variation?)
```

| Argument | Type | Notes |
|---|---|---|
| `anim` | `AnimationDataEnum` |  |
| `variation` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetBarberShopAlternateForm

```lua
FrameAPICharacterModelBase:SetBarberShopAlternateForm()
```

### FrameAPICharacterModelBase:SetCamDistanceScale

```lua
FrameAPICharacterModelBase:SetCamDistanceScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetCreature

```lua
FrameAPICharacterModelBase:SetCreature(creatureID, displayID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |
| `displayID` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetDisplayInfo

```lua
FrameAPICharacterModelBase:SetDisplayInfo(displayID, mountDisplayID?)
```

| Argument | Type | Notes |
|---|---|---|
| `displayID` | `number` |  |
| `mountDisplayID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetDoBlend

```lua
FrameAPICharacterModelBase:SetDoBlend(doBlend)
```

| Argument | Type | Notes |
|---|---|---|
| `doBlend` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetItem

```lua
FrameAPICharacterModelBase:SetItem(itemID, appearanceModID?, itemVisualID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `appearanceModID` | `number` | optional |
| `itemVisualID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetItemAppearance

```lua
FrameAPICharacterModelBase:SetItemAppearance(itemAppearanceID, itemVisualID?, itemSubclass?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `itemVisualID` | `number` | optional |
| `itemSubclass` | [`ItemWeaponSubclass`](types.md#enumitemweaponsubclass) | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetKeepModelOnHide

```lua
FrameAPICharacterModelBase:SetKeepModelOnHide(keepModelOnHide)
```

| Argument | Type | Notes |
|---|---|---|
| `keepModelOnHide` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetPortraitZoom

```lua
FrameAPICharacterModelBase:SetPortraitZoom(zoom)
```

| Argument | Type | Notes |
|---|---|---|
| `zoom` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetRotation

```lua
FrameAPICharacterModelBase:SetRotation(radians, animate)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |
| `animate` | `bool` | default `true` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:SetUnit

```lua
success = FrameAPICharacterModelBase:SetUnit(unit, blend, useNativeForm?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `blend` | `bool` | default `true` |
| `useNativeForm` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresDeclassifiedUnitIdentity` `SecretArguments=AllowedWhenUntainted`

### FrameAPICharacterModelBase:StopAnimKit

```lua
FrameAPICharacterModelBase:StopAnimKit()
```

### FrameAPICharacterModelBase:ZeroCachedCenterXY

```lua
FrameAPICharacterModelBase:ZeroCachedCenterXY()
```

## FrameAPICinematicModel

Source: [FrameAPICinematicModel](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPICinematicModelDocumentation.lua)

### FrameAPICinematicModel:EquipItem

```lua
FrameAPICinematicModel:EquipItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:InitializeCamera

```lua
FrameAPICinematicModel:InitializeCamera(scaleFactor)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleFactor` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:InitializePanCamera

```lua
FrameAPICinematicModel:InitializePanCamera(scaleFactor)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleFactor` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:RefreshCamera

```lua
FrameAPICinematicModel:RefreshCamera()
```

### FrameAPICinematicModel:SetAnimOffset

```lua
FrameAPICinematicModel:SetAnimOffset(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetCameraPosition

```lua
FrameAPICinematicModel:SetCameraPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetCameraTarget

```lua
FrameAPICinematicModel:SetCameraTarget(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetCreatureData

```lua
FrameAPICinematicModel:SetCreatureData(creatureID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetFacingLeft

```lua
FrameAPICinematicModel:SetFacingLeft(isFacingLeft)
```

| Argument | Type | Notes |
|---|---|---|
| `isFacingLeft` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetFadeTimes

```lua
FrameAPICinematicModel:SetFadeTimes(fadeInSeconds, fadeOutSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `fadeInSeconds` | `number` |  |
| `fadeOutSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetHeightFactor

```lua
FrameAPICinematicModel:SetHeightFactor(factor)
```

| Argument | Type | Notes |
|---|---|---|
| `factor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetJumpInfo

```lua
FrameAPICinematicModel:SetJumpInfo(jumpLength, jumpHeight)
```

| Argument | Type | Notes |
|---|---|---|
| `jumpLength` | `number` |  |
| `jumpHeight` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetPanDistance

```lua
FrameAPICinematicModel:SetPanDistance(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetSpellVisualKit

```lua
FrameAPICinematicModel:SetSpellVisualKit(visualKitID)
```

| Argument | Type | Notes |
|---|---|---|
| `visualKitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:SetTargetDistance

```lua
FrameAPICinematicModel:SetTargetDistance(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:StartPan

```lua
FrameAPICinematicModel:StartPan(panType, durationSeconds, doFade, visKitID, startPositionScale, speedMultiplier)
```

| Argument | Type | Notes |
|---|---|---|
| `panType` | `luaIndex` |  |
| `durationSeconds` | `number` |  |
| `doFade` | `bool` | default `false` |
| `visKitID` | `number` | default `0` |
| `startPositionScale` | `number` | default `0` |
| `speedMultiplier` | `number` | default `1` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICinematicModel:StopPan

```lua
FrameAPICinematicModel:StopPan()
```

### FrameAPICinematicModel:UnequipItems

```lua
FrameAPICinematicModel:UnequipItems()
```

## FrameAPICooldown

Source: [FrameAPICooldown](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPICooldownDocumentation.lua)

### FrameAPICooldown:Clear

```lua
FrameAPICooldown:Clear()
```

Flags: `IsProtectedFunction`

### FrameAPICooldown:GetCooldownDisplayDuration

```lua
duration = FrameAPICooldown:GetCooldownDisplayDuration()
```

The returned duration unit is milliseconds, unaffected by modRate.

| Returns | Type | Notes |
|---|---|---|
| `duration` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Cooldown]`

### FrameAPICooldown:GetCooldownDuration

```lua
duration = FrameAPICooldown:GetCooldownDuration()
```

The returned duration unit is milliseconds and is multiplied by the modRate.

| Returns | Type | Notes |
|---|---|---|
| `duration` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Cooldown]`

### FrameAPICooldown:GetCooldownTimes

```lua
start, duration = FrameAPICooldown:GetCooldownTimes()
```

| Returns | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `duration` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Cooldown]`

### FrameAPICooldown:GetCountdownAbbrevThreshold

```lua
seconds = FrameAPICooldown:GetCountdownAbbrevThreshold()
```

Returns the threshold below which cooldown numbers are displayed as an abbreviated form without a unit suffix (eg. '1:31').

| Returns | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

### FrameAPICooldown:GetCountdownFontString

```lua
countdownString = FrameAPICooldown:GetCountdownFontString()
```

| Returns | Type | Notes |
|---|---|---|
| `countdownString` | `SimpleFontString` |  |

### FrameAPICooldown:GetCountdownFormatter

```lua
formatter? = FrameAPICooldown:GetCountdownFormatter()
```

| Returns | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` | nilable |

### FrameAPICooldown:GetCountdownMillisecondsThreshold

```lua
seconds = FrameAPICooldown:GetCountdownMillisecondsThreshold()
```

Returns the threshold below which cooldown numbers are displayed as a decimal value with one place for milliseconds (eg. '8.7').

| Returns | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

### FrameAPICooldown:GetDrawBling

```lua
drawBling = FrameAPICooldown:GetDrawBling()
```

| Returns | Type | Notes |
|---|---|---|
| `drawBling` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.CooldownStyle]`

### FrameAPICooldown:GetDrawEdge

```lua
drawEdge = FrameAPICooldown:GetDrawEdge()
```

| Returns | Type | Notes |
|---|---|---|
| `drawEdge` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.CooldownStyle]`

### FrameAPICooldown:GetDrawSwipe

```lua
drawSwipe = FrameAPICooldown:GetDrawSwipe()
```

| Returns | Type | Notes |
|---|---|---|
| `drawSwipe` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.CooldownStyle]`

### FrameAPICooldown:GetEdgeScale

```lua
edgeScale = FrameAPICooldown:GetEdgeScale()
```

| Returns | Type | Notes |
|---|---|---|
| `edgeScale` | `number` |  |

### FrameAPICooldown:GetHideCountdownNumbers

```lua
hideNumbers = FrameAPICooldown:GetHideCountdownNumbers()
```

| Returns | Type | Notes |
|---|---|---|
| `hideNumbers` | `bool` |  |

### FrameAPICooldown:GetMinimumCountdownDuration

```lua
milliseconds = FrameAPICooldown:GetMinimumCountdownDuration()
```

| Returns | Type | Notes |
|---|---|---|
| `milliseconds` | `Milliseconds` |  |

### FrameAPICooldown:GetReverse

```lua
reverse = FrameAPICooldown:GetReverse()
```

| Returns | Type | Notes |
|---|---|---|
| `reverse` | `bool` |  |

### FrameAPICooldown:GetRotation

```lua
rotationRadians = FrameAPICooldown:GetRotation()
```

| Returns | Type | Notes |
|---|---|---|
| `rotationRadians` | `number` |  |

### FrameAPICooldown:GetUseAuraDisplayTime

```lua
useAuraDisplayTime = FrameAPICooldown:GetUseAuraDisplayTime()
```

| Returns | Type | Notes |
|---|---|---|
| `useAuraDisplayTime` | `bool` |  |

### FrameAPICooldown:IsPaused

```lua
isPaused = FrameAPICooldown:IsPaused()
```

| Returns | Type | Notes |
|---|---|---|
| `isPaused` | `bool` |  |

### FrameAPICooldown:Pause

```lua
FrameAPICooldown:Pause()
```

### FrameAPICooldown:Resume

```lua
FrameAPICooldown:Resume()
```

### FrameAPICooldown:SetBlingTexture

```lua
FrameAPICooldown:SetBlingTexture(texture, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `FileAsset` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCooldown

```lua
FrameAPICooldown:SetCooldown(start, duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `Seconds` |  |
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1` |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.Cooldown]` `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCooldownDuration

```lua
FrameAPICooldown:SetCooldownDuration(duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1` |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.Cooldown]` `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCooldownFromDurationObject

```lua
FrameAPICooldown:SetCooldownFromDurationObject(duration, clearIfZero)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |
| `clearIfZero` | `bool` | default `true` |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCooldownFromExpirationTime

```lua
FrameAPICooldown:SetCooldownFromExpirationTime(expirationTime, duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `expirationTime` | `Seconds` |  |
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1` |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.Cooldown]` `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCooldownUNIX

```lua
FrameAPICooldown:SetCooldownUNIX(start, duration, modRate)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `duration` | `number` |  |
| `modRate` | `number` | default `1` |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.Cooldown]` `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCountdownAbbrevThreshold

```lua
FrameAPICooldown:SetCountdownAbbrevThreshold(seconds)
```

Sets the threshold below which cooldown numbers are displayed as an abbreviated form without a unit suffix (eg. '1:31').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` | Number of seconds below which numbers will be abbreviated. If above one hour or below one minute, no abbreviation will be performed. |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCountdownFont

```lua
FrameAPICooldown:SetCountdownFont(fontName)
```

| Argument | Type | Notes |
|---|---|---|
| `fontName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCountdownFormatter

```lua
FrameAPICooldown:SetCountdownFormatter(formatter?)
```

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetCountdownMillisecondsThreshold

```lua
FrameAPICooldown:SetCountdownMillisecondsThreshold(seconds)
```

Sets the threshold below which cooldown numbers are displayed as a decimal value with one place for milliseconds (eg. '8.7').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` | Number of seconds below which numbers are displayed with milliseconds. |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetDrawBling

```lua
FrameAPICooldown:SetDrawBling(drawBling)
```

| Argument | Type | Notes |
|---|---|---|
| `drawBling` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.CooldownStyle]` `SecretArguments=AllowedWhenTainted`

### FrameAPICooldown:SetDrawEdge

```lua
FrameAPICooldown:SetDrawEdge(drawEdge)
```

| Argument | Type | Notes |
|---|---|---|
| `drawEdge` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.CooldownStyle]` `SecretArguments=AllowedWhenTainted`

### FrameAPICooldown:SetDrawSwipe

```lua
FrameAPICooldown:SetDrawSwipe(drawSwipe)
```

| Argument | Type | Notes |
|---|---|---|
| `drawSwipe` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.CooldownStyle]` `SecretArguments=AllowedWhenTainted`

### FrameAPICooldown:SetEdgeColor

```lua
FrameAPICooldown:SetEdgeColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.CooldownStyle]` `SecretArguments=AllowedWhenTainted`

### FrameAPICooldown:SetEdgeScale

```lua
FrameAPICooldown:SetEdgeScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetEdgeTexture

```lua
FrameAPICooldown:SetEdgeTexture(texture, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `FileAsset` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetHideCountdownNumbers

```lua
FrameAPICooldown:SetHideCountdownNumbers(hideNumbers)
```

| Argument | Type | Notes |
|---|---|---|
| `hideNumbers` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetMinimumCountdownDuration

```lua
FrameAPICooldown:SetMinimumCountdownDuration(milliseconds)
```

Controls the minimum duration above which countdown text will be shown. This is applied based upon the total duration of the cooldown, not the remaining duration as it ticks down.

| Argument | Type | Notes |
|---|---|---|
| `milliseconds` | `Milliseconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetPaused

```lua
FrameAPICooldown:SetPaused(paused)
```

| Argument | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetReverse

```lua
FrameAPICooldown:SetReverse(reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetRotation

```lua
FrameAPICooldown:SetRotation(rotationRadians)
```

| Argument | Type | Notes |
|---|---|---|
| `rotationRadians` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetSwipeColor

```lua
FrameAPICooldown:SetSwipeColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.CooldownStyle]` `SecretArguments=AllowedWhenTainted`

### FrameAPICooldown:SetSwipeTexture

```lua
FrameAPICooldown:SetSwipeTexture(texture?, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `FileAsset` | optional |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetTexCoordRange

```lua
FrameAPICooldown:SetTexCoordRange(low, high)
```

| Argument | Type | Notes |
|---|---|---|
| `low` | `vector2` (`Vector2DMixin`) |  |
| `high` | `vector2` (`Vector2DMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetUseAuraDisplayTime

```lua
FrameAPICooldown:SetUseAuraDisplayTime(useAuraDisplayTime)
```

Aura durations are displayed slightly differently than cooldown durations. Setting this to true will adjust the display logic to stay in sync with aura timers.

| Argument | Type | Notes |
|---|---|---|
| `useAuraDisplayTime` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPICooldown:SetUseCircularEdge

```lua
FrameAPICooldown:SetUseCircularEdge(useCircularEdge)
```

| Argument | Type | Notes |
|---|---|---|
| `useCircularEdge` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPIDressUpModel

Source: [FrameAPIDressUpModel](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIDressUpModelDocumentation.lua)

### FrameAPIDressUpModel:Dress

```lua
FrameAPIDressUpModel:Dress()
```

### FrameAPIDressUpModel:GetAutoDress

```lua
enabled = FrameAPIDressUpModel:GetAutoDress()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### FrameAPIDressUpModel:GetItemTransmogInfo

```lua
itemTransmogInfo = FrameAPIDressUpModel:GetItemTransmogInfo(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemTransmogInfo` | `ItemTransmogInfo` (`ItemTransmogInfoMixin`) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:GetItemTransmogInfoList

```lua
infoList = FrameAPIDressUpModel:GetItemTransmogInfoList()
```

| Returns | Type | Notes |
|---|---|---|
| `infoList` | `table`&lt;`ItemTransmogInfo`&gt; |  |

### FrameAPIDressUpModel:GetObeyHideInTransmogFlag

```lua
enabled = FrameAPIDressUpModel:GetObeyHideInTransmogFlag()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### FrameAPIDressUpModel:GetSheathed

```lua
sheathed = FrameAPIDressUpModel:GetSheathed()
```

| Returns | Type | Notes |
|---|---|---|
| `sheathed` | `bool` |  |

### FrameAPIDressUpModel:GetUseTransmogChoices

```lua
enabled = FrameAPIDressUpModel:GetUseTransmogChoices()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### FrameAPIDressUpModel:GetUseTransmogSkin

```lua
enabled = FrameAPIDressUpModel:GetUseTransmogSkin()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### FrameAPIDressUpModel:IsGeoReady

```lua
ready = FrameAPIDressUpModel:IsGeoReady()
```

| Returns | Type | Notes |
|---|---|---|
| `ready` | `bool` |  |

### FrameAPIDressUpModel:IsSlotAllowed

```lua
allowed = FrameAPIDressUpModel:IsSlotAllowed(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:IsSlotVisible

```lua
visible = FrameAPIDressUpModel:IsSlotVisible(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:SetAutoDress

```lua
FrameAPIDressUpModel:SetAutoDress(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:SetItemTransmogInfo

```lua
result = FrameAPIDressUpModel:SetItemTransmogInfo(itemTransmogInfo, inventorySlot?, ignoreChildItems)
```

| Argument | Type | Notes |
|---|---|---|
| `itemTransmogInfo` | `ItemTransmogInfo` (`ItemTransmogInfoMixin`) |  |
| `inventorySlot` | `luaIndex` | optional |
| `ignoreChildItems` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ItemTryOnReason`](types.md#enumitemtryonreason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:SetObeyHideInTransmogFlag

```lua
FrameAPIDressUpModel:SetObeyHideInTransmogFlag(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:SetSheathed

```lua
FrameAPIDressUpModel:SetSheathed(sheathed, hideWeapons)
```

| Argument | Type | Notes |
|---|---|---|
| `sheathed` | `bool` | default `false` |
| `hideWeapons` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:SetUseTransmogChoices

```lua
FrameAPIDressUpModel:SetUseTransmogChoices(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:SetUseTransmogSkin

```lua
FrameAPIDressUpModel:SetUseTransmogSkin(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:TryOn

```lua
result? = FrameAPIDressUpModel:TryOn(linkOrItemModifiedAppearanceID, handSlotName?, spellEnchantID?)
```

| Argument | Type | Notes |
|---|---|---|
| `linkOrItemModifiedAppearanceID` | `IDOrLink` |  |
| `handSlotName` | `cstring` | optional |
| `spellEnchantID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ItemTryOnReason`](types.md#enumitemtryonreason) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIDressUpModel:Undress

```lua
FrameAPIDressUpModel:Undress()
```

### FrameAPIDressUpModel:UndressSlot

```lua
FrameAPIDressUpModel:UndressSlot(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPIFogOfWarFrame

Source: [FrameAPIFogOfWarFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIFogOfWarFrameDocumentation.lua)

### FrameAPIFogOfWarFrame:GetFogOfWarBackgroundAtlas

```lua
atlas = FrameAPIFogOfWarFrame:GetFogOfWarBackgroundAtlas()
```

| Returns | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

### FrameAPIFogOfWarFrame:GetFogOfWarBackgroundTexture

```lua
asset? = FrameAPIFogOfWarFrame:GetFogOfWarBackgroundTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` | nilable |

### FrameAPIFogOfWarFrame:GetFogOfWarMaskAtlas

```lua
atlas = FrameAPIFogOfWarFrame:GetFogOfWarMaskAtlas()
```

| Returns | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

### FrameAPIFogOfWarFrame:GetFogOfWarMaskTexture

```lua
asset? = FrameAPIFogOfWarFrame:GetFogOfWarMaskTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` | nilable |

### FrameAPIFogOfWarFrame:GetMaskScalar

```lua
scalar = FrameAPIFogOfWarFrame:GetMaskScalar()
```

| Returns | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

### FrameAPIFogOfWarFrame:GetUiMapID

```lua
uiMapID = FrameAPIFogOfWarFrame:GetUiMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

### FrameAPIFogOfWarFrame:SetFogOfWarBackgroundAtlas

```lua
FrameAPIFogOfWarFrame:SetFogOfWarBackgroundAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIFogOfWarFrame:SetFogOfWarBackgroundTexture

```lua
FrameAPIFogOfWarFrame:SetFogOfWarBackgroundTexture(asset, horizontalTile, verticalTile)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |
| `horizontalTile` | `bool` |  |
| `verticalTile` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIFogOfWarFrame:SetFogOfWarMaskAtlas

```lua
FrameAPIFogOfWarFrame:SetFogOfWarMaskAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIFogOfWarFrame:SetFogOfWarMaskTexture

```lua
FrameAPIFogOfWarFrame:SetFogOfWarMaskTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIFogOfWarFrame:SetMaskScalar

```lua
FrameAPIFogOfWarFrame:SetMaskScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIFogOfWarFrame:SetUiMapID

```lua
FrameAPIFogOfWarFrame:SetUiMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPIModelSceneFrame

Source: [FrameAPIModelSceneFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIModelSceneFrameDocumentation.lua)

### FrameAPIModelSceneFrame:ClearFog

```lua
FrameAPIModelSceneFrame:ClearFog()
```

### FrameAPIModelSceneFrame:CreateActor

```lua
FrameAPIModelSceneFrame:CreateActor(name, template)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `template` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:GetActorAtIndex

```lua
FrameAPIModelSceneFrame:GetActorAtIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:GetAllowOverlappedModels

```lua
allowOverlappedModels = FrameAPIModelSceneFrame:GetAllowOverlappedModels()
```

| Returns | Type | Notes |
|---|---|---|
| `allowOverlappedModels` | `bool` |  |

### FrameAPIModelSceneFrame:GetCameraFarClip

```lua
farClip = FrameAPIModelSceneFrame:GetCameraFarClip()
```

| Returns | Type | Notes |
|---|---|---|
| `farClip` | `number` |  |

### FrameAPIModelSceneFrame:GetCameraFieldOfView

```lua
fov = FrameAPIModelSceneFrame:GetCameraFieldOfView()
```

Field of view in radians

| Returns | Type | Notes |
|---|---|---|
| `fov` | `number` |  |

### FrameAPIModelSceneFrame:GetCameraForward

```lua
forwardX, forwardY, forwardZ = FrameAPIModelSceneFrame:GetCameraForward()
```

| Returns | Type | Notes |
|---|---|---|
| `forwardX` | `number` |  |
| `forwardY` | `number` |  |
| `forwardZ` | `number` |  |

### FrameAPIModelSceneFrame:GetCameraNearClip

```lua
nearClip = FrameAPIModelSceneFrame:GetCameraNearClip()
```

| Returns | Type | Notes |
|---|---|---|
| `nearClip` | `number` |  |

### FrameAPIModelSceneFrame:GetCameraPosition

```lua
positionX, positionY, positionZ = FrameAPIModelSceneFrame:GetCameraPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### FrameAPIModelSceneFrame:GetCameraRight

```lua
rightX, rightY, rightZ = FrameAPIModelSceneFrame:GetCameraRight()
```

| Returns | Type | Notes |
|---|---|---|
| `rightX` | `number` |  |
| `rightY` | `number` |  |
| `rightZ` | `number` |  |

### FrameAPIModelSceneFrame:GetCameraUp

```lua
upX, upY, upZ = FrameAPIModelSceneFrame:GetCameraUp()
```

| Returns | Type | Notes |
|---|---|---|
| `upX` | `number` |  |
| `upY` | `number` |  |
| `upZ` | `number` |  |

### FrameAPIModelSceneFrame:GetDrawLayer

```lua
layer, sublevel = FrameAPIModelSceneFrame:GetDrawLayer()
```

| Returns | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublevel` | `number` |  |

### FrameAPIModelSceneFrame:GetFogColor

```lua
colorR, colorG, colorB = FrameAPIModelSceneFrame:GetFogColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

### FrameAPIModelSceneFrame:GetFogFar

```lua
far = FrameAPIModelSceneFrame:GetFogFar()
```

| Returns | Type | Notes |
|---|---|---|
| `far` | `number` |  |

### FrameAPIModelSceneFrame:GetFogNear

```lua
near = FrameAPIModelSceneFrame:GetFogNear()
```

| Returns | Type | Notes |
|---|---|---|
| `near` | `number` |  |

### FrameAPIModelSceneFrame:GetLightAmbientColor

```lua
colorR, colorG, colorB = FrameAPIModelSceneFrame:GetLightAmbientColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

### FrameAPIModelSceneFrame:GetLightDiffuseColor

```lua
colorR, colorG, colorB = FrameAPIModelSceneFrame:GetLightDiffuseColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

### FrameAPIModelSceneFrame:GetLightDirection

```lua
directionX, directionY, directionZ = FrameAPIModelSceneFrame:GetLightDirection()
```

| Returns | Type | Notes |
|---|---|---|
| `directionX` | `number` |  |
| `directionY` | `number` |  |
| `directionZ` | `number` |  |

### FrameAPIModelSceneFrame:GetLightPosition

```lua
positionX, positionY, positionZ = FrameAPIModelSceneFrame:GetLightPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### FrameAPIModelSceneFrame:GetLightType

```lua
lightType? = FrameAPIModelSceneFrame:GetLightType()
```

| Returns | Type | Notes |
|---|---|---|
| `lightType` | [`ModelLightType`](types.md#enummodellighttype) | nilable |

### FrameAPIModelSceneFrame:GetNumActors

```lua
numActors = FrameAPIModelSceneFrame:GetNumActors()
```

| Returns | Type | Notes |
|---|---|---|
| `numActors` | `number` |  |

### FrameAPIModelSceneFrame:GetViewInsets

```lua
insets = FrameAPIModelSceneFrame:GetViewInsets()
```

| Returns | Type | Notes |
|---|---|---|
| `insets` | `uiRect` |  |

### FrameAPIModelSceneFrame:GetViewTranslation

```lua
translationX, translationY = FrameAPIModelSceneFrame:GetViewTranslation()
```

| Returns | Type | Notes |
|---|---|---|
| `translationX` | `number` |  |
| `translationY` | `number` |  |

### FrameAPIModelSceneFrame:IsLightVisible

```lua
isVisible = FrameAPIModelSceneFrame:IsLightVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

### FrameAPIModelSceneFrame:Project3DPointTo2D

```lua
point2DX, point2DY, depth = FrameAPIModelSceneFrame:Project3DPointTo2D(pointX, pointY, pointZ)
```

| Argument | Type | Notes |
|---|---|---|
| `pointX` | `number` |  |
| `pointY` | `number` |  |
| `pointZ` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `point2DX` | `number` |  |
| `point2DY` | `number` |  |
| `depth` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetAllowOverlappedModels

```lua
FrameAPIModelSceneFrame:SetAllowOverlappedModels(allowOverlappedModels)
```

| Argument | Type | Notes |
|---|---|---|
| `allowOverlappedModels` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetCameraFarClip

```lua
FrameAPIModelSceneFrame:SetCameraFarClip(farClip)
```

| Argument | Type | Notes |
|---|---|---|
| `farClip` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetCameraFieldOfView

```lua
FrameAPIModelSceneFrame:SetCameraFieldOfView(fov)
```

Field of view in radians

| Argument | Type | Notes |
|---|---|---|
| `fov` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetCameraNearClip

```lua
FrameAPIModelSceneFrame:SetCameraNearClip(nearClip)
```

| Argument | Type | Notes |
|---|---|---|
| `nearClip` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetCameraOrientationByAxisVectors

```lua
FrameAPIModelSceneFrame:SetCameraOrientationByAxisVectors(forwardX, forwardY, forwardZ, rightX, rightY, rightZ, upX, upY, upZ)
```

| Argument | Type | Notes |
|---|---|---|
| `forwardX` | `number` |  |
| `forwardY` | `number` |  |
| `forwardZ` | `number` |  |
| `rightX` | `number` |  |
| `rightY` | `number` |  |
| `rightZ` | `number` |  |
| `upX` | `number` |  |
| `upY` | `number` |  |
| `upZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetCameraOrientationByYawPitchRoll

```lua
FrameAPIModelSceneFrame:SetCameraOrientationByYawPitchRoll(yaw, pitch, roll)
```

| Argument | Type | Notes |
|---|---|---|
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetCameraPosition

```lua
FrameAPIModelSceneFrame:SetCameraPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetDesaturation

```lua
FrameAPIModelSceneFrame:SetDesaturation(strength)
```

| Argument | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetDrawLayer

```lua
FrameAPIModelSceneFrame:SetDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetFogColor

```lua
FrameAPIModelSceneFrame:SetFogColor(colorR, colorG, colorB)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetFogFar

```lua
FrameAPIModelSceneFrame:SetFogFar(far)
```

| Argument | Type | Notes |
|---|---|---|
| `far` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetFogNear

```lua
FrameAPIModelSceneFrame:SetFogNear(near)
```

| Argument | Type | Notes |
|---|---|---|
| `near` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetLightAmbientColor

```lua
FrameAPIModelSceneFrame:SetLightAmbientColor(colorR, colorG, colorB)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetLightDiffuseColor

```lua
FrameAPIModelSceneFrame:SetLightDiffuseColor(colorR, colorG, colorB)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetLightDirection

```lua
FrameAPIModelSceneFrame:SetLightDirection(directionX, directionY, directionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `directionX` | `number` |  |
| `directionY` | `number` |  |
| `directionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetLightPosition

```lua
FrameAPIModelSceneFrame:SetLightPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetLightType

```lua
FrameAPIModelSceneFrame:SetLightType(lightType)
```

| Argument | Type | Notes |
|---|---|---|
| `lightType` | [`ModelLightType`](types.md#enummodellighttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetLightVisible

```lua
FrameAPIModelSceneFrame:SetLightVisible(visible)
```

| Argument | Type | Notes |
|---|---|---|
| `visible` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetPaused

```lua
FrameAPIModelSceneFrame:SetPaused(paused, affectsGlobalPause)
```

| Argument | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |
| `affectsGlobalPause` | `bool` | default `true` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetViewInsets

```lua
FrameAPIModelSceneFrame:SetViewInsets(insets)
```

| Argument | Type | Notes |
|---|---|---|
| `insets` | `uiRect` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:SetViewTranslation

```lua
FrameAPIModelSceneFrame:SetViewTranslation(translationX, translationY)
```

| Argument | Type | Notes |
|---|---|---|
| `translationX` | `number` |  |
| `translationY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrame:TakeActor

```lua
FrameAPIModelSceneFrame:TakeActor()
```

## FrameAPIModelSceneFrameActor

Source: [FrameAPIModelSceneFrameActor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIModelSceneFrameActorDocumentation.lua)

### FrameAPIModelSceneFrameActor:AttachToMount

```lua
success = FrameAPIModelSceneFrameActor:AttachToMount(rider, animation, spellKitVisualID?)
```

| Argument | Type | Notes |
|---|---|---|
| `rider` | `ModelSceneFrameActor` |  |
| `animation` | `AnimationDataEnum` |  |
| `spellKitVisualID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:CalculateMountScale

```lua
scale = FrameAPIModelSceneFrameActor:CalculateMountScale(rider)
```

| Argument | Type | Notes |
|---|---|---|
| `rider` | `ModelSceneFrameActor` |  |

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:DetachFromMount

```lua
success = FrameAPIModelSceneFrameActor:DetachFromMount(rider)
```

| Argument | Type | Notes |
|---|---|---|
| `rider` | `ModelSceneFrameActor` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:Dress

```lua
FrameAPIModelSceneFrameActor:Dress()
```

### FrameAPIModelSceneFrameActor:DressPlayerSlot

```lua
FrameAPIModelSceneFrameActor:DressPlayerSlot(invSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `invSlot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:GetAutoDress

```lua
autoDress = FrameAPIModelSceneFrameActor:GetAutoDress()
```

| Returns | Type | Notes |
|---|---|---|
| `autoDress` | `bool` |  |

### FrameAPIModelSceneFrameActor:GetItemTransmogInfo

```lua
itemTransmogInfo? = FrameAPIModelSceneFrameActor:GetItemTransmogInfo(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemTransmogInfo` | `ItemTransmogInfo` (`ItemTransmogInfoMixin`) | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:GetItemTransmogInfoList

```lua
infoList = FrameAPIModelSceneFrameActor:GetItemTransmogInfoList()
```

| Returns | Type | Notes |
|---|---|---|
| `infoList` | `table`&lt;`ItemTransmogInfo`&gt; |  |

### FrameAPIModelSceneFrameActor:GetObeyHideInTransmogFlag

```lua
obey = FrameAPIModelSceneFrameActor:GetObeyHideInTransmogFlag()
```

| Returns | Type | Notes |
|---|---|---|
| `obey` | `bool` |  |

### FrameAPIModelSceneFrameActor:GetPaused

```lua
paused, globalPaused = FrameAPIModelSceneFrameActor:GetPaused()
```

| Returns | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |
| `globalPaused` | `bool` |  |

### FrameAPIModelSceneFrameActor:GetSheathed

```lua
sheathed = FrameAPIModelSceneFrameActor:GetSheathed()
```

| Returns | Type | Notes |
|---|---|---|
| `sheathed` | `bool` |  |

### FrameAPIModelSceneFrameActor:GetUseTransmogChoices

```lua
use = FrameAPIModelSceneFrameActor:GetUseTransmogChoices()
```

| Returns | Type | Notes |
|---|---|---|
| `use` | `bool` |  |

### FrameAPIModelSceneFrameActor:GetUseTransmogSkin

```lua
use = FrameAPIModelSceneFrameActor:GetUseTransmogSkin()
```

| Returns | Type | Notes |
|---|---|---|
| `use` | `bool` |  |

### FrameAPIModelSceneFrameActor:IsGeoReady

```lua
isReady = FrameAPIModelSceneFrameActor:IsGeoReady()
```

| Returns | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

### FrameAPIModelSceneFrameActor:IsSlotAllowed

```lua
allowed = FrameAPIModelSceneFrameActor:IsSlotAllowed(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:IsSlotVisible

```lua
visible = FrameAPIModelSceneFrameActor:IsSlotVisible(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:ReleaseFrontEndCharacterDisplays

```lua
success = FrameAPIModelSceneFrameActor:ReleaseFrontEndCharacterDisplays()
```

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### FrameAPIModelSceneFrameActor:ResetNextHandSlot

```lua
FrameAPIModelSceneFrameActor:ResetNextHandSlot()
```

### FrameAPIModelSceneFrameActor:SetAutoDress

```lua
FrameAPIModelSceneFrameActor:SetAutoDress(autoDress)
```

| Argument | Type | Notes |
|---|---|---|
| `autoDress` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetFrontEndLobbyModelFromDefaultCharacterDisplay

```lua
success = FrameAPIModelSceneFrameActor:SetFrontEndLobbyModelFromDefaultCharacterDisplay(characterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `characterIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetItemTransmogInfo

```lua
result = FrameAPIModelSceneFrameActor:SetItemTransmogInfo(transmogInfo, inventorySlots?, ignoreChildItems)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogInfo` | `ItemTransmogInfo` (`ItemTransmogInfoMixin`) |  |
| `inventorySlots` | `number` | optional |
| `ignoreChildItems` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ItemTryOnReason`](types.md#enumitemtryonreason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetModelByHyperlink

```lua
success = FrameAPIModelSceneFrameActor:SetModelByHyperlink(link)
```

| Argument | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetObeyHideInTransmogFlag

```lua
FrameAPIModelSceneFrameActor:SetObeyHideInTransmogFlag(obey)
```

| Argument | Type | Notes |
|---|---|---|
| `obey` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetPaused

```lua
FrameAPIModelSceneFrameActor:SetPaused(paused, affectsGlobalPause)
```

| Argument | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |
| `affectsGlobalPause` | `bool` | default `true` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetSheathed

```lua
FrameAPIModelSceneFrameActor:SetSheathed(sheathed, hidden)
```

| Argument | Type | Notes |
|---|---|---|
| `sheathed` | `bool` |  |
| `hidden` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetSheathedCategory

```lua
FrameAPIModelSceneFrameActor:SetSheathedCategory(inventorySlots, category)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |
| `category` | [`TransmogOutfitSlotOptionSheatheCategory`](types-2.md#enumtransmogoutfitslotoptionsheathecategory) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetUseTransmogChoices

```lua
FrameAPIModelSceneFrameActor:SetUseTransmogChoices(use)
```

| Argument | Type | Notes |
|---|---|---|
| `use` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:SetUseTransmogSkin

```lua
FrameAPIModelSceneFrameActor:SetUseTransmogSkin(use)
```

| Argument | Type | Notes |
|---|---|---|
| `use` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:Undress

```lua
FrameAPIModelSceneFrameActor:Undress(includeWeapons)
```

| Argument | Type | Notes |
|---|---|---|
| `includeWeapons` | `bool` | default `true` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:UndressSlot

```lua
FrameAPIModelSceneFrameActor:UndressSlot(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActor:UseUnitSheatheCategory

```lua
FrameAPIModelSceneFrameActor:UseUnitSheatheCategory(useCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `useCategory` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPIModelSceneFrameActorBase

Source: [FrameAPIModelSceneFrameActorBase](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIModelSceneFrameActorBaseDocumentation.lua)

### FrameAPIModelSceneFrameActorBase:ClearModel

```lua
FrameAPIModelSceneFrameActorBase:ClearModel()
```

### FrameAPIModelSceneFrameActorBase:GetActiveBoundingBox

```lua
boxBottom, boxTop = FrameAPIModelSceneFrameActorBase:GetActiveBoundingBox()
```

| Returns | Type | Notes |
|---|---|---|
| `boxBottom` | `vector3` (`Vector3DMixin`) |  |
| `boxTop` | `vector3` (`Vector3DMixin`) |  |

### FrameAPIModelSceneFrameActorBase:GetAlpha

```lua
alpha = FrameAPIModelSceneFrameActorBase:GetAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Alpha]`

### FrameAPIModelSceneFrameActorBase:GetAnimation

```lua
animation = FrameAPIModelSceneFrameActorBase:GetAnimation()
```

| Returns | Type | Notes |
|---|---|---|
| `animation` | `AnimationDataEnum` |  |

### FrameAPIModelSceneFrameActorBase:GetAnimationBlendOperation

```lua
blendOp = FrameAPIModelSceneFrameActorBase:GetAnimationBlendOperation()
```

| Returns | Type | Notes |
|---|---|---|
| `blendOp` | [`ModelBlendOperation`](types.md#enummodelblendoperation) |  |

### FrameAPIModelSceneFrameActorBase:GetAnimationVariation

```lua
variation = FrameAPIModelSceneFrameActorBase:GetAnimationVariation()
```

| Returns | Type | Notes |
|---|---|---|
| `variation` | `number` |  |

### FrameAPIModelSceneFrameActorBase:GetDesaturation

```lua
strength = FrameAPIModelSceneFrameActorBase:GetDesaturation()
```

| Returns | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

### FrameAPIModelSceneFrameActorBase:GetMaxBoundingBox

```lua
boxBottom, boxTop = FrameAPIModelSceneFrameActorBase:GetMaxBoundingBox()
```

| Returns | Type | Notes |
|---|---|---|
| `boxBottom` | `vector3` (`Vector3DMixin`) |  |
| `boxTop` | `vector3` (`Vector3DMixin`) |  |

### FrameAPIModelSceneFrameActorBase:GetModelFileID

```lua
file = FrameAPIModelSceneFrameActorBase:GetModelFileID()
```

| Returns | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### FrameAPIModelSceneFrameActorBase:GetModelPath

```lua
path = FrameAPIModelSceneFrameActorBase:GetModelPath()
```

| Returns | Type | Notes |
|---|---|---|
| `path` | `string` |  |

### FrameAPIModelSceneFrameActorBase:GetModelUnitGUID

```lua
guid = FrameAPIModelSceneFrameActorBase:GetModelUnitGUID()
```

| Returns | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

### FrameAPIModelSceneFrameActorBase:GetParticleOverrideScale

```lua
scale? = FrameAPIModelSceneFrameActorBase:GetParticleOverrideScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` | nilable |

### FrameAPIModelSceneFrameActorBase:GetPitch

```lua
pitch = FrameAPIModelSceneFrameActorBase:GetPitch()
```

| Returns | Type | Notes |
|---|---|---|
| `pitch` | `number` |  |

### FrameAPIModelSceneFrameActorBase:GetPosition

```lua
positionX, positionY, positionZ = FrameAPIModelSceneFrameActorBase:GetPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### FrameAPIModelSceneFrameActorBase:GetRoll

```lua
roll = FrameAPIModelSceneFrameActorBase:GetRoll()
```

| Returns | Type | Notes |
|---|---|---|
| `roll` | `number` |  |

### FrameAPIModelSceneFrameActorBase:GetScale

```lua
scale = FrameAPIModelSceneFrameActorBase:GetScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### FrameAPIModelSceneFrameActorBase:GetSpellVisualKit

```lua
spellVisualKitID = FrameAPIModelSceneFrameActorBase:GetSpellVisualKit()
```

| Returns | Type | Notes |
|---|---|---|
| `spellVisualKitID` | `number` |  |

### FrameAPIModelSceneFrameActorBase:GetYaw

```lua
yaw = FrameAPIModelSceneFrameActorBase:GetYaw()
```

| Returns | Type | Notes |
|---|---|---|
| `yaw` | `number` |  |

### FrameAPIModelSceneFrameActorBase:Hide

```lua
FrameAPIModelSceneFrameActorBase:Hide()
```

### FrameAPIModelSceneFrameActorBase:IsLoaded

```lua
isLoaded = FrameAPIModelSceneFrameActorBase:IsLoaded()
```

| Returns | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |

### FrameAPIModelSceneFrameActorBase:IsPreferringModelCollisionBounds

```lua
preferringCollisionBounds = FrameAPIModelSceneFrameActorBase:IsPreferringModelCollisionBounds()
```

| Returns | Type | Notes |
|---|---|---|
| `preferringCollisionBounds` | `bool` |  |

### FrameAPIModelSceneFrameActorBase:IsShown

```lua
isShown = FrameAPIModelSceneFrameActorBase:IsShown()
```

| Returns | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

### FrameAPIModelSceneFrameActorBase:IsUsingCenterForOrigin

```lua
x, y, z = FrameAPIModelSceneFrameActorBase:IsUsingCenterForOrigin()
```

| Returns | Type | Notes |
|---|---|---|
| `x` | `bool` |  |
| `y` | `bool` |  |
| `z` | `bool` |  |

### FrameAPIModelSceneFrameActorBase:IsVisible

```lua
isVisible = FrameAPIModelSceneFrameActorBase:IsVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

### FrameAPIModelSceneFrameActorBase:PlayAnimationKit

```lua
FrameAPIModelSceneFrameActorBase:PlayAnimationKit(animationKit, isLooping)
```

| Argument | Type | Notes |
|---|---|---|
| `animationKit` | `number` |  |
| `isLooping` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetAlpha

```lua
FrameAPIModelSceneFrameActorBase:SetAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetAnimation

```lua
FrameAPIModelSceneFrameActorBase:SetAnimation(animation, variation?, animSpeed, animOffsetSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `animation` | `AnimationDataEnum` |  |
| `variation` | `number` | optional |
| `animSpeed` | `number` | default `1` |
| `animOffsetSeconds` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetAnimationBlendOperation

```lua
FrameAPIModelSceneFrameActorBase:SetAnimationBlendOperation(blendOp)
```

| Argument | Type | Notes |
|---|---|---|
| `blendOp` | [`ModelBlendOperation`](types.md#enummodelblendoperation) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetDesaturation

```lua
FrameAPIModelSceneFrameActorBase:SetDesaturation(strength)
```

| Argument | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetGradientMask

```lua
FrameAPIModelSceneFrameActorBase:SetGradientMask(gradientIndex0, gradientIndex1, gradientIndex2, gradientIndex3)
```

| Argument | Type | Notes |
|---|---|---|
| `gradientIndex0` | `number` |  |
| `gradientIndex1` | `number` |  |
| `gradientIndex2` | `number` |  |
| `gradientIndex3` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetGradientMaskWithDyes

```lua
FrameAPIModelSceneFrameActorBase:SetGradientMaskWithDyes(grad0DyeColorID?, grad1DyeColorID?, grad2DyeColorID?)
```

| Argument | Type | Notes |
|---|---|---|
| `grad0DyeColorID` | `number` | optional |
| `grad1DyeColorID` | `number` | optional |
| `grad2DyeColorID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetModelByCreatureDisplayID

```lua
success = FrameAPIModelSceneFrameActorBase:SetModelByCreatureDisplayID(creatureDisplayID, useActivePlayerCustomizations)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureDisplayID` | `number` |  |
| `useActivePlayerCustomizations` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetModelByFileID

```lua
success = FrameAPIModelSceneFrameActorBase:SetModelByFileID(asset, useMips)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |
| `useMips` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetModelByPath

```lua
success = FrameAPIModelSceneFrameActorBase:SetModelByPath(asset, useMips)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |
| `useMips` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetModelByUnit

```lua
success = FrameAPIModelSceneFrameActorBase:SetModelByUnit(unit, sheatheWeapons, autoDress, hideWeapons, usePlayerNativeForm, holdBowString, customRaceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `sheatheWeapons` | `bool` | default `false` |
| `autoDress` | `bool` | default `true` |
| `hideWeapons` | `bool` | default `false` |
| `usePlayerNativeForm` | `bool` | default `true` |
| `holdBowString` | `bool` | default `false` |
| `customRaceID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresDeclassifiedUnitIdentity` `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetModelByUnitCreatureDisplayID

```lua
success = FrameAPIModelSceneFrameActorBase:SetModelByUnitCreatureDisplayID(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetParticleOverrideScale

```lua
FrameAPIModelSceneFrameActorBase:SetParticleOverrideScale(scale?)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetPitch

```lua
FrameAPIModelSceneFrameActorBase:SetPitch(pitch)
```

| Argument | Type | Notes |
|---|---|---|
| `pitch` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetPlayerModelFromGlues

```lua
success = FrameAPIModelSceneFrameActorBase:SetPlayerModelFromGlues(characterIndex?, sheatheWeapons, autoDress, hideWeapons, usePlayerNativeForm, customRaceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `characterIndex` | `number` | optional |
| `sheatheWeapons` | `bool` | default `false` |
| `autoDress` | `bool` | default `true` |
| `hideWeapons` | `bool` | default `false` |
| `usePlayerNativeForm` | `bool` | default `true` |
| `customRaceID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetPosition

```lua
FrameAPIModelSceneFrameActorBase:SetPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetPreferModelCollisionBounds

```lua
FrameAPIModelSceneFrameActorBase:SetPreferModelCollisionBounds(preferCollisionBounds)
```

If true, will try to use the collision bounds of models for sizing and centering. Will fall back to default model bounds if set to False, or if collision bounds are unavailable.

| Argument | Type | Notes |
|---|---|---|
| `preferCollisionBounds` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetRoll

```lua
FrameAPIModelSceneFrameActorBase:SetRoll(roll)
```

| Argument | Type | Notes |
|---|---|---|
| `roll` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetScale

```lua
FrameAPIModelSceneFrameActorBase:SetScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetShown

```lua
FrameAPIModelSceneFrameActorBase:SetShown(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetSpellVisualKit

```lua
FrameAPIModelSceneFrameActorBase:SetSpellVisualKit(spellVisualKitID, oneShot)
```

| Argument | Type | Notes |
|---|---|---|
| `spellVisualKitID` | `number` | default `0` |
| `oneShot` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetUseCenterForOrigin

```lua
FrameAPIModelSceneFrameActorBase:SetUseCenterForOrigin(x, y, z)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `bool` | default `false` |
| `y` | `bool` | default `false` |
| `z` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:SetYaw

```lua
FrameAPIModelSceneFrameActorBase:SetYaw(yaw)
```

| Argument | Type | Notes |
|---|---|---|
| `yaw` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIModelSceneFrameActorBase:Show

```lua
FrameAPIModelSceneFrameActorBase:Show()
```

### FrameAPIModelSceneFrameActorBase:StopAnimationKit

```lua
FrameAPIModelSceneFrameActorBase:StopAnimationKit()
```

### FrameAPIModelSceneFrameActorBase:TryOn

```lua
reason? = FrameAPIModelSceneFrameActorBase:TryOn(itemLinkOrItemModifiedAppearanceID, handSlotName?, spellEnchantmentID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLinkOrItemModifiedAppearanceID` | `cstring` |  |
| `handSlotName` | `cstring` | optional |
| `spellEnchantmentID` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `reason` | [`ItemTryOnReason`](types.md#enumitemtryonreason) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPINamePlate

Source: [FrameAPINamePlate](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPINamePlateDocumentation.lua)

### FrameAPINamePlate:CanChangeHitTestPoints

```lua
canChangeHitTestPoints = FrameAPINamePlate:CanChangeHitTestPoints()
```

Returns true if this nameplate permits changes to its hit-test points. Updates are normally blocked for tainted code during combat, except on the tick a unit is first assigned or when untainted code updates hit-test points on the same tick.

| Returns | Type | Notes |
|---|---|---|
| `canChangeHitTestPoints` | `bool` |  |

### FrameAPINamePlate:ClearAllHitTestPoints

```lua
FrameAPINamePlate:ClearAllHitTestPoints()
```

Clears the anchor points that determine where the mouse interacts with the nameplate.

Flags: `RequiresCanChangeHitTestPoints`

### FrameAPINamePlate:GetHitTestPoints

```lua
anchors = FrameAPINamePlate:GetHitTestPoints()
```

Returns the anchor points that determine where the mouse interacts with the nameplate.

| Returns | Type | Notes |
|---|---|---|
| `anchors` | `table`&lt;[`AnchorBinding`](types.md#anchorbinding)&gt; |  |

### FrameAPINamePlate:SetAllHitTestPoints

```lua
FrameAPINamePlate:SetAllHitTestPoints(relativeTo)
```

Sets the anchor points that determine where the mouse interacts with the nameplate to fully encompass the target region.

| Argument | Type | Notes |
|---|---|---|
| `relativeTo` | `ScriptRegion` |  |

Flags: `RequiresCanChangeHitTestPoints` `SecretArguments=AllowedWhenUntainted`

### FrameAPINamePlate:SetHitTestPoints

```lua
FrameAPINamePlate:SetHitTestPoints(anchors)
```

Sets the anchor points that determine where the mouse interacts with the nameplate.

| Argument | Type | Notes |
|---|---|---|
| `anchors` | `table`&lt;[`AnchorBinding`](types.md#anchorbinding)&gt; | List of anchor points to use for hit testing. All existing points will be cleared. |

Flags: `RequiresCanChangeHitTestPoints` `SecretArguments=AllowedWhenUntainted`

### FrameAPINamePlate:SetStackingBoundsFrame

```lua
FrameAPINamePlate:SetStackingBoundsFrame(frame)
```

| Argument | Type | Notes |
|---|---|---|
| `frame` | `SimpleFrame` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPIQuestPOI

Source: [FrameAPIQuestPOI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIQuestPOIDocumentation.lua)

### FrameAPIQuestPOI:GetNumTooltips

```lua
numObjectives = FrameAPIQuestPOI:GetNumTooltips()
```

| Returns | Type | Notes |
|---|---|---|
| `numObjectives` | `number` |  |

### FrameAPIQuestPOI:GetTooltipIndex

```lua
objectiveIndex = FrameAPIQuestPOI:GetTooltipIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `objectiveIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIQuestPOI:UpdateMouseOverTooltip

```lua
questID?, numObjectives? = FrameAPIQuestPOI:UpdateMouseOverTooltip(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |
| `numObjectives` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPIScenarioPOI

Source: [FrameAPIScenarioPOI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIScenarioPOIDocumentation.lua)

### FrameAPIScenarioPOI:GetScenarioTooltipText

```lua
tooltipText? = FrameAPIScenarioPOI:GetScenarioTooltipText()
```

| Returns | Type | Notes |
|---|---|---|
| `tooltipText` | `cstring` | nilable |

### FrameAPIScenarioPOI:UpdateMouseOverTooltip

```lua
hasTooltip = FrameAPIScenarioPOI:UpdateMouseOverTooltip(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasTooltip` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## FrameAPISimpleCheckout

Source: [FrameAPISimpleCheckout](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPISimpleCheckoutDocumentation.lua)

### FrameAPISimpleCheckout:CancelOpenCheckout

```lua
FrameAPISimpleCheckout:CancelOpenCheckout()
```

Flags: `HasRestrictions`

### FrameAPISimpleCheckout:ClearFocus

```lua
FrameAPISimpleCheckout:ClearFocus()
```

### FrameAPISimpleCheckout:CloseCheckout

```lua
FrameAPISimpleCheckout:CloseCheckout()
```

Flags: `HasRestrictions`

### FrameAPISimpleCheckout:CopyExternalLink

```lua
FrameAPISimpleCheckout:CopyExternalLink()
```

### FrameAPISimpleCheckout:OpenCheckout

```lua
wasOpened = FrameAPISimpleCheckout:OpenCheckout(checkoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `checkoutID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `wasOpened` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### FrameAPISimpleCheckout:OpenExternalLink

```lua
FrameAPISimpleCheckout:OpenExternalLink()
```

### FrameAPISimpleCheckout:SetFocus

```lua
FrameAPISimpleCheckout:SetFocus()
```

### FrameAPISimpleCheckout:SetZoom

```lua
FrameAPISimpleCheckout:SetZoom(zoomLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomLevel` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## FrameAPITabardModel

Source: [FrameAPITabardModel](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPITabardModelDocumentation.lua)

### FrameAPITabardModel:GetLowerBackgroundFileName

```lua
file = FrameAPITabardModel:GetLowerBackgroundFileName()
```

| Returns | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### FrameAPITabardModel:GetLowerBorderFile

```lua
file = FrameAPITabardModel:GetLowerBorderFile()
```

| Returns | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### FrameAPITabardModel:GetLowerEmblemFile

```lua
file = FrameAPITabardModel:GetLowerEmblemFile()
```

| Returns | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### FrameAPITabardModel:GetUpperBackgroundFileName

```lua
file = FrameAPITabardModel:GetUpperBackgroundFileName()
```

| Returns | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### FrameAPITabardModel:GetUpperBorderFile

```lua
file = FrameAPITabardModel:GetUpperBorderFile()
```

| Returns | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### FrameAPITabardModel:GetUpperEmblemFile

```lua
file = FrameAPITabardModel:GetUpperEmblemFile()
```

| Returns | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

## FrameAPITabardModelBase

Source: [FrameAPITabardModelBase](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPITabardModelBaseDocumentation.lua)

### FrameAPITabardModelBase:CanSaveTabardNow

```lua
canSave = FrameAPITabardModelBase:CanSaveTabardNow()
```

| Returns | Type | Notes |
|---|---|---|
| `canSave` | `bool` |  |

### FrameAPITabardModelBase:CycleVariation

```lua
FrameAPITabardModelBase:CycleVariation(variationIndex, delta)
```

| Argument | Type | Notes |
|---|---|---|
| `variationIndex` | `luaIndex` |  |
| `delta` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPITabardModelBase:GetLowerEmblemTexture

```lua
FrameAPITabardModelBase:GetLowerEmblemTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPITabardModelBase:GetUpperEmblemTexture

```lua
FrameAPITabardModelBase:GetUpperEmblemTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPITabardModelBase:InitializeTabardColors

```lua
FrameAPITabardModelBase:InitializeTabardColors()
```

### FrameAPITabardModelBase:IsGuildTabard

```lua
isGuildTabard = FrameAPITabardModelBase:IsGuildTabard()
```

| Returns | Type | Notes |
|---|---|---|
| `isGuildTabard` | `bool` |  |

### FrameAPITabardModelBase:Save

```lua
FrameAPITabardModelBase:Save()
```

## FrameAPITooltip

Source: [FrameAPITooltip](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPITooltipDocumentation.lua)

### FrameAPITooltip:AddFontStrings

```lua
FrameAPITooltip:AddFontStrings(leftFontString, rightFontString)
```

| Argument | Type | Notes |
|---|---|---|
| `leftFontString` | `SimpleFontString` |  |
| `rightFontString` | `SimpleFontString` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: leftFontString, Aspect: Enum.ForbiddenAspect.RemoveSecretAspects; Argument: rightFontString, Aspect: Enum.ForbiddenAspect.RemoveSecretAspects]`

### FrameAPITooltip:ClearPadding

```lua
FrameAPITooltip:ClearPadding()
```

Set all padding values to 0.0 and remove the Padding SecretAspect.

### FrameAPITooltip:GetLeftLine

```lua
leftFontString = FrameAPITooltip:GetLeftLine(line)
```

| Argument | Type | Notes |
|---|---|---|
| `line` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `leftFontString` | `SimpleFontString` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPITooltip:GetMinimumWidth

```lua
width, forced = FrameAPITooltip:GetMinimumWidth()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `number` |  |
| `forced` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.MinimumWidth]`

### FrameAPITooltip:GetPadding

```lua
right, bottom, left, top = FrameAPITooltip:GetPadding()
```

| Returns | Type | Notes |
|---|---|---|
| `right` | `number` |  |
| `bottom` | `number` |  |
| `left` | `number` |  |
| `top` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Padding]`

### FrameAPITooltip:GetRightLine

```lua
rightFontString = FrameAPITooltip:GetRightLine(line)
```

| Argument | Type | Notes |
|---|---|---|
| `line` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `rightFontString` | `SimpleFontString` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPITooltip:SetMinimumWidth

```lua
FrameAPITooltip:SetMinimumWidth(width, force)
```

| Argument | Type | Notes |
|---|---|---|
| `width` | `number` |  |
| `force` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.MinimumWidth]` `SecretArguments=AllowedWhenUntainted`

### FrameAPITooltip:SetPadding

```lua
FrameAPITooltip:SetPadding(right, bottom, left?, top?)
```

| Argument | Type | Notes |
|---|---|---|
| `right` | `number` |  |
| `bottom` | `number` |  |
| `left` | `number` | optional |
| `top` | `number` | optional |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Padding]` `SecretArguments=AllowedWhenUntainted`

### FrameAPITooltip:SetText

```lua
FrameAPITooltip:SetText(text, colorR, colorG, colorB, alpha, wrap)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | `ConditionalSecret` |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `alpha` | `number` | default `1`; `ConditionalSecret` |
| `wrap` | `bool` | default `false`; `ConditionalSecret` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenTainted`

## FrameAPIUnitPositionFrame

Source: [FrameAPIUnitPositionFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIUnitPositionFrameDocumentation.lua)

### FrameAPIUnitPositionFrame:AddUnit

```lua
FrameAPIUnitPositionFrame:AddUnit(unitTokenString, asset, width?, height?, r?, g?, b?, a?, sublayer?, showFacing?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitTokenString` | `cstring` |  |
| `asset` | `TextureAssetDisk` |  |
| `width` | `uiUnit` | optional |
| `height` | `uiUnit` | optional |
| `r` | `number` | optional |
| `g` | `number` | optional |
| `b` | `number` | optional |
| `a` | `number` | optional |
| `sublayer` | `number` | optional |
| `showFacing` | `bool` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIUnitPositionFrame:ClearUnits

```lua
FrameAPIUnitPositionFrame:ClearUnits()
```

### FrameAPIUnitPositionFrame:FinalizeUnits

```lua
FrameAPIUnitPositionFrame:FinalizeUnits()
```

### FrameAPIUnitPositionFrame:GetMouseOverUnits

```lua
units, ... = FrameAPIUnitPositionFrame:GetMouseOverUnits()
```

| Returns | Type | Notes |
|---|---|---|
| `units` | [`UnitTokenType`](types-2.md#enumunittokentype) | repeats (stride index 1) |

### FrameAPIUnitPositionFrame:GetPlayerPingScale

```lua
scale = FrameAPIUnitPositionFrame:GetPlayerPingScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### FrameAPIUnitPositionFrame:GetUiMapID

```lua
mapID = FrameAPIUnitPositionFrame:GetUiMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

### FrameAPIUnitPositionFrame:SetPlayerPingScale

```lua
FrameAPIUnitPositionFrame:SetPlayerPingScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIUnitPositionFrame:SetPlayerPingTexture

```lua
FrameAPIUnitPositionFrame:SetPlayerPingTexture(textureType, asset, width, height)
```

| Argument | Type | Notes |
|---|---|---|
| `textureType` | [`PingTextureType`](types.md#enumpingtexturetype) |  |
| `asset` | `FileAsset` |  |
| `width` | `uiUnit` | default `0` |
| `height` | `uiUnit` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIUnitPositionFrame:SetUiMapID

```lua
FrameAPIUnitPositionFrame:SetUiMapID(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIUnitPositionFrame:SetUnitColor

```lua
FrameAPIUnitPositionFrame:SetUnitColor(unit, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | [`UnitTokenType`](types-2.md#enumunittokentype) |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIUnitPositionFrame:StartPlayerPing

```lua
FrameAPIUnitPositionFrame:StartPlayerPing(duration, fadeDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `number` | default `0` |
| `fadeDuration` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### FrameAPIUnitPositionFrame:StopPlayerPing

```lua
FrameAPIUnitPositionFrame:StopPlayerPing()
```

## HousingCatalogSearcherAPI

Source: [HousingCatalogSearcherAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogSearcherAPIDocumentation.lua) · ObjectType `Userdata`

### HousingCatalogSearcherAPI:GetAllSearchItems

```lua
matchingEntryVariantIDs = HousingCatalogSearcherAPI:GetAllSearchItems()
```

Returns all catalog entries being searched (note these are NOT search results, this is the source collection of what's being searched)

| Returns | Type | Notes |
|---|---|---|
| `matchingEntryVariantIDs` | `table`&lt;[`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid)&gt; |  |

### HousingCatalogSearcherAPI:GetCatalogSearchResults

```lua
matchingEntryVariantIDs = HousingCatalogSearcherAPI:GetCatalogSearchResults()
```

Returns the most recent search result entries

| Returns | Type | Notes |
|---|---|---|
| `matchingEntryVariantIDs` | `table`&lt;[`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid)&gt; |  |

### HousingCatalogSearcherAPI:GetEditorModeContext

```lua
editorModeContext? = HousingCatalogSearcherAPI:GetEditorModeContext()
```

| Returns | Type | Notes |
|---|---|---|
| `editorModeContext` | [`HouseEditorMode`](types.md#enumhouseeditormode) | nilable |

### HousingCatalogSearcherAPI:GetFilteredCategoryID

```lua
categoryID? = HousingCatalogSearcherAPI:GetFilteredCategoryID()
```

| Returns | Type | Notes |
|---|---|---|
| `categoryID` | `number` | nilable |

### HousingCatalogSearcherAPI:GetFilteredSubcategoryID

```lua
subcategoryID? = HousingCatalogSearcherAPI:GetFilteredSubcategoryID()
```

| Returns | Type | Notes |
|---|---|---|
| `subcategoryID` | `number` | nilable |

### HousingCatalogSearcherAPI:GetFilterTagStatus

```lua
active = HousingCatalogSearcherAPI:GetFilterTagStatus(groupID, tagID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `tagID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:GetNumSearchItems

```lua
numSearchItems = HousingCatalogSearcherAPI:GetNumSearchItems()
```

Returns the total number of entries being searched through

| Returns | Type | Notes |
|---|---|---|
| `numSearchItems` | `number` |  |

### HousingCatalogSearcherAPI:GetSearchCount

```lua
searchCount = HousingCatalogSearcherAPI:GetSearchCount()
```

Returns the total number of owned instances across all most recent search result entries

| Returns | Type | Notes |
|---|---|---|
| `searchCount` | `number` |  |

### HousingCatalogSearcherAPI:GetSearchText

```lua
searchText? = HousingCatalogSearcherAPI:GetSearchText()
```

| Returns | Type | Notes |
|---|---|---|
| `searchText` | `string` | nilable |

### HousingCatalogSearcherAPI:GetSortType

```lua
sortType = HousingCatalogSearcherAPI:GetSortType()
```

| Returns | Type | Notes |
|---|---|---|
| `sortType` | [`HousingCatalogSortType`](types.md#enumhousingcatalogsorttype) |  |

### HousingCatalogSearcherAPI:IsAllowedIndoorsActive

```lua
isActive = HousingCatalogSearcherAPI:IsAllowedIndoorsActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### HousingCatalogSearcherAPI:IsAllowedOutdoorsActive

```lua
isActive = HousingCatalogSearcherAPI:IsAllowedOutdoorsActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### HousingCatalogSearcherAPI:IsBaseVariantOnlyActive

```lua
isActive = HousingCatalogSearcherAPI:IsBaseVariantOnlyActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### HousingCatalogSearcherAPI:IsCollectedActive

```lua
isActive = HousingCatalogSearcherAPI:IsCollectedActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### HousingCatalogSearcherAPI:IsCustomizableOnlyActive

```lua
isActive = HousingCatalogSearcherAPI:IsCustomizableOnlyActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### HousingCatalogSearcherAPI:IsFirstAcquisitionBonusOnlyActive

```lua
isActive = HousingCatalogSearcherAPI:IsFirstAcquisitionBonusOnlyActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### HousingCatalogSearcherAPI:IsSearchInProgress

```lua
isSearchInProgress = HousingCatalogSearcherAPI:IsSearchInProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `isSearchInProgress` | `bool` |  |

### HousingCatalogSearcherAPI:IsStoredOnlyActive

```lua
isActive = HousingCatalogSearcherAPI:IsStoredOnlyActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### HousingCatalogSearcherAPI:IsUncollectedActive

```lua
isActive = HousingCatalogSearcherAPI:IsUncollectedActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### HousingCatalogSearcherAPI:RunSearch

```lua
HousingCatalogSearcherAPI:RunSearch()
```

Run search with all current param values

### HousingCatalogSearcherAPI:SetAllInFilterTagGroup

```lua
HousingCatalogSearcherAPI:SetAllInFilterTagGroup(groupID, active)
```

Set the toggle state of all filter tags within a specific group; If active, only entries that match Any of the tags in the group will be included in search results

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetAllowedIndoors

```lua
HousingCatalogSearcherAPI:SetAllowedIndoors(isActive)
```

Search parameter; If true, entries that can be placed in house interiors will be included in the search; Note many decor objects can be placed both indoors and outdoors, so having only this toggled on may still include decor that can also be placed outdoors

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetAllowedOutdoors

```lua
HousingCatalogSearcherAPI:SetAllowedOutdoors(isActive)
```

Search parameter; If true, entries that can be placed outside in plots will be included in the search; Note many decor objects can be placed both indoors and outdoors, so having only this toggled on may still include decor that can also be placed indoors

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetAutoUpdateOnParamChanges

```lua
HousingCatalogSearcherAPI:SetAutoUpdateOnParamChanges(autoUpdateActive)
```

If true, searcher automatically updates results whenever search param values are changed

| Argument | Type | Notes |
|---|---|---|
| `autoUpdateActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetBaseVariantOnly

```lua
HousingCatalogSearcherAPI:SetBaseVariantOnly(isActive)
```

Search parameter; If true, only the base variant of each decor entry will be included

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetCollected

```lua
HousingCatalogSearcherAPI:SetCollected(isActive)
```

Search parameter; If true, includes all owned entries, including those that are in storage OR placed in an owned house or plot; See IsStoredOnlyActive for a more exclusive toggle

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetCustomizableOnly

```lua
HousingCatalogSearcherAPI:SetCustomizableOnly(isActive)
```

Search parameter; If true, catalog entries that cannot be customized (ie dyed) will be excluded from the search

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetEditorModeContext

```lua
HousingCatalogSearcherAPI:SetEditorModeContext(editorModeContext?)
```

Search parameter; If set, limits search results to only entries that are used/valid in the specified editor mode

| Argument | Type | Notes |
|---|---|---|
| `editorModeContext` | [`HouseEditorMode`](types.md#enumhouseeditormode) | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetFilteredCategoryID

```lua
HousingCatalogSearcherAPI:SetFilteredCategoryID(categoryID?)
```

Search parameter; If set, limits search results to only those within the specified category

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetFilteredSubcategoryID

```lua
HousingCatalogSearcherAPI:SetFilteredSubcategoryID(subcategoryID?)
```

Search parameter; If set, limits search results to only those within the specified subcategory

| Argument | Type | Notes |
|---|---|---|
| `subcategoryID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetFilterTagStatus

```lua
HousingCatalogSearcherAPI:SetFilterTagStatus(groupID, tagID, active)
```

Set the toggle state of a single filter tag within a specific group

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `tagID` | `number` |  |
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetFirstAcquisitionBonusOnly

```lua
HousingCatalogSearcherAPI:SetFirstAcquisitionBonusOnly(isActive)
```

Search parameter; If true, excludes any entries that do not reward house xp when acquired for the first time

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetResultsUpdatedCallback

```lua
HousingCatalogSearcherAPI:SetResultsUpdatedCallback(callback)
```

| Argument | Type | Notes |
|---|---|---|
| `callback` | [`HousingCatalogSearchResultsUpdatedCallback`](types-2.md#housingcatalogsearchresultsupdatedcallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetSearchText

```lua
HousingCatalogSearcherAPI:SetSearchText(searchText?)
```

Search parameter; If set, multiple text fields are checked for instances of the text, including name, category, subcategory, and data tags

| Argument | Type | Notes |
|---|---|---|
| `searchText` | `string` | optional; Supports advanced search tokens ('"' '-' and '\|'), case and accent insensitive; Set nil to clear out the search text |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetSortType

```lua
HousingCatalogSearcherAPI:SetSortType(sortType)
```

| Argument | Type | Notes |
|---|---|---|
| `sortType` | [`HousingCatalogSortType`](types.md#enumhousingcatalogsorttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetStoredOnly

```lua
HousingCatalogSearcherAPI:SetStoredOnly(isActive)
```

Search parameter; If true, only entries that you have instances of available in storage will be included; This does not include entries that you own but have all been placed in a house; See IsCollectedActive for param that includes placed entries

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:SetUncollected

```lua
HousingCatalogSearcherAPI:SetUncollected(isActive)
```

Search parameter; If true, includes entries that are not owned, meaning not available in storage nor placed in any owned houses or plots

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:ToggleAllowedIndoors

```lua
HousingCatalogSearcherAPI:ToggleAllowedIndoors()
```

### HousingCatalogSearcherAPI:ToggleAllowedOutdoors

```lua
HousingCatalogSearcherAPI:ToggleAllowedOutdoors()
```

### HousingCatalogSearcherAPI:ToggleBaseVariantOnly

```lua
HousingCatalogSearcherAPI:ToggleBaseVariantOnly()
```

### HousingCatalogSearcherAPI:ToggleCollected

```lua
HousingCatalogSearcherAPI:ToggleCollected()
```

### HousingCatalogSearcherAPI:ToggleCustomizableOnly

```lua
HousingCatalogSearcherAPI:ToggleCustomizableOnly()
```

### HousingCatalogSearcherAPI:ToggleFilterTag

```lua
HousingCatalogSearcherAPI:ToggleFilterTag(groupID, tagID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `tagID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingCatalogSearcherAPI:ToggleFirstAcquisitionBonusOnly

```lua
HousingCatalogSearcherAPI:ToggleFirstAcquisitionBonusOnly()
```

### HousingCatalogSearcherAPI:ToggleStoredOnly

```lua
HousingCatalogSearcherAPI:ToggleStoredOnly()
```

### HousingCatalogSearcherAPI:ToggleUncollected

```lua
HousingCatalogSearcherAPI:ToggleUncollected()
```

## HousingFixturePointFrameAPI

Source: [HousingFixturePointFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingFixturePointFrameAPIDocumentation.lua)

### HousingFixturePointFrameAPI:HasAttachedFixture

```lua
hasAttachedFixture = HousingFixturePointFrameAPI:HasAttachedFixture()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAttachedFixture` | `bool` |  |

### HousingFixturePointFrameAPI:IsSelected

```lua
isSelected = HousingFixturePointFrameAPI:IsSelected()
```

| Returns | Type | Notes |
|---|---|---|
| `isSelected` | `bool` |  |

### HousingFixturePointFrameAPI:IsValid

```lua
isValid = HousingFixturePointFrameAPI:IsValid()
```

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### HousingFixturePointFrameAPI:Select

```lua
HousingFixturePointFrameAPI:Select()
```

### HousingFixturePointFrameAPI:SetUpdateCallback

```lua
HousingFixturePointFrameAPI:SetUpdateCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`FixturePointUpdatedCallback`](types-2.md#fixturepointupdatedcallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## HousingLayoutPinFrameAPI

Source: [HousingLayoutPinFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutPinFrameAPIDocumentation.lua)

### HousingLayoutPinFrameAPI:CanMove

```lua
moveRestriction = HousingLayoutPinFrameAPI:CanMove()
```

| Returns | Type | Notes |
|---|---|---|
| `moveRestriction` | [`HousingLayoutRestriction`](types.md#enumhousinglayoutrestriction) |  |

### HousingLayoutPinFrameAPI:CanRemove

```lua
removalRestriction = HousingLayoutPinFrameAPI:CanRemove()
```

| Returns | Type | Notes |
|---|---|---|
| `removalRestriction` | [`HousingLayoutRestriction`](types.md#enumhousinglayoutrestriction) |  |

### HousingLayoutPinFrameAPI:CanRotate

```lua
rotateRestriction = HousingLayoutPinFrameAPI:CanRotate()
```

| Returns | Type | Notes |
|---|---|---|
| `rotateRestriction` | [`HousingLayoutRestriction`](types.md#enumhousinglayoutrestriction) |  |

### HousingLayoutPinFrameAPI:Drag

```lua
HousingLayoutPinFrameAPI:Drag(isAccessible)
```

| Argument | Type | Notes |
|---|---|---|
| `isAccessible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### HousingLayoutPinFrameAPI:GetDoorConnectionInfo

```lua
connectionInfo? = HousingLayoutPinFrameAPI:GetDoorConnectionInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `connectionInfo` | [`DoorConnectionInfo`](types.md#doorconnectioninfo) | nilable |

### HousingLayoutPinFrameAPI:GetPinType

```lua
type = HousingLayoutPinFrameAPI:GetPinType()
```

| Returns | Type | Notes |
|---|---|---|
| `type` | [`HousingLayoutPinType`](types.md#enumhousinglayoutpintype) |  |

### HousingLayoutPinFrameAPI:GetRoomGUID

```lua
roomGUID = HousingLayoutPinFrameAPI:GetRoomGUID()
```

| Returns | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

### HousingLayoutPinFrameAPI:GetRoomName

```lua
name? = HousingLayoutPinFrameAPI:GetRoomName()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` | nilable |

### HousingLayoutPinFrameAPI:IsAnyPartOfRoomSelected

```lua
isSelected = HousingLayoutPinFrameAPI:IsAnyPartOfRoomSelected()
```

Returns true if this pin's associated room, or anything attached to it, is selected. Ex: If pin is for a door, returns true if its room, or any other doors on that room, are selected

| Returns | Type | Notes |
|---|---|---|
| `isSelected` | `bool` |  |

### HousingLayoutPinFrameAPI:IsConnectedToDraggingRoom

```lua
isConnectedToDraggingRoom = HousingLayoutPinFrameAPI:IsConnectedToDraggingRoom()
```

| Returns | Type | Notes |
|---|---|---|
| `isConnectedToDraggingRoom` | `bool` |  |

### HousingLayoutPinFrameAPI:IsOccupiedDoor

```lua
isOccupied? = HousingLayoutPinFrameAPI:IsOccupiedDoor()
```

Will be nil if pin is not a Door

| Returns | Type | Notes |
|---|---|---|
| `isOccupied` | `bool` | nilable |

### HousingLayoutPinFrameAPI:IsPartOfDraggingRoom

```lua
isPartOfDraggingRoom = HousingLayoutPinFrameAPI:IsPartOfDraggingRoom()
```

| Returns | Type | Notes |
|---|---|---|
| `isPartOfDraggingRoom` | `bool` |  |

### HousingLayoutPinFrameAPI:IsSelected

```lua
isSelected = HousingLayoutPinFrameAPI:IsSelected()
```

Returns true if this pin's object is itself selected; See IsAnyPartOfRoomSelected for a broader Selected check

| Returns | Type | Notes |
|---|---|---|
| `isSelected` | `bool` |  |

### HousingLayoutPinFrameAPI:IsValid

```lua
isValid = HousingLayoutPinFrameAPI:IsValid()
```

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### HousingLayoutPinFrameAPI:IsValidForSelectedFloorplan

```lua
isValid = HousingLayoutPinFrameAPI:IsValidForSelectedFloorplan()
```

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### HousingLayoutPinFrameAPI:Select

```lua
HousingLayoutPinFrameAPI:Select()
```

### HousingLayoutPinFrameAPI:SetUpdateCallback

```lua
HousingLayoutPinFrameAPI:SetUpdateCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PinUpdatedCallback`](types-2.md#pinupdatedcallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## LuaColorCurveObjectAPI

Source: [LuaColorCurveObjectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaColorCurveObjectAPIDocumentation.lua) · ObjectType `Userdata`

### LuaColorCurveObjectAPI:AddPoint

```lua
LuaColorCurveObjectAPI:AddPoint(x, y)
```

Adds a single point to the curve.

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaColorCurveObjectAPI:ClearPoints

```lua
LuaColorCurveObjectAPI:ClearPoints()
```

Removes all points from the curve. Evaluating an empty curve always yields a zero value.

### LuaColorCurveObjectAPI:Copy

```lua
curve = LuaColorCurveObjectAPI:Copy()
```

Returns a new copy of this curve.

| Returns | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |

Flags: `ReturnsNeverSecret`

### LuaColorCurveObjectAPI:Evaluate

```lua
y = LuaColorCurveObjectAPI:Evaluate(x)
```

Returns a calculated color value from the configured curve points.

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `y` | `colorRGBA` (`ColorMixin`) |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### LuaColorCurveObjectAPI:EvaluateUnpacked

```lua
yR, yG, yB, yA = LuaColorCurveObjectAPI:EvaluateUnpacked(x)
```

Returns an unpacked calculated color value from the configured curve points.

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `yR` | `number` |  |
| `yG` | `number` |  |
| `yB` | `number` |  |
| `yA` | `number` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### LuaColorCurveObjectAPI:GetPoint

```lua
point? = LuaColorCurveObjectAPI:GetPoint(index)
```

Returns the vector for an individual point index on the curve.

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `point` | [`LuaColorCurvePoint`](types-2.md#luacolorcurvepoint) | nilable |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### LuaColorCurveObjectAPI:GetPointCount

```lua
count = LuaColorCurveObjectAPI:GetPointCount()
```

Returns the total number of points on the curve.

| Returns | Type | Notes |
|---|---|---|
| `count` | `size` |  |

### LuaColorCurveObjectAPI:GetPoints

```lua
point = LuaColorCurveObjectAPI:GetPoints()
```

Returns the vectors for all points on the curve.

| Returns | Type | Notes |
|---|---|---|
| `point` | `table`&lt;[`LuaColorCurvePoint`](types-2.md#luacolorcurvepoint)&gt; |  |

### LuaColorCurveObjectAPI:RemovePoint

```lua
LuaColorCurveObjectAPI:RemovePoint(index)
```

Removes a single point from the curve. Raises an error if the supplied point index is out of range.

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaColorCurveObjectAPI:SetPoints

```lua
LuaColorCurveObjectAPI:SetPoints(point)
```

Replaces all points on the curve.

| Argument | Type | Notes |
|---|---|---|
| `point` | `table`&lt;[`LuaColorCurvePoint`](types-2.md#luacolorcurvepoint)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaColorCurveObjectAPI:SetToDefaults

```lua
LuaColorCurveObjectAPI:SetToDefaults()
```

Resets all state on the curve, and clears the secret values flag.

## LuaCurveObjectAPI

Source: [LuaCurveObjectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaCurveObjectAPIDocumentation.lua) · ObjectType `Userdata`

### LuaCurveObjectAPI:AddPoint

```lua
LuaCurveObjectAPI:AddPoint(pointX, pointY)
```

Adds a single point to the curve.

| Argument | Type | Notes |
|---|---|---|
| `pointX` | `number` |  |
| `pointY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaCurveObjectAPI:ClearPoints

```lua
LuaCurveObjectAPI:ClearPoints()
```

Removes all points from the curve. Evaluating an empty curve always yields a zero value.

### LuaCurveObjectAPI:Copy

```lua
curve = LuaCurveObjectAPI:Copy()
```

Returns a new copy of this curve.

| Returns | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

Flags: `ReturnsNeverSecret`

### LuaCurveObjectAPI:Evaluate

```lua
y = LuaCurveObjectAPI:Evaluate(x)
```

Returns a calculated 'y' value from the configured curve points.

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `y` | `number` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### LuaCurveObjectAPI:GetPoint

```lua
point? = LuaCurveObjectAPI:GetPoint(index)
```

Returns the vector for an individual point index on the curve.

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `point` | `vector2` (`Vector2DMixin`) | nilable |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### LuaCurveObjectAPI:GetPointCount

```lua
count = LuaCurveObjectAPI:GetPointCount()
```

Returns the total number of points on the curve.

| Returns | Type | Notes |
|---|---|---|
| `count` | `size` |  |

### LuaCurveObjectAPI:GetPoints

```lua
point = LuaCurveObjectAPI:GetPoints()
```

Returns the vectors for all points on the curve.

| Returns | Type | Notes |
|---|---|---|
| `point` | `table`&lt;`vector2`&gt; |  |

### LuaCurveObjectAPI:RemovePoint

```lua
LuaCurveObjectAPI:RemovePoint(index)
```

Removes a single point from the curve. Raises an error if the supplied point index is out of range.

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaCurveObjectAPI:SetPoints

```lua
LuaCurveObjectAPI:SetPoints(point)
```

Replaces all points on the curve.

| Argument | Type | Notes |
|---|---|---|
| `point` | `table`&lt;`vector2`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaCurveObjectAPI:SetToDefaults

```lua
LuaCurveObjectAPI:SetToDefaults()
```

Resets all state on the curve, and clears the secret values flag.

## LuaCurveObjectBaseAPI

Source: [LuaCurveObjectBaseAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaCurveObjectBaseAPIDocumentation.lua) · ObjectType `Userdata`

### LuaCurveObjectBaseAPI:GetType

```lua
curveType = LuaCurveObjectBaseAPI:GetType()
```

Returns the configured type of the curve.

| Returns | Type | Notes |
|---|---|---|
| `curveType` | [`LuaCurveType`](types.md#enumluacurvetype) |  |

### LuaCurveObjectBaseAPI:HasSecretValues

```lua
hasSecretValues = LuaCurveObjectBaseAPI:HasSecretValues()
```

Returns true if the curve has been configured with any secret values. Curves with secret values always produce secret results when evaluated.

| Returns | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `ReturnsNeverSecret`

### LuaCurveObjectBaseAPI:SetType

```lua
LuaCurveObjectBaseAPI:SetType(type)
```

Changes the evaluation type of the curve.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`LuaCurveType`](types.md#enumluacurvetype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## LuaDurationClockObjectAPI

Source: [LuaDurationClockObjectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaDurationClockAPIDocumentation.lua) · ObjectType `Userdata`

### LuaDurationClockObjectAPI:GetTime

```lua
time = LuaDurationClockObjectAPI:GetTime()
```

Returns the current time value represented by this clock.

| Returns | Type | Notes |
|---|---|---|
| `time` | `FrameTime` |  |

## LuaDurationManualClockAPI

Source: [LuaDurationManualClockAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaDurationManualClockAPIDocumentation.lua) · ObjectType `Userdata`

### LuaDurationManualClockAPI:AdvanceTime

```lua
LuaDurationManualClockAPI:AdvanceTime(delta)
```

Advances the clock by a specified number of seconds.

| Argument | Type | Notes |
|---|---|---|
| `delta` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationManualClockAPI:ResetTime

```lua
LuaDurationManualClockAPI:ResetTime()
```

Resets the clock to a zero time value.

### LuaDurationManualClockAPI:RewindTime

```lua
LuaDurationManualClockAPI:RewindTime(delta)
```

Rewinds the clock by a specified number of seconds.

| Argument | Type | Notes |
|---|---|---|
| `delta` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationManualClockAPI:SetTime

```lua
LuaDurationManualClockAPI:SetTime(time)
```

Sets the current clock timestamp to a given value.

| Argument | Type | Notes |
|---|---|---|
| `time` | `FrameTime` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## LuaDurationObjectAPI

Source: [LuaDurationObjectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaDurationObjectAPIDocumentation.lua) · ObjectType `Userdata`

### LuaDurationObjectAPI:Assign

```lua
LuaDurationObjectAPI:Assign(other)
```

Copies another duration object and assigns it to this one.

| Argument | Type | Notes |
|---|---|---|
| `other` | `LuaDurationObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:Copy

```lua
copy = LuaDurationObjectAPI:Copy()
```

Returns a copy of this duration object.

| Returns | Type | Notes |
|---|---|---|
| `copy` | `LuaDurationObject` |  |

Flags: `ReturnsNeverSecret`

### LuaDurationObjectAPI:EvaluateElapsedDuration

```lua
result = LuaDurationObjectAPI:EvaluateElapsedDuration(curve, modifier)
```

Calculates the elapsed duration in seconds and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret` `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:EvaluateElapsedPercent

```lua
result = LuaDurationObjectAPI:EvaluateElapsedPercent(curve, modifier)
```

Calculates the elapsed duration as a percentage value and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret` `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:EvaluateRemainingDuration

```lua
result = LuaDurationObjectAPI:EvaluateRemainingDuration(curve, modifier)
```

Calculates the remaining duration in seconds and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret` `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:EvaluateRemainingPercent

```lua
result = LuaDurationObjectAPI:EvaluateRemainingPercent(curve, modifier)
```

Calculates the remaining duration as a percentage value and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret` `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:EvaluateTotalDuration

```lua
result = LuaDurationObjectAPI:EvaluateTotalDuration(curve, modifier)
```

Calculates the total duration in seconds and evaluates it against a supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretWhenCurveSecret` `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:FormatElapsedDuration

```lua
formatted = LuaDurationObjectAPI:FormatElapsedDuration(formatter, modifier)
```

Formats the elapsed duration of this object to a string.

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` |  |
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `formatted` | `string` |  |

Flags: `SecretWhenNumericFormatterSecret` `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:FormatRemainingDuration

```lua
formatted = LuaDurationObjectAPI:FormatRemainingDuration(formatter, modifier)
```

Formats the remaining duration of this object to a string.

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` |  |
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `formatted` | `string` |  |

Flags: `SecretWhenNumericFormatterSecret` `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:FormatTotalDuration

```lua
formatted = LuaDurationObjectAPI:FormatTotalDuration(formatter, modifier)
```

Formats the total duration of this object to a string.

| Argument | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` |  |
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `formatted` | `string` |  |

Flags: `SecretWhenNumericFormatterSecret` `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:GetClock

```lua
clock? = LuaDurationObjectAPI:GetClock()
```

Returns the clock source used by this object.

| Returns | Type | Notes |
|---|---|---|
| `clock` | `LuaDurationClock` | nilable; If nil, the duration object is using an internal default clock source equivalent to GetTime(). |

### LuaDurationObjectAPI:GetClockTime

```lua
clockTime = LuaDurationObjectAPI:GetClockTime()
```

Returns the current time of the clock source used by this object.

| Returns | Type | Notes |
|---|---|---|
| `clockTime` | `FrameTime` |  |

### LuaDurationObjectAPI:GetElapsedDuration

```lua
elapsedDuration = LuaDurationObjectAPI:GetElapsedDuration(modifier)
```

Calculates the elapsed duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `elapsedDuration` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:GetElapsedPercent

```lua
elapsedPercent = LuaDurationObjectAPI:GetElapsedPercent(modifier)
```

Calculates the elapsed duration as a percentage value.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `elapsedPercent` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:GetEndTime

```lua
endTime = LuaDurationObjectAPI:GetEndTime(modifier)
```

Calculates the end time of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `endTime` | `FrameTime` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:GetModRate

```lua
modRate = LuaDurationObjectAPI:GetModRate()
```

Returns the divisor used to convert a duration from real time to base time.

| Returns | Type | Notes |
|---|---|---|
| `modRate` | `number` |  |

### LuaDurationObjectAPI:GetRemainingDuration

```lua
remainingDuration = LuaDurationObjectAPI:GetRemainingDuration(modifier)
```

Calculates the remaining duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `remainingDuration` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:GetRemainingPercent

```lua
remainingPercent = LuaDurationObjectAPI:GetRemainingPercent(modifier)
```

Calculates the remaining duration as a percentage value.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `remainingPercent` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:GetStartTime

```lua
startTime = LuaDurationObjectAPI:GetStartTime(modifier)
```

Calculates the start time of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `FrameTime` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:GetTotalDuration

```lua
totalDuration = LuaDurationObjectAPI:GetTotalDuration(modifier)
```

Calculates the total duration of the stored time span.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `totalDuration` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:HasExpired

```lua
hasExpired = LuaDurationObjectAPI:HasExpired(modifier)
```

Returns true once the duration has reached its end time.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `hasExpired` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:HasSecretValues

```lua
hasSecretValues = LuaDurationObjectAPI:HasSecretValues()
```

Returns true if the duration has been configured with any secret values.

| Returns | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `ReturnsNeverSecret`

### LuaDurationObjectAPI:HasStarted

```lua
hasStarted = LuaDurationObjectAPI:HasStarted(modifier)
```

Returns true once the duration has reached its start time.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `hasStarted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:IsActive

```lua
isActive = LuaDurationObjectAPI:IsActive(modifier)
```

Returns true while the duration is at or after its start time and before its end time.

| Argument | Type | Notes |
|---|---|---|
| `modifier` | [`DurationTimeModifier`](types.md#enumdurationtimemodifier) | default `"RealTime"` |

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:IsZero

```lua
isZero = LuaDurationObjectAPI:IsZero()
```

Returns true if the duration object is measuring a zero duration time span.

| Returns | Type | Notes |
|---|---|---|
| `isZero` | `bool` |  |

### LuaDurationObjectAPI:Reset

```lua
LuaDurationObjectAPI:Reset()
```

Resets the duration object to represent a zero duration time span.

### LuaDurationObjectAPI:SetClock

```lua
LuaDurationObjectAPI:SetClock(clock?)
```

Configures the clock source used by this object.

| Argument | Type | Notes |
|---|---|---|
| `clock` | `LuaDurationClock` | optional; If nil, the duration object will use an internal default clock source equivalent to GetTime(). |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:SetTimeFromEnd

```lua
LuaDurationObjectAPI:SetTimeFromEnd(endTime, duration, modRate)
```

Configures the duration object to represent an end time and a duration.

| Argument | Type | Notes |
|---|---|---|
| `endTime` | `FrameTime` |  |
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1`; Optional divisor for converting this time span to a base time. |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:SetTimeFromStart

```lua
LuaDurationObjectAPI:SetTimeFromStart(startTime, duration, modRate)
```

Configures the duration object to represent a start time and a duration.

| Argument | Type | Notes |
|---|---|---|
| `startTime` | `FrameTime` |  |
| `duration` | `Seconds` |  |
| `modRate` | `number` | default `1`; Optional divisor for converting this time span to a base time. |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:SetTimeSpan

```lua
LuaDurationObjectAPI:SetTimeSpan(startTime, endTime)
```

Configures the duration object to represent a fixed start and end time span. If the end time is earlier than the start time, the duration will clamp to zero.

| Argument | Type | Notes |
|---|---|---|
| `startTime` | `FrameTime` |  |
| `endTime` | `FrameTime` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaDurationObjectAPI:SetToDefaults

```lua
LuaDurationObjectAPI:SetToDefaults()
```

Resets all state on the duration, and clears the secret values flag.

## LuaLocaleContextAPI

Source: [LuaLocaleContextAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaLocaleContextAPIDocumentation.lua) · ObjectType `Userdata`

### LuaLocaleContextAPI:CompareStrings

```lua
result = LuaLocaleContextAPI:CompareStrings(left, right, strength)
```

Compares two UTF-8 strings using the options specified on a collator.

| Argument | Type | Notes |
|---|---|---|
| `left` | `cstring` | The first UTF-8 string passed to collation comparison. |
| `right` | `cstring` | The second UTF-8 string passed to collation comparison. |
| `strength` | [`CollationStrength`](types.md#enumcollationstrength) | The comparison level used by the collator for ordering and equality. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | The comparison result: less than, equal to, or greater than zero. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:FindBreaks

```lua
byteOffsets = LuaLocaleContextAPI:FindBreaks(text, breakType)
```

Opens a break iterator for locating text boundaries in the context locale.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose boundary offsets are requested. |
| `breakType` | [`BreakType`](types.md#enumbreaktype) | The break iterator kind to use for boundary analysis. |

| Returns | Type | Notes |
|---|---|---|
| `byteOffsets` | `table`&lt;`luaIndex`&gt; | The native UTF-8 string indices for the text boundaries (returned with 1-based indexes for lua convenience). |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:FindStringMatches

```lua
byteOffsets = LuaLocaleContextAPI:FindStringMatches(text, pattern, strength)
```

Creates a string search iterator using a collator and returns every match position.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text scanned by the string search iterator. |
| `pattern` | `cstring` | The UTF-8 pattern whose collation-aware matches are returned. |
| `strength` | [`CollationStrength`](types.md#enumcollationstrength) | The comparison level used by the collator while searching for matches. |

| Returns | Type | Notes |
|---|---|---|
| `byteOffsets` | `table`&lt;`luaIndex`&gt; | The UTF-8 byte offsets of matches in the text (returned with 1-based indexes for lua convenience). |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:FoldCase

```lua
result = LuaLocaleContextAPI:FoldCase(text)
```

Case-folds the characters in a string; case-folding is locale-independent and not context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text converted with locale-independent case folding. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The case-folded string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:FormatCurrency

```lua
result = LuaLocaleContextAPI:FormatCurrency(number, currencyCode)
```

Formats a double as a localized currency value using the provided ISO 4217 currency code.

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` | The double value formatted by the locale currency formatter. |
| `currencyCode` | `cstring` | The 3-letter null-terminated ISO 4217 currency code for currency formatting. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The localized currency text produced by the formatter. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:FormatDate

```lua
result = LuaLocaleContextAPI:FormatDate(unixTimeSeconds, style, timeZone)
```

Formats Unix time as localized date text using locale date patterns, symbols, style, and optional time zone.

| Argument | Type | Notes |
|---|---|---|
| `unixTimeSeconds` | `number` | The date as seconds since the Unix epoch; this API converts it to milliseconds. |
| `style` | [`DateTimeStyle`](types.md#enumdatetimestyle) | The date format length; None omits the date portion. |
| `timeZone` | `cstring` | The time zone ID applied to the formatter; empty strings keep the formatter default. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The formatted date string. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:FormatDateTime

```lua
result = LuaLocaleContextAPI:FormatDateTime(unixTimeSeconds, dateStyle, timeStyle, timeZone)
```

Formats Unix time as localized date and time text using locale patterns, symbols, styles, and optional time zone.

| Argument | Type | Notes |
|---|---|---|
| `unixTimeSeconds` | `number` | The date and time as seconds since the Unix epoch; this API converts it to milliseconds. |
| `dateStyle` | [`DateTimeStyle`](types.md#enumdatetimestyle) | The date format length; None omits the date portion. |
| `timeStyle` | [`DateTimeStyle`](types.md#enumdatetimestyle) | The time format length; None omits the time portion. |
| `timeZone` | `cstring` | The time zone ID applied to the formatter; empty strings keep the formatter default. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The formatted date and time string. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:FormatNumber

```lua
result = LuaLocaleContextAPI:FormatNumber(number, style)
```

Formats a double with locale number formatting using locale symbols, grouping, and the selected non-currency style.

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` | The double value formatted according to the selected number formatter. |
| `style` | [`NumberStyle`](types.md#enumnumberstyle) | The number style to format with; Currency is not accepted here, use FormatCurrency instead. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The localized number text produced by the formatter. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:FormatTime

```lua
result = LuaLocaleContextAPI:FormatTime(unixTimeSeconds, style, timeZone)
```

Formats Unix time as localized time text using locale time patterns, symbols, style, and optional time zone.

| Argument | Type | Notes |
|---|---|---|
| `unixTimeSeconds` | `number` | The time as seconds since the Unix epoch; this API converts it to milliseconds. |
| `style` | [`DateTimeStyle`](types.md#enumdatetimestyle) | The time format length; None omits the time portion. |
| `timeZone` | `cstring` | The time zone ID applied to the formatter; empty strings keep the formatter default. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The formatted time string. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:GetCurrencyName

```lua
result = LuaLocaleContextAPI:GetCurrencyName(currencyCode, style)
```

Returns the display name for a currency in the context locale.

| Argument | Type | Notes |
|---|---|---|
| `currencyCode` | `cstring` | The null-terminated 3-letter ISO 4217 currency code. |
| `style` | [`CurrencyNameStyle`](types.md#enumcurrencynamestyle) | The selector for which kind of currency name to return. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The display string for the currency, or the currency code itself if no localized name is available. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:GetDisplayName

```lua
result = LuaLocaleContextAPI:GetDisplayName(displayLocale)
```

Gets a display name suitable for the specified locale.

| Argument | Type | Notes |
|---|---|---|
| `displayLocale` | `cstring` | The locale whose language conventions are used for the display name |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The displayable name for the locale. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:GetLocale

```lua
result = LuaLocaleContextAPI:GetLocale()
```

Gets the locale used by this locale context.

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The locale ID of this locale context. |

### LuaLocaleContextAPI:GetSortKey

```lua
result = LuaLocaleContextAPI:GetSortKey(text, strength)
```

Transforms a string into a collation sort key.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text converted into collation sort-key bytes. |
| `strength` | [`CollationStrength`](types.md#enumcollationstrength) | The comparison level used by the collator; lower strengths ignore later-level differences. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The sort key bytes excluding the terminating zero byte. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:Length

```lua
result = LuaLocaleContextAPI:Length(text)
```

Counts character break boundaries in UTF-8 text.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text counted by character break iteration. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | The number of character boundaries minus the initial boundary. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:ParseCurrency

```lua
result = LuaLocaleContextAPI:ParseCurrency(text)
```

Parses an entire localized currency string into a double amount and ISO 4217 currency code.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The localized currency text to parse for both amount and ISO 4217 code. |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CurrencyParseResult`](types.md#currencyparseresult) | The numeric amount and ISO 4217 currency code parsed from the localized currency text. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:ParseNumber

```lua
result = LuaLocaleContextAPI:ParseNumber(text, style)
```

Parses an entire localized number string into a double using the selected non-currency number formatter.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The localized numeric text to parse with the selected style. |
| `style` | [`NumberStyle`](types.md#enumnumberstyle) | The number style to parse with; Currency is not accepted here, use ParseCurrency instead. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | The numeric value parsed from the localized number text. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:SelectPlural

```lua
result = LuaLocaleContextAPI:SelectPlural(number, pluralType)
```

Returns the keyword of the first plural rule that applies to a number.

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` | The number for which the plural rule has to be determined. |
| `pluralType` | [`PluralType`](types.md#enumpluraltype) | The plural rule type, cardinal or ordinal. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The plural keyword for the rule that applies to the number. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:SetLocale

```lua
success = LuaLocaleContextAPI:SetLocale(locale)
```

Sets the locale used by this locale context.

| Argument | Type | Notes |
|---|---|---|
| `locale` | `cstring` | The locale ID used by subsequent locale context calls. |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` | True if the locale was updated. |

Flags: `SecretArguments=AllowedWhenUntainted`

### LuaLocaleContextAPI:ToLower

```lua
result = LuaLocaleContextAPI:ToLower(text)
```

Lowercases the characters in a string; casing is locale-dependent and context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose characters are lowercased. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The lowercased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:ToTitle

```lua
result = LuaLocaleContextAPI:ToTitle(text)
```

Titlecases a string using titlecase positions determined by the default Unicode algorithm.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose titlecase positions are mapped. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The titlecased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:ToUpper

```lua
result = LuaLocaleContextAPI:ToUpper(text)
```

Uppercases the characters in a string; casing is locale-dependent and context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose characters are uppercased. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The uppercased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### LuaLocaleContextAPI:TransformLocale

```lua
result = LuaLocaleContextAPI:TransformLocale(transform)
```

Applies a locale transform to the context locale and returns the transformed locale string.

| Argument | Type | Notes |
|---|---|---|
| `transform` | [`LocaleTransform`](types.md#enumlocaletransform) | The locale transform to apply. |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | The transformed locale string. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

## MinimapFrameAPI

Source: [MinimapFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapFrameAPIDocumentation.lua)

### MinimapFrameAPI:GetPingPosition

```lua
positionX, positionY = MinimapFrameAPI:GetPingPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |

### MinimapFrameAPI:GetZoom

```lua
zoomFactor = MinimapFrameAPI:GetZoom()
```

| Returns | Type | Notes |
|---|---|---|
| `zoomFactor` | `number` |  |

### MinimapFrameAPI:GetZoomLevels

```lua
zoomLevels = MinimapFrameAPI:GetZoomLevels()
```

| Returns | Type | Notes |
|---|---|---|
| `zoomLevels` | `number` |  |

### MinimapFrameAPI:PingLocation

```lua
MinimapFrameAPI:PingLocation(locationX, locationY)
```

| Argument | Type | Notes |
|---|---|---|
| `locationX` | `number` |  |
| `locationY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetArchBlobInsideAlpha

```lua
MinimapFrameAPI:SetArchBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetArchBlobInsideTexture

```lua
MinimapFrameAPI:SetArchBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetArchBlobOutsideAlpha

```lua
MinimapFrameAPI:SetArchBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetArchBlobOutsideTexture

```lua
MinimapFrameAPI:SetArchBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetArchBlobRingAlpha

```lua
MinimapFrameAPI:SetArchBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetArchBlobRingScalar

```lua
MinimapFrameAPI:SetArchBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetArchBlobRingTexture

```lua
MinimapFrameAPI:SetArchBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetIconScale

```lua
MinimapFrameAPI:SetIconScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetMaskTexture

```lua
MinimapFrameAPI:SetMaskTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetQuestBlobInsideAlpha

```lua
MinimapFrameAPI:SetQuestBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetQuestBlobInsideTexture

```lua
MinimapFrameAPI:SetQuestBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetQuestBlobOutsideAlpha

```lua
MinimapFrameAPI:SetQuestBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetQuestBlobOutsideTexture

```lua
MinimapFrameAPI:SetQuestBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetQuestBlobRingAlpha

```lua
MinimapFrameAPI:SetQuestBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetQuestBlobRingScalar

```lua
MinimapFrameAPI:SetQuestBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetQuestBlobRingTexture

```lua
MinimapFrameAPI:SetQuestBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetTaskBlobInsideAlpha

```lua
MinimapFrameAPI:SetTaskBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetTaskBlobInsideTexture

```lua
MinimapFrameAPI:SetTaskBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetTaskBlobOutsideAlpha

```lua
MinimapFrameAPI:SetTaskBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetTaskBlobOutsideTexture

```lua
MinimapFrameAPI:SetTaskBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetTaskBlobRingAlpha

```lua
MinimapFrameAPI:SetTaskBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetTaskBlobRingScalar

```lua
MinimapFrameAPI:SetTaskBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetTaskBlobRingTexture

```lua
MinimapFrameAPI:SetTaskBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetUsingSoftCursor

```lua
MinimapFrameAPI:SetUsingSoftCursor(usingSoftCursor)
```

| Argument | Type | Notes |
|---|---|---|
| `usingSoftCursor` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:SetZoom

```lua
MinimapFrameAPI:SetZoom(zoomFactor)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomFactor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### MinimapFrameAPI:UpdateBlips

```lua
MinimapFrameAPI:UpdateBlips()
```

### MinimapFrameAPI:UpdateMouseoverAtPoint

```lua
MinimapFrameAPI:UpdateMouseoverAtPoint(pointX, pointY)
```

| Argument | Type | Notes |
|---|---|---|
| `pointX` | `number` |  |
| `pointY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## NumericFormatterAPI

Source: [NumericFormatterAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NumericFormatterAPIDocumentation.lua) · ObjectType `Userdata`

### NumericFormatterAPI:FormatNumber

```lua
formatted = NumericFormatterAPI:FormatNumber(number)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `formatted` | `string` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

## NumericRuleFormatterAPI

Source: [NumericRuleFormatterAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NumericRuleFormatterAPIDocumentation.lua) · ObjectType `Userdata`

### NumericRuleFormatterAPI:AddBreakpoint

```lua
NumericRuleFormatterAPI:AddBreakpoint(breakpoint)
```

Adds a new breakpoint to the formatter.

| Argument | Type | Notes |
|---|---|---|
| `breakpoint` | [`NumericRuleFormatBreakpoint`](types-2.md#numericruleformatbreakpoint) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### NumericRuleFormatterAPI:ClearBreakpoints

```lua
NumericRuleFormatterAPI:ClearBreakpoints()
```

Removes all configured breakpoints from the formatter.

### NumericRuleFormatterAPI:Copy

```lua
copy = NumericRuleFormatterAPI:Copy()
```

Returns a new copy of this formatter.

| Returns | Type | Notes |
|---|---|---|
| `copy` | `NumericRuleFormatter` |  |

Flags: `ReturnsNeverSecret`

### NumericRuleFormatterAPI:GetBreakpoints

```lua
breakpoints = NumericRuleFormatterAPI:GetBreakpoints()
```

Returns a list of all configured breakpoints on this formatter.

| Returns | Type | Notes |
|---|---|---|
| `breakpoints` | `table`&lt;[`NumericRuleFormatBreakpoint`](types-2.md#numericruleformatbreakpoint)&gt; |  |

### NumericRuleFormatterAPI:SetBreakpoints

```lua
NumericRuleFormatterAPI:SetBreakpoints(breakpoints)
```

Replaces all breakpoints on the formatter.

| Argument | Type | Notes |
|---|---|---|
| `breakpoints` | `table`&lt;[`NumericRuleFormatBreakpoint`](types-2.md#numericruleformatbreakpoint)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## PingPinFrameAPI

Source: [PingPinFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingPinFrameAPIDocumentation.lua)

## SecondsFormatterAPI

Source: [SecondsFormatterAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecondsFormatterAPIDocumentation.lua) · ObjectType `Userdata`

### SecondsFormatterAPI:CanApproximate

```lua
canApproximate = SecondsFormatterAPI:CanApproximate(seconds)
```

Returns true if the given number of seconds is within an appropriate range for approximated formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

| Returns | Type | Notes |
|---|---|---|
| `canApproximate` | `bool` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:CanRoundUpIntervals

```lua
canRound = SecondsFormatterAPI:CanRoundUpIntervals()
```

Returns true if the formatter can promote values to higher interval bands.

| Returns | Type | Notes |
|---|---|---|
| `canRound` | `bool` |  |

### SecondsFormatterAPI:CanRoundUpLastUnit

```lua
canRound = SecondsFormatterAPI:CanRoundUpLastUnit()
```

Returns true if the formatter should round the final unit up rather than down.

| Returns | Type | Notes |
|---|---|---|
| `canRound` | `bool` |  |

### SecondsFormatterAPI:EvaluateDesiredUnitCount

```lua
count = SecondsFormatterAPI:EvaluateDesiredUnitCount(seconds)
```

Returns the unit count that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:EvaluateMaxInterval

```lua
interval = SecondsFormatterAPI:EvaluateMaxInterval(seconds)
```

Returns the maximum interval band that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

| Returns | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](types-2.md#enumsecondsformatterinterval) |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:EvaluateMinInterval

```lua
interval = SecondsFormatterAPI:EvaluateMinInterval(seconds)
```

Returns the minimum interval band that a given number of seconds will use for formatting.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

| Returns | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](types-2.md#enumsecondsformatterinterval) |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:Format

```lua
formattedSeconds = SecondsFormatterAPI:Format(seconds, abbreviation?)
```

Formats a number of seconds and returns the resulting string.

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |
| `abbreviation` | [`SecondsFormatterAbbreviation`](types-2.md#enumsecondsformatterabbreviation) | optional; Optional abbreviation mode to use in-place of the default. |

| Returns | Type | Notes |
|---|---|---|
| `formattedSeconds` | `string` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:FormatZero

```lua
formattedSeconds = SecondsFormatterAPI:FormatZero(abbreviation?)
```

Returns formatted string representing a zero second duration.

| Argument | Type | Notes |
|---|---|---|
| `abbreviation` | [`SecondsFormatterAbbreviation`](types-2.md#enumsecondsformatterabbreviation) | optional; Optional abbreviation mode to use in-place of the default. |

| Returns | Type | Notes |
|---|---|---|
| `formattedSeconds` | `string` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:GetApproximationSeconds

```lua
approximationSeconds = SecondsFormatterAPI:GetApproximationSeconds()
```

Returns the threshold below which numeric values are formatted as approximated strings.

| Returns | Type | Notes |
|---|---|---|
| `approximationSeconds` | `Seconds` |  |

### SecondsFormatterAPI:GetConvertToLower

```lua
convert = SecondsFormatterAPI:GetConvertToLower()
```

Returns true if the formatter should lowercase all unit format strings.

| Returns | Type | Notes |
|---|---|---|
| `convert` | `bool` |  |

### SecondsFormatterAPI:GetDefaultAbbreviation

```lua
abbreviation? = SecondsFormatterAPI:GetDefaultAbbreviation()
```

Returns the default abbreviation mode used for formatting.

| Returns | Type | Notes |
|---|---|---|
| `abbreviation` | [`SecondsFormatterAbbreviation`](types-2.md#enumsecondsformatterabbreviation) | nilable |

### SecondsFormatterAPI:GetDesiredUnitCount

```lua
count? = SecondsFormatterAPI:GetDesiredUnitCount()
```

Returns the desired unit count for formatting.

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` | nilable; Nil if configured to use a curve. |

### SecondsFormatterAPI:GetDesiredUnitCountCurve

```lua
curve? = SecondsFormatterAPI:GetDesiredUnitCountCurve()
```

Returns the desired unit count curve for formatting.

| Returns | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` | nilable; Nil if configured to static unit count. |

### SecondsFormatterAPI:GetMaxInterval

```lua
interval? = SecondsFormatterAPI:GetMaxInterval()
```

Returns the maximum interval band permitted for formatting.

| Returns | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](types-2.md#enumsecondsformatterinterval) | nilable; Nil if configured to use a curve. |

### SecondsFormatterAPI:GetMaxIntervalCurve

```lua
curve? = SecondsFormatterAPI:GetMaxIntervalCurve()
```

Returns the maximum interval band curve permitted for formatting.

| Returns | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` | nilable; Nil if configured to static interval band. |

### SecondsFormatterAPI:GetMillisecondsThreshold

```lua
threshold = SecondsFormatterAPI:GetMillisecondsThreshold()
```

Returns the threshold below which a value will be formatted as a decimal number of seconds with one place for milliseconds (eg. '3.4')

| Returns | Type | Notes |
|---|---|---|
| `threshold` | `Seconds` |  |

### SecondsFormatterAPI:GetMinInterval

```lua
interval? = SecondsFormatterAPI:GetMinInterval()
```

Returns the minimum interval band permitted for formatting.

| Returns | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](types-2.md#enumsecondsformatterinterval) | nilable; Nil if configured to use a curve. |

### SecondsFormatterAPI:GetMinIntervalCurve

```lua
curve? = SecondsFormatterAPI:GetMinIntervalCurve()
```

Returns the minimum interval band curve permitted for formatting.

| Returns | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` | nilable; Nil if configured to static interval band. |

### SecondsFormatterAPI:GetRounding

```lua
rounding = SecondsFormatterAPI:GetRounding()
```

Returns how fractional seconds are rounded when not displaying milliseconds.

| Returns | Type | Notes |
|---|---|---|
| `rounding` | [`SecondsFormatterRounding`](types-2.md#enumsecondsformatterrounding) | The configured rounding mode. |

### SecondsFormatterAPI:GetStripIntervalWhitespace

```lua
strip = SecondsFormatterAPI:GetStripIntervalWhitespace()
```

Returns the whitespace stripping mode of the formatter.

| Returns | Type | Notes |
|---|---|---|
| `strip` | [`SecondsFormatterIntervalWhitespace`](types-2.md#enumsecondsformatterintervalwhitespace) |  |

### SecondsFormatterAPI:Reset

```lua
SecondsFormatterAPI:Reset()
```

Resets all stored configuration of the formatter.

### SecondsFormatterAPI:SetApproximationSeconds

```lua
SecondsFormatterAPI:SetApproximationSeconds(seconds)
```

Configures the formatter to render numeric values between zero and this value as approximated strings (eg. '&lt; 1m').

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetCanRoundUpIntervals

```lua
SecondsFormatterAPI:SetCanRoundUpIntervals(canRound)
```

Configures the formatter to promote intervals if values are large enough (eg. '60m' -&gt; '1h').

| Argument | Type | Notes |
|---|---|---|
| `canRound` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetCanRoundUpLastUnit

```lua
SecondsFormatterAPI:SetCanRoundUpLastUnit(canRound)
```

Configures the formatter to round the last formatted unit up, rather than down.

| Argument | Type | Notes |
|---|---|---|
| `canRound` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetConvertToLower

```lua
SecondsFormatterAPI:SetConvertToLower(convert)
```

Configures the formatter to convert all interval format strings to lowercase.

| Argument | Type | Notes |
|---|---|---|
| `convert` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetDefaultAbbreviation

```lua
SecondsFormatterAPI:SetDefaultAbbreviation(abbreviation)
```

Sets the default abbreviation mode used for formatting.

| Argument | Type | Notes |
|---|---|---|
| `abbreviation` | [`SecondsFormatterAbbreviation`](types-2.md#enumsecondsformatterabbreviation) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetDesiredUnitCount

```lua
SecondsFormatterAPI:SetDesiredUnitCount(count)
```

Sets the desired unit count used for formatting.

| Argument | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetDesiredUnitCountCurve

```lua
SecondsFormatterAPI:SetDesiredUnitCountCurve(curve)
```

Sets the desired unit count used for formatting to a curve that will be evaluated with seconds values to produce a desired unit count.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetMaxInterval

```lua
SecondsFormatterAPI:SetMaxInterval(interval)
```

Sets the maximum interval band used for formatting.

| Argument | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](types-2.md#enumsecondsformatterinterval) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetMaxIntervalCurve

```lua
SecondsFormatterAPI:SetMaxIntervalCurve(curve)
```

Sets the maximum interval band used for formatting to a curve that will be evaluated with seconds values to produce a value matching a SecondsFormatterInterval enum member.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetMillisecondsThreshold

```lua
SecondsFormatterAPI:SetMillisecondsThreshold(threshold)
```

Sets the threshold below which a value will be formatted as a decimal number of seconds with one place for milliseconds (eg. '3.4')

| Argument | Type | Notes |
|---|---|---|
| `threshold` | `Seconds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetMinInterval

```lua
SecondsFormatterAPI:SetMinInterval(interval)
```

Sets the minimum interval band used for formatting.

| Argument | Type | Notes |
|---|---|---|
| `interval` | [`SecondsFormatterInterval`](types-2.md#enumsecondsformatterinterval) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetMinIntervalCurve

```lua
SecondsFormatterAPI:SetMinIntervalCurve(curve)
```

Sets the minimum interval band used for formatting to a curve that will be evaluated with seconds values to produce a value matching a SecondsFormatterInterval enum member.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetRounding

```lua
SecondsFormatterAPI:SetRounding(rounding)
```

Sets how fractional seconds are rounded when not displaying milliseconds.

| Argument | Type | Notes |
|---|---|---|
| `rounding` | [`SecondsFormatterRounding`](types-2.md#enumsecondsformatterrounding) | The rounding mode to use. |

Flags: `SecretArguments=AllowedWhenUntainted`

### SecondsFormatterAPI:SetStripIntervalWhitespace

```lua
SecondsFormatterAPI:SetStripIntervalWhitespace(strip)
```

Sets the whitespace stripping mode for the formatter.

| Argument | Type | Notes |
|---|---|---|
| `strip` | [`SecondsFormatterIntervalWhitespace`](types-2.md#enumsecondsformatterintervalwhitespace) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleAnimAlphaAPI

Source: [SimpleAnimAlphaAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimAlphaAPIDocumentation.lua)

### SimpleAnimAlphaAPI:GetFromAlpha

```lua
normalizedAlpha = SimpleAnimAlphaAPI:GetFromAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `normalizedAlpha` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Alpha]`

### SimpleAnimAlphaAPI:GetToAlpha

```lua
normalizedAlpha = SimpleAnimAlphaAPI:GetToAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `normalizedAlpha` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Alpha]`

### SimpleAnimAlphaAPI:SetFromAlpha

```lua
SimpleAnimAlphaAPI:SetFromAlpha(normalizedAlpha)
```

| Argument | Type | Notes |
|---|---|---|
| `normalizedAlpha` | `number` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenUntainted`

### SimpleAnimAlphaAPI:SetToAlpha

```lua
SimpleAnimAlphaAPI:SetToAlpha(normalizedAlpha)
```

| Argument | Type | Notes |
|---|---|---|
| `normalizedAlpha` | `number` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenUntainted`

## SimpleAnimAPI

Source: [SimpleAnimAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimAPIDocumentation.lua)

### SimpleAnimAPI:GetDuration

```lua
durationSec = SimpleAnimAPI:GetDuration()
```

| Returns | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |

### SimpleAnimAPI:GetElapsed

```lua
elapsedSec = SimpleAnimAPI:GetElapsed()
```

| Returns | Type | Notes |
|---|---|---|
| `elapsedSec` | `number` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimAPI:GetEndDelay

```lua
delaySec = SimpleAnimAPI:GetEndDelay()
```

| Returns | Type | Notes |
|---|---|---|
| `delaySec` | `number` |  |

### SimpleAnimAPI:GetOrder

```lua
order = SimpleAnimAPI:GetOrder()
```

| Returns | Type | Notes |
|---|---|---|
| `order` | `number` |  |

### SimpleAnimAPI:GetProgress

```lua
progress = SimpleAnimAPI:GetProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimAPI:GetRegionParent

```lua
region = SimpleAnimAPI:GetRegionParent()
```

| Returns | Type | Notes |
|---|---|---|
| `region` | `CScriptObject` |  |

### SimpleAnimAPI:GetScript

```lua
script = SimpleAnimAPI:GetScript(scriptTypeName, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `bindingType` | [`ScriptBindingType`](types-2.md#enumscriptbindingtype) | default `"Extrinsic"` |

| Returns | Type | Notes |
|---|---|---|
| `script` | `LuaFunctionReference` |  |

Flags: `RequiresSupportedScript` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleAnimAPI:GetSmoothing

```lua
weights = SimpleAnimAPI:GetSmoothing()
```

| Returns | Type | Notes |
|---|---|---|
| `weights` | `SmoothingType` |  |

### SimpleAnimAPI:GetSmoothProgress

```lua
progress = SimpleAnimAPI:GetSmoothProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimAPI:GetStartDelay

```lua
delaySec = SimpleAnimAPI:GetStartDelay()
```

| Returns | Type | Notes |
|---|---|---|
| `delaySec` | `number` |  |

### SimpleAnimAPI:GetTarget

```lua
target = SimpleAnimAPI:GetTarget()
```

| Returns | Type | Notes |
|---|---|---|
| `target` | `CScriptObject` |  |

### SimpleAnimAPI:HasScript

```lua
hasScript = SimpleAnimAPI:HasScript(scriptName)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasScript` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectType]` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleAnimAPI:HookScript

```lua
success = SimpleAnimAPI:HookScript(scriptTypeName, script, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` |  |
| `bindingType` | [`ScriptBindingType`](types-2.md#enumscriptbindingtype) | default `"Extrinsic"` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresAssignableScript` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleAnimAPI:IsDelaying

```lua
isDelaying = SimpleAnimAPI:IsDelaying()
```

| Returns | Type | Notes |
|---|---|---|
| `isDelaying` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimAPI:IsDone

```lua
isDone = SimpleAnimAPI:IsDone()
```

| Returns | Type | Notes |
|---|---|---|
| `isDone` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimAPI:IsPaused

```lua
isPaused = SimpleAnimAPI:IsPaused()
```

| Returns | Type | Notes |
|---|---|---|
| `isPaused` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimAPI:IsPlaying

```lua
isPlaying = SimpleAnimAPI:IsPlaying()
```

| Returns | Type | Notes |
|---|---|---|
| `isPlaying` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimAPI:IsStopped

```lua
isStopped = SimpleAnimAPI:IsStopped()
```

| Returns | Type | Notes |
|---|---|---|
| `isStopped` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimAPI:Pause

```lua
SimpleAnimAPI:Pause()
```

### SimpleAnimAPI:Play

```lua
SimpleAnimAPI:Play()
```

### SimpleAnimAPI:Restart

```lua
SimpleAnimAPI:Restart()
```

### SimpleAnimAPI:SetChildKey

```lua
success = SimpleAnimAPI:SetChildKey(childKey)
```

| Argument | Type | Notes |
|---|---|---|
| `childKey` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ChangeAnimationTarget]`

### SimpleAnimAPI:SetDuration

```lua
SimpleAnimAPI:SetDuration(durationSec, recomputeGroupDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |
| `recomputeGroupDuration` | `bool` | default `true` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimAPI:SetEndDelay

```lua
SimpleAnimAPI:SetEndDelay(delaySec, recomputeGroupDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `delaySec` | `number` |  |
| `recomputeGroupDuration` | `bool` | default `true` |

Flags: `SecretArguments=NotAllowed`

### SimpleAnimAPI:SetOrder

```lua
SimpleAnimAPI:SetOrder(newOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `newOrder` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleAnimAPI:SetParent

```lua
SimpleAnimAPI:SetParent(parent, order?)
```

| Argument | Type | Notes |
|---|---|---|
| `parent` | `SimpleAnimGroup` |  |
| `order` | `number` | optional |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: parent, Aspect: Enum.ForbiddenAspect.AddAnimations]`

### SimpleAnimAPI:SetPlaying

```lua
SimpleAnimAPI:SetPlaying(play)
```

| Argument | Type | Notes |
|---|---|---|
| `play` | `bool` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleAnimAPI:SetScript

```lua
SimpleAnimAPI:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` | optional |

Flags: `RequiresAssignableScript` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleAnimAPI:SetSmoothing

```lua
SimpleAnimAPI:SetSmoothing(weights)
```

| Argument | Type | Notes |
|---|---|---|
| `weights` | `SmoothingType` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimAPI:SetSmoothProgress

```lua
SimpleAnimAPI:SetSmoothProgress(durationSec)
```

| Argument | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleAnimAPI:SetStartDelay

```lua
SimpleAnimAPI:SetStartDelay(delaySec, recomputeGroupDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `delaySec` | `number` |  |
| `recomputeGroupDuration` | `bool` | default `true` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimAPI:SetTarget

```lua
success = SimpleAnimAPI:SetTarget(target)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `CScriptObject` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ChangeAnimationTarget]`

### SimpleAnimAPI:SetTargetKey

```lua
success = SimpleAnimAPI:SetTargetKey(key)
```

| Argument | Type | Notes |
|---|---|---|
| `key` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ChangeAnimationTarget]`

### SimpleAnimAPI:SetTargetName

```lua
success = SimpleAnimAPI:SetTargetName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ChangeAnimationTarget]`

### SimpleAnimAPI:SetTargetParent

```lua
success = SimpleAnimAPI:SetTargetParent()
```

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ChangeAnimationTarget]`

### SimpleAnimAPI:Stop

```lua
SimpleAnimAPI:Stop()
```

## SimpleAnimatableObjectAPI

Source: [SimpleAnimatableObjectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimatableObjectAPIDocumentation.lua)

### SimpleAnimatableObjectAPI:CreateAnimationGroup

```lua
group = SimpleAnimatableObjectAPI:CreateAnimationGroup(name?, templateName?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | optional |
| `templateName` | `cstring` | optional |

| Returns | Type | Notes |
|---|---|---|
| `group` | `SimpleAnimGroup` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleAnimatableObjectAPI:GetAnimationGroups

```lua
groups, ... = SimpleAnimatableObjectAPI:GetAnimationGroups()
```

| Returns | Type | Notes |
|---|---|---|
| `groups` | `SimpleAnimGroup` | repeats (stride index 1) |

### SimpleAnimatableObjectAPI:StopAnimating

```lua
SimpleAnimatableObjectAPI:StopAnimating()
```

## SimpleAnimFlipBookAPI

Source: [SimpleAnimFlipBookAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimFlipBookAPIDocumentation.lua)

### SimpleAnimFlipBookAPI:GetFlipBookColumns

```lua
columns = SimpleAnimFlipBookAPI:GetFlipBookColumns()
```

| Returns | Type | Notes |
|---|---|---|
| `columns` | `number` |  |

### SimpleAnimFlipBookAPI:GetFlipBookFrameHeight

```lua
height = SimpleAnimFlipBookAPI:GetFlipBookFrameHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `height` | `number` |  |

### SimpleAnimFlipBookAPI:GetFlipBookFrames

```lua
frames = SimpleAnimFlipBookAPI:GetFlipBookFrames()
```

| Returns | Type | Notes |
|---|---|---|
| `frames` | `number` |  |

### SimpleAnimFlipBookAPI:GetFlipBookFrameWidth

```lua
width = SimpleAnimFlipBookAPI:GetFlipBookFrameWidth()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `number` |  |

### SimpleAnimFlipBookAPI:GetFlipBookRows

```lua
rows = SimpleAnimFlipBookAPI:GetFlipBookRows()
```

| Returns | Type | Notes |
|---|---|---|
| `rows` | `number` |  |

### SimpleAnimFlipBookAPI:SetFlipBookColumns

```lua
SimpleAnimFlipBookAPI:SetFlipBookColumns(columns)
```

| Argument | Type | Notes |
|---|---|---|
| `columns` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimFlipBookAPI:SetFlipBookFrameHeight

```lua
SimpleAnimFlipBookAPI:SetFlipBookFrameHeight(height)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimFlipBookAPI:SetFlipBookFrames

```lua
SimpleAnimFlipBookAPI:SetFlipBookFrames(frames)
```

| Argument | Type | Notes |
|---|---|---|
| `frames` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimFlipBookAPI:SetFlipBookFrameWidth

```lua
SimpleAnimFlipBookAPI:SetFlipBookFrameWidth(width)
```

| Argument | Type | Notes |
|---|---|---|
| `width` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimFlipBookAPI:SetFlipBookRows

```lua
SimpleAnimFlipBookAPI:SetFlipBookRows(rows)
```

| Argument | Type | Notes |
|---|---|---|
| `rows` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleAnimGroupAPI

Source: [SimpleAnimGroupAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimGroupAPIDocumentation.lua)

### SimpleAnimGroupAPI:CreateAnimation

```lua
anim = SimpleAnimGroupAPI:CreateAnimation(animationType?, name?, templateName?)
```

| Argument | Type | Notes |
|---|---|---|
| `animationType` | `cstring` | optional |
| `name` | `cstring` | optional |
| `templateName` | `cstring` | optional |

| Returns | Type | Notes |
|---|---|---|
| `anim` | `SimpleAnim` |  |

Flags: `SecretArguments=NotAllowed` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.AddAnimations]`

### SimpleAnimGroupAPI:Finish

```lua
SimpleAnimGroupAPI:Finish()
```

### SimpleAnimGroupAPI:GetAnimations

```lua
anims, ... = SimpleAnimGroupAPI:GetAnimations()
```

| Returns | Type | Notes |
|---|---|---|
| `anims` | `SimpleAnim` | repeats (stride index 1) |

### SimpleAnimGroupAPI:GetAnimationSpeedMultiplier

```lua
animationSpeedMultiplier = SimpleAnimGroupAPI:GetAnimationSpeedMultiplier()
```

| Returns | Type | Notes |
|---|---|---|
| `animationSpeedMultiplier` | `number` |  |

### SimpleAnimGroupAPI:GetDuration

```lua
durationSec = SimpleAnimGroupAPI:GetDuration()
```

| Returns | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |

### SimpleAnimGroupAPI:GetElapsed

```lua
elapsedSec = SimpleAnimGroupAPI:GetElapsed()
```

| Returns | Type | Notes |
|---|---|---|
| `elapsedSec` | `number` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimGroupAPI:GetLooping

```lua
loopType = SimpleAnimGroupAPI:GetLooping()
```

| Returns | Type | Notes |
|---|---|---|
| `loopType` | `LoopType` |  |

### SimpleAnimGroupAPI:GetLoopState

```lua
loopState = SimpleAnimGroupAPI:GetLoopState()
```

| Returns | Type | Notes |
|---|---|---|
| `loopState` | `cstring` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimGroupAPI:GetProgress

```lua
progress = SimpleAnimGroupAPI:GetProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimGroupAPI:GetScript

```lua
script = SimpleAnimGroupAPI:GetScript(scriptTypeName, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `bindingType` | [`ScriptBindingType`](types-2.md#enumscriptbindingtype) | default `"Extrinsic"` |

| Returns | Type | Notes |
|---|---|---|
| `script` | `LuaFunctionReference` |  |

Flags: `RequiresSupportedScript` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleAnimGroupAPI:HasScript

```lua
hasScript = SimpleAnimGroupAPI:HasScript(scriptName)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasScript` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectType]` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleAnimGroupAPI:HookScript

```lua
success = SimpleAnimGroupAPI:HookScript(scriptTypeName, script, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` |  |
| `bindingType` | [`ScriptBindingType`](types-2.md#enumscriptbindingtype) | default `"Extrinsic"` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresAssignableScript` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleAnimGroupAPI:IsDone

```lua
isDone = SimpleAnimGroupAPI:IsDone()
```

| Returns | Type | Notes |
|---|---|---|
| `isDone` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimGroupAPI:IsPaused

```lua
isPaused = SimpleAnimGroupAPI:IsPaused()
```

| Returns | Type | Notes |
|---|---|---|
| `isPaused` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimGroupAPI:IsPendingFinish

```lua
isPendingFinish = SimpleAnimGroupAPI:IsPendingFinish()
```

| Returns | Type | Notes |
|---|---|---|
| `isPendingFinish` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimGroupAPI:IsPlaying

```lua
isPlaying = SimpleAnimGroupAPI:IsPlaying()
```

| Returns | Type | Notes |
|---|---|---|
| `isPlaying` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimGroupAPI:IsReverse

```lua
isReverse = SimpleAnimGroupAPI:IsReverse()
```

| Returns | Type | Notes |
|---|---|---|
| `isReverse` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryAnimationProgress]`

### SimpleAnimGroupAPI:IsSetToFinalAlpha

```lua
isSetToFinalAlpha = SimpleAnimGroupAPI:IsSetToFinalAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `isSetToFinalAlpha` | `bool` |  |

### SimpleAnimGroupAPI:Pause

```lua
SimpleAnimGroupAPI:Pause()
```

### SimpleAnimGroupAPI:Play

```lua
SimpleAnimGroupAPI:Play(reverse, offset)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `false` |
| `offset` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimGroupAPI:RemoveAnimations

```lua
SimpleAnimGroupAPI:RemoveAnimations()
```

### SimpleAnimGroupAPI:Restart

```lua
SimpleAnimGroupAPI:Restart(reverse, offset)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `false` |
| `offset` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimGroupAPI:SetAnimationSpeedMultiplier

```lua
SimpleAnimGroupAPI:SetAnimationSpeedMultiplier(animationSpeedMultiplier)
```

| Argument | Type | Notes |
|---|---|---|
| `animationSpeedMultiplier` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimGroupAPI:SetLooping

```lua
SimpleAnimGroupAPI:SetLooping(loopType)
```

| Argument | Type | Notes |
|---|---|---|
| `loopType` | `LoopType` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleAnimGroupAPI:SetPlaying

```lua
SimpleAnimGroupAPI:SetPlaying(play)
```

| Argument | Type | Notes |
|---|---|---|
| `play` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimGroupAPI:SetScript

```lua
SimpleAnimGroupAPI:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` | optional |

Flags: `RequiresAssignableScript` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleAnimGroupAPI:SetToFinalAlpha

```lua
SimpleAnimGroupAPI:SetToFinalAlpha(setToFinalAlpha)
```

| Argument | Type | Notes |
|---|---|---|
| `setToFinalAlpha` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimGroupAPI:Stop

```lua
SimpleAnimGroupAPI:Stop()
```

## SimpleAnimPathAPI

Source: [SimpleAnimPathAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimPathAPIDocumentation.lua)

### SimpleAnimPathAPI:CreateControlPoint

```lua
point = SimpleAnimPathAPI:CreateControlPoint(name?, templateName?, order?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | optional |
| `templateName` | `cstring` | optional |
| `order` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `point` | `SimpleControlPoint` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleAnimPathAPI:GetControlPoints

```lua
points, ... = SimpleAnimPathAPI:GetControlPoints()
```

| Returns | Type | Notes |
|---|---|---|
| `points` | `SimpleControlPoint` | repeats (stride index 1) |

### SimpleAnimPathAPI:GetCurveType

```lua
curveType = SimpleAnimPathAPI:GetCurveType()
```

| Returns | Type | Notes |
|---|---|---|
| `curveType` | `CurveType` |  |

### SimpleAnimPathAPI:GetMaxControlPointOrder

```lua
maxOrder = SimpleAnimPathAPI:GetMaxControlPointOrder()
```

| Returns | Type | Notes |
|---|---|---|
| `maxOrder` | `number` |  |

### SimpleAnimPathAPI:SetCurveType

```lua
SimpleAnimPathAPI:SetCurveType(curveType)
```

| Argument | Type | Notes |
|---|---|---|
| `curveType` | `CurveType` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleAnimRadialProgressAPI

Source: [SimpleAnimRadialProgressAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimRadialProgressAPIDocumentation.lua)

### SimpleAnimRadialProgressAPI:GetFromPercent

```lua
percent = SimpleAnimRadialProgressAPI:GetFromPercent()
```

| Returns | Type | Notes |
|---|---|---|
| `percent` | `number` |  |

### SimpleAnimRadialProgressAPI:GetToPercent

```lua
percent = SimpleAnimRadialProgressAPI:GetToPercent()
```

| Returns | Type | Notes |
|---|---|---|
| `percent` | `number` |  |

### SimpleAnimRadialProgressAPI:SetFromPercent

```lua
SimpleAnimRadialProgressAPI:SetFromPercent(percent)
```

| Argument | Type | Notes |
|---|---|---|
| `percent` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimRadialProgressAPI:SetToPercent

```lua
SimpleAnimRadialProgressAPI:SetToPercent(percent)
```

| Argument | Type | Notes |
|---|---|---|
| `percent` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleAnimRotationAPI

Source: [SimpleAnimRotationAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimRotationAPIDocumentation.lua)

### SimpleAnimRotationAPI:GetDegrees

```lua
angle = SimpleAnimRotationAPI:GetDegrees()
```

| Returns | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

### SimpleAnimRotationAPI:GetOrigin

```lua
point, originX, originY = SimpleAnimRotationAPI:GetOrigin()
```

| Returns | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `originX` | `number` |  |
| `originY` | `number` |  |

### SimpleAnimRotationAPI:GetRadians

```lua
angle = SimpleAnimRotationAPI:GetRadians()
```

| Returns | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

### SimpleAnimRotationAPI:SetDegrees

```lua
SimpleAnimRotationAPI:SetDegrees(angle)
```

| Argument | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimRotationAPI:SetOrigin

```lua
SimpleAnimRotationAPI:SetOrigin(point, originX, originY)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `originX` | `number` |  |
| `originY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimRotationAPI:SetRadians

```lua
SimpleAnimRotationAPI:SetRadians(angle)
```

| Argument | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleAnimScaleAPI

Source: [SimpleAnimScaleAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimScaleAPIDocumentation.lua)

### SimpleAnimScaleAPI:GetOrigin

```lua
point, originX, originY = SimpleAnimScaleAPI:GetOrigin()
```

| Returns | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `originX` | `number` |  |
| `originY` | `number` |  |

### SimpleAnimScaleAPI:GetScale

```lua
scaleX, scaleY = SimpleAnimScaleAPI:GetScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

### SimpleAnimScaleAPI:GetScaleFrom

```lua
scaleX, scaleY = SimpleAnimScaleAPI:GetScaleFrom()
```

| Returns | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

### SimpleAnimScaleAPI:GetScaleTo

```lua
scaleX, scaleY = SimpleAnimScaleAPI:GetScaleTo()
```

| Returns | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

### SimpleAnimScaleAPI:SetOrigin

```lua
SimpleAnimScaleAPI:SetOrigin(point, originX, originY)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `originX` | `number` |  |
| `originY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimScaleAPI:SetScale

```lua
SimpleAnimScaleAPI:SetScale(scaleX, scaleY)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimScaleAPI:SetScaleFrom

```lua
SimpleAnimScaleAPI:SetScaleFrom(scaleX, scaleY)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleAnimScaleAPI:SetScaleTo

```lua
SimpleAnimScaleAPI:SetScaleTo(scaleX, scaleY)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleAnimScaleLineAPI

Source: [SimpleAnimScaleLineAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimScaleLineAPIDocumentation.lua)

## SimpleAnimTextureCoordTranslationAPI

Source: [SimpleAnimTextureCoordTranslationAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimTextureCoordTranslationAPIDocumentation.lua)

### SimpleAnimTextureCoordTranslationAPI:GetOffset

```lua
offsetU, offsetV = SimpleAnimTextureCoordTranslationAPI:GetOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `offsetU` | `number` |  |
| `offsetV` | `number` |  |

### SimpleAnimTextureCoordTranslationAPI:SetOffset

```lua
SimpleAnimTextureCoordTranslationAPI:SetOffset(offsetU, offsetV)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetU` | `number` |  |
| `offsetV` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleAnimTranslationAPI

Source: [SimpleAnimTranslationAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimTranslationAPIDocumentation.lua)

### SimpleAnimTranslationAPI:GetOffset

```lua
offsetX, offsetY = SimpleAnimTranslationAPI:GetOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### SimpleAnimTranslationAPI:SetOffset

```lua
SimpleAnimTranslationAPI:SetOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleAnimTranslationLineAPI

Source: [SimpleAnimTranslationLineAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimTranslationLineAPIDocumentation.lua)

## SimpleAnimVertexColorAPI

Source: [SimpleAnimVertexColorAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleAnimVertexColorAPIDocumentation.lua)

### SimpleAnimVertexColorAPI:GetEndColor

```lua
color = SimpleAnimVertexColorAPI:GetEndColor()
```

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) |  |

### SimpleAnimVertexColorAPI:GetStartColor

```lua
color = SimpleAnimVertexColorAPI:GetStartColor()
```

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) |  |

### SimpleAnimVertexColorAPI:SetEndColor

```lua
SimpleAnimVertexColorAPI:SetEndColor(color)
```

| Argument | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenTainted`

### SimpleAnimVertexColorAPI:SetStartColor

```lua
SimpleAnimVertexColorAPI:SetStartColor(color)
```

| Argument | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenTainted`

## SimpleBrowserAPI

Source: [SimpleBrowserAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleBrowserAPIDocumentation.lua)

### SimpleBrowserAPI:ClearFocus

```lua
SimpleBrowserAPI:ClearFocus()
```

### SimpleBrowserAPI:CopyExternalLink

```lua
SimpleBrowserAPI:CopyExternalLink()
```

### SimpleBrowserAPI:DeleteCookies

```lua
SimpleBrowserAPI:DeleteCookies()
```

### SimpleBrowserAPI:NavigateBack

```lua
SimpleBrowserAPI:NavigateBack()
```

### SimpleBrowserAPI:NavigateForward

```lua
SimpleBrowserAPI:NavigateForward()
```

### SimpleBrowserAPI:NavigateHome

```lua
SimpleBrowserAPI:NavigateHome(urlType)
```

| Argument | Type | Notes |
|---|---|---|
| `urlType` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleBrowserAPI:NavigateReload

```lua
SimpleBrowserAPI:NavigateReload()
```

### SimpleBrowserAPI:NavigateStop

```lua
SimpleBrowserAPI:NavigateStop()
```

### SimpleBrowserAPI:OpenExternalLink

```lua
SimpleBrowserAPI:OpenExternalLink()
```

### SimpleBrowserAPI:OpenTicket

```lua
SimpleBrowserAPI:OpenTicket(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleBrowserAPI:SetFocus

```lua
SimpleBrowserAPI:SetFocus()
```

### SimpleBrowserAPI:SetZoom

```lua
SimpleBrowserAPI:SetZoom(zoom)
```

| Argument | Type | Notes |
|---|---|---|
| `zoom` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleButtonAPI

Source: [SimpleButtonAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleButtonAPIDocumentation.lua)

### SimpleButtonAPI:ClearDisabledTexture

```lua
SimpleButtonAPI:ClearDisabledTexture()
```

### SimpleButtonAPI:ClearHighlightTexture

```lua
SimpleButtonAPI:ClearHighlightTexture()
```

### SimpleButtonAPI:ClearNormalTexture

```lua
SimpleButtonAPI:ClearNormalTexture()
```

### SimpleButtonAPI:ClearPushedTexture

```lua
SimpleButtonAPI:ClearPushedTexture()
```

### SimpleButtonAPI:Click

```lua
SimpleButtonAPI:Click(button, isDown)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `cstring` | default `"LeftButton"` |
| `isDown` | `bool` | default `false` |

Flags: `SecretArguments=NotAllowed` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptedInput]`

### SimpleButtonAPI:Disable

```lua
SimpleButtonAPI:Disable()
```

Flags: `IsProtectedFunction`

### SimpleButtonAPI:Enable

```lua
SimpleButtonAPI:Enable()
```

Flags: `IsProtectedFunction`

### SimpleButtonAPI:GetButtonState

```lua
buttonState = SimpleButtonAPI:GetButtonState()
```

| Returns | Type | Notes |
|---|---|---|
| `buttonState` | `SimpleButtonStateToken` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ButtonState]`

### SimpleButtonAPI:GetDisabledFontObject

```lua
font = SimpleButtonAPI:GetDisabledFontObject()
```

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### SimpleButtonAPI:GetDisabledTexture

```lua
texture = SimpleButtonAPI:GetDisabledTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleButtonAPI:GetFontString

```lua
fontString = SimpleButtonAPI:GetFontString()
```

| Returns | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` |  |

### SimpleButtonAPI:GetHighlightFontObject

```lua
font = SimpleButtonAPI:GetHighlightFontObject()
```

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### SimpleButtonAPI:GetHighlightTexture

```lua
texture = SimpleButtonAPI:GetHighlightTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleButtonAPI:GetMotionScriptsWhileDisabled

```lua
motionScriptsWhileDisabled = SimpleButtonAPI:GetMotionScriptsWhileDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `motionScriptsWhileDisabled` | `bool` |  |

### SimpleButtonAPI:GetNormalFontObject

```lua
font = SimpleButtonAPI:GetNormalFontObject()
```

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### SimpleButtonAPI:GetNormalTexture

```lua
texture = SimpleButtonAPI:GetNormalTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleButtonAPI:GetPushedTextOffset

```lua
offsetX, offsetY = SimpleButtonAPI:GetPushedTextOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### SimpleButtonAPI:GetPushedTexture

```lua
texture = SimpleButtonAPI:GetPushedTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleButtonAPI:GetText

```lua
text = SimpleButtonAPI:GetText()
```

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Text]`

### SimpleButtonAPI:GetTextHeight

```lua
height = SimpleButtonAPI:GetTextHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

### SimpleButtonAPI:GetTextWidth

```lua
width = SimpleButtonAPI:GetTextWidth()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

### SimpleButtonAPI:IsEnabled

```lua
isEnabled = SimpleButtonAPI:IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ButtonState]`

### SimpleButtonAPI:RegisterForClicks

```lua
SimpleButtonAPI:RegisterForClicks(buttons, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `buttons` | `ClickButton` | repeats (stride index 1) |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleButtonAPI:RegisterForMouse

```lua
SimpleButtonAPI:RegisterForMouse(buttons, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `buttons` | `ClickButton` | repeats (stride index 1) |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleButtonAPI:SetButtonState

```lua
SimpleButtonAPI:SetButtonState(buttonState, lock)
```

| Argument | Type | Notes |
|---|---|---|
| `buttonState` | `SimpleButtonStateToken` |  |
| `lock` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.ButtonState]` `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetDisabledAtlas

```lua
SimpleButtonAPI:SetDisabledAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetDisabledFontObject

```lua
SimpleButtonAPI:SetDisabledFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetDisabledTexture

```lua
SimpleButtonAPI:SetDisabledTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetEnabled

```lua
SimpleButtonAPI:SetEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.ButtonState]` `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetFontString

```lua
SimpleButtonAPI:SetFontString(fontString)
```

| Argument | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetFormattedText

```lua
SimpleButtonAPI:SetFormattedText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetHighlightAtlas

```lua
SimpleButtonAPI:SetHighlightAtlas(atlas, blendMode?)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |
| `blendMode` | `BlendMode` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetHighlightFontObject

```lua
SimpleButtonAPI:SetHighlightFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetHighlightTexture

```lua
SimpleButtonAPI:SetHighlightTexture(asset, blendMode?)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |
| `blendMode` | `BlendMode` | optional |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetMotionScriptsWhileDisabled

```lua
SimpleButtonAPI:SetMotionScriptsWhileDisabled(motionScriptsWhileDisabled)
```

| Argument | Type | Notes |
|---|---|---|
| `motionScriptsWhileDisabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetNormalAtlas

```lua
SimpleButtonAPI:SetNormalAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetNormalFontObject

```lua
SimpleButtonAPI:SetNormalFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetNormalTexture

```lua
SimpleButtonAPI:SetNormalTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetPushedAtlas

```lua
SimpleButtonAPI:SetPushedAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetPushedTextOffset

```lua
SimpleButtonAPI:SetPushedTextOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetPushedTexture

```lua
SimpleButtonAPI:SetPushedTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleButtonAPI:SetText

```lua
SimpleButtonAPI:SetText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | default `""` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenUntainted`

## SimpleCheckboxAPI

Source: [SimpleCheckboxAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleCheckboxAPIDocumentation.lua)

### SimpleCheckboxAPI:GetChecked

```lua
checked = SimpleCheckboxAPI:GetChecked()
```

| Returns | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

### SimpleCheckboxAPI:GetCheckedTexture

```lua
texture = SimpleCheckboxAPI:GetCheckedTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleCheckboxAPI:GetDisabledCheckedTexture

```lua
texture = SimpleCheckboxAPI:GetDisabledCheckedTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleCheckboxAPI:SetChecked

```lua
SimpleCheckboxAPI:SetChecked(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleCheckboxAPI:SetCheckedTexture

```lua
SimpleCheckboxAPI:SetCheckedTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleCheckboxAPI:SetDisabledCheckedTexture

```lua
SimpleCheckboxAPI:SetDisabledCheckedTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

## SimpleColorSelectAPI

Source: [SimpleColorSelectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleColorSelectAPIDocumentation.lua)

### SimpleColorSelectAPI:ClearColorWheelTexture

```lua
SimpleColorSelectAPI:ClearColorWheelTexture()
```

### SimpleColorSelectAPI:GetColorAlpha

```lua
alpha = SimpleColorSelectAPI:GetColorAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

### SimpleColorSelectAPI:GetColorAlphaTexture

```lua
texture = SimpleColorSelectAPI:GetColorAlphaTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleColorSelectAPI:GetColorAlphaThumbTexture

```lua
texture = SimpleColorSelectAPI:GetColorAlphaThumbTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleColorSelectAPI:GetColorHSV

```lua
hsvX, hsvY, hsvZ = SimpleColorSelectAPI:GetColorHSV()
```

| Returns | Type | Notes |
|---|---|---|
| `hsvX` | `number` |  |
| `hsvY` | `number` |  |
| `hsvZ` | `number` |  |

### SimpleColorSelectAPI:GetColorRGB

```lua
rgbR, rgbG, rgbB = SimpleColorSelectAPI:GetColorRGB()
```

| Returns | Type | Notes |
|---|---|---|
| `rgbR` | `number` |  |
| `rgbG` | `number` |  |
| `rgbB` | `number` |  |

### SimpleColorSelectAPI:GetColorValueTexture

```lua
texture = SimpleColorSelectAPI:GetColorValueTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleColorSelectAPI:GetColorValueThumbTexture

```lua
texture = SimpleColorSelectAPI:GetColorValueThumbTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleColorSelectAPI:GetColorWheelTexture

```lua
texture = SimpleColorSelectAPI:GetColorWheelTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleColorSelectAPI:GetColorWheelThumbTexture

```lua
texture = SimpleColorSelectAPI:GetColorWheelThumbTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleColorSelectAPI:SetColorAlpha

```lua
SimpleColorSelectAPI:SetColorAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleColorSelectAPI:SetColorAlphaTexture

```lua
SimpleColorSelectAPI:SetColorAlphaTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleColorSelectAPI:SetColorAlphaThumbTexture

```lua
SimpleColorSelectAPI:SetColorAlphaThumbTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleColorSelectAPI:SetColorHSV

```lua
SimpleColorSelectAPI:SetColorHSV(hsvX, hsvY, hsvZ)
```

| Argument | Type | Notes |
|---|---|---|
| `hsvX` | `number` |  |
| `hsvY` | `number` |  |
| `hsvZ` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleColorSelectAPI:SetColorRGB

```lua
SimpleColorSelectAPI:SetColorRGB(rgbR, rgbG, rgbB)
```

| Argument | Type | Notes |
|---|---|---|
| `rgbR` | `number` |  |
| `rgbG` | `number` |  |
| `rgbB` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleColorSelectAPI:SetColorValueTexture

```lua
SimpleColorSelectAPI:SetColorValueTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleColorSelectAPI:SetColorValueThumbTexture

```lua
SimpleColorSelectAPI:SetColorValueThumbTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleColorSelectAPI:SetColorWheelTexture

```lua
SimpleColorSelectAPI:SetColorWheelTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleColorSelectAPI:SetColorWheelThumbTexture

```lua
SimpleColorSelectAPI:SetColorWheelThumbTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

## SimpleControlPointAPI

Source: [SimpleControlPointAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleControlPointAPIDocumentation.lua)

### SimpleControlPointAPI:GetOffset

```lua
offsetX, offsetY = SimpleControlPointAPI:GetOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### SimpleControlPointAPI:GetOrder

```lua
order = SimpleControlPointAPI:GetOrder()
```

| Returns | Type | Notes |
|---|---|---|
| `order` | `number` |  |

### SimpleControlPointAPI:SetOffset

```lua
SimpleControlPointAPI:SetOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleControlPointAPI:SetOrder

```lua
SimpleControlPointAPI:SetOrder(order)
```

| Argument | Type | Notes |
|---|---|---|
| `order` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleControlPointAPI:SetParent

```lua
SimpleControlPointAPI:SetParent(parent, order?)
```

| Argument | Type | Notes |
|---|---|---|
| `parent` | `SimplePathAnim` |  |
| `order` | `number` | optional |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

## SimpleEditBoxAPI

Source: [SimpleEditBoxAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleEditBoxAPIDocumentation.lua)

### SimpleEditBoxAPI:AddHistoryLine

```lua
SimpleEditBoxAPI:AddHistoryLine(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:ClearFocus

```lua
SimpleEditBoxAPI:ClearFocus()
```

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptedInput]`

### SimpleEditBoxAPI:ClearHighlightText

```lua
SimpleEditBoxAPI:ClearHighlightText()
```

### SimpleEditBoxAPI:ClearHistory

```lua
SimpleEditBoxAPI:ClearHistory()
```

### SimpleEditBoxAPI:Disable

```lua
SimpleEditBoxAPI:Disable()
```

### SimpleEditBoxAPI:Enable

```lua
SimpleEditBoxAPI:Enable()
```

### SimpleEditBoxAPI:GetAltArrowKeyMode

```lua
altMode = SimpleEditBoxAPI:GetAltArrowKeyMode()
```

| Returns | Type | Notes |
|---|---|---|
| `altMode` | `bool` |  |

### SimpleEditBoxAPI:GetBlinkSpeed

```lua
cursorBlinkSpeedSec = SimpleEditBoxAPI:GetBlinkSpeed()
```

| Returns | Type | Notes |
|---|---|---|
| `cursorBlinkSpeedSec` | `number` |  |

### SimpleEditBoxAPI:GetCursorPosition

```lua
cursorPosition = SimpleEditBoxAPI:GetCursorPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `cursorPosition` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Cursor; Enum.SecretAspect.Text]`

### SimpleEditBoxAPI:GetDisplayText

```lua
displayText = SimpleEditBoxAPI:GetDisplayText()
```

| Returns | Type | Notes |
|---|---|---|
| `displayText` | `string` |  |

Flags: `MayReturnNothing` `SecretReturnsForAspect=[Enum.SecretAspect.Text]`

### SimpleEditBoxAPI:GetFont

```lua
name, fontHeight, flags = SimpleEditBoxAPI:GetFont()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `fontHeight` | `uiUnit` |  |
| `flags` | `TBFFlags` |  |

### SimpleEditBoxAPI:GetFontObject

```lua
font = SimpleEditBoxAPI:GetFontObject()
```

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### SimpleEditBoxAPI:GetHighlightColor

```lua
colorR, colorG, colorB, colorA = SimpleEditBoxAPI:GetHighlightColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleEditBoxAPI:GetHistoryLines

```lua
numHistoryLines = SimpleEditBoxAPI:GetHistoryLines()
```

| Returns | Type | Notes |
|---|---|---|
| `numHistoryLines` | `number` |  |

### SimpleEditBoxAPI:GetIndentedWordWrap

```lua
isIndented = SimpleEditBoxAPI:GetIndentedWordWrap()
```

| Returns | Type | Notes |
|---|---|---|
| `isIndented` | `bool` |  |

### SimpleEditBoxAPI:GetInputLanguage

```lua
language = SimpleEditBoxAPI:GetInputLanguage()
```

| Returns | Type | Notes |
|---|---|---|
| `language` | `cstring` |  |

### SimpleEditBoxAPI:GetJustifyH

```lua
justifyH = SimpleEditBoxAPI:GetJustifyH()
```

| Returns | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

### SimpleEditBoxAPI:GetJustifyV

```lua
justifyV = SimpleEditBoxAPI:GetJustifyV()
```

| Returns | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

### SimpleEditBoxAPI:GetMaxBytes

```lua
maxBytes = SimpleEditBoxAPI:GetMaxBytes()
```

| Returns | Type | Notes |
|---|---|---|
| `maxBytes` | `number` |  |

### SimpleEditBoxAPI:GetMaxLetters

```lua
maxLetters = SimpleEditBoxAPI:GetMaxLetters()
```

| Returns | Type | Notes |
|---|---|---|
| `maxLetters` | `number` |  |

### SimpleEditBoxAPI:GetNumber

```lua
number? = SimpleEditBoxAPI:GetNumber()
```

| Returns | Type | Notes |
|---|---|---|
| `number` | `number` | nilable |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Text]`

### SimpleEditBoxAPI:GetNumLetters

```lua
numLetters = SimpleEditBoxAPI:GetNumLetters()
```

| Returns | Type | Notes |
|---|---|---|
| `numLetters` | `number` |  |

Flags: `MayReturnNothing`

### SimpleEditBoxAPI:GetNumLines

```lua
lines = SimpleEditBoxAPI:GetNumLines()
```

| Returns | Type | Notes |
|---|---|---|
| `lines` | `number` |  |

### SimpleEditBoxAPI:GetShadowColor

```lua
colorR, colorG, colorB, colorA = SimpleEditBoxAPI:GetShadowColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleEditBoxAPI:GetShadowOffset

```lua
offsetX, offsetY = SimpleEditBoxAPI:GetShadowOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### SimpleEditBoxAPI:GetSpacing

```lua
fontHeight = SimpleEditBoxAPI:GetSpacing()
```

| Returns | Type | Notes |
|---|---|---|
| `fontHeight` | `uiUnit` |  |

### SimpleEditBoxAPI:GetText

```lua
text = SimpleEditBoxAPI:GetText()
```

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Text]`

### SimpleEditBoxAPI:GetTextColor

```lua
colorR, colorG, colorB, colorA = SimpleEditBoxAPI:GetTextColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleEditBoxAPI:GetTextInsets

```lua
left, right, top, bottom = SimpleEditBoxAPI:GetTextInsets()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### SimpleEditBoxAPI:GetUTF8CursorPosition

```lua
cursorPosition = SimpleEditBoxAPI:GetUTF8CursorPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `cursorPosition` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Cursor; Enum.SecretAspect.Text]`

### SimpleEditBoxAPI:GetVisibleTextByteLimit

```lua
maxVisibleBytes = SimpleEditBoxAPI:GetVisibleTextByteLimit()
```

| Returns | Type | Notes |
|---|---|---|
| `maxVisibleBytes` | `number` |  |

### SimpleEditBoxAPI:HasFocus

```lua
hasFocus = SimpleEditBoxAPI:HasFocus()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFocus` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryFocus]`

### SimpleEditBoxAPI:HasText

```lua
hasText = SimpleEditBoxAPI:HasText()
```

| Returns | Type | Notes |
|---|---|---|
| `hasText` | `bool` |  |

### SimpleEditBoxAPI:HighlightText

```lua
SimpleEditBoxAPI:HighlightText(start, stop)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `number` | default `0` |
| `stop` | `number` | default `-1` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:Insert

```lua
SimpleEditBoxAPI:Insert(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:IsAlphabeticOnly

```lua
enabled = SimpleEditBoxAPI:IsAlphabeticOnly()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleEditBoxAPI:IsAutoFocus

```lua
autoFocus = SimpleEditBoxAPI:IsAutoFocus()
```

| Returns | Type | Notes |
|---|---|---|
| `autoFocus` | `bool` |  |

### SimpleEditBoxAPI:IsCountInvisibleLetters

```lua
countInvisibleLetters = SimpleEditBoxAPI:IsCountInvisibleLetters()
```

| Returns | Type | Notes |
|---|---|---|
| `countInvisibleLetters` | `bool` |  |

### SimpleEditBoxAPI:IsEnabled

```lua
isEnabled = SimpleEditBoxAPI:IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### SimpleEditBoxAPI:IsInIMECompositionMode

```lua
isInIMECompositionMode = SimpleEditBoxAPI:IsInIMECompositionMode()
```

| Returns | Type | Notes |
|---|---|---|
| `isInIMECompositionMode` | `bool` |  |

### SimpleEditBoxAPI:IsMultiLine

```lua
multiline = SimpleEditBoxAPI:IsMultiLine()
```

| Returns | Type | Notes |
|---|---|---|
| `multiline` | `bool` |  |

### SimpleEditBoxAPI:IsNumeric

```lua
isNumeric = SimpleEditBoxAPI:IsNumeric()
```

| Returns | Type | Notes |
|---|---|---|
| `isNumeric` | `bool` |  |

### SimpleEditBoxAPI:IsNumericFullRange

```lua
isNumeric = SimpleEditBoxAPI:IsNumericFullRange()
```

| Returns | Type | Notes |
|---|---|---|
| `isNumeric` | `bool` |  |

### SimpleEditBoxAPI:IsPassword

```lua
isPassword = SimpleEditBoxAPI:IsPassword()
```

| Returns | Type | Notes |
|---|---|---|
| `isPassword` | `bool` |  |

### SimpleEditBoxAPI:IsSecureText

```lua
isSecure = SimpleEditBoxAPI:IsSecureText()
```

| Returns | Type | Notes |
|---|---|---|
| `isSecure` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.SecureText]`

### SimpleEditBoxAPI:ResetInputMode

```lua
SimpleEditBoxAPI:ResetInputMode()
```

### SimpleEditBoxAPI:SetAlphabeticOnly

```lua
SimpleEditBoxAPI:SetAlphabeticOnly(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetAltArrowKeyMode

```lua
SimpleEditBoxAPI:SetAltArrowKeyMode(altMode)
```

| Argument | Type | Notes |
|---|---|---|
| `altMode` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetAutoFocus

```lua
SimpleEditBoxAPI:SetAutoFocus(autoFocus)
```

| Argument | Type | Notes |
|---|---|---|
| `autoFocus` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetBlinkSpeed

```lua
SimpleEditBoxAPI:SetBlinkSpeed(cursorBlinkSpeedSec)
```

| Argument | Type | Notes |
|---|---|---|
| `cursorBlinkSpeedSec` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetCountInvisibleLetters

```lua
SimpleEditBoxAPI:SetCountInvisibleLetters(countInvisibleLetters)
```

| Argument | Type | Notes |
|---|---|---|
| `countInvisibleLetters` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetCursorPosition

```lua
SimpleEditBoxAPI:SetCursorPosition(cursorPosition)
```

| Argument | Type | Notes |
|---|---|---|
| `cursorPosition` | `number` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Cursor]` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptedInput]`

### SimpleEditBoxAPI:SetEnabled

```lua
SimpleEditBoxAPI:SetEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetFocus

```lua
SimpleEditBoxAPI:SetFocus()
```

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptedInput]`

### SimpleEditBoxAPI:SetFont

```lua
success = SimpleEditBoxAPI:SetFont(fontFile, height, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresValidFontAsset` `RequiresValidFontHeight` `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetFontObject

```lua
SimpleEditBoxAPI:SetFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetHighlightColor

```lua
SimpleEditBoxAPI:SetHighlightColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetHistoryLines

```lua
SimpleEditBoxAPI:SetHistoryLines(numHistoryLines)
```

| Argument | Type | Notes |
|---|---|---|
| `numHistoryLines` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetIndentedWordWrap

```lua
SimpleEditBoxAPI:SetIndentedWordWrap(isIndented)
```

| Argument | Type | Notes |
|---|---|---|
| `isIndented` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetJustifyH

```lua
SimpleEditBoxAPI:SetJustifyH(justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetJustifyV

```lua
SimpleEditBoxAPI:SetJustifyV(justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetMaxBytes

```lua
SimpleEditBoxAPI:SetMaxBytes(maxBytes)
```

| Argument | Type | Notes |
|---|---|---|
| `maxBytes` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetMaxLetters

```lua
SimpleEditBoxAPI:SetMaxLetters(maxLetters)
```

| Argument | Type | Notes |
|---|---|---|
| `maxLetters` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetMultiLine

```lua
SimpleEditBoxAPI:SetMultiLine(multiline)
```

| Argument | Type | Notes |
|---|---|---|
| `multiline` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetNumber

```lua
SimpleEditBoxAPI:SetNumber(number)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetNumeric

```lua
SimpleEditBoxAPI:SetNumeric(isNumeric)
```

| Argument | Type | Notes |
|---|---|---|
| `isNumeric` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetNumericFullRange

```lua
SimpleEditBoxAPI:SetNumericFullRange(isNumeric)
```

| Argument | Type | Notes |
|---|---|---|
| `isNumeric` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetPassword

```lua
SimpleEditBoxAPI:SetPassword(isPassword)
```

| Argument | Type | Notes |
|---|---|---|
| `isPassword` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetSecureText

```lua
SimpleEditBoxAPI:SetSecureText(isSecure)
```

| Argument | Type | Notes |
|---|---|---|
| `isSecure` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.SecureText]` `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetSecurityDisablePaste

```lua
SimpleEditBoxAPI:SetSecurityDisablePaste()
```

### SimpleEditBoxAPI:SetSecurityDisableSetText

```lua
SimpleEditBoxAPI:SetSecurityDisableSetText()
```

### SimpleEditBoxAPI:SetShadowColor

```lua
SimpleEditBoxAPI:SetShadowColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetShadowOffset

```lua
SimpleEditBoxAPI:SetShadowOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetSpacing

```lua
SimpleEditBoxAPI:SetSpacing(fontHeight)
```

| Argument | Type | Notes |
|---|---|---|
| `fontHeight` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetText

```lua
SimpleEditBoxAPI:SetText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetTextColor

```lua
SimpleEditBoxAPI:SetTextColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetTextInsets

```lua
SimpleEditBoxAPI:SetTextInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:SetVisibleTextByteLimit

```lua
SimpleEditBoxAPI:SetVisibleTextByteLimit(maxVisibleBytes)
```

| Argument | Type | Notes |
|---|---|---|
| `maxVisibleBytes` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleEditBoxAPI:ToggleInputLanguage

```lua
SimpleEditBoxAPI:ToggleInputLanguage()
```

## SimpleFontAPI

Source: [SimpleFontAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleFontAPIDocumentation.lua)

### SimpleFontAPI:CopyFontObject

```lua
SimpleFontAPI:CopyFontObject(sourceFont)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceFont` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:GetAlpha

```lua
alpha = SimpleFontAPI:GetAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

### SimpleFontAPI:GetFont

```lua
fontFile, height, flags = SimpleFontAPI:GetFont()
```

| Returns | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

### SimpleFontAPI:GetFontHeight

```lua
height = SimpleFontAPI:GetFontHeight()
```

Return is either in uiUnits or internal height due to fixedHeight.

| Returns | Type | Notes |
|---|---|---|
| `height` | `number` |  |

### SimpleFontAPI:GetFontObject

```lua
font = SimpleFontAPI:GetFontObject()
```

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### SimpleFontAPI:GetFontObjectForAlphabet

```lua
font = SimpleFontAPI:GetFontObjectForAlphabet(alphabet)
```

| Argument | Type | Notes |
|---|---|---|
| `alphabet` | `FontAlphabet` |  |

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:GetIndentedWordWrap

```lua
wordWrap = SimpleFontAPI:GetIndentedWordWrap()
```

| Returns | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

### SimpleFontAPI:GetJustifyH

```lua
justifyH = SimpleFontAPI:GetJustifyH()
```

| Returns | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

### SimpleFontAPI:GetJustifyV

```lua
justifyV = SimpleFontAPI:GetJustifyV()
```

| Returns | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

### SimpleFontAPI:GetShadowColor

```lua
colorR, colorG, colorB, colorA = SimpleFontAPI:GetShadowColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleFontAPI:GetShadowOffset

```lua
offsetX, offsetY = SimpleFontAPI:GetShadowOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### SimpleFontAPI:GetSpacing

```lua
spacing = SimpleFontAPI:GetSpacing()
```

| Returns | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

### SimpleFontAPI:GetTextColor

```lua
colorR, colorG, colorB, colorA = SimpleFontAPI:GetTextColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleFontAPI:SetAlpha

```lua
SimpleFontAPI:SetAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetFont

```lua
SimpleFontAPI:SetFont(fontFile, height, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

Flags: `RequiresValidFontAsset` `RequiresValidFontHeight` `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetFontHeight

```lua
SimpleFontAPI:SetFontHeight(height)
```

Preserves all flags, does correct height conversion due to fixedHeight.

| Argument | Type | Notes |
|---|---|---|
| `height` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetFontObject

```lua
SimpleFontAPI:SetFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetIndentedWordWrap

```lua
SimpleFontAPI:SetIndentedWordWrap(wordWrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetJustifyH

```lua
SimpleFontAPI:SetJustifyH(justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetJustifyV

```lua
SimpleFontAPI:SetJustifyV(justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetShadowColor

```lua
SimpleFontAPI:SetShadowColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetShadowOffset

```lua
SimpleFontAPI:SetShadowOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetSpacing

```lua
SimpleFontAPI:SetSpacing(spacing)
```

| Argument | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontAPI:SetTextColor

```lua
SimpleFontAPI:SetTextColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleFontStringAPI

Source: [SimpleFontStringAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleFontStringAPIDocumentation.lua)

### SimpleFontStringAPI:CalculateScreenAreaFromCharacterSpan

```lua
areas? = SimpleFontStringAPI:CalculateScreenAreaFromCharacterSpan(leftIndex, rightIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `leftIndex` | `luaIndex` |  |
| `rightIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `areas` | `table`&lt;[`uiBoundsRect`](types-2.md#uiboundsrect)&gt; | nilable |

Flags: `RequiresFontStringTextAccess` `SecretWhenAnchoringSecret` `SecretReturnsForAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:CanNonSpaceWrap

```lua
wrap = SimpleFontStringAPI:CanNonSpaceWrap()
```

| Returns | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

### SimpleFontStringAPI:CanWordWrap

```lua
wrap = SimpleFontStringAPI:CanWordWrap()
```

| Returns | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

### SimpleFontStringAPI:ClearAlphaGradient

```lua
SimpleFontStringAPI:ClearAlphaGradient()
```

### SimpleFontStringAPI:ClearText

```lua
SimpleFontStringAPI:ClearText()
```

Sets text to an empty string and removes the Text secret aspect.

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.RemoveSecretAspects]`

### SimpleFontStringAPI:FindCharacterIndexAtCoordinate

```lua
characterIndex, inside = SimpleFontStringAPI:FindCharacterIndexAtCoordinate(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

| Returns | Type | Notes |
|---|---|---|
| `characterIndex` | `luaIndex` |  |
| `inside` | `bool` |  |

Flags: `MayReturnNothing` `RequiresFontStringTextAccess` `SecretWhenAnchoringSecret` `SecretReturnsForAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:GetAlphaGradient

```lua
start, length = SimpleFontStringAPI:GetAlphaGradient()
```

| Returns | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `length` | `number` |  |

### SimpleFontStringAPI:GetFieldSize

```lua
fieldSize = SimpleFontStringAPI:GetFieldSize()
```

| Returns | Type | Notes |
|---|---|---|
| `fieldSize` | `number` |  |

### SimpleFontStringAPI:GetFont

```lua
fontFile?, fontHeight, flags = SimpleFontStringAPI:GetFont()
```

| Returns | Type | Notes |
|---|---|---|
| `fontFile` | `FontAsset` | nilable |
| `fontHeight` | `uiUnit` |  |
| `flags` | `TBFFlags` |  |

### SimpleFontStringAPI:GetFontHeight

```lua
height = SimpleFontStringAPI:GetFontHeight(calculated)
```

| Argument | Type | Notes |
|---|---|---|
| `calculated` | `bool` | default `true` |

| Returns | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:GetFontObject

```lua
font = SimpleFontStringAPI:GetFontObject()
```

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### SimpleFontStringAPI:GetIndentedWordWrap

```lua
wrap = SimpleFontStringAPI:GetIndentedWordWrap()
```

| Returns | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

### SimpleFontStringAPI:GetJustifyH

```lua
justifyH = SimpleFontStringAPI:GetJustifyH()
```

| Returns | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

### SimpleFontStringAPI:GetJustifyV

```lua
justifyV = SimpleFontStringAPI:GetJustifyV()
```

| Returns | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

### SimpleFontStringAPI:GetLineHeight

```lua
lineHeight = SimpleFontStringAPI:GetLineHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `lineHeight` | `uiUnit` |  |

### SimpleFontStringAPI:GetMaxLines

```lua
maxLines = SimpleFontStringAPI:GetMaxLines()
```

| Returns | Type | Notes |
|---|---|---|
| `maxLines` | `number` |  |

### SimpleFontStringAPI:GetNumLines

```lua
numLines = SimpleFontStringAPI:GetNumLines()
```

| Returns | Type | Notes |
|---|---|---|
| `numLines` | `number` |  |

Flags: `SecretWhenAnchoringSecret`

### SimpleFontStringAPI:GetRotation

```lua
radians = SimpleFontStringAPI:GetRotation()
```

| Returns | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

### SimpleFontStringAPI:GetScaleAnimationMode

```lua
scaleAnimationMode = SimpleFontStringAPI:GetScaleAnimationMode()
```

| Returns | Type | Notes |
|---|---|---|
| `scaleAnimationMode` | [`FontStringScaleAnimationMode`](types.md#enumfontstringscaleanimationmode) |  |

### SimpleFontStringAPI:GetShadowColor

```lua
colorR, colorG, colorB, colorA = SimpleFontStringAPI:GetShadowColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleFontStringAPI:GetShadowOffset

```lua
offsetX, offsetY = SimpleFontStringAPI:GetShadowOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### SimpleFontStringAPI:GetSmoothScaling

```lua
smoothScaling = SimpleFontStringAPI:GetSmoothScaling()
```

| Returns | Type | Notes |
|---|---|---|
| `smoothScaling` | `bool` |  |

### SimpleFontStringAPI:GetSpacing

```lua
spacing = SimpleFontStringAPI:GetSpacing()
```

| Returns | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

### SimpleFontStringAPI:GetStringHeight

```lua
height = SimpleFontStringAPI:GetStringHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`

### SimpleFontStringAPI:GetStringWidth

```lua
width = SimpleFontStringAPI:GetStringWidth()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`

### SimpleFontStringAPI:GetText

```lua
text = SimpleFontStringAPI:GetText()
```

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Text]`

### SimpleFontStringAPI:GetTextColor

```lua
colorR, colorG, colorB, colorA = SimpleFontStringAPI:GetTextColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `MayReturnNothing` `SecretReturnsForAspect=[Enum.SecretAspect.VertexColor; Enum.SecretAspect.Alpha]`

### SimpleFontStringAPI:GetTextScale

```lua
textScale = SimpleFontStringAPI:GetTextScale()
```

| Returns | Type | Notes |
|---|---|---|
| `textScale` | `number` |  |

### SimpleFontStringAPI:GetUnboundedStringWidth

```lua
width = SimpleFontStringAPI:GetUnboundedStringWidth()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`

### SimpleFontStringAPI:GetUnboundedStringWidthForText

```lua
width = SimpleFontStringAPI:GetUnboundedStringWidthForText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret` `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:GetWrappedWidth

```lua
width = SimpleFontStringAPI:GetWrappedWidth()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`

### SimpleFontStringAPI:IsTruncated

```lua
isTruncated = SimpleFontStringAPI:IsTruncated()
```

| Returns | Type | Notes |
|---|---|---|
| `isTruncated` | `bool` |  |

Flags: `SecretWhenAnchoringSecret`

### SimpleFontStringAPI:OnColorsUpdated

```lua
SimpleFontStringAPI:OnColorsUpdated()
```

### SimpleFontStringAPI:SetAlphaGradient

```lua
isWithinText = SimpleFontStringAPI:SetAlphaGradient(start, length)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `length` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isWithinText` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetDesaturateEmbeddedTextures

```lua
SimpleFontStringAPI:SetDesaturateEmbeddedTextures(desaturate)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetFixedColor

```lua
SimpleFontStringAPI:SetFixedColor(fixedColor)
```

| Argument | Type | Notes |
|---|---|---|
| `fixedColor` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetFont

```lua
success = SimpleFontStringAPI:SetFont(fontFile, fontHeight, flags?)
```

| Argument | Type | Notes |
|---|---|---|
| `fontFile` | `FontAsset` |  |
| `fontHeight` | `uiFontHeight` |  |
| `flags` | `TBFFlags` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresValidFontAsset` `RequiresValidFontHeight` `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetFontHeight

```lua
SimpleFontStringAPI:SetFontHeight(height)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetFontObject

```lua
SimpleFontStringAPI:SetFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetFormattedText

```lua
SimpleFontStringAPI:SetFormattedText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenTainted`

### SimpleFontStringAPI:SetIndentedWordWrap

```lua
SimpleFontStringAPI:SetIndentedWordWrap(wrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetJustifyH

```lua
SimpleFontStringAPI:SetJustifyH(justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetJustifyV

```lua
SimpleFontStringAPI:SetJustifyV(justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetMaxLines

```lua
SimpleFontStringAPI:SetMaxLines(maxLines)
```

| Argument | Type | Notes |
|---|---|---|
| `maxLines` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetNonSpaceWrap

```lua
SimpleFontStringAPI:SetNonSpaceWrap(wrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetRotation

```lua
SimpleFontStringAPI:SetRotation(radians)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetScaleAnimationMode

```lua
SimpleFontStringAPI:SetScaleAnimationMode(scaleAnimationMode)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleAnimationMode` | [`FontStringScaleAnimationMode`](types.md#enumfontstringscaleanimationmode) |  |

Flags: `SecretArguments=NotAllowed`

### SimpleFontStringAPI:SetShadowColor

```lua
SimpleFontStringAPI:SetShadowColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetShadowOffset

```lua
SimpleFontStringAPI:SetShadowOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetSmoothScaling

```lua
SimpleFontStringAPI:SetSmoothScaling(smoothScaling)
```

| Argument | Type | Notes |
|---|---|---|
| `smoothScaling` | `bool` | If true, text height will not snap to nearest whole numbers for scaled font strings. |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetSpacing

```lua
SimpleFontStringAPI:SetSpacing(spacing)
```

| Argument | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetText

```lua
SimpleFontStringAPI:SetText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | default `""` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenTainted`

### SimpleFontStringAPI:SetTextColor

```lua
SimpleFontStringAPI:SetTextColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.VertexColor; Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenTainted`

### SimpleFontStringAPI:SetTextHeight

```lua
SimpleFontStringAPI:SetTextHeight(height)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetTextScale

```lua
SimpleFontStringAPI:SetTextScale(textScale)
```

| Argument | Type | Notes |
|---|---|---|
| `textScale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFontStringAPI:SetTextToFit

```lua
SimpleFontStringAPI:SetTextToFit(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | default `""` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenTainted`

### SimpleFontStringAPI:SetWordWrap

```lua
SimpleFontStringAPI:SetWordWrap(wrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleFrameAPI

Source: [SimpleFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleFrameAPIDocumentation.lua)

### SimpleFrameAPI:AbortDrag

```lua
SimpleFrameAPI:AbortDrag()
```

### SimpleFrameAPI:AddRoleset

```lua
SimpleFrameAPI:AddRoleset(roleset)
```

Adds a roleset tag to this frame without removing existing ones.

| Argument | Type | Notes |
|---|---|---|
| `roleset` | `string` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:CanChangeAttribute

```lua
canChangeAttributes = SimpleFrameAPI:CanChangeAttribute()
```

| Returns | Type | Notes |
|---|---|---|
| `canChangeAttributes` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleFrameAPI:ClearAlphaGradient

```lua
SimpleFrameAPI:ClearAlphaGradient()
```

### SimpleFrameAPI:ClearAttribute

```lua
cleared = SimpleFrameAPI:ClearAttribute(attributeName)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `cleared` | `bool` |  |

Flags: `IsProtectedFunction` `SecretReturnsForAspect=[Enum.SecretAspect.Attributes]` `SecretArguments=NotAllowed`

### SimpleFrameAPI:ClearAttributes

```lua
SimpleFrameAPI:ClearAttributes()
```

Flags: `IsProtectedFunction`

### SimpleFrameAPI:CreateFontString

```lua
line = SimpleFrameAPI:CreateFontString(name?, drawLayer?, templateName?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | optional |
| `drawLayer` | `DrawLayer` | optional |
| `templateName` | `cstring` | optional |

| Returns | Type | Notes |
|---|---|---|
| `line` | `SimpleFontString` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleFrameAPI:CreateLine

```lua
line = SimpleFrameAPI:CreateLine(name?, drawLayer?, templateName?, subLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | optional |
| `drawLayer` | `DrawLayer` | optional |
| `templateName` | `cstring` | optional |
| `subLevel` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `line` | `SimpleLine` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleFrameAPI:CreateMaskTexture

```lua
maskTexture = SimpleFrameAPI:CreateMaskTexture(name?, drawLayer?, templateName?, subLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | optional |
| `drawLayer` | `DrawLayer` | optional |
| `templateName` | `cstring` | optional |
| `subLevel` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `maskTexture` | `SimpleMaskTexture` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleFrameAPI:CreateTexture

```lua
texture = SimpleFrameAPI:CreateTexture(name?, drawLayer?, templateName?, subLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | optional |
| `drawLayer` | `DrawLayer` | optional |
| `templateName` | `cstring` | optional |
| `subLevel` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleFrameAPI:CreateVectorGraphics

```lua
vectorGraphics = SimpleFrameAPI:CreateVectorGraphics(name?, drawLayer?, templateName?, subLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | optional |
| `drawLayer` | `DrawLayer` | optional |
| `templateName` | `cstring` | optional |
| `subLevel` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `vectorGraphics` | `SimpleVectorGraphics` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleFrameAPI:DesaturateHierarchy

```lua
SimpleFrameAPI:DesaturateHierarchy(desaturation, excludeRoot)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturation` | `number` |  |
| `excludeRoot` | `bool` | default `false` |

Flags: `SecretArguments=NotAllowed`

### SimpleFrameAPI:DisableDrawLayer

```lua
SimpleFrameAPI:DisableDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:DoesClipChildren

```lua
clipsChildren = SimpleFrameAPI:DoesClipChildren()
```

| Returns | Type | Notes |
|---|---|---|
| `clipsChildren` | `bool` |  |

### SimpleFrameAPI:DoesHyperlinkPropagateToParent

```lua
canPropagate = SimpleFrameAPI:DoesHyperlinkPropagateToParent()
```

Returns whether hyperlink events (ex. OnHyperlinkEnter, OnHyperlinkLeave, OnHyperlinkClick) are propagated to this frame's parent.

| Returns | Type | Notes |
|---|---|---|
| `canPropagate` | `bool` |  |

### SimpleFrameAPI:EnableDrawLayer

```lua
SimpleFrameAPI:EnableDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:EnableGamePadButton

```lua
SimpleFrameAPI:EnableGamePadButton(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleFrameAPI:EnableGamePadStick

```lua
SimpleFrameAPI:EnableGamePadStick(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleFrameAPI:EnableKeyboard

```lua
SimpleFrameAPI:EnableKeyboard(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleFrameAPI:ExecuteAttribute

```lua
success, returns?, ... = SimpleFrameAPI:ExecuteAttribute(attributeName, arguments?, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |
| `arguments` | `cstring` | optional; repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `returns` | `cstring` | nilable; repeats (stride index 1) |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Attributes]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:GetAlpha

```lua
alpha = SimpleFrameAPI:GetAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Alpha]`

### SimpleFrameAPI:GetAttribute

```lua
value = SimpleFrameAPI:GetAttribute(attributeName)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `cstring` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Attributes]` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:GetBoundsRect

```lua
left, bottom, width, height = SimpleFrameAPI:GetBoundsRect()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` | `ConditionalSecret` |
| `bottom` | `uiUnit` | `ConditionalSecret` |
| `width` | `uiUnit` | `ConditionalSecret` |
| `height` | `uiUnit` | `ConditionalSecret` |

### SimpleFrameAPI:GetChildren

```lua
children, ... = SimpleFrameAPI:GetChildren()
```

| Returns | Type | Notes |
|---|---|---|
| `children` | `SimpleFrame` | repeats (stride index 1) |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Hierarchy]`

### SimpleFrameAPI:GetClampRectInsets

```lua
left, right, top, bottom = SimpleFrameAPI:GetClampRectInsets()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### SimpleFrameAPI:GetDontSavePosition

```lua
dontSave = SimpleFrameAPI:GetDontSavePosition()
```

| Returns | Type | Notes |
|---|---|---|
| `dontSave` | `bool` |  |

### SimpleFrameAPI:GetEffectiveAlpha

```lua
effectiveAlpha = SimpleFrameAPI:GetEffectiveAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `effectiveAlpha` | `SingleColorValue` |  |

Flags: `RequiresScriptObjectAlphaAccess` `SecretReturnsForAspect=[Enum.SecretAspect.Alpha]`

### SimpleFrameAPI:GetEffectivelyFlattensRenderLayers

```lua
flatten = SimpleFrameAPI:GetEffectivelyFlattensRenderLayers()
```

| Returns | Type | Notes |
|---|---|---|
| `flatten` | `bool` |  |

### SimpleFrameAPI:GetEffectiveScale

```lua
effectiveScale = SimpleFrameAPI:GetEffectiveScale()
```

| Returns | Type | Notes |
|---|---|---|
| `effectiveScale` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Scale]`

### SimpleFrameAPI:GetFlattensRenderLayers

```lua
flatten = SimpleFrameAPI:GetFlattensRenderLayers()
```

| Returns | Type | Notes |
|---|---|---|
| `flatten` | `bool` |  |

### SimpleFrameAPI:GetFrameLevel

```lua
frameLevel = SimpleFrameAPI:GetFrameLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `frameLevel` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.FrameLevel]`

### SimpleFrameAPI:GetFrameStrata

```lua
strata = SimpleFrameAPI:GetFrameStrata()
```

| Returns | Type | Notes |
|---|---|---|
| `strata` | `FrameStrata` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.FrameStrata]`

### SimpleFrameAPI:GetHighestFrameLevel

```lua
frameLevel = SimpleFrameAPI:GetHighestFrameLevel(iterateAllChildren)
```

Returns the highest framelevel of the frame and its first order children, or all children if iterateAllChildren is true.

| Argument | Type | Notes |
|---|---|---|
| `iterateAllChildren` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `frameLevel` | `number` | `ConditionalSecret` |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:GetHitRectInsets

```lua
left, right, top, bottom = SimpleFrameAPI:GetHitRectInsets()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### SimpleFrameAPI:GetHyperlinksEnabled

```lua
enabled = SimpleFrameAPI:GetHyperlinksEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleFrameAPI:GetID

```lua
id = SimpleFrameAPI:GetID()
```

| Returns | Type | Notes |
|---|---|---|
| `id` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ID]`

### SimpleFrameAPI:GetNumChildren

```lua
numChildren = SimpleFrameAPI:GetNumChildren()
```

| Returns | Type | Notes |
|---|---|---|
| `numChildren` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Hierarchy]`

### SimpleFrameAPI:GetNumRegions

```lua
numRegions = SimpleFrameAPI:GetNumRegions()
```

| Returns | Type | Notes |
|---|---|---|
| `numRegions` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Hierarchy]`

### SimpleFrameAPI:GetOnUpdateMode

```lua
onUpdateMode = SimpleFrameAPI:GetOnUpdateMode()
```

Returns the currently configured OnUpdate script execution mode.

| Returns | Type | Notes |
|---|---|---|
| `onUpdateMode` | [`OnUpdateMode`](types.md#enumonupdatemode) |  |

### SimpleFrameAPI:GetPropagateKeyboardInput

```lua
propagate = SimpleFrameAPI:GetPropagateKeyboardInput()
```

| Returns | Type | Notes |
|---|---|---|
| `propagate` | `bool` |  |

### SimpleFrameAPI:GetRaisedFrameLevel

```lua
frameLevel = SimpleFrameAPI:GetRaisedFrameLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `frameLevel` | `number` |  |

### SimpleFrameAPI:GetRegions

```lua
regions, ... = SimpleFrameAPI:GetRegions()
```

| Returns | Type | Notes |
|---|---|---|
| `regions` | `SimpleRegion` | repeats (stride index 1) |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Hierarchy]`

### SimpleFrameAPI:GetResizeBounds

```lua
minWidth, minHeight, maxWidth, maxHeight = SimpleFrameAPI:GetResizeBounds()
```

| Returns | Type | Notes |
|---|---|---|
| `minWidth` | `uiUnit` |  |
| `minHeight` | `uiUnit` |  |
| `maxWidth` | `uiUnit` |  |
| `maxHeight` | `uiUnit` |  |

### SimpleFrameAPI:GetRolesetNames

```lua
rolesets = SimpleFrameAPI:GetRolesetNames()
```

Returns the roleset tags assigned to this frame. Returns a list containing 'roleless' if none are assigned.

| Returns | Type | Notes |
|---|---|---|
| `rolesets` | `table`&lt;`string`&gt; |  |

### SimpleFrameAPI:GetScale

```lua
frameScale = SimpleFrameAPI:GetScale()
```

| Returns | Type | Notes |
|---|---|---|
| `frameScale` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Scale]`

### SimpleFrameAPI:GetWindow

```lua
window = SimpleFrameAPI:GetWindow()
```

| Returns | Type | Notes |
|---|---|---|
| `window` | `SimpleWindow` |  |

### SimpleFrameAPI:HasAlphaGradient

```lua
hasAlphaGradient = SimpleFrameAPI:HasAlphaGradient()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAlphaGradient` | `bool` |  |

### SimpleFrameAPI:HasFixedFrameLevel

```lua
isFixed = SimpleFrameAPI:HasFixedFrameLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `isFixed` | `bool` |  |

### SimpleFrameAPI:HasFixedFrameStrata

```lua
isFixed = SimpleFrameAPI:HasFixedFrameStrata()
```

| Returns | Type | Notes |
|---|---|---|
| `isFixed` | `bool` |  |

### SimpleFrameAPI:Hide

```lua
SimpleFrameAPI:Hide()
```

Flags: `IsProtectedFunction`

### SimpleFrameAPI:InterceptStartDrag

```lua
success = SimpleFrameAPI:InterceptStartDrag(delegate)
```

| Argument | Type | Notes |
|---|---|---|
| `delegate` | `SimpleFrame` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:IsClampedToScreen

```lua
clampedToScreen = SimpleFrameAPI:IsClampedToScreen()
```

| Returns | Type | Notes |
|---|---|---|
| `clampedToScreen` | `bool` |  |

### SimpleFrameAPI:IsDrawLayerEnabled

```lua
isEnabled = SimpleFrameAPI:IsDrawLayerEnabled(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:IsEventRegistered

```lua
isRegistered, units?, ... = SimpleFrameAPI:IsEventRegistered(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRegistered` | `bool` |  |
| `units` | [`UnitTokenType`](types-2.md#enumunittokentype) | nilable; repeats (stride index 1) |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]`

### SimpleFrameAPI:IsFrameBuffer

```lua
isFrameBuffer = SimpleFrameAPI:IsFrameBuffer()
```

| Returns | Type | Notes |
|---|---|---|
| `isFrameBuffer` | `bool` |  |

### SimpleFrameAPI:IsGamePadButtonEnabled

```lua
enabled = SimpleFrameAPI:IsGamePadButtonEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleFrameAPI:IsGamePadStickEnabled

```lua
enabled = SimpleFrameAPI:IsGamePadStickEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleFrameAPI:IsHighlightLocked

```lua
locked = SimpleFrameAPI:IsHighlightLocked()
```

| Returns | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |

### SimpleFrameAPI:IsIgnoringChildrenForBounds

```lua
ignore = SimpleFrameAPI:IsIgnoringChildrenForBounds()
```

| Returns | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

### SimpleFrameAPI:IsIgnoringParentAlpha

```lua
ignore = SimpleFrameAPI:IsIgnoringParentAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

### SimpleFrameAPI:IsIgnoringParentScale

```lua
ignore = SimpleFrameAPI:IsIgnoringParentScale()
```

| Returns | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

### SimpleFrameAPI:IsKeyboardEnabled

```lua
enabled = SimpleFrameAPI:IsKeyboardEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleFrameAPI:IsMovable

```lua
isMovable = SimpleFrameAPI:IsMovable()
```

| Returns | Type | Notes |
|---|---|---|
| `isMovable` | `bool` |  |

### SimpleFrameAPI:IsObjectLoaded

```lua
isLoaded = SimpleFrameAPI:IsObjectLoaded()
```

| Returns | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |

### SimpleFrameAPI:IsResizable

```lua
resizable = SimpleFrameAPI:IsResizable()
```

| Returns | Type | Notes |
|---|---|---|
| `resizable` | `bool` |  |

### SimpleFrameAPI:IsRolesetFiltered

```lua
isRolesetFiltered = SimpleFrameAPI:IsRolesetFiltered()
```

Returns whether this frame is hidden because of its rolesets being filtered.

| Returns | Type | Notes |
|---|---|---|
| `isRolesetFiltered` | `bool` |  |

### SimpleFrameAPI:IsShown

```lua
isShown = SimpleFrameAPI:IsShown()
```

| Returns | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Shown]`

### SimpleFrameAPI:IsToplevel

```lua
isTopLevel = SimpleFrameAPI:IsToplevel()
```

| Returns | Type | Notes |
|---|---|---|
| `isTopLevel` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Toplevel]`

### SimpleFrameAPI:IsUserPlaced

```lua
isUserPlaced = SimpleFrameAPI:IsUserPlaced()
```

| Returns | Type | Notes |
|---|---|---|
| `isUserPlaced` | `bool` |  |

### SimpleFrameAPI:IsUsingParentLevel

```lua
usingParentLevel = SimpleFrameAPI:IsUsingParentLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `usingParentLevel` | `bool` |  |

### SimpleFrameAPI:IsVisible

```lua
isVisible = SimpleFrameAPI:IsVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Shown]`

### SimpleFrameAPI:LockHighlight

```lua
SimpleFrameAPI:LockHighlight()
```

### SimpleFrameAPI:Lower

```lua
SimpleFrameAPI:Lower()
```

Flags: `IsProtectedFunction`

### SimpleFrameAPI:Raise

```lua
SimpleFrameAPI:Raise()
```

Flags: `IsProtectedFunction`

### SimpleFrameAPI:RegisterAllEvents

```lua
SimpleFrameAPI:RegisterAllEvents()
```

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]` `AddsForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]`

### SimpleFrameAPI:RegisterEvent

```lua
registered = SimpleFrameAPI:RegisterEvent(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]` `AddsForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]`

### SimpleFrameAPI:RegisterEventCallback

```lua
registered = SimpleFrameAPI:RegisterEventCallback(eventName, cb)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `cb` | [`FrameEventCallbackType`](types-2.md#frameeventcallbacktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]` `AddsForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]`

### SimpleFrameAPI:RegisterForDrag

```lua
SimpleFrameAPI:RegisterForDrag(buttons, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `buttons` | `MouseButton` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:RegisterUnitEvent

```lua
registered = SimpleFrameAPI:RegisterUnitEvent(eventName, units, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `units` | [`UnitTokenType`](types-2.md#enumunittokentype) | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]` `AddsForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]`

### SimpleFrameAPI:RegisterUnitEventCallback

```lua
registered = SimpleFrameAPI:RegisterUnitEventCallback(eventName, cb, units, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `cb` | [`FrameEventCallbackType`](types-2.md#frameeventcallbacktype) |  |
| `units` | [`UnitTokenType`](types-2.md#enumunittokentype) | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]` `AddsForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]`

### SimpleFrameAPI:RemoveRoleset

```lua
SimpleFrameAPI:RemoveRoleset(roleset)
```

Removes a roleset tag from this frame.

| Argument | Type | Notes |
|---|---|---|
| `roleset` | `string` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:ResizeToBoundsRect

```lua
SimpleFrameAPI:ResizeToBoundsRect()
```

Flags: `IsProtectedFunction`

### SimpleFrameAPI:RotateTextures

```lua
SimpleFrameAPI:RotateTextures(radians, x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |
| `x` | `number` | default `0.5` |
| `y` | `number` | default `0.5` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetAlpha

```lua
SimpleFrameAPI:SetAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenTainted`

### SimpleFrameAPI:SetAlphaFromBoolean

```lua
SimpleFrameAPI:SetAlphaFromBoolean(value, alphaIfTrue, alphaIfFalse)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `bool` |  |
| `alphaIfTrue` | `SingleColorValue` | default `255` |
| `alphaIfFalse` | `SingleColorValue` | default `0` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenTainted`

### SimpleFrameAPI:SetAlphaGradient

```lua
SimpleFrameAPI:SetAlphaGradient(index, gradient)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `gradient` | `vector2` (`Vector2DMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetAttribute

```lua
SimpleFrameAPI:SetAttribute(attributeName, value)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |
| `value` | `cstring` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Attributes]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetAttributeNoHandler

```lua
SimpleFrameAPI:SetAttributeNoHandler(attributeName, value)
```

| Argument | Type | Notes |
|---|---|---|
| `attributeName` | `cstring` |  |
| `value` | `cstring` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Attributes]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetClampedToScreen

```lua
SimpleFrameAPI:SetClampedToScreen(clampedToScreen)
```

| Argument | Type | Notes |
|---|---|---|
| `clampedToScreen` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleFrameAPI:SetClampRectInsets

```lua
SimpleFrameAPI:SetClampRectInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetClipsChildren

```lua
SimpleFrameAPI:SetClipsChildren(clipsChildren)
```

| Argument | Type | Notes |
|---|---|---|
| `clipsChildren` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetDontSavePosition

```lua
SimpleFrameAPI:SetDontSavePosition(dontSave)
```

| Argument | Type | Notes |
|---|---|---|
| `dontSave` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetDrawLayerEnabled

```lua
SimpleFrameAPI:SetDrawLayerEnabled(layer, isEnabled)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `isEnabled` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetFixedFrameLevel

```lua
SimpleFrameAPI:SetFixedFrameLevel(isFixed)
```

| Argument | Type | Notes |
|---|---|---|
| `isFixed` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetFixedFrameStrata

```lua
SimpleFrameAPI:SetFixedFrameStrata(isFixed)
```

| Argument | Type | Notes |
|---|---|---|
| `isFixed` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetFlattensRenderLayers

```lua
SimpleFrameAPI:SetFlattensRenderLayers(flatten)
```

| Argument | Type | Notes |
|---|---|---|
| `flatten` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetFrameLevel

```lua
SimpleFrameAPI:SetFrameLevel(frameLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `frameLevel` | `number` |  |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.FrameLevel]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetFrameStrata

```lua
SimpleFrameAPI:SetFrameStrata(strata)
```

| Argument | Type | Notes |
|---|---|---|
| `strata` | `FrameStrata` |  |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.FrameStrata]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetHighlightLocked

```lua
SimpleFrameAPI:SetHighlightLocked(locked)
```

| Argument | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetHitRectInsets

```lua
SimpleFrameAPI:SetHitRectInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleFrameAPI:SetHyperlinkPropagateToParent

```lua
SimpleFrameAPI:SetHyperlinkPropagateToParent(canPropagate)
```

Enables or disables propagating hyperlink events (ex. OnHyperlinkEnter, OnHyperlinkLeave, OnHyperlinkClick) to this frame's parent.

| Argument | Type | Notes |
|---|---|---|
| `canPropagate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.UntrustedScriptExecution]`

### SimpleFrameAPI:SetHyperlinksEnabled

```lua
SimpleFrameAPI:SetHyperlinksEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleFrameAPI:SetID

```lua
SimpleFrameAPI:SetID(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.ID]` `SecretArguments=AllowedWhenTainted`

### SimpleFrameAPI:SetIgnoreParentAlpha

```lua
SimpleFrameAPI:SetIgnoreParentAlpha(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetIgnoreParentScale

```lua
SimpleFrameAPI:SetIgnoreParentScale(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleFrameAPI:SetIgnoringChildrenForBounds

```lua
SimpleFrameAPI:SetIgnoringChildrenForBounds(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetIsFrameBuffer

```lua
SimpleFrameAPI:SetIsFrameBuffer(isFrameBuffer)
```

| Argument | Type | Notes |
|---|---|---|
| `isFrameBuffer` | `bool` |  |

Flags: `SecretArguments=NotAllowed`

### SimpleFrameAPI:SetMovable

```lua
SimpleFrameAPI:SetMovable(movable)
```

| Argument | Type | Notes |
|---|---|---|
| `movable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetOnUpdateMode

```lua
SimpleFrameAPI:SetOnUpdateMode(onUpdateMode)
```

Changes when OnUpdate scripts are executed for this object.

| Argument | Type | Notes |
|---|---|---|
| `onUpdateMode` | [`OnUpdateMode`](types.md#enumonupdatemode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetPropagateKeyboardInput

```lua
SimpleFrameAPI:SetPropagateKeyboardInput(propagate)
```

| Argument | Type | Notes |
|---|---|---|
| `propagate` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetResizable

```lua
SimpleFrameAPI:SetResizable(resizable)
```

| Argument | Type | Notes |
|---|---|---|
| `resizable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetResizeBounds

```lua
SimpleFrameAPI:SetResizeBounds(minWidth, minHeight, maxWidth?, maxHeight?)
```

| Argument | Type | Notes |
|---|---|---|
| `minWidth` | `uiUnit` |  |
| `minHeight` | `uiUnit` |  |
| `maxWidth` | `uiUnit` | optional |
| `maxHeight` | `uiUnit` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetRolesets

```lua
SimpleFrameAPI:SetRolesets(rolesetsString?)
```

Sets the roleset tags for this frame, used by the UI mode system to gate visibility. Supports comma-separated names to assign multiple rolesets. Pass nil to clear.

| Argument | Type | Notes |
|---|---|---|
| `rolesetsString` | `cstring` | optional |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetScale

```lua
SimpleFrameAPI:SetScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.Scale]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetShown

```lua
SimpleFrameAPI:SetShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.Shown]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetToplevel

```lua
SimpleFrameAPI:SetToplevel(topLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `topLevel` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.Toplevel]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetUserPlaced

```lua
SimpleFrameAPI:SetUserPlaced(userPlaced)
```

| Argument | Type | Notes |
|---|---|---|
| `userPlaced` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetUsingParentLevel

```lua
SimpleFrameAPI:SetUsingParentLevel(usingParentLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `usingParentLevel` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:SetWindow

```lua
SimpleFrameAPI:SetWindow(window?)
```

| Argument | Type | Notes |
|---|---|---|
| `window` | `SimpleWindow` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:Show

```lua
SimpleFrameAPI:Show()
```

Flags: `IsProtectedFunction`

### SimpleFrameAPI:StartMoving

```lua
SimpleFrameAPI:StartMoving(alwaysStartFromMouse)
```

| Argument | Type | Notes |
|---|---|---|
| `alwaysStartFromMouse` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:StartSizing

```lua
SimpleFrameAPI:StartSizing(resizePoint?, alwaysStartFromMouse)
```

| Argument | Type | Notes |
|---|---|---|
| `resizePoint` | `FramePoint` | optional |
| `alwaysStartFromMouse` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameAPI:StopMovingOrSizing

```lua
SimpleFrameAPI:StopMovingOrSizing()
```

Flags: `IsProtectedFunction`

### SimpleFrameAPI:UnlockHighlight

```lua
SimpleFrameAPI:UnlockHighlight()
```

### SimpleFrameAPI:UnregisterAllEvents

```lua
SimpleFrameAPI:UnregisterAllEvents()
```

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]` `AddsForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]`

### SimpleFrameAPI:UnregisterEvent

```lua
registered = SimpleFrameAPI:UnregisterEvent(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]` `AddsForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.EventRegistrations]`

## SimpleFrameScriptObjectAPI

Source: [SimpleFrameScriptObjectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleFrameScriptObjectAPIDocumentation.lua)

### SimpleFrameScriptObjectAPI:AddAccessRestrictions

```lua
SimpleFrameScriptObjectAPI:AddAccessRestrictions(restrictions)
```

Adds access restrictions to a script object, preventing it from being used in API calls when enforced.

| Argument | Type | Notes |
|---|---|---|
| `restrictions` | [`ScriptObjectAccessRestriction`](types-2.md#enumscriptobjectaccessrestriction) |  |

Flags: `HasRestrictions` `SecretArguments=NotAllowed`

### SimpleFrameScriptObjectAPI:AddForbiddenAspects

```lua
SimpleFrameScriptObjectAPI:AddForbiddenAspects(aspects)
```

Adds forbidden aspects to a script object, restricting access to various functionalities such as script bindings.

| Argument | Type | Notes |
|---|---|---|
| `aspects` | [`ForbiddenAspect`](types.md#enumforbiddenaspect) |  |

Flags: `HasRestrictions` `SecretArguments=NotAllowed`

### SimpleFrameScriptObjectAPI:AddSecretAspect

```lua
SimpleFrameScriptObjectAPI:AddSecretAspect(aspect)
```

| Argument | Type | Notes |
|---|---|---|
| `aspect` | [`SecretAspect`](types-2.md#enumsecretaspect) | `NeverSecret` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameScriptObjectAPI:CanBeAccessedInContext

```lua
canAccess = SimpleFrameScriptObjectAPI:CanBeAccessedInContext()
```

Returns whether the current Lua execution context has permission to access this object.

| Returns | Type | Notes |
|---|---|---|
| `canAccess` | `bool` | False if access is denied, such as when execution is tainted and the object is forbidden or enforcing access restrictions. |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleFrameScriptObjectAPI:GetAccessRestrictions

```lua
restrictions = SimpleFrameScriptObjectAPI:GetAccessRestrictions()
```

Returns the mask of all access restrictions applied to this object.

| Returns | Type | Notes |
|---|---|---|
| `restrictions` | [`ScriptObjectAccessRestriction`](types-2.md#enumscriptobjectaccessrestriction) |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleFrameScriptObjectAPI:GetForbiddenAspects

```lua
aspects = SimpleFrameScriptObjectAPI:GetForbiddenAspects()
```

Returns the mask of all forbidden aspects applied to this object.

| Returns | Type | Notes |
|---|---|---|
| `aspects` | [`ForbiddenAspect`](types.md#enumforbiddenaspect) |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleFrameScriptObjectAPI:GetInheritableForbiddenAspects

```lua
aspects = SimpleFrameScriptObjectAPI:GetInheritableForbiddenAspects(path)
```

Returns the mask of all forbidden aspects applied to this object that can propagate to others.

| Argument | Type | Notes |
|---|---|---|
| `path` | [`ScriptObjectPropagationPath`](types-2.md#enumscriptobjectpropagationpath) |  |

| Returns | Type | Notes |
|---|---|---|
| `aspects` | [`ForbiddenAspect`](types.md#enumforbiddenaspect) |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]` `SecretArguments=NotAllowed`

### SimpleFrameScriptObjectAPI:GetName

```lua
name = SimpleFrameScriptObjectAPI:GetName()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectName]`

### SimpleFrameScriptObjectAPI:GetObjectTable

```lua
objectTable = SimpleFrameScriptObjectAPI:GetObjectTable()
```

| Returns | Type | Notes |
|---|---|---|
| `objectTable` | `FrameScriptObject` |  |

### SimpleFrameScriptObjectAPI:GetObjectType

```lua
objectType = SimpleFrameScriptObjectAPI:GetObjectType()
```

| Returns | Type | Notes |
|---|---|---|
| `objectType` | `cstring` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectType]`

### SimpleFrameScriptObjectAPI:HasAccessConstraints

```lua
hasAccessConstraints = SimpleFrameScriptObjectAPI:HasAccessConstraints()
```

Returns whether this object has any access constraints that may limit access from some Lua execution contexts.

| Returns | Type | Notes |
|---|---|---|
| `hasAccessConstraints` | `bool` | True if this object is forbidden or subject to conditional access restrictions. |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleFrameScriptObjectAPI:HasAnyAccessRestrictions

```lua
hasAnyAccessRestriction = SimpleFrameScriptObjectAPI:HasAnyAccessRestrictions(restrictions?)
```

Returns true if this object has any of the supplied access restrictions applied.

| Argument | Type | Notes |
|---|---|---|
| `restrictions` | [`ScriptObjectAccessRestriction`](types-2.md#enumscriptobjectaccessrestriction) | optional |

| Returns | Type | Notes |
|---|---|---|
| `hasAnyAccessRestriction` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameScriptObjectAPI:HasAnyForbiddenAspects

```lua
hasAnyForbiddenAspect = SimpleFrameScriptObjectAPI:HasAnyForbiddenAspects(aspects?)
```

Returns true if this object has any of the supplied forbidden aspects added.

| Argument | Type | Notes |
|---|---|---|
| `aspects` | [`ForbiddenAspect`](types.md#enumforbiddenaspect) | optional |

| Returns | Type | Notes |
|---|---|---|
| `hasAnyForbiddenAspect` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameScriptObjectAPI:HasAnySecretAspect

```lua
hasSecretAspect = SimpleFrameScriptObjectAPI:HasAnySecretAspect()
```

| Returns | Type | Notes |
|---|---|---|
| `hasSecretAspect` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecrets]`

### SimpleFrameScriptObjectAPI:HasSecretAspect

```lua
hasSecretAspect = SimpleFrameScriptObjectAPI:HasSecretAspect(aspect)
```

| Argument | Type | Notes |
|---|---|---|
| `aspect` | [`SecretAspect`](types-2.md#enumsecretaspect) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSecretAspect` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecrets]` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameScriptObjectAPI:HasSecretValues

```lua
hasSecretValues = SimpleFrameScriptObjectAPI:HasSecretValues()
```

| Returns | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecrets]`

### SimpleFrameScriptObjectAPI:IsForbidden

```lua
isForbidden = SimpleFrameScriptObjectAPI:IsForbidden()
```

Returns whether this object has been explicitly marked as forbidden.

| Returns | Type | Notes |
|---|---|---|
| `isForbidden` | `bool` | True if this object has been explicitly marked as forbidden, regardless of the current Lua execution context. |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleFrameScriptObjectAPI:IsObjectType

```lua
isType = SimpleFrameScriptObjectAPI:IsObjectType(objectType)
```

| Argument | Type | Notes |
|---|---|---|
| `objectType` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isType` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectType]` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleFrameScriptObjectAPI:IsPreventingSecretValues

```lua
isPreventingSecretValues = SimpleFrameScriptObjectAPI:IsPreventingSecretValues()
```

| Returns | Type | Notes |
|---|---|---|
| `isPreventingSecretValues` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecrets]`

### SimpleFrameScriptObjectAPI:SetForbidden

```lua
SimpleFrameScriptObjectAPI:SetForbidden()
```

Flags: `HasRestrictions`

### SimpleFrameScriptObjectAPI:SetToDefaults

```lua
SimpleFrameScriptObjectAPI:SetToDefaults()
```

Reset all script accessible values to their default values. If possible, clears secret states.

Flags: `IsProtectedFunction` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.SetToDefaults; Argument: self, Aspect: Enum.ForbiddenAspect.RemoveSecretAspects]`

## SimpleHTMLAPI

Source: [SimpleHTMLAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleHTMLAPIDocumentation.lua)

### SimpleHTMLAPI:GetContentHeight

```lua
height = SimpleHTMLAPI:GetContentHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

### SimpleHTMLAPI:GetFont

```lua
fontFile, height, flags = SimpleHTMLAPI:GetFont(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetFontObject

```lua
font = SimpleHTMLAPI:GetFontObject(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetHyperlinkFormat

```lua
format = SimpleHTMLAPI:GetHyperlinkFormat()
```

| Returns | Type | Notes |
|---|---|---|
| `format` | `cstring` |  |

### SimpleHTMLAPI:GetIndentedWordWrap

```lua
wordWrap = SimpleHTMLAPI:GetIndentedWordWrap(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetJustifyH

```lua
justifyH = SimpleHTMLAPI:GetJustifyH(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetJustifyV

```lua
justifyV = SimpleHTMLAPI:GetJustifyV(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetShadowColor

```lua
colorR, colorG, colorB, colorA = SimpleHTMLAPI:GetShadowColor(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetShadowOffset

```lua
offsetX, offsetY = SimpleHTMLAPI:GetShadowOffset(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetSpacing

```lua
spacing = SimpleHTMLAPI:GetSpacing(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetTextColor

```lua
colorR, colorG, colorB, colorA = SimpleHTMLAPI:GetTextColor(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:GetTextData

```lua
content = SimpleHTMLAPI:GetTextData()
```

| Returns | Type | Notes |
|---|---|---|
| `content` | `table`&lt;[`HTMLContentNode`](types-2.md#htmlcontentnode)&gt; |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Text]`

### SimpleHTMLAPI:SetFont

```lua
SimpleHTMLAPI:SetFont(textType, fontFile, height, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

Flags: `RequiresValidFontAsset` `RequiresValidFontHeight` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetFontObject

```lua
SimpleHTMLAPI:SetFontObject(textType, font)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetHyperlinkFormat

```lua
SimpleHTMLAPI:SetHyperlinkFormat(format)
```

| Argument | Type | Notes |
|---|---|---|
| `format` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetIndentedWordWrap

```lua
SimpleHTMLAPI:SetIndentedWordWrap(textType, wordWrap)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `wordWrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetJustifyH

```lua
SimpleHTMLAPI:SetJustifyH(textType, justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetJustifyV

```lua
SimpleHTMLAPI:SetJustifyV(textType, justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetShadowColor

```lua
SimpleHTMLAPI:SetShadowColor(textType, colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetShadowOffset

```lua
SimpleHTMLAPI:SetShadowOffset(textType, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetSpacing

```lua
SimpleHTMLAPI:SetSpacing(textType, spacing)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `spacing` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetText

```lua
SimpleHTMLAPI:SetText(text, ignoreMarkup)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `ignoreMarkup` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Text]` `SecretArguments=AllowedWhenUntainted`

### SimpleHTMLAPI:SetTextColor

```lua
SimpleHTMLAPI:SetTextColor(textType, colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleLineAPI

Source: [SimpleLineAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleLineAPIDocumentation.lua)

### SimpleLineAPI:ClearAllPoints

```lua
SimpleLineAPI:ClearAllPoints()
```

Flags: `IsProtectedFunction`

### SimpleLineAPI:GetEndPoint

```lua
relativePoint, relativeTo, offsetX, offsetY = SimpleLineAPI:GetEndPoint()
```

| Returns | Type | Notes |
|---|---|---|
| `relativePoint` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### SimpleLineAPI:GetHitRectThickness

```lua
thickness = SimpleLineAPI:GetHitRectThickness()
```

| Returns | Type | Notes |
|---|---|---|
| `thickness` | `uiUnit` |  |

### SimpleLineAPI:GetStartPoint

```lua
relativePoint, relativeTo, offsetX, offsetY = SimpleLineAPI:GetStartPoint()
```

| Returns | Type | Notes |
|---|---|---|
| `relativePoint` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### SimpleLineAPI:GetThickness

```lua
thickness = SimpleLineAPI:GetThickness()
```

| Returns | Type | Notes |
|---|---|---|
| `thickness` | `uiUnit` |  |

### SimpleLineAPI:SetEndPoint

```lua
SimpleLineAPI:SetEndPoint(relativePoint, relativeTo, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `relativePoint` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `offsetX` | `uiUnit` | default `0` |
| `offsetY` | `uiUnit` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleLineAPI:SetHitRectThickness

```lua
SimpleLineAPI:SetHitRectThickness(thickness)
```

| Argument | Type | Notes |
|---|---|---|
| `thickness` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleLineAPI:SetStartPoint

```lua
SimpleLineAPI:SetStartPoint(relativePoint, relativeTo, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `relativePoint` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `offsetX` | `uiUnit` | default `0` |
| `offsetY` | `uiUnit` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleLineAPI:SetThickness

```lua
SimpleLineAPI:SetThickness(thickness)
```

| Argument | Type | Notes |
|---|---|---|
| `thickness` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleMapSceneAPI

Source: [SimpleMapSceneAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleMapSceneAPIDocumentation.lua)

### SimpleMapSceneAPI:GetMaxCharacterSlotCount

```lua
maxCharacterSlotCount = SimpleMapSceneAPI:GetMaxCharacterSlotCount()
```

| Returns | Type | Notes |
|---|---|---|
| `maxCharacterSlotCount` | `number` |  |

### SimpleMapSceneAPI:GetModelDrawLayer

```lua
layer, sublayer = SimpleMapSceneAPI:GetModelDrawLayer()
```

| Returns | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublayer` | `number` |  |

### SimpleMapSceneAPI:GetViewInsets

```lua
left, right, top, bottom = SimpleMapSceneAPI:GetViewInsets()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### SimpleMapSceneAPI:SetModelDrawLayer

```lua
SimpleMapSceneAPI:SetModelDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMapSceneAPI:SetViewInsets

```lua
SimpleMapSceneAPI:SetViewInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleMaskTextureAPI

Source: [SimpleMaskTextureAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleMaskTextureAPIDocumentation.lua)

## SimpleMessageFrameAPI

Source: [SimpleMessageFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleMessageFrameAPIDocumentation.lua)

### SimpleMessageFrameAPI:AddMessage

```lua
SimpleMessageFrameAPI:AddMessage(text, colorR, colorG, colorB, a?, messageID?)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |
| `messageID` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:Clear

```lua
SimpleMessageFrameAPI:Clear()
```

### SimpleMessageFrameAPI:GetFadeDuration

```lua
fadeDurationSeconds = SimpleMessageFrameAPI:GetFadeDuration()
```

| Returns | Type | Notes |
|---|---|---|
| `fadeDurationSeconds` | `number` |  |

### SimpleMessageFrameAPI:GetFadePower

```lua
fadePower = SimpleMessageFrameAPI:GetFadePower()
```

| Returns | Type | Notes |
|---|---|---|
| `fadePower` | `number` |  |

### SimpleMessageFrameAPI:GetFading

```lua
isFading = SimpleMessageFrameAPI:GetFading()
```

| Returns | Type | Notes |
|---|---|---|
| `isFading` | `bool` |  |

### SimpleMessageFrameAPI:GetFont

```lua
fontFile, height, flags = SimpleMessageFrameAPI:GetFont()
```

| Returns | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

### SimpleMessageFrameAPI:GetFontObject

```lua
font = SimpleMessageFrameAPI:GetFontObject()
```

| Returns | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### SimpleMessageFrameAPI:GetFontStringByID

```lua
fontString = SimpleMessageFrameAPI:GetFontStringByID(messageID)
```

| Argument | Type | Notes |
|---|---|---|
| `messageID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `fontString` | `SimpleFontString` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:GetIndentedWordWrap

```lua
wordWrap = SimpleMessageFrameAPI:GetIndentedWordWrap()
```

| Returns | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

### SimpleMessageFrameAPI:GetInsertMode

```lua
mode = SimpleMessageFrameAPI:GetInsertMode()
```

| Returns | Type | Notes |
|---|---|---|
| `mode` | `InsertMode` |  |

### SimpleMessageFrameAPI:GetJustifyH

```lua
justifyH = SimpleMessageFrameAPI:GetJustifyH()
```

| Returns | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

### SimpleMessageFrameAPI:GetJustifyV

```lua
justifyV = SimpleMessageFrameAPI:GetJustifyV()
```

| Returns | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

### SimpleMessageFrameAPI:GetShadowColor

```lua
colorR, colorG, colorB, colorA = SimpleMessageFrameAPI:GetShadowColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleMessageFrameAPI:GetShadowOffset

```lua
offsetX, offsetY = SimpleMessageFrameAPI:GetShadowOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### SimpleMessageFrameAPI:GetSpacing

```lua
spacing = SimpleMessageFrameAPI:GetSpacing()
```

| Returns | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

### SimpleMessageFrameAPI:GetTextColor

```lua
colorR, colorG, colorB, colorA = SimpleMessageFrameAPI:GetTextColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleMessageFrameAPI:GetTimeVisible

```lua
timeVisibleSeconds = SimpleMessageFrameAPI:GetTimeVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `timeVisibleSeconds` | `number` |  |

### SimpleMessageFrameAPI:HasMessageByID

```lua
hasMessage = SimpleMessageFrameAPI:HasMessageByID(messageID)
```

| Argument | Type | Notes |
|---|---|---|
| `messageID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasMessage` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:ResetMessageFadeByID

```lua
SimpleMessageFrameAPI:ResetMessageFadeByID(messageID)
```

| Argument | Type | Notes |
|---|---|---|
| `messageID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetFadeDuration

```lua
SimpleMessageFrameAPI:SetFadeDuration(fadeDurationSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `fadeDurationSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetFadePower

```lua
SimpleMessageFrameAPI:SetFadePower(fadePower)
```

| Argument | Type | Notes |
|---|---|---|
| `fadePower` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetFading

```lua
SimpleMessageFrameAPI:SetFading(fading)
```

| Argument | Type | Notes |
|---|---|---|
| `fading` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetFont

```lua
SimpleMessageFrameAPI:SetFont(fontFile, height, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

Flags: `RequiresValidFontAsset` `RequiresValidFontHeight` `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetFontObject

```lua
SimpleMessageFrameAPI:SetFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetIndentedWordWrap

```lua
SimpleMessageFrameAPI:SetIndentedWordWrap(wordWrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetInsertMode

```lua
SimpleMessageFrameAPI:SetInsertMode(mode)
```

| Argument | Type | Notes |
|---|---|---|
| `mode` | `InsertMode` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetJustifyH

```lua
SimpleMessageFrameAPI:SetJustifyH(justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetJustifyV

```lua
SimpleMessageFrameAPI:SetJustifyV(justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetShadowColor

```lua
SimpleMessageFrameAPI:SetShadowColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetShadowOffset

```lua
SimpleMessageFrameAPI:SetShadowOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetSpacing

```lua
SimpleMessageFrameAPI:SetSpacing(spacing)
```

| Argument | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetTextColor

```lua
SimpleMessageFrameAPI:SetTextColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMessageFrameAPI:SetTimeVisible

```lua
SimpleMessageFrameAPI:SetTimeVisible(timeVisibleSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `timeVisibleSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleModelAPI

Source: [SimpleModelAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleModelAPIDocumentation.lua)

### SimpleModelAPI:AdvanceTime

```lua
SimpleModelAPI:AdvanceTime()
```

### SimpleModelAPI:ClearFog

```lua
SimpleModelAPI:ClearFog()
```

### SimpleModelAPI:ClearModel

```lua
SimpleModelAPI:ClearModel()
```

### SimpleModelAPI:ClearTransform

```lua
SimpleModelAPI:ClearTransform()
```

### SimpleModelAPI:GetCameraDistance

```lua
distance = SimpleModelAPI:GetCameraDistance()
```

| Returns | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

### SimpleModelAPI:GetCameraFacing

```lua
radians = SimpleModelAPI:GetCameraFacing()
```

| Returns | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

### SimpleModelAPI:GetCameraPosition

```lua
positionX, positionY, positionZ = SimpleModelAPI:GetCameraPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### SimpleModelAPI:GetCameraRoll

```lua
radians = SimpleModelAPI:GetCameraRoll()
```

| Returns | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

### SimpleModelAPI:GetCameraTarget

```lua
targetX, targetY, targetZ = SimpleModelAPI:GetCameraTarget()
```

| Returns | Type | Notes |
|---|---|---|
| `targetX` | `number` |  |
| `targetY` | `number` |  |
| `targetZ` | `number` |  |

### SimpleModelAPI:GetDesaturation

```lua
strength = SimpleModelAPI:GetDesaturation()
```

| Returns | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

### SimpleModelAPI:GetFacing

```lua
facing = SimpleModelAPI:GetFacing()
```

| Returns | Type | Notes |
|---|---|---|
| `facing` | `number` |  |

### SimpleModelAPI:GetFogColor

```lua
colorR, colorG, colorB, colorA = SimpleModelAPI:GetFogColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SimpleModelAPI:GetFogFar

```lua
fogFar = SimpleModelAPI:GetFogFar()
```

| Returns | Type | Notes |
|---|---|---|
| `fogFar` | `number` |  |

### SimpleModelAPI:GetFogNear

```lua
fogNear = SimpleModelAPI:GetFogNear()
```

| Returns | Type | Notes |
|---|---|---|
| `fogNear` | `number` |  |

### SimpleModelAPI:GetLight

```lua
enabled, light = SimpleModelAPI:GetLight()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `light` | [`ModelLight`](types-2.md#modellight) |  |

### SimpleModelAPI:GetModelAlpha

```lua
alpha = SimpleModelAPI:GetModelAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

### SimpleModelAPI:GetModelDrawLayer

```lua
layer, sublayer = SimpleModelAPI:GetModelDrawLayer()
```

| Returns | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublayer` | `number` |  |

### SimpleModelAPI:GetModelFileID

```lua
modelFileID = SimpleModelAPI:GetModelFileID()
```

| Returns | Type | Notes |
|---|---|---|
| `modelFileID` | `fileID` |  |

### SimpleModelAPI:GetModelScale

```lua
scale = SimpleModelAPI:GetModelScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### SimpleModelAPI:GetPaused

```lua
paused = SimpleModelAPI:GetPaused()
```

| Returns | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |

### SimpleModelAPI:GetPitch

```lua
pitch = SimpleModelAPI:GetPitch()
```

| Returns | Type | Notes |
|---|---|---|
| `pitch` | `number` |  |

### SimpleModelAPI:GetPosition

```lua
positionX, positionY, positionZ = SimpleModelAPI:GetPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

### SimpleModelAPI:GetRoll

```lua
roll = SimpleModelAPI:GetRoll()
```

| Returns | Type | Notes |
|---|---|---|
| `roll` | `number` |  |

### SimpleModelAPI:GetShadowEffect

```lua
strength = SimpleModelAPI:GetShadowEffect()
```

| Returns | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

### SimpleModelAPI:GetViewInsets

```lua
left, right, top, bottom = SimpleModelAPI:GetViewInsets()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### SimpleModelAPI:GetViewTranslation

```lua
x, y = SimpleModelAPI:GetViewTranslation()
```

| Returns | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

### SimpleModelAPI:GetWorldScale

```lua
worldScale = SimpleModelAPI:GetWorldScale()
```

| Returns | Type | Notes |
|---|---|---|
| `worldScale` | `number` |  |

### SimpleModelAPI:HasAttachmentPoints

```lua
hasAttachmentPoints = SimpleModelAPI:HasAttachmentPoints()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAttachmentPoints` | `bool` |  |

### SimpleModelAPI:HasCustomCamera

```lua
hasCustomCamera = SimpleModelAPI:HasCustomCamera()
```

| Returns | Type | Notes |
|---|---|---|
| `hasCustomCamera` | `bool` |  |

### SimpleModelAPI:IsUsingModelCenterToTransform

```lua
useCenter = SimpleModelAPI:IsUsingModelCenterToTransform()
```

| Returns | Type | Notes |
|---|---|---|
| `useCenter` | `bool` |  |

### SimpleModelAPI:MakeCurrentCameraCustom

```lua
SimpleModelAPI:MakeCurrentCameraCustom()
```

### SimpleModelAPI:ReplaceIconTexture

```lua
SimpleModelAPI:ReplaceIconTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetCamera

```lua
SimpleModelAPI:SetCamera(cameraIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `cameraIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetCameraDistance

```lua
SimpleModelAPI:SetCameraDistance(distance)
```

| Argument | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetCameraFacing

```lua
SimpleModelAPI:SetCameraFacing(radians)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetCameraPosition

```lua
SimpleModelAPI:SetCameraPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetCameraRoll

```lua
SimpleModelAPI:SetCameraRoll(radians)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetCameraTarget

```lua
SimpleModelAPI:SetCameraTarget(targetX, targetY, targetZ)
```

| Argument | Type | Notes |
|---|---|---|
| `targetX` | `number` |  |
| `targetY` | `number` |  |
| `targetZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetCustomCamera

```lua
SimpleModelAPI:SetCustomCamera(cameraIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `cameraIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetDesaturation

```lua
SimpleModelAPI:SetDesaturation(strength)
```

| Argument | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetFacing

```lua
SimpleModelAPI:SetFacing(facing)
```

| Argument | Type | Notes |
|---|---|---|
| `facing` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetFogColor

```lua
SimpleModelAPI:SetFogColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetFogFar

```lua
SimpleModelAPI:SetFogFar(fogFar)
```

| Argument | Type | Notes |
|---|---|---|
| `fogFar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetFogNear

```lua
SimpleModelAPI:SetFogNear(fogNear)
```

| Argument | Type | Notes |
|---|---|---|
| `fogNear` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetGlow

```lua
SimpleModelAPI:SetGlow(glow)
```

| Argument | Type | Notes |
|---|---|---|
| `glow` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetGradientMask

```lua
SimpleModelAPI:SetGradientMask(grad0, grad1, grad2, grad3)
```

| Argument | Type | Notes |
|---|---|---|
| `grad0` | `number` |  |
| `grad1` | `number` |  |
| `grad2` | `number` |  |
| `grad3` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetLight

```lua
SimpleModelAPI:SetLight(enabled, light)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `light` | [`ModelLight`](types-2.md#modellight) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetModel

```lua
SimpleModelAPI:SetModel(asset, noMip)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `ModelAsset` |  |
| `noMip` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetModelAlpha

```lua
SimpleModelAPI:SetModelAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetModelDrawLayer

```lua
SimpleModelAPI:SetModelDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetModelScale

```lua
SimpleModelAPI:SetModelScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetParticlesEnabled

```lua
SimpleModelAPI:SetParticlesEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetPaused

```lua
SimpleModelAPI:SetPaused(paused)
```

| Argument | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetPitch

```lua
SimpleModelAPI:SetPitch(pitch)
```

| Argument | Type | Notes |
|---|---|---|
| `pitch` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetPosition

```lua
SimpleModelAPI:SetPosition(positionX, positionY, positionZ)
```

| Argument | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |
| `positionZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetRoll

```lua
SimpleModelAPI:SetRoll(roll)
```

| Argument | Type | Notes |
|---|---|---|
| `roll` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetSequence

```lua
SimpleModelAPI:SetSequence(sequence)
```

| Argument | Type | Notes |
|---|---|---|
| `sequence` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetSequenceTime

```lua
SimpleModelAPI:SetSequenceTime(sequence, timeOffset)
```

| Argument | Type | Notes |
|---|---|---|
| `sequence` | `number` |  |
| `timeOffset` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetShadowEffect

```lua
SimpleModelAPI:SetShadowEffect(strength)
```

| Argument | Type | Notes |
|---|---|---|
| `strength` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetTransform

```lua
SimpleModelAPI:SetTransform(translation?, rotation?, scale?)
```

| Argument | Type | Notes |
|---|---|---|
| `translation` | `vector3` (`Vector3DMixin`) | optional |
| `rotation` | `vector3` (`Vector3DMixin`) | optional |
| `scale` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetUseGBuffer

```lua
SimpleModelAPI:SetUseGBuffer(useGBuffer)
```

| Argument | Type | Notes |
|---|---|---|
| `useGBuffer` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetViewInsets

```lua
SimpleModelAPI:SetViewInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:SetViewTranslation

```lua
SimpleModelAPI:SetViewTranslation(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:TransformCameraSpaceToModelSpace

```lua
modelPosition = SimpleModelAPI:TransformCameraSpaceToModelSpace(cameraPosition)
```

| Argument | Type | Notes |
|---|---|---|
| `cameraPosition` | `vector3` (`Vector3DMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `modelPosition` | `vector3` (`Vector3DMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelAPI:UseModelCenterToTransform

```lua
SimpleModelAPI:UseModelCenterToTransform(useCenter)
```

| Argument | Type | Notes |
|---|---|---|
| `useCenter` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleModelFFXAPI

Source: [SimpleModelFFXAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleModelFFXAPIDocumentation.lua)

### SimpleModelFFXAPI:AddCharacterLight

```lua
SimpleModelFFXAPI:AddCharacterLight(index?, light)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` | optional |
| `light` | [`ModelLight`](types-2.md#modellight) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelFFXAPI:AddLight

```lua
SimpleModelFFXAPI:AddLight(index?, light)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` | optional |
| `light` | [`ModelLight`](types-2.md#modellight) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelFFXAPI:AddPetLight

```lua
SimpleModelFFXAPI:AddPetLight(index?, light)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` | optional |
| `light` | [`ModelLight`](types-2.md#modellight) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleModelFFXAPI:ResetLights

```lua
SimpleModelFFXAPI:ResetLights()
```

## SimpleMovieAPI

Source: [SimpleMovieAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleMovieAPIDocumentation.lua)

### SimpleMovieAPI:EnableSubtitles

```lua
SimpleMovieAPI:EnableSubtitles(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMovieAPI:StartMovie

```lua
success, returnCode = SimpleMovieAPI:StartMovie(movieID, looping)
```

| Argument | Type | Notes |
|---|---|---|
| `movieID` | `number` |  |
| `looping` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `returnCode` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMovieAPI:StartMovieByName

```lua
success, returnCode = SimpleMovieAPI:StartMovieByName(movieName, looping, resolution)
```

| Argument | Type | Notes |
|---|---|---|
| `movieName` | `cstring` |  |
| `looping` | `bool` | default `false` |
| `resolution` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `returnCode` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleMovieAPI:StopMovie

```lua
SimpleMovieAPI:StopMovie()
```

## SimpleObjectAPI

Source: [SimpleObjectAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleObjectAPIDocumentation.lua)

### SimpleObjectAPI:ClearParentKey

```lua
SimpleObjectAPI:ClearParentKey()
```

### SimpleObjectAPI:GetDebugName

```lua
debugName = SimpleObjectAPI:GetDebugName(preferParentKey)
```

| Argument | Type | Notes |
|---|---|---|
| `preferParentKey` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `debugName` | `string` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleObjectAPI:GetParent

```lua
parent = SimpleObjectAPI:GetParent()
```

| Returns | Type | Notes |
|---|---|---|
| `parent` | `CScriptObject` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Hierarchy]`

### SimpleObjectAPI:GetParentKey

```lua
parentKey = SimpleObjectAPI:GetParentKey()
```

| Returns | Type | Notes |
|---|---|---|
| `parentKey` | `cstring` |  |

### SimpleObjectAPI:SetParentKey

```lua
SimpleObjectAPI:SetParentKey(parentKey, clearOtherKeys)
```

| Argument | Type | Notes |
|---|---|---|
| `parentKey` | `cstring` |  |
| `clearOtherKeys` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleOffScreenFrameAPI

Source: [SimpleOffScreenFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleOffScreenFrameAPIDocumentation.lua)

### SimpleOffScreenFrameAPI:ApplySnapshot

```lua
success = SimpleOffScreenFrameAPI:ApplySnapshot(texture, snapshotID)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `snapshotID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleOffScreenFrameAPI:Flush

```lua
SimpleOffScreenFrameAPI:Flush()
```

### SimpleOffScreenFrameAPI:GetMaxSnapshots

```lua
maxSnapshots = SimpleOffScreenFrameAPI:GetMaxSnapshots()
```

| Returns | Type | Notes |
|---|---|---|
| `maxSnapshots` | `number` |  |

### SimpleOffScreenFrameAPI:IsSnapshotValid

```lua
isValid = SimpleOffScreenFrameAPI:IsSnapshotValid(snapshotID)
```

| Argument | Type | Notes |
|---|---|---|
| `snapshotID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleOffScreenFrameAPI:SetMaxSnapshots

```lua
SimpleOffScreenFrameAPI:SetMaxSnapshots(maxSnapshots)
```

| Argument | Type | Notes |
|---|---|---|
| `maxSnapshots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleOffScreenFrameAPI:TakeSnapshot

```lua
snapshotID? = SimpleOffScreenFrameAPI:TakeSnapshot()
```

| Returns | Type | Notes |
|---|---|---|
| `snapshotID` | `number` | nilable |

### SimpleOffScreenFrameAPI:TestPrintToFile

```lua
success = SimpleOffScreenFrameAPI:TestPrintToFile(snapshotID, filename)
```

Unavailable in public builds

| Argument | Type | Notes |
|---|---|---|
| `snapshotID` | `number` |  |
| `filename` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleOffScreenFrameAPI:UsesNPOT

```lua
usesNPOT? = SimpleOffScreenFrameAPI:UsesNPOT()
```

| Returns | Type | Notes |
|---|---|---|
| `usesNPOT` | `bool` | nilable |

## SimpleRegionAPI

Source: [SimpleRegionAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleRegionAPIDocumentation.lua)

### SimpleRegionAPI:GetAlpha

```lua
alpha = SimpleRegionAPI:GetAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Alpha]`

### SimpleRegionAPI:GetDrawLayer

```lua
layer, sublayer = SimpleRegionAPI:GetDrawLayer()
```

| Returns | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublayer` | `number` |  |

### SimpleRegionAPI:GetEffectiveScale

```lua
effectiveScale = SimpleRegionAPI:GetEffectiveScale()
```

| Returns | Type | Notes |
|---|---|---|
| `effectiveScale` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Scale]`

### SimpleRegionAPI:GetScale

```lua
scale = SimpleRegionAPI:GetScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Scale]`

### SimpleRegionAPI:GetVertexColor

```lua
colorR, colorG, colorB, colorA = SimpleRegionAPI:GetVertexColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `MayReturnNothing` `SecretReturnsForAspect=[Enum.SecretAspect.VertexColor; Enum.SecretAspect.Alpha]`

### SimpleRegionAPI:IsIgnoringParentAlpha

```lua
isIgnoring = SimpleRegionAPI:IsIgnoringParentAlpha()
```

| Returns | Type | Notes |
|---|---|---|
| `isIgnoring` | `bool` |  |

### SimpleRegionAPI:IsIgnoringParentScale

```lua
isIgnoring = SimpleRegionAPI:IsIgnoringParentScale()
```

| Returns | Type | Notes |
|---|---|---|
| `isIgnoring` | `bool` |  |

### SimpleRegionAPI:IsObjectLoaded

```lua
isLoaded = SimpleRegionAPI:IsObjectLoaded()
```

| Returns | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |

### SimpleRegionAPI:SetAlpha

```lua
SimpleRegionAPI:SetAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenTainted`

### SimpleRegionAPI:SetAlphaFromBoolean

```lua
SimpleRegionAPI:SetAlphaFromBoolean(value, alphaIfTrue, alphaIfFalse)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `bool` |  |
| `alphaIfTrue` | `SingleColorValue` | default `255` |
| `alphaIfFalse` | `SingleColorValue` | default `0` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenTainted`

### SimpleRegionAPI:SetDrawLayer

```lua
SimpleRegionAPI:SetDrawLayer(layer, sublevel)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublevel` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleRegionAPI:SetIgnoreParentAlpha

```lua
SimpleRegionAPI:SetIgnoreParentAlpha(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleRegionAPI:SetIgnoreParentScale

```lua
SimpleRegionAPI:SetIgnoreParentScale(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleRegionAPI:SetScale

```lua
SimpleRegionAPI:SetScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.Scale]` `SecretArguments=AllowedWhenUntainted`

### SimpleRegionAPI:SetVertexColor

```lua
SimpleRegionAPI:SetVertexColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.VertexColor; Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenTainted`

### SimpleRegionAPI:SetVertexColorFromBoolean

```lua
SimpleRegionAPI:SetVertexColorFromBoolean(value, colorIfTrue, colorIfFalse)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `bool` |  |
| `colorIfTrue` | `colorRGBA` (`ColorMixin`) |  |
| `colorIfFalse` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.VertexColor; Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenTainted`

## SimpleScriptRegionAPI

Source: [SimpleScriptRegionAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleScriptRegionAPIDocumentation.lua)

### SimpleScriptRegionAPI:CanChangeProtectedState

```lua
canChange = SimpleScriptRegionAPI:CanChangeProtectedState()
```

| Returns | Type | Notes |
|---|---|---|
| `canChange` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleScriptRegionAPI:CanPropagateMouseClicks

```lua
canPropagate = SimpleScriptRegionAPI:CanPropagateMouseClicks()
```

| Returns | Type | Notes |
|---|---|---|
| `canPropagate` | `bool` |  |

### SimpleScriptRegionAPI:CanPropagateMouseMotion

```lua
canPropagate = SimpleScriptRegionAPI:CanPropagateMouseMotion()
```

| Returns | Type | Notes |
|---|---|---|
| `canPropagate` | `bool` |  |

### SimpleScriptRegionAPI:ClearScripts

```lua
SimpleScriptRegionAPI:ClearScripts()
```

Remove all script handlers set through Scripts in XML or SetScript in Lua

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleScriptRegionAPI:CollapsesLayout

```lua
collapsesLayout = SimpleScriptRegionAPI:CollapsesLayout()
```

| Returns | Type | Notes |
|---|---|---|
| `collapsesLayout` | `bool` |  |

### SimpleScriptRegionAPI:EnableMouse

```lua
SimpleScriptRegionAPI:EnableMouse(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:EnableMouseMotion

```lua
SimpleScriptRegionAPI:EnableMouseMotion(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:EnableMouseWheel

```lua
SimpleScriptRegionAPI:EnableMouseWheel(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:FocusEnter

```lua
SimpleScriptRegionAPI:FocusEnter(fromMouseMotion)
```

| Argument | Type | Notes |
|---|---|---|
| `fromMouseMotion` | `bool` | default `true` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptedInput]`

### SimpleScriptRegionAPI:FocusExit

```lua
SimpleScriptRegionAPI:FocusExit(fromMouseMotion)
```

| Argument | Type | Notes |
|---|---|---|
| `fromMouseMotion` | `bool` | default `true` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptedInput]`

### SimpleScriptRegionAPI:GetBottom

```lua
bottom = SimpleScriptRegionAPI:GetBottom()
```

| Returns | Type | Notes |
|---|---|---|
| `bottom` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret`

### SimpleScriptRegionAPI:GetCenter

```lua
x, y = SimpleScriptRegionAPI:GetCenter()
```

| Returns | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret`

### SimpleScriptRegionAPI:GetHeight

```lua
height = SimpleScriptRegionAPI:GetHeight(ignoreRect)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreRect` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionAPI:GetLeft

```lua
left = SimpleScriptRegionAPI:GetLeft()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret`

### SimpleScriptRegionAPI:GetRect

```lua
left, bottom, width, height = SimpleScriptRegionAPI:GetRect()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret`

### SimpleScriptRegionAPI:GetRight

```lua
right = SimpleScriptRegionAPI:GetRight()
```

| Returns | Type | Notes |
|---|---|---|
| `right` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret`

### SimpleScriptRegionAPI:GetRoundLayoutToNearestPixel

```lua
enabled = SimpleScriptRegionAPI:GetRoundLayoutToNearestPixel()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleScriptRegionAPI:GetScaledRect

```lua
left, bottom, width, height = SimpleScriptRegionAPI:GetScaledRect()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret`

### SimpleScriptRegionAPI:GetScript

```lua
script = SimpleScriptRegionAPI:GetScript(scriptTypeName, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `bindingType` | [`ScriptBindingType`](types-2.md#enumscriptbindingtype) | default `"Extrinsic"` |

| Returns | Type | Notes |
|---|---|---|
| `script` | `LuaFunctionReference` |  |

Flags: `RequiresSupportedScript` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleScriptRegionAPI:GetSize

```lua
width, height = SimpleScriptRegionAPI:GetSize(ignoreRect)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreRect` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionAPI:GetSourceLocation

```lua
location = SimpleScriptRegionAPI:GetSourceLocation()
```

| Returns | Type | Notes |
|---|---|---|
| `location` | `string` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectDebug]`

### SimpleScriptRegionAPI:GetTop

```lua
top = SimpleScriptRegionAPI:GetTop()
```

| Returns | Type | Notes |
|---|---|---|
| `top` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret`

### SimpleScriptRegionAPI:GetWidth

```lua
width = SimpleScriptRegionAPI:GetWidth(ignoreRect)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreRect` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionAPI:HasScript

```lua
hasScript = SimpleScriptRegionAPI:HasScript(scriptName)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasScript` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectType]` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionAPI:Hide

```lua
SimpleScriptRegionAPI:Hide()
```

### SimpleScriptRegionAPI:HookScript

```lua
success = SimpleScriptRegionAPI:HookScript(scriptTypeName, script, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` |  |
| `bindingType` | [`ScriptBindingType`](types-2.md#enumscriptbindingtype) | default `"Extrinsic"` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresAssignableScript` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleScriptRegionAPI:Intersects

```lua
intersects = SimpleScriptRegionAPI:Intersects(region)
```

| Argument | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |

| Returns | Type | Notes |
|---|---|---|
| `intersects` | `bool` |  |

Flags: `SecretWhenAnchoringSecret` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionAPI:IsAnchoringRestricted

```lua
isRestricted = SimpleScriptRegionAPI:IsAnchoringRestricted()
```

| Returns | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleScriptRegionAPI:IsAnchoringSecret

```lua
isSecret = SimpleScriptRegionAPI:IsAnchoringSecret()
```

| Returns | Type | Notes |
|---|---|---|
| `isSecret` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecrets]`

### SimpleScriptRegionAPI:IsCollapsed

```lua
isCollapsed = SimpleScriptRegionAPI:IsCollapsed()
```

| Returns | Type | Notes |
|---|---|---|
| `isCollapsed` | `bool` |  |

### SimpleScriptRegionAPI:IsDragging

```lua
isDragging = SimpleScriptRegionAPI:IsDragging()
```

| Returns | Type | Notes |
|---|---|---|
| `isDragging` | `bool` |  |

### SimpleScriptRegionAPI:IsMouseClickEnabled

```lua
enabled = SimpleScriptRegionAPI:IsMouseClickEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleScriptRegionAPI:IsMouseEnabled

```lua
enabled = SimpleScriptRegionAPI:IsMouseEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleScriptRegionAPI:IsMouseMotionEnabled

```lua
enabled = SimpleScriptRegionAPI:IsMouseMotionEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleScriptRegionAPI:IsMouseMotionFocus

```lua
isMouseMotionFocus = SimpleScriptRegionAPI:IsMouseMotionFocus()
```

| Returns | Type | Notes |
|---|---|---|
| `isMouseMotionFocus` | `bool` |  |

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryFocus]`

### SimpleScriptRegionAPI:IsMouseOver

```lua
isMouseOver = SimpleScriptRegionAPI:IsMouseOver(offsetTop, offsetBottom, offsetLeft, offsetRight)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetTop` | `uiUnit` | default `0` |
| `offsetBottom` | `uiUnit` | default `0` |
| `offsetLeft` | `uiUnit` | default `0` |
| `offsetRight` | `uiUnit` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `isMouseOver` | `bool` |  |

Flags: `SecretWhenAnchoringSecret` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionAPI:IsMouseWheelEnabled

```lua
enabled = SimpleScriptRegionAPI:IsMouseWheelEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleScriptRegionAPI:IsProtected

```lua
isProtected, isProtectedExplicitly = SimpleScriptRegionAPI:IsProtected()
```

| Returns | Type | Notes |
|---|---|---|
| `isProtected` | `bool` |  |
| `isProtectedExplicitly` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ObjectSecurity]`

### SimpleScriptRegionAPI:IsRectValid

```lua
isValid = SimpleScriptRegionAPI:IsRectValid()
```

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### SimpleScriptRegionAPI:IsShown

```lua
isShown = SimpleScriptRegionAPI:IsShown()
```

| Returns | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Shown]`

### SimpleScriptRegionAPI:IsVisible

```lua
isVisible = SimpleScriptRegionAPI:IsVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Shown]`

### SimpleScriptRegionAPI:MouseDown

```lua
SimpleScriptRegionAPI:MouseDown(button)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `cstring` | default `"LeftButton"` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptedInput]`

### SimpleScriptRegionAPI:MouseUp

```lua
SimpleScriptRegionAPI:MouseUp(button)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `cstring` | default `"LeftButton"` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptedInput]`

### SimpleScriptRegionAPI:SetCollapsesLayout

```lua
SimpleScriptRegionAPI:SetCollapsesLayout(collapsesLayout)
```

| Argument | Type | Notes |
|---|---|---|
| `collapsesLayout` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:SetMouseClickEnabled

```lua
SimpleScriptRegionAPI:SetMouseClickEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:SetMouseMotionEnabled

```lua
SimpleScriptRegionAPI:SetMouseMotionEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `false` |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:SetParent

```lua
SimpleScriptRegionAPI:SetParent(parent?)
```

| Argument | Type | Notes |
|---|---|---|
| `parent` | `SimpleFrame` | optional |

Flags: `IsProtectedFunction` `CheckAllowChangeParent` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:SetPassThroughButtons

```lua
SimpleScriptRegionAPI:SetPassThroughButtons(buttons, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `buttons` | `MouseButton` | repeats (stride index 1) |

Flags: `IsProtectedFunction` `HasRestrictions` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:SetPropagateMouseClicks

```lua
SimpleScriptRegionAPI:SetPropagateMouseClicks(propagate)
```

| Argument | Type | Notes |
|---|---|---|
| `propagate` | `bool` |  |

Flags: `IsProtectedFunction` `HasRestrictions` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:SetPropagateMouseMotion

```lua
SimpleScriptRegionAPI:SetPropagateMouseMotion(propagate)
```

| Argument | Type | Notes |
|---|---|---|
| `propagate` | `bool` |  |

Flags: `IsProtectedFunction` `HasRestrictions` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:SetRoundLayoutToNearestPixel

```lua
SimpleScriptRegionAPI:SetRoundLayoutToNearestPixel(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `IsProtectedFunction` `SecretArguments=NotAllowed`

### SimpleScriptRegionAPI:SetScript

```lua
SimpleScriptRegionAPI:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` | optional |

Flags: `RequiresAssignableScript` `SecretArguments=AllowedWhenUntainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.ScriptBindings]`

### SimpleScriptRegionAPI:SetShown

```lua
SimpleScriptRegionAPI:SetShown(show)
```

| Argument | Type | Notes |
|---|---|---|
| `show` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Shown]` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionAPI:ShouldButtonPassThrough

```lua
shouldPassThrough = SimpleScriptRegionAPI:ShouldButtonPassThrough(button)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `MouseButton` |  |

| Returns | Type | Notes |
|---|---|---|
| `shouldPassThrough` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionAPI:Show

```lua
SimpleScriptRegionAPI:Show()
```

## SimpleScriptRegionResizingAPI

Source: [SimpleScriptRegionResizingAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleScriptRegionResizingAPIDocumentation.lua)

### SimpleScriptRegionResizingAPI:AdjustPointsOffset

```lua
SimpleScriptRegionResizingAPI:AdjustPointsOffset(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:ClearAllPoints

```lua
SimpleScriptRegionResizingAPI:ClearAllPoints()
```

Clears all points and immediately invalidates the rect. (Prior to 11.2.0, this would only invalidate rect immediately for AnchoringRestricted regions.)

Flags: `IsProtectedFunction`

### SimpleScriptRegionResizingAPI:ClearPoint

```lua
SimpleScriptRegionResizingAPI:ClearPoint(point)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:ClearPointsOffset

```lua
SimpleScriptRegionResizingAPI:ClearPointsOffset()
```

Flags: `IsProtectedFunction`

### SimpleScriptRegionResizingAPI:GetNumPoints

```lua
numPoints = SimpleScriptRegionResizingAPI:GetNumPoints()
```

| Returns | Type | Notes |
|---|---|---|
| `numPoints` | `number` |  |

### SimpleScriptRegionResizingAPI:GetPoint

```lua
point, relativeTo, relativePoint, offsetX, offsetY = SimpleScriptRegionResizingAPI:GetPoint(anchorIndex, resolveCollapsed)
```

| Argument | Type | Notes |
|---|---|---|
| `anchorIndex` | `luaIndex` | default `0` |
| `resolveCollapsed` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:GetPointByName

```lua
point, relativeTo, relativePoint, offsetX, offsetY = SimpleScriptRegionResizingAPI:GetPointByName(point, resolveCollapsed)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `resolveCollapsed` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `MayReturnNothing` `SecretWhenAnchoringSecret` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:SetAllPoints

```lua
SimpleScriptRegionResizingAPI:SetAllPoints(relativeTo, doResize)
```

| Argument | Type | Notes |
|---|---|---|
| `relativeTo` | `ScriptRegion` |  |
| `doResize` | `bool` | default `true` |

Flags: `IsProtectedFunction` `CheckAllowInheritForbiddenLayoutAspects` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:SetHeight

```lua
SimpleScriptRegionResizingAPI:SetHeight(height)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:SetPoint

```lua
SimpleScriptRegionResizingAPI:SetPoint(point, relativeTo, relativePoint, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `IsProtectedFunction` `CheckAllowInheritForbiddenLayoutAspects` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:SetPointsOffset

```lua
SimpleScriptRegionResizingAPI:SetPointsOffset(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:SetSize

```lua
SimpleScriptRegionResizingAPI:SetSize(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### SimpleScriptRegionResizingAPI:SetWidth

```lua
SimpleScriptRegionResizingAPI:SetWidth(width)
```

| Argument | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

## SimpleScrollFrameAPI

Source: [SimpleScrollFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleScrollFrameAPIDocumentation.lua)

### SimpleScrollFrameAPI:GetHorizontalScroll

```lua
offset = SimpleScrollFrameAPI:GetHorizontalScroll()
```

| Returns | Type | Notes |
|---|---|---|
| `offset` | `uiUnit` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ScrollOffset]`

### SimpleScrollFrameAPI:GetHorizontalScrollRange

```lua
range = SimpleScrollFrameAPI:GetHorizontalScrollRange()
```

| Returns | Type | Notes |
|---|---|---|
| `range` | `uiUnit` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ScrollRange]`

### SimpleScrollFrameAPI:GetScrollChild

```lua
scrollChild = SimpleScrollFrameAPI:GetScrollChild()
```

| Returns | Type | Notes |
|---|---|---|
| `scrollChild` | `SimpleFrame` |  |

### SimpleScrollFrameAPI:GetVerticalScroll

```lua
offset = SimpleScrollFrameAPI:GetVerticalScroll()
```

| Returns | Type | Notes |
|---|---|---|
| `offset` | `uiUnit` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ScrollOffset]`

### SimpleScrollFrameAPI:GetVerticalScrollRange

```lua
range = SimpleScrollFrameAPI:GetVerticalScrollRange()
```

| Returns | Type | Notes |
|---|---|---|
| `range` | `uiUnit` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.ScrollRange]`

### SimpleScrollFrameAPI:SetHorizontalScroll

```lua
SimpleScrollFrameAPI:SetHorizontalScroll(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.ScrollOffset]` `SecretArguments=AllowedWhenUntainted`

### SimpleScrollFrameAPI:SetScrollChild

```lua
SimpleScrollFrameAPI:SetScrollChild(scrollChild)
```

| Argument | Type | Notes |
|---|---|---|
| `scrollChild` | `SimpleFrame` |  |

Flags: `IsProtectedFunction` `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleScrollFrameAPI:SetVerticalScroll

```lua
SimpleScrollFrameAPI:SetVerticalScroll(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `uiUnit` |  |

Flags: `IsProtectedFunction` `SecretArgumentsAddAspect=[Enum.SecretAspect.ScrollOffset]` `SecretArguments=AllowedWhenUntainted`

### SimpleScrollFrameAPI:UpdateScrollChildRect

```lua
SimpleScrollFrameAPI:UpdateScrollChildRect()
```

## SimpleSliderAPI

Source: [SimpleSliderAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleSliderAPIDocumentation.lua)

### SimpleSliderAPI:Disable

```lua
SimpleSliderAPI:Disable()
```

### SimpleSliderAPI:Enable

```lua
SimpleSliderAPI:Enable()
```

### SimpleSliderAPI:GetMinMaxValues

```lua
minValue, maxValue = SimpleSliderAPI:GetMinMaxValues()
```

| Returns | Type | Notes |
|---|---|---|
| `minValue` | `number` |  |
| `maxValue` | `number` |  |

### SimpleSliderAPI:GetObeyStepOnDrag

```lua
isObeyStepOnDrag = SimpleSliderAPI:GetObeyStepOnDrag()
```

| Returns | Type | Notes |
|---|---|---|
| `isObeyStepOnDrag` | `bool` |  |

### SimpleSliderAPI:GetOrientation

```lua
orientation = SimpleSliderAPI:GetOrientation()
```

| Returns | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |

### SimpleSliderAPI:GetStepsPerPage

```lua
stepsPerPage = SimpleSliderAPI:GetStepsPerPage()
```

| Returns | Type | Notes |
|---|---|---|
| `stepsPerPage` | `number` |  |

### SimpleSliderAPI:GetThumbTexture

```lua
texture = SimpleSliderAPI:GetThumbTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleSliderAPI:GetValue

```lua
value = SimpleSliderAPI:GetValue()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

### SimpleSliderAPI:GetValueStep

```lua
valueStep = SimpleSliderAPI:GetValueStep()
```

| Returns | Type | Notes |
|---|---|---|
| `valueStep` | `number` |  |

### SimpleSliderAPI:IsDraggingThumb

```lua
isDraggingThumb = SimpleSliderAPI:IsDraggingThumb()
```

| Returns | Type | Notes |
|---|---|---|
| `isDraggingThumb` | `bool` |  |

### SimpleSliderAPI:IsEnabled

```lua
enabled = SimpleSliderAPI:IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### SimpleSliderAPI:SetEnabled

```lua
SimpleSliderAPI:SetEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleSliderAPI:SetMinMaxValues

```lua
SimpleSliderAPI:SetMinMaxValues(minValue, maxValue)
```

| Argument | Type | Notes |
|---|---|---|
| `minValue` | `number` |  |
| `maxValue` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleSliderAPI:SetObeyStepOnDrag

```lua
SimpleSliderAPI:SetObeyStepOnDrag(obeyStepOnDrag)
```

| Argument | Type | Notes |
|---|---|---|
| `obeyStepOnDrag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleSliderAPI:SetOrientation

```lua
SimpleSliderAPI:SetOrientation(orientation)
```

| Argument | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleSliderAPI:SetStepsPerPage

```lua
SimpleSliderAPI:SetStepsPerPage(stepsPerPage)
```

| Argument | Type | Notes |
|---|---|---|
| `stepsPerPage` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleSliderAPI:SetThumbTexture

```lua
SimpleSliderAPI:SetThumbTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleSliderAPI:SetValue

```lua
SimpleSliderAPI:SetValue(value, treatAsMouseEvent)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` |  |
| `treatAsMouseEvent` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleSliderAPI:SetValueStep

```lua
SimpleSliderAPI:SetValueStep(valueStep)
```

| Argument | Type | Notes |
|---|---|---|
| `valueStep` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleStatusBarAPI

Source: [SimpleStatusBarAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleStatusBarAPIDocumentation.lua)

### SimpleStatusBarAPI:GetFillStyle

```lua
fillStyle = SimpleStatusBarAPI:GetFillStyle()
```

| Returns | Type | Notes |
|---|---|---|
| `fillStyle` | [`StatusBarFillStyle`](types-2.md#enumstatusbarfillstyle) |  |

### SimpleStatusBarAPI:GetInterpolatedValue

```lua
value = SimpleStatusBarAPI:GetInterpolatedValue()
```

Returns the current interpolated value displayed by the bar.

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.BarValue]`

### SimpleStatusBarAPI:GetMinMaxValues

```lua
minValue, maxValue = SimpleStatusBarAPI:GetMinMaxValues()
```

| Returns | Type | Notes |
|---|---|---|
| `minValue` | `number` |  |
| `maxValue` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.BarValue]`

### SimpleStatusBarAPI:GetOrientation

```lua
orientation = SimpleStatusBarAPI:GetOrientation()
```

| Returns | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |

### SimpleStatusBarAPI:GetRenderMode

```lua
renderMode = SimpleStatusBarAPI:GetRenderMode()
```

| Returns | Type | Notes |
|---|---|---|
| `renderMode` | [`StatusBarRenderMode`](types-2.md#enumstatusbarrendermode) |  |

### SimpleStatusBarAPI:GetReverseFill

```lua
isReverseFill = SimpleStatusBarAPI:GetReverseFill()
```

| Returns | Type | Notes |
|---|---|---|
| `isReverseFill` | `bool` |  |

### SimpleStatusBarAPI:GetRotatesTexture

```lua
rotatesTexture = SimpleStatusBarAPI:GetRotatesTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `rotatesTexture` | `bool` |  |

### SimpleStatusBarAPI:GetStatusBarColor

```lua
colorR, colorG, colorB, colorA = SimpleStatusBarAPI:GetStatusBarColor()
```

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.VertexColor; Enum.SecretAspect.Alpha]`

### SimpleStatusBarAPI:GetStatusBarDesaturation

```lua
desaturation = SimpleStatusBarAPI:GetStatusBarDesaturation()
```

| Returns | Type | Notes |
|---|---|---|
| `desaturation` | `normalizedValue` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Desaturation]`

### SimpleStatusBarAPI:GetStatusBarTexture

```lua
texture = SimpleStatusBarAPI:GetStatusBarTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SimpleStatusBarAPI:GetTimerDuration

```lua
duration = SimpleStatusBarAPI:GetTimerDuration()
```

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

### SimpleStatusBarAPI:GetValue

```lua
value = SimpleStatusBarAPI:GetValue()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.BarValue]`

### SimpleStatusBarAPI:IsInterpolating

```lua
isInterpolating = SimpleStatusBarAPI:IsInterpolating()
```

Returns true if the status bar is currently interpolating toward a target value.

| Returns | Type | Notes |
|---|---|---|
| `isInterpolating` | `bool` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.BarValue]`

### SimpleStatusBarAPI:IsStatusBarDesaturated

```lua
desaturated = SimpleStatusBarAPI:IsStatusBarDesaturated()
```

| Returns | Type | Notes |
|---|---|---|
| `desaturated` | `bool` |  |

Flags: `RequiresStatusBarDesaturationAccess` `SecretReturnsForAspect=[Enum.SecretAspect.Desaturation]`

### SimpleStatusBarAPI:SetColorFill

```lua
SimpleStatusBarAPI:SetColorFill(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleStatusBarAPI:SetFillStyle

```lua
SimpleStatusBarAPI:SetFillStyle(fillStyle)
```

| Argument | Type | Notes |
|---|---|---|
| `fillStyle` | [`StatusBarFillStyle`](types-2.md#enumstatusbarfillstyle) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleStatusBarAPI:SetMinMaxValues

```lua
SimpleStatusBarAPI:SetMinMaxValues(minValue, maxValue, interpolation)
```

| Argument | Type | Notes |
|---|---|---|
| `minValue` | `number` |  |
| `maxValue` | `number` |  |
| `interpolation` | [`StatusBarInterpolation`](types-2.md#enumstatusbarinterpolation) | default `"Immediate"`; `NeverSecret` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.BarValue]` `SecretArguments=AllowedWhenTainted`

### SimpleStatusBarAPI:SetOrientation

```lua
SimpleStatusBarAPI:SetOrientation(orientation)
```

| Argument | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleStatusBarAPI:SetRenderMode

```lua
SimpleStatusBarAPI:SetRenderMode(renderMode)
```

| Argument | Type | Notes |
|---|---|---|
| `renderMode` | [`StatusBarRenderMode`](types-2.md#enumstatusbarrendermode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleStatusBarAPI:SetReverseFill

```lua
SimpleStatusBarAPI:SetReverseFill(isReverseFill)
```

| Argument | Type | Notes |
|---|---|---|
| `isReverseFill` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleStatusBarAPI:SetRotatesTexture

```lua
SimpleStatusBarAPI:SetRotatesTexture(rotatesTexture)
```

| Argument | Type | Notes |
|---|---|---|
| `rotatesTexture` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleStatusBarAPI:SetStatusBarColor

```lua
SimpleStatusBarAPI:SetStatusBarColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.VertexColor; Enum.SecretAspect.Alpha]` `SecretArguments=AllowedWhenTainted`

### SimpleStatusBarAPI:SetStatusBarDesaturated

```lua
SimpleStatusBarAPI:SetStatusBarDesaturated(desaturated)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturated` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Desaturation]` `SecretArguments=AllowedWhenTainted`

### SimpleStatusBarAPI:SetStatusBarDesaturation

```lua
SimpleStatusBarAPI:SetStatusBarDesaturation(desaturation)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturation` | `normalizedValue` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Desaturation]` `SecretArguments=AllowedWhenTainted`

### SimpleStatusBarAPI:SetStatusBarTexture

```lua
success = SimpleStatusBarAPI:SetStatusBarTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `CheckAllowChangeParent` `SecretArguments=AllowedWhenUntainted`

### SimpleStatusBarAPI:SetTimerDuration

```lua
SimpleStatusBarAPI:SetTimerDuration(duration, interpolation, direction)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |
| `interpolation` | [`StatusBarInterpolation`](types-2.md#enumstatusbarinterpolation) | default `"Immediate"` |
| `direction` | [`StatusBarTimerDirection`](types-2.md#enumstatusbartimerdirection) | default `"ElapsedTime"` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleStatusBarAPI:SetToTargetValue

```lua
SimpleStatusBarAPI:SetToTargetValue()
```

Immediately finishes any interpolation of the bar and snaps it to the target value.

### SimpleStatusBarAPI:SetValue

```lua
SimpleStatusBarAPI:SetValue(value, interpolation)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` |  |
| `interpolation` | [`StatusBarInterpolation`](types-2.md#enumstatusbarinterpolation) | default `"Immediate"`; `NeverSecret` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.BarValue]` `SecretArguments=AllowedWhenTainted`

## SimpleTextureAPI

Source: [SimpleTextureAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleTextureAPIDocumentation.lua)

### SimpleTextureAPI:AddMaskTexture

```lua
SimpleTextureAPI:AddMaskTexture(mask)
```

| Argument | Type | Notes |
|---|---|---|
| `mask` | `SimpleMaskTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureAPI:GetMaskTexture

```lua
mask = SimpleTextureAPI:GetMaskTexture(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `mask` | `SimpleMaskTexture` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Hierarchy]` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleTextureAPI:GetNumMaskTextures

```lua
count = SimpleTextureAPI:GetNumMaskTextures()
```

| Returns | Type | Notes |
|---|---|---|
| `count` | `size` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Hierarchy]`

### SimpleTextureAPI:RemoveMaskTexture

```lua
SimpleTextureAPI:RemoveMaskTexture(mask)
```

| Argument | Type | Notes |
|---|---|---|
| `mask` | `SimpleMaskTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleTextureBaseAPI

Source: [SimpleTextureBaseAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleTextureBaseAPIDocumentation.lua)

### SimpleTextureBaseAPI:ClearRadialProgressBar

```lua
SimpleTextureBaseAPI:ClearRadialProgressBar()
```

Disable radial progress bar rendering and restore standard texture display.

### SimpleTextureBaseAPI:ClearSVG

```lua
SimpleTextureBaseAPI:ClearSVG()
```

Flags: `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.SetTexture]`

### SimpleTextureBaseAPI:ClearTextureSlice

```lua
SimpleTextureBaseAPI:ClearTextureSlice()
```

Disable shader based nineslice texture rendering. Since SetAtlas will automatically load slice data for the atlas from the DB, can be useful if you want to disable nineslice after setting an atlas.

### SimpleTextureBaseAPI:ClearVertexOffsets

```lua
SimpleTextureBaseAPI:ClearVertexOffsets()
```

### SimpleTextureBaseAPI:GetAtlas

```lua
atlas = SimpleTextureBaseAPI:GetAtlas()
```

| Returns | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

### SimpleTextureBaseAPI:GetBlendMode

```lua
blendMode = SimpleTextureBaseAPI:GetBlendMode()
```

| Returns | Type | Notes |
|---|---|---|
| `blendMode` | `BlendMode` |  |

### SimpleTextureBaseAPI:GetDesaturation

```lua
desaturation = SimpleTextureBaseAPI:GetDesaturation()
```

| Returns | Type | Notes |
|---|---|---|
| `desaturation` | `normalizedValue` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Desaturation]`

### SimpleTextureBaseAPI:GetHorizTile

```lua
tiling = SimpleTextureBaseAPI:GetHorizTile()
```

| Returns | Type | Notes |
|---|---|---|
| `tiling` | `bool` |  |

### SimpleTextureBaseAPI:GetRadialProgressBarEndOffset

```lua
offset = SimpleTextureBaseAPI:GetRadialProgressBarEndOffset()
```

Returns the end angle offset of the radial progress bar as a normalized value (0 to 1).

| Returns | Type | Notes |
|---|---|---|
| `offset` | `normalizedValue` |  |

### SimpleTextureBaseAPI:GetRadialProgressBarFeather

```lua
feather = SimpleTextureBaseAPI:GetRadialProgressBarFeather()
```

Returns the feather/blur amount applied to the radial progress bar edge.

| Returns | Type | Notes |
|---|---|---|
| `feather` | `normalizedValue` |  |

### SimpleTextureBaseAPI:GetRadialProgressBarPercent

```lua
percent = SimpleTextureBaseAPI:GetRadialProgressBarPercent()
```

Returns the fill percentage of the radial progress bar (0 to 1).

| Returns | Type | Notes |
|---|---|---|
| `percent` | `normalizedValue` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.RadialProgress]`

### SimpleTextureBaseAPI:GetRadialProgressBarReverse

```lua
reverse = SimpleTextureBaseAPI:GetRadialProgressBarReverse()
```

Returns whether the radial progress bar fills in reverse (counterclockwise) direction.

| Returns | Type | Notes |
|---|---|---|
| `reverse` | `bool` |  |

### SimpleTextureBaseAPI:GetRadialProgressBarStartOffset

```lua
offset = SimpleTextureBaseAPI:GetRadialProgressBarStartOffset()
```

Returns the start angle offset of the radial progress bar as a normalized value (0 to 1).

| Returns | Type | Notes |
|---|---|---|
| `offset` | `normalizedValue` |  |

### SimpleTextureBaseAPI:GetRotation

```lua
radians, normalizedRotationPoint = SimpleTextureBaseAPI:GetRotation()
```

| Returns | Type | Notes |
|---|---|---|
| `radians` | `number` |  |
| `normalizedRotationPoint` | `vector2` (`Vector2DMixin`) |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.Rotation]` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.QueryRotation]`

### SimpleTextureBaseAPI:GetTexCoord

```lua
ulX, ulY, llX, llY, urX, urY, lrX, lrY = SimpleTextureBaseAPI:GetTexCoord()
```

| Returns | Type | Notes |
|---|---|---|
| `ulX` | `number` |  |
| `ulY` | `number` |  |
| `llX` | `number` |  |
| `llY` | `number` |  |
| `urX` | `number` |  |
| `urY` | `number` |  |
| `lrX` | `number` |  |
| `lrY` | `number` |  |

Flags: `SecretReturnsForAspect=[Enum.SecretAspect.TexCoords]`

### SimpleTextureBaseAPI:GetTexelSnappingBias

```lua
bias = SimpleTextureBaseAPI:GetTexelSnappingBias()
```

| Returns | Type | Notes |
|---|---|---|
| `bias` | `normalizedValue` |  |

### SimpleTextureBaseAPI:GetTexture

```lua
textureFile? = SimpleTextureBaseAPI:GetTexture()
```

| Returns | Type | Notes |
|---|---|---|
| `textureFile` | `cstring` | nilable |

### SimpleTextureBaseAPI:GetTextureFileID

```lua
textureFile = SimpleTextureBaseAPI:GetTextureFileID()
```

| Returns | Type | Notes |
|---|---|---|
| `textureFile` | `fileID` |  |

### SimpleTextureBaseAPI:GetTextureFilePath

```lua
textureFile? = SimpleTextureBaseAPI:GetTextureFilePath()
```

| Returns | Type | Notes |
|---|---|---|
| `textureFile` | `cstring` | nilable |

### SimpleTextureBaseAPI:GetTextureSliceMargins

```lua
left, top, right, bottom = SimpleTextureBaseAPI:GetTextureSliceMargins()
```

| Returns | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `top` | `number` |  |
| `right` | `number` |  |
| `bottom` | `number` |  |

Flags: `MayReturnNothing`

### SimpleTextureBaseAPI:GetTextureSliceMode

```lua
sliceMode = SimpleTextureBaseAPI:GetTextureSliceMode()
```

| Returns | Type | Notes |
|---|---|---|
| `sliceMode` | [`UITextureSliceMode`](types-2.md#enumuitextureslicemode) |  |

Flags: `MayReturnNothing`

### SimpleTextureBaseAPI:GetVertexOffset

```lua
offsetX, offsetY = SimpleTextureBaseAPI:GetVertexOffset(vertexIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `vertexIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:GetVertTile

```lua
tiling = SimpleTextureBaseAPI:GetVertTile()
```

| Returns | Type | Notes |
|---|---|---|
| `tiling` | `bool` |  |

### SimpleTextureBaseAPI:IsBlockingLoadRequested

```lua
blocking = SimpleTextureBaseAPI:IsBlockingLoadRequested()
```

| Returns | Type | Notes |
|---|---|---|
| `blocking` | `bool` |  |

### SimpleTextureBaseAPI:IsDesaturated

```lua
desaturated = SimpleTextureBaseAPI:IsDesaturated()
```

| Returns | Type | Notes |
|---|---|---|
| `desaturated` | `bool` |  |

Flags: `RequiresScriptObjectDesaturationAccess` `SecretReturnsForAspect=[Enum.SecretAspect.Desaturation]`

### SimpleTextureBaseAPI:IsSnappingToPixelGrid

```lua
snap = SimpleTextureBaseAPI:IsSnappingToPixelGrid()
```

| Returns | Type | Notes |
|---|---|---|
| `snap` | `bool` |  |

### SimpleTextureBaseAPI:ResetTexCoord

```lua
SimpleTextureBaseAPI:ResetTexCoord()
```

### SimpleTextureBaseAPI:SetAtlas

```lua
SimpleTextureBaseAPI:SetAtlas(atlas, useAtlasSize, filterMode?, resetTexCoords?, wrapModeHorizontal?, wrapModeVertical?)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |
| `useAtlasSize` | `bool` | default `false`; `NeverSecret` |
| `filterMode` | `FilterMode` | optional; `NeverSecret` |
| `resetTexCoords` | `bool` | optional; `NeverSecret` |
| `wrapModeHorizontal` | `cstring` | optional; `NeverSecret` |
| `wrapModeVertical` | `cstring` | optional; `NeverSecret` |

Flags: `SecretArguments=AllowedWhenTainted`

### SimpleTextureBaseAPI:SetBlendMode

```lua
SimpleTextureBaseAPI:SetBlendMode(blendMode)
```

| Argument | Type | Notes |
|---|---|---|
| `blendMode` | `BlendMode` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetBlockingLoadsRequested

```lua
SimpleTextureBaseAPI:SetBlockingLoadsRequested(blocking)
```

| Argument | Type | Notes |
|---|---|---|
| `blocking` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetColorTexture

```lua
SimpleTextureBaseAPI:SetColorTexture(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue` | optional |

Flags: `SecretArguments=AllowedWhenTainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.SetTexture]`

### SimpleTextureBaseAPI:SetDesaturated

```lua
SimpleTextureBaseAPI:SetDesaturated(desaturated)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturated` | `bool` | default `false` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Desaturation]` `SecretArguments=AllowedWhenTainted`

### SimpleTextureBaseAPI:SetDesaturation

```lua
SimpleTextureBaseAPI:SetDesaturation(desaturation)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturation` | `normalizedValue` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Desaturation]` `SecretArguments=AllowedWhenTainted`

### SimpleTextureBaseAPI:SetGradient

```lua
SimpleTextureBaseAPI:SetGradient(orientation, minColor, maxColor)
```

| Argument | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |
| `minColor` | `colorRGBA` (`ColorMixin`) |  |
| `maxColor` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetHorizTile

```lua
SimpleTextureBaseAPI:SetHorizTile(tiling)
```

| Argument | Type | Notes |
|---|---|---|
| `tiling` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetMask

```lua
SimpleTextureBaseAPI:SetMask(file)
```

| Argument | Type | Notes |
|---|---|---|
| `file` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetRadialProgressBarEndOffset

```lua
SimpleTextureBaseAPI:SetRadialProgressBarEndOffset(offset)
```

Sets the end angle offset of the radial progress bar as a normalized value (0 to 1).

| Argument | Type | Notes |
|---|---|---|
| `offset` | `normalizedValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetRadialProgressBarFeather

```lua
SimpleTextureBaseAPI:SetRadialProgressBarFeather(feather)
```

Sets the feather/blur amount applied to the radial progress bar edge (higher = more gradual falloff).

| Argument | Type | Notes |
|---|---|---|
| `feather` | `normalizedValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetRadialProgressBarPercent

```lua
SimpleTextureBaseAPI:SetRadialProgressBarPercent(percent)
```

Sets the fill percentage of the radial progress bar (0 to 1).

| Argument | Type | Notes |
|---|---|---|
| `percent` | `normalizedValue` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.RadialProgress]` `SecretArguments=AllowedWhenTainted`

### SimpleTextureBaseAPI:SetRadialProgressBarReverse

```lua
SimpleTextureBaseAPI:SetRadialProgressBarReverse(reverse)
```

Sets whether the radial progress bar fills in reverse (counterclockwise) direction.

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetRadialProgressBarStartOffset

```lua
SimpleTextureBaseAPI:SetRadialProgressBarStartOffset(offset)
```

Sets the start angle offset of the radial progress bar as a normalized value (0 to 1), where 0 is at the bottom.

| Argument | Type | Notes |
|---|---|---|
| `offset` | `normalizedValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetRotation

```lua
SimpleTextureBaseAPI:SetRotation(radians, normalizedRotationPoint?)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |
| `normalizedRotationPoint` | `vector2` (`Vector2DMixin`) | optional |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.Rotation]` `SecretArguments=AllowedWhenTainted`

### SimpleTextureBaseAPI:SetSnapToPixelGrid

```lua
SimpleTextureBaseAPI:SetSnapToPixelGrid(snap)
```

| Argument | Type | Notes |
|---|---|---|
| `snap` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetSpriteSheetCell

```lua
SimpleTextureBaseAPI:SetSpriteSheetCell(cell, numRows, numColumns, cellWidth?, cellHeight?)
```

| Argument | Type | Notes |
|---|---|---|
| `cell` | `luaIndex` | `ConditionalSecret` |
| `numRows` | `number` | `NeverSecret` |
| `numColumns` | `number` | `NeverSecret` |
| `cellWidth` | `number` | optional; `NeverSecret` |
| `cellHeight` | `number` | optional; `NeverSecret` |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.TexCoords]` `SecretArguments=AllowedWhenTainted`

### SimpleTextureBaseAPI:SetSVG

```lua
success = SimpleTextureBaseAPI:SetSVG(svgAsset)
```

| Argument | Type | Notes |
|---|---|---|
| `svgAsset` | `FileAsset` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted` `ChecksForbiddenAspects=[Argument: self, Aspect: Enum.ForbiddenAspect.SetTexture]`

### SimpleTextureBaseAPI:SetTexCoord

```lua
SimpleTextureBaseAPI:SetTexCoord(left, right, bottom, top)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `right` | `number` |  |
| `bottom` | `number` |  |
| `top` | `number` |  |

Flags: `SecretArgumentsAddAspect=[Enum.SecretAspect.TexCoords]` `SecretArguments=AllowedWhenTainted`

### SimpleTextureBaseAPI:SetTexelSnappingBias

```lua
SimpleTextureBaseAPI:SetTexelSnappingBias(bias)
```

| Argument | Type | Notes |
|---|---|---|
| `bias` | `normalizedValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetTexture

```lua
success = SimpleTextureBaseAPI:SetTexture(textureAsset?, wrapModeHorizontal?, wrapModeVertical?, filterMode?)
```

| Argument | Type | Notes |
|---|---|---|
| `textureAsset` | `cstring` | optional |
| `wrapModeHorizontal` | `cstring` | optional |
| `wrapModeVertical` | `cstring` | optional |
| `filterMode` | `cstring` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### SimpleTextureBaseAPI:SetTextureSliceMargins

```lua
SimpleTextureBaseAPI:SetTextureSliceMargins(left, top, right, bottom)
```

Enables nineslice texture rendering using the specified pixel margins. Preferred over legacy nineslice approach that uses 9 separate textures.

| Argument | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `top` | `number` |  |
| `right` | `number` |  |
| `bottom` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetTextureSliceMode

```lua
SimpleTextureBaseAPI:SetTextureSliceMode(sliceMode)
```

Controls whether the center and sides are Stretched or Tiled when using nineslice texture rendering. Defaults to Stretched.

| Argument | Type | Notes |
|---|---|---|
| `sliceMode` | [`UITextureSliceMode`](types-2.md#enumuitextureslicemode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetVertexOffset

```lua
SimpleTextureBaseAPI:SetVertexOffset(vertexIndex, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `vertexIndex` | `luaIndex` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SimpleTextureBaseAPI:SetVertTile

```lua
SimpleTextureBaseAPI:SetVertTile(tiling)
```

| Argument | Type | Notes |
|---|---|---|
| `tiling` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

## SimpleVectorGraphicsAPI

Source: [SimpleVectorGraphicsAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleVectorGraphicsAPIDocumentation.lua)

### SimpleVectorGraphicsAPI:ClearSVG

```lua
SimpleVectorGraphicsAPI:ClearSVG()
```

### SimpleVectorGraphicsAPI:GetSVGFileID

```lua
svgFile = SimpleVectorGraphicsAPI:GetSVGFileID()
```

| Returns | Type | Notes |
|---|---|---|
| `svgFile` | `fileID` |  |

### SimpleVectorGraphicsAPI:HasSVG

```lua
hasSVG = SimpleVectorGraphicsAPI:HasSVG()
```

| Returns | Type | Notes |
|---|---|---|
| `hasSVG` | `bool` |  |

### SimpleVectorGraphicsAPI:SetSVG

```lua
success = SimpleVectorGraphicsAPI:SetSVG(svgAsset)
```

| Argument | Type | Notes |
|---|---|---|
| `svgAsset` | `FileAsset` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## TimedSignalMapAPI

Source: [TimedSignalMapAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TimedSignalMapAPIDocumentation.lua) · ObjectType `Userdata`

An object that manages a collection of integer keys, each scheduled to signal at a specific time. When a key's time arrives it is removed from the map and passed to the map's callback, letting you track many keyed deadlines through a single callback rather than scheduling each one individually.

### TimedSignalMapAPI:CancelAllSignals

```lua
TimedSignalMapAPI:CancelAllSignals()
```

Cancels all scheduled signals.

Flags: `RequiresTimedSignalMapAccess`

### TimedSignalMapAPI:CancelSignal

```lua
TimedSignalMapAPI:CancelSignal(key)
```

Cancels the scheduled signal for the specified key, if one exists.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to cancel. No effect if the key is not scheduled. |

Flags: `RequiresTimedSignalMapAccess` `SecretArguments=AllowedWhenUntainted`

### TimedSignalMapAPI:GetNextSignal

```lua
key, time = TimedSignalMapAPI:GetNextSignal()
```

Returns the next key due to signal along with its scheduled time.

| Returns | Type | Notes |
|---|---|---|
| `key` | `number` | The key that has been scheduled. |
| `time` | `FrameTime` | Absolute time, on the same clock as GetTime(), at which the key is scheduled to signal. |

Flags: `RequiresTimedSignalMapAccess`

### TimedSignalMapAPI:GetSignalCount

```lua
count = TimedSignalMapAPI:GetSignalCount()
```

Returns the number of keys currently scheduled to signal.

| Returns | Type | Notes |
|---|---|---|
| `count` | `size` | Count of scheduled keys. |

Flags: `RequiresTimedSignalMapAccess`

### TimedSignalMapAPI:GetSignalTime

```lua
time? = TimedSignalMapAPI:GetSignalTime(key)
```

Returns the absolute time at which the specified key is scheduled to signal.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to query. |

| Returns | Type | Notes |
|---|---|---|
| `time` | `FrameTime` | nilable; Absolute time the key will signal; nil if not scheduled. |

Flags: `RequiresTimedSignalMapAccess` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### TimedSignalMapAPI:HasSignal

```lua
hasSignal = TimedSignalMapAPI:HasSignal(key)
```

Returns whether the specified key is currently scheduled to signal.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to test. |

| Returns | Type | Notes |
|---|---|---|
| `hasSignal` | `bool` | True if the key is scheduled to signal. |

Flags: `RequiresTimedSignalMapAccess` `ConstSecretAccessor` `SecretArguments=AllowedWhenUntainted`

### TimedSignalMapAPI:SignalAfter

```lua
TimedSignalMapAPI:SignalAfter(key, secondsFromNow)
```

Schedules the specified key to signal after a delay from the current time, replacing any existing schedule for that key.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to signal. Re-scheduling an existing key replaces its time. |
| `secondsFromNow` | `Seconds` | Delay in seconds from now, converted to an absolute time when scheduled. |

Flags: `RequiresTimedSignalMapAccess` `SecretArguments=AllowedWhenUntainted`

### TimedSignalMapAPI:SignalAt

```lua
TimedSignalMapAPI:SignalAt(key, time)
```

Schedules the specified key to signal at an absolute time, replacing any existing schedule for that key.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to signal. Re-scheduling an existing key replaces its time. |
| `time` | `FrameTime` | Absolute time at which to signal, on the same clock as GetTime(). |

Flags: `RequiresTimedSignalMapAccess` `SecretArguments=AllowedWhenUntainted`

## UnitHealPredictionCalculatorAPI

Source: [UnitHealPredictionCalculatorAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitHealPredictionCalculatorAPIDocumentation.lua) · ObjectType `Userdata`

### UnitHealPredictionCalculatorAPI:EvaluateCurrentHealthPercent

```lua
result = UnitHealPredictionCalculatorAPI:EvaluateCurrentHealthPercent(curve)
```

Calculates the percentage of current unit health and evaluates it against the supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHealPredictionCalculatorAPI:EvaluateMissingHealthPercent

```lua
result = UnitHealPredictionCalculatorAPI:EvaluateMissingHealthPercent(curve)
```

Calculates the percentage of missing unit health and evaluates it against the supplied curve.

| Argument | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObjectBase` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaCurveEvaluatedResult` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHealPredictionCalculatorAPI:GetCurrentHealth

```lua
currentHealth = UnitHealPredictionCalculatorAPI:GetCurrentHealth()
```

Returns the base amount of unit health.

| Returns | Type | Notes |
|---|---|---|
| `currentHealth` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetCurrentHealthPercent

```lua
currentHealthPercent = UnitHealPredictionCalculatorAPI:GetCurrentHealthPercent()
```

Returns the percentage of current unit health.

| Returns | Type | Notes |
|---|---|---|
| `currentHealthPercent` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetDamageAbsorbClampMode

```lua
damageAbsorbClampMode = UnitHealPredictionCalculatorAPI:GetDamageAbsorbClampMode()
```

Returns the configured damage absorb clamping mode.

| Returns | Type | Notes |
|---|---|---|
| `damageAbsorbClampMode` | [`UnitDamageAbsorbClampMode`](types-2.md#enumunitdamageabsorbclampmode) |  |

Flags: `ReturnsNeverSecret`

### UnitHealPredictionCalculatorAPI:GetDamageAbsorbs

```lua
amount, clamped = UnitHealPredictionCalculatorAPI:GetDamageAbsorbs()
```

Calculates damage absorb values and clamping according to the configured options.

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of applied damage absorb affects with potential reductions from clamping included. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### UnitHealPredictionCalculatorAPI:GetHealAbsorbClampMode

```lua
healAbsorbClampMode = UnitHealPredictionCalculatorAPI:GetHealAbsorbClampMode()
```

Returns the configured heal absorb clamping mode.

| Returns | Type | Notes |
|---|---|---|
| `healAbsorbClampMode` | [`UnitHealAbsorbClampMode`](types-2.md#enumunithealabsorbclampmode) |  |

Flags: `ReturnsNeverSecret`

### UnitHealPredictionCalculatorAPI:GetHealAbsorbMode

```lua
healAbsorbMode = UnitHealPredictionCalculatorAPI:GetHealAbsorbMode()
```

Returns the configured heal absorb processing mode.

| Returns | Type | Notes |
|---|---|---|
| `healAbsorbMode` | [`UnitHealAbsorbMode`](types-2.md#enumunithealabsorbmode) |  |

Flags: `ReturnsNeverSecret`

### UnitHealPredictionCalculatorAPI:GetHealAbsorbs

```lua
amount, clamped = UnitHealPredictionCalculatorAPI:GetHealAbsorbs()
```

Calculates heal absorb values and clamping according to the configured options.

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of applied heal absorb affects with potential reductions from incoming heals and clamping included. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### UnitHealPredictionCalculatorAPI:GetIncomingHealClampMode

```lua
incomingHealClampMode = UnitHealPredictionCalculatorAPI:GetIncomingHealClampMode()
```

Returns the configured incoming heal clamping mode.

| Returns | Type | Notes |
|---|---|---|
| `incomingHealClampMode` | [`UnitIncomingHealClampMode`](types-2.md#enumunitincominghealclampmode) |  |

Flags: `ReturnsNeverSecret`

### UnitHealPredictionCalculatorAPI:GetIncomingHealOverflowPercent

```lua
incomingHealOverflowPercent = UnitHealPredictionCalculatorAPI:GetIncomingHealOverflowPercent()
```

Returns the configured incoming heal maximum overflow percentage.

| Returns | Type | Notes |
|---|---|---|
| `incomingHealOverflowPercent` | `number` |  |

Flags: `ReturnsNeverSecret`

### UnitHealPredictionCalculatorAPI:GetIncomingHeals

```lua
amount, amountFromHealer, amountFromOthers, clamped = UnitHealPredictionCalculatorAPI:GetIncomingHeals()
```

Calculates incoming heal values and clamping according to the configured options.

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of incoming heals across all units with potential reductions from heal absorb effects included. |
| `amountFromHealer` | `number` | Amount of incoming heals from the healer unit. Will never exceed the all-units value. |
| `amountFromOthers` | `number` | Amount of incoming heals from units other than theh healer. Calculated as the difference between amount and amount-from-healer. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### UnitHealPredictionCalculatorAPI:GetMaximumDamageAbsorbs

```lua
maximumDamageAbsorbs = UnitHealPredictionCalculatorAPI:GetMaximumDamageAbsorbs()
```

Returns the maximum clamping amount for damage absorbs.

| Returns | Type | Notes |
|---|---|---|
| `maximumDamageAbsorbs` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetMaximumHealAbsorbs

```lua
maximumHealAbsorbs = UnitHealPredictionCalculatorAPI:GetMaximumHealAbsorbs()
```

Returns the maximum clamping amount for heal absorbs.

| Returns | Type | Notes |
|---|---|---|
| `maximumHealAbsorbs` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetMaximumHealth

```lua
maximumHealth = UnitHealPredictionCalculatorAPI:GetMaximumHealth()
```

Returns the base amount of maximum unit health.

| Returns | Type | Notes |
|---|---|---|
| `maximumHealth` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetMaximumHealthMode

```lua
maximumHealthMode = UnitHealPredictionCalculatorAPI:GetMaximumHealthMode()
```

Returns the configured maximum health mode.

| Returns | Type | Notes |
|---|---|---|
| `maximumHealthMode` | [`UnitMaximumHealthMode`](types-2.md#enumunitmaximumhealthmode) |  |

Flags: `ReturnsNeverSecret`

### UnitHealPredictionCalculatorAPI:GetMaximumIncomingHeals

```lua
maximumIncomingHeals = UnitHealPredictionCalculatorAPI:GetMaximumIncomingHeals()
```

Returns the maximum clamping amount for incoming heals.

| Returns | Type | Notes |
|---|---|---|
| `maximumIncomingHeals` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetMissingHealth

```lua
missingHealth = UnitHealPredictionCalculatorAPI:GetMissingHealth()
```

Returns the base amount of missing unit health.

| Returns | Type | Notes |
|---|---|---|
| `missingHealth` | `number` |  |
