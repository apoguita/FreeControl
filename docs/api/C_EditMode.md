# C_EditMode

[API index](README.md)

Namespace · 12 functions on WoW Forever, 12 documented by Blizzard

Blizzard system [EditModeManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerDocumentation.lua)

**Functions:** [`ConvertLayoutInfoToString`](#c_editmodeconvertlayoutinfotostring) · [`ConvertStringToLayoutInfo`](#c_editmodeconvertstringtolayoutinfo) · [`GetAccountSettings`](#c_editmodegetaccountsettings) · [`GetEditModeDefaultLayout`](#c_editmodegeteditmodedefaultlayout) · [`GetLayouts`](#c_editmodegetlayouts) · [`IsValidLayoutName`](#c_editmodeisvalidlayoutname) · [`OnEditModeExit`](#c_editmodeoneditmodeexit) · [`OnLayoutAdded`](#c_editmodeonlayoutadded) · [`OnLayoutDeleted`](#c_editmodeonlayoutdeleted) · [`SaveLayouts`](#c_editmodesavelayouts) · [`SetAccountSetting`](#c_editmodesetaccountsetting) · [`SetActiveLayout`](#c_editmodesetactivelayout)

**Events:** [`EDIT_MODE_LAYOUTS_UPDATED`](events-1.md#edit_mode_layouts_updated)

**Types:** [`EditModeAnchorInfo`](#editmodeanchorinfo) · [`EditModeLayoutInfo`](#editmodelayoutinfo) · [`EditModeLayouts`](#editmodelayouts) · [`EditModeSettingInfo`](#editmodesettinginfo) · [`EditModeSystemInfo`](#editmodesysteminfo)

## Functions

### C_EditMode.ConvertLayoutInfoToString

```lua
layoutInfoAsString = C_EditMode.ConvertLayoutInfoToString(layoutInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `layoutInfo` | [`EditModeLayoutInfo`](#editmodelayoutinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `layoutInfoAsString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.ConvertStringToLayoutInfo

```lua
layoutInfo = C_EditMode.ConvertStringToLayoutInfo(layoutInfoAsString)
```

| Argument | Type | Notes |
|---|---|---|
| `layoutInfoAsString` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `layoutInfo` | [`EditModeLayoutInfo`](#editmodelayoutinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EditMode.GetAccountSettings

```lua
accountSettings = C_EditMode.GetAccountSettings()
```

| Returns | Type | Notes |
|---|---|---|
| `accountSettings` | `table`&lt;[`EditModeSettingInfo`](#editmodesettinginfo)&gt; |  |

### C_EditMode.GetEditModeDefaultLayout

```lua
defaultLayout = C_EditMode.GetEditModeDefaultLayout()
```

| Returns | Type | Notes |
|---|---|---|
| `defaultLayout` | `number` |  |

### C_EditMode.GetLayouts

```lua
layoutInfo = C_EditMode.GetLayouts()
```

| Returns | Type | Notes |
|---|---|---|
| `layoutInfo` | [`EditModeLayouts`](#editmodelayouts) |  |

### C_EditMode.IsValidLayoutName

```lua
isApproved = C_EditMode.IsValidLayoutName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.OnEditModeExit

```lua
C_EditMode.OnEditModeExit()
```

### C_EditMode.OnLayoutAdded

```lua
C_EditMode.OnLayoutAdded(addedLayoutIndex, activateNewLayout, isLayoutImported)
```

| Argument | Type | Notes |
|---|---|---|
| `addedLayoutIndex` | `luaIndex` |  |
| `activateNewLayout` | `bool` |  |
| `isLayoutImported` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.OnLayoutDeleted

```lua
C_EditMode.OnLayoutDeleted(deletedLayoutIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `deletedLayoutIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.SaveLayouts

```lua
C_EditMode.SaveLayouts(saveInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `saveInfo` | [`EditModeLayouts`](#editmodelayouts) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.SetAccountSetting

```lua
C_EditMode.SetAccountSetting(setting, value)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`EditModeAccountSetting`](types.md#enumeditmodeaccountsetting) |  |
| `value` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.SetActiveLayout

```lua
C_EditMode.SetActiveLayout(activeLayout)
```

| Argument | Type | Notes |
|---|---|---|
| `activeLayout` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### EditModeAnchorInfo

Structure · from [EditModeManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `string` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### EditModeLayoutInfo

Structure · from [EditModeManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `layoutName` | `string` |  |
| `layoutType` | [`EditModeLayoutType`](types.md#enumeditmodelayouttype) |  |
| `interfaceStyle` | [`InputDeviceInterfaceType`](types.md#enuminputdeviceinterfacetype) | nilable |
| `systems` | `table`&lt;[`EditModeSystemInfo`](#editmodesysteminfo)&gt; |  |

### EditModeLayouts

Structure · from [EditModeManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `layouts` | `table`&lt;[`EditModeLayoutInfo`](#editmodelayoutinfo)&gt; |  |
| `activeLayout` | `luaIndex` |  |

### EditModeSettingInfo

Structure · from [EditModeManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `setting` | `number` |  |
| `value` | `number` |  |

### EditModeSystemInfo

Structure · from [EditModeManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `system` | [`EditModeSystem`](types.md#enumeditmodesystem) |  |
| `systemIndex` | `luaIndex` | nilable |
| `anchorInfo` | [`EditModeAnchorInfo`](#editmodeanchorinfo) |  |
| `anchorInfo2` | [`EditModeAnchorInfo`](#editmodeanchorinfo) | nilable |
| `settings` | `table`&lt;[`EditModeSettingInfo`](#editmodesettinginfo)&gt; |  |
| `isInDefaultPosition` | `bool` |  |
