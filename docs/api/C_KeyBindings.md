# C_KeyBindings

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua)

**Functions:** [`ActivateBindingContext`](#c_keybindingsactivatebindingcontext) · [`DeactivateBindingContext`](#c_keybindingsdeactivatebindingcontext) · [`GetBindingByKey`](#c_keybindingsgetbindingbykey) · [`GetBindingContextForAction`](#c_keybindingsgetbindingcontextforaction) · [`GetBindingIndex`](#c_keybindingsgetbindingindex) · [`GetCustomBindingType`](#c_keybindingsgetcustombindingtype) · [`GetSearchTagsForAction`](#c_keybindingsgetsearchtagsforaction) · [`GetTurnStrafeStyle`](#c_keybindingsgetturnstrafestyle) · [`IsBindingContextActive`](#c_keybindingsisbindingcontextactive) · [`SetTurnStrafeStyle`](#c_keybindingssetturnstrafestyle) · [`UpdateTurnStrafeBindingsForCharacter`](#c_keybindingsupdateturnstrafebindingsforcharacter)

**Events:** [`BINDINGS_LOADED`](events-1.md#bindings_loaded) · [`MODIFIER_STATE_CHANGED`](events-2.md#modifier_state_changed) · [`NOTIFY_TURN_STRAFE_CHANGE`](events-2.md#notify_turn_strafe_change) · [`UPDATE_BINDINGS`](events-2.md#update_bindings)

**Types:** [`Enum.BindingContext`](#enumbindingcontext) · [`Enum.BindingSet`](#enumbindingset) · [`Enum.CustomBindingType`](#enumcustombindingtype) · [`Enum.TurnStrafeStyle`](#enumturnstrafestyle) · [`InputCommandCallback`](#inputcommandcallback)

## Functions

### C_KeyBindings.ActivateBindingContext

```lua
C_KeyBindings.ActivateBindingContext(newContext)
```

| Argument | Type | Notes |
|---|---|---|
| `newContext` | [`BindingContext`](#enumbindingcontext) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.DeactivateBindingContext

```lua
C_KeyBindings.DeactivateBindingContext(context)
```

| Argument | Type | Notes |
|---|---|---|
| `context` | [`BindingContext`](#enumbindingcontext) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetBindingByKey

```lua
binding = C_KeyBindings.GetBindingByKey(action, context?)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `cstring` |  |
| `context` | [`BindingContext`](#enumbindingcontext) | optional |

| Returns | Type | Notes |
|---|---|---|
| `binding` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetBindingContextForAction

```lua
context? = C_KeyBindings.GetBindingContextForAction(action)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `context` | [`BindingContext`](#enumbindingcontext) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetBindingIndex

```lua
bindingIndex? = C_KeyBindings.GetBindingIndex(action)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `bindingIndex` | `luaIndex` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetCustomBindingType

```lua
customBindingType? = C_KeyBindings.GetCustomBindingType(bindingIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bindingIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `customBindingType` | [`CustomBindingType`](#enumcustombindingtype) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetSearchTagsForAction

```lua
searchTags? = C_KeyBindings.GetSearchTagsForAction(action)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `searchTags` | `table`&lt;`string`&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.GetTurnStrafeStyle

```lua
style = C_KeyBindings.GetTurnStrafeStyle()
```

| Returns | Type | Notes |
|---|---|---|
| `style` | [`TurnStrafeStyle`](#enumturnstrafestyle) |  |

### C_KeyBindings.IsBindingContextActive

```lua
isActive = C_KeyBindings.IsBindingContextActive(context)
```

| Argument | Type | Notes |
|---|---|---|
| `context` | [`BindingContext`](#enumbindingcontext) |  |

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.SetTurnStrafeStyle

```lua
C_KeyBindings.SetTurnStrafeStyle(style)
```

Can only set to Modern or Legacy.

| Argument | Type | Notes |
|---|---|---|
| `style` | [`TurnStrafeStyle`](#enumturnstrafestyle) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_KeyBindings.UpdateTurnStrafeBindingsForCharacter

```lua
C_KeyBindings.UpdateTurnStrafeBindingsForCharacter()
```

## Types

### Enum.BindingContext

Enumeration · from [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `HousingEditor` | `1` |  |
| `HousingEditorBasicDecorMode` | `2` |  |
| `HousingEditorExpertDecorMode` | `3` |  |
| `HousingEditorCustomizeMode` | `4` |  |
| `HousingEditorCleanupMode` | `5` |  |
| `HousingEditorLayoutMode` | `6` |  |
| `HousingEditorBasicAndExpertDecorMode` | `7` |  |
| `HousingEditorExteriorCustomizationMode` | `8` |  |
| `GamepadModeInGameCore` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.BindingSet

Enumeration · from [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `Account` | `1` |  |
| `Character` | `2` |  |
| `Current` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.CustomBindingType

Enumeration · from [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `VoicePushToTalk` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.TurnStrafeStyle

Enumeration · from [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Modern` | `0` |  |
| `Legacy` | `1` |  |
| `Custom` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### InputCommandCallback

CallbackType · from [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `keystate` | `cstring` |  |
