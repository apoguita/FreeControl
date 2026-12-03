# C_CVar

[API index](README.md)

Namespace · 12 functions on WoW Forever, 12 documented by Blizzard

Blizzard system [CVarScripts](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CVarDocumentation.lua)

**Functions:** [`AreCVarsLoaded`](#c_cvararecvarsloaded) · [`GetCVar`](#c_cvargetcvar) · [`GetCVarBitfield`](#c_cvargetcvarbitfield) · [`GetCVarBool`](#c_cvargetcvarbool) · [`GetCVarDefault`](#c_cvargetcvardefault) · [`GetCVarInfo`](#c_cvargetcvarinfo) · [`RegisterCVar`](#c_cvarregistercvar) · [`RemoveTempCVar`](#c_cvarremovetempcvar) · [`ResetTestCVars`](#c_cvarresettestcvars) · [`SetCVar`](#c_cvarsetcvar) · [`SetCVarBitfield`](#c_cvarsetcvarbitfield) · [`SetTempCVar`](#c_cvarsettempcvar)

**Types:** [`CVarInfo`](#cvarinfo)

## Functions

### C_CVar.AreCVarsLoaded

```lua
loaded = C_CVar.AreCVarsLoaded()
```

| Returns | Type | Notes |
|---|---|---|
| `loaded` | `bool` |  |

### C_CVar.GetCVar

```lua
value? = C_CVar.GetCVar(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `string` | nilable |

Flags: `SecretArguments=NotAllowed`

### C_CVar.GetCVarBitfield

```lua
value? = C_CVar.GetCVarBitfield(name, index)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `bool` | nilable |

Flags: `SecretArguments=NotAllowed`

### C_CVar.GetCVarBool

```lua
value? = C_CVar.GetCVarBool(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `bool` | nilable |

Flags: `SecretArguments=NotAllowed`

### C_CVar.GetCVarDefault

```lua
defaultValue? = C_CVar.GetCVarDefault(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `defaultValue` | `string` | nilable |

Flags: `RequiresValidAndPublicCVar` `SecretArguments=NotAllowed`

### C_CVar.GetCVarInfo

```lua
value, defaultValue, isStoredServerAccount, isStoredServerCharacter, isLockedFromUser, isSecure, isReadOnly = C_CVar.GetCVarInfo(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `cstring` |  |
| `defaultValue` | `cstring` |  |
| `isStoredServerAccount` | `bool` |  |
| `isStoredServerCharacter` | `bool` |  |
| `isLockedFromUser` | `bool` |  |
| `isSecure` | `bool` |  |
| `isReadOnly` | `bool` |  |

Flags: `SecretArguments=NotAllowed` · Forever (wowless): `mayreturnnothing`

### C_CVar.RegisterCVar

```lua
C_CVar.RegisterCVar(name, value?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `cstring` | optional |

Flags: `SecretArguments=NotAllowed`

### C_CVar.RemoveTempCVar

```lua
C_CVar.RemoveTempCVar(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `RequiresValidAndPublicCVar` `RequiresNonReadOnlyCVar` `RequiresNonSecureCVar` `SecretArguments=NotAllowed`

### C_CVar.ResetTestCVars

```lua
C_CVar.ResetTestCVars()
```

### C_CVar.SetCVar

```lua
success = C_CVar.SetCVar(name, value?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `cstring` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresValidAndPublicCVar` `RequiresNonReadOnlyCVar` `RequiresNonSecureCVar` `SecretArguments=NotAllowed` · Forever (wowless): `mayreturnnothing`

### C_CVar.SetCVarBitfield

```lua
success = C_CVar.SetCVarBitfield(name, index, value)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `index` | `luaIndex` |  |
| `value` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresValidAndPublicCVar` `RequiresNonReadOnlyCVar` `RequiresNonSecureCVar` `RequiresIndexInRange` `SecretArguments=NotAllowed`

### C_CVar.SetTempCVar

```lua
C_CVar.SetTempCVar(name, value?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `cstring` | optional |

Flags: `RequiresValidAndPublicCVar` `RequiresNonReadOnlyCVar` `RequiresNonSecureCVar` `SecretArguments=NotAllowed`

## Types

### CVarInfo

Structure · from [CVarScripts](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CVarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `value` | `cstring` |  |
| `defaultValue` | `cstring` |  |
| `isStoredServerAccount` | `bool` |  |
| `isStoredServerCharacter` | `bool` |  |
| `isLockedFromUser` | `bool` |  |
| `isSecure` | `bool` |  |
| `isReadOnly` | `bool` |  |
