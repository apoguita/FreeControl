# C_NamePlateManager

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [NamePlateManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateManagerDocumentation.lua)

**Functions:** [`GetNamePlateHitTestInsets`](#c_nameplatemanagergetnameplatehittestinsets) · [`IsNamePlateUnitBehindCamera`](#c_nameplatemanagerisnameplateunitbehindcamera) · [`SetNamePlateHitTestInsets`](#c_nameplatemanagersetnameplatehittestinsets) · [`SetNamePlateSimplified`](#c_nameplatemanagersetnameplatesimplified)

**Events:** [`FORBIDDEN_NAME_PLATE_CREATED`](events-1.md#forbidden_name_plate_created) · [`FORBIDDEN_NAME_PLATE_UNIT_ADDED`](events-1.md#forbidden_name_plate_unit_added) · [`FORBIDDEN_NAME_PLATE_UNIT_REMOVED`](events-1.md#forbidden_name_plate_unit_removed) · [`NAME_PLATE_CREATED`](events-2.md#name_plate_created) · [`NAME_PLATE_UNIT_ADDED`](events-2.md#name_plate_unit_added) · [`NAME_PLATE_UNIT_BEHIND_CAMERA_CHANGED`](events-2.md#name_plate_unit_behind_camera_changed) · [`NAME_PLATE_UNIT_REMOVED`](events-2.md#name_plate_unit_removed)

## Functions

### C_NamePlateManager.GetNamePlateHitTestInsets

```lua
left, right, top, bottom = C_NamePlateManager.GetNamePlateHitTestInsets(type)
```

Returns the values used to adjust the hit testing area for nameplates.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`NamePlateType`](types.md#enumnameplatetype) |  |

| Returns | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NamePlateManager.IsNamePlateUnitBehindCamera

```lua
isBehindCamera = C_NamePlateManager.IsNamePlateUnitBehindCamera(unitToken)
```

Returns whether the unit to which the nameplate is attached is behind the player's camera.

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenNamePlate` |  |

| Returns | Type | Notes |
|---|---|---|
| `isBehindCamera` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NamePlateManager.SetNamePlateHitTestInsets

```lua
C_NamePlateManager.SetNamePlateHitTestInsets(type, left, right, top, bottom)
```

Provide values to adjust the hit testing area for nameplates. Positive values will decrease the hit test area, negative values will increase it. Note that all hit testing is clamped to the bounds of the nameplate and can not be moved outside it.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`NamePlateType`](types.md#enumnameplatetype) |  |
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `HasRestrictions` `SecretArguments=NotAllowed`

### C_NamePlateManager.SetNamePlateSimplified

```lua
C_NamePlateManager.SetNamePlateSimplified(unitToken, isSimplified)
```

Set whether the nameplate attached to a unit is considered simplified, which can change the way it's displayed.

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenNamePlate` |  |
| `isSimplified` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
