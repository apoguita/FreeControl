# C_HousingInspectMode

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [HousingInspectModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingInspectModeUIDocumentation.lua)

**Functions:** [`EnterInspectMode`](#c_housinginspectmodeenterinspectmode) · [`ExitInspectMode`](#c_housinginspectmodeexitinspectmode) · [`GetHoveredDecorGUID`](#c_housinginspectmodegethovereddecorguid) · [`IsHoveringDecor`](#c_housinginspectmodeishoveringdecor) · [`IsInInspectMode`](#c_housinginspectmodeisininspectmode)

**Events:** [`HOUSING_INSPECT_MODE_DECOR_HOVERED_CHANGED`](events-1.md#housing_inspect_mode_decor_hovered_changed) · [`HOUSING_INSPECT_MODE_STATE_UPDATED`](events-1.md#housing_inspect_mode_state_updated)

## Functions

### C_HousingInspectMode.EnterInspectMode

```lua
C_HousingInspectMode.EnterInspectMode()
```

Enters inspect mode, enabling decor inspection

### C_HousingInspectMode.ExitInspectMode

```lua
C_HousingInspectMode.ExitInspectMode()
```

Exits inspect mode, disabling decor inspection

### C_HousingInspectMode.GetHoveredDecorGUID

```lua
decorGUID = C_HousingInspectMode.GetHoveredDecorGUID()
```

Returns the GUID of the decor instance currently being hovered, if there is one

| Returns | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

### C_HousingInspectMode.IsHoveringDecor

```lua
isHoveringDecor = C_HousingInspectMode.IsHoveringDecor()
```

Returns true if a decor instance is currently being hovered in inspect mode

| Returns | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingInspectMode.IsInInspectMode

```lua
isInInspectMode = C_HousingInspectMode.IsInInspectMode()
```

Returns true if the player is currently in inspect mode

| Returns | Type | Notes |
|---|---|---|
| `isInInspectMode` | `bool` |  |
