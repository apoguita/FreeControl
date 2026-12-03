# C_HouseEditor

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [HouseEditorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseEditorUIDocumentation.lua)

**Functions:** [`ActivateHouseEditorMode`](#c_houseeditoractivatehouseeditormode) · [`EnterHouseEditor`](#c_houseeditorenterhouseeditor) · [`GetActiveHouseEditorMode`](#c_houseeditorgetactivehouseeditormode) · [`GetHouseEditorAvailability`](#c_houseeditorgethouseeditoravailability) · [`GetHouseEditorModeAvailability`](#c_houseeditorgethouseeditormodeavailability) · [`GetHouseEditorPlayerType`](#c_houseeditorgethouseeditorplayertype) · [`IsHouseEditorActive`](#c_houseeditorishouseeditoractive) · [`IsHouseEditorModeActive`](#c_houseeditorishouseeditormodeactive) · [`IsHouseEditorStatusAvailable`](#c_houseeditorishouseeditorstatusavailable) · [`LeaveHouseEditor`](#c_houseeditorleavehouseeditor)

**Events:** [`HOUSE_EDITOR_AVAILABILITY_CHANGED`](events-1.md#house_editor_availability_changed) · [`HOUSE_EDITOR_MODE_CHANGED`](events-1.md#house_editor_mode_changed) · [`HOUSE_EDITOR_MODE_CHANGE_FAILURE`](events-1.md#house_editor_mode_change_failure)

**Types:** [`Enum.HouseEditorPlayerType`](#enumhouseeditorplayertype)

## Functions

### C_HouseEditor.ActivateHouseEditorMode

```lua
result = C_HouseEditor.ActivateHouseEditorMode(editMode)
```

Attempts switch the House Editor to a specific House Editor mode

| Argument | Type | Notes |
|---|---|---|
| `editMode` | [`HouseEditorMode`](types.md#enumhouseeditormode) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) | The initial result of the attempt to activate the mode; If Success, mode is either already active, or we've succesfully started making required requests to server; Listen for MODE_CHANGED or MODE_CHANGE_FAILURE events for ultimate end result after server calls |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseEditor.EnterHouseEditor

```lua
result = C_HouseEditor.EnterHouseEditor()
```

Attempts to open the House Editor to the default House Editor mode

| Returns | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) | The initial result of the attempt to open the Editor; If Success, Editor is either already active, or we've succesfully started making required requests to server; Listen for MODE_CHANGED or MODE_CHANGE_FAILURE events for ultimate end result after server calls |

### C_HouseEditor.GetActiveHouseEditorMode

```lua
editMode = C_HouseEditor.GetActiveHouseEditorMode()
```

| Returns | Type | Notes |
|---|---|---|
| `editMode` | [`HouseEditorMode`](types.md#enumhouseeditormode) |  |

### C_HouseEditor.GetHouseEditorAvailability

```lua
result = C_HouseEditor.GetHouseEditorAvailability()
```

Returns the availability state of the House Editor overall

| Returns | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

### C_HouseEditor.GetHouseEditorModeAvailability

```lua
result = C_HouseEditor.GetHouseEditorModeAvailability(editMode)
```

Returns the availability of a specific House Editor mode

| Argument | Type | Notes |
|---|---|---|
| `editMode` | [`HouseEditorMode`](types.md#enumhouseeditormode) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseEditor.GetHouseEditorPlayerType

```lua
playerType = C_HouseEditor.GetHouseEditorPlayerType()
```

| Returns | Type | Notes |
|---|---|---|
| `playerType` | [`HouseEditorPlayerType`](#enumhouseeditorplayertype) |  |

### C_HouseEditor.IsHouseEditorActive

```lua
isEditorActive = C_HouseEditor.IsHouseEditorActive()
```

Returns whether the House Editor is active, in any mode

| Returns | Type | Notes |
|---|---|---|
| `isEditorActive` | `bool` |  |

### C_HouseEditor.IsHouseEditorModeActive

```lua
isModeActive = C_HouseEditor.IsHouseEditorModeActive(editMode)
```

Returns whether the specific House Editor mode is active

| Argument | Type | Notes |
|---|---|---|
| `editMode` | [`HouseEditorMode`](types.md#enumhouseeditormode) |  |

| Returns | Type | Notes |
|---|---|---|
| `isModeActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseEditor.IsHouseEditorStatusAvailable

```lua
editorStatusAvailable = C_HouseEditor.IsHouseEditorStatusAvailable()
```

Returns true if the HouseEditor currently able process mode availability and switching; May be false if not in a house or plot, or while waiting to get house settings back from the server

| Returns | Type | Notes |
|---|---|---|
| `editorStatusAvailable` | `bool` |  |

### C_HouseEditor.LeaveHouseEditor

```lua
C_HouseEditor.LeaveHouseEditor()
```

## Types

### Enum.HouseEditorPlayerType

Enumeration · from [HouseEditorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseEditorUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` | Not in a house or plot, or at one without even sufficient visiting permissions |
| `Owner` | `1` | Owner of the current house or plot |
| `Visitor` | `2` | A visitor of the current house or plot |

NumValues 3, MinValue 0, MaxValue 2
