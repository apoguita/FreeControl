# C_Macro

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [UIMacros](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIMacrosDocumentation.lua)

**Functions:** [`GetMacroName`](#c_macrogetmacroname) · [`GetSelectedMacroIcon`](#c_macrogetselectedmacroicon) · [`RunMacroText`](#c_macrorunmacrotext) · [`SetMacroExecuteLineCallback`](#c_macrosetmacroexecutelinecallback)

**Events:** [`UPDATE_MACROS`](events-2.md#update_macros)

**Types:** [`MacroExecuteLineCallback`](#macroexecutelinecallback)

## Functions

### C_Macro.GetMacroName

```lua
name? = C_Macro.GetMacroName(macroId)
```

| Argument | Type | Notes |
|---|---|---|
| `macroId` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Macro.GetSelectedMacroIcon

```lua
textureNum = C_Macro.GetSelectedMacroIcon(macroId)
```

| Argument | Type | Notes |
|---|---|---|
| `macroId` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `textureNum` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Macro.RunMacroText

```lua
C_Macro.RunMacroText(text, button)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `button` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Macro.SetMacroExecuteLineCallback

```lua
C_Macro.SetMacroExecuteLineCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`MacroExecuteLineCallback`](#macroexecutelinecallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## Types

### MacroExecuteLineCallback

CallbackType · from [UIMacros](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIMacrosDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `macroLine` | `cstring` |  |
