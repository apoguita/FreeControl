# C_AddOns

[API index](README.md)

Namespace · 29 functions on WoW Forever, 29 documented by Blizzard

Blizzard system [AddOns](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnsDocumentation.lua)

**Functions:** [`DisableAddOn`](#c_addonsdisableaddon) · [`DisableAllAddOns`](#c_addonsdisablealladdons) · [`DoesAddOnExist`](#c_addonsdoesaddonexist) · [`DoesAddOnHaveLoadError`](#c_addonsdoesaddonhaveloaderror) · [`EnableAddOn`](#c_addonsenableaddon) · [`EnableAllAddOns`](#c_addonsenablealladdons) · [`GetAddOnDependencies`](#c_addonsgetaddondependencies) · [`GetAddOnEnableState`](#c_addonsgetaddonenablestate) · [`GetAddOnInfo`](#c_addonsgetaddoninfo) · [`GetAddOnInterfaceVersion`](#c_addonsgetaddoninterfaceversion) · [`GetAddOnLocalTable`](#c_addonsgetaddonlocaltable) · [`GetAddOnMetadata`](#c_addonsgetaddonmetadata) · [`GetAddOnName`](#c_addonsgetaddonname) · [`GetAddOnNotes`](#c_addonsgetaddonnotes) · [`GetAddOnOptionalDependencies`](#c_addonsgetaddonoptionaldependencies) · [`GetAddOnSecurity`](#c_addonsgetaddonsecurity) · [`GetAddOnTitle`](#c_addonsgetaddontitle) · [`GetNumAddOns`](#c_addonsgetnumaddons) · [`GetScriptsDisallowedForBeta`](#c_addonsgetscriptsdisallowedforbeta) · [`IsAddOnDefaultEnabled`](#c_addonsisaddondefaultenabled) · [`IsAddOnLoadable`](#c_addonsisaddonloadable) · [`IsAddOnLoaded`](#c_addonsisaddonloaded) · [`IsAddOnLoadOnDemand`](#c_addonsisaddonloadondemand) · [`IsAddonVersionCheckEnabled`](#c_addonsisaddonversioncheckenabled) · [`LoadAddOn`](#c_addonsloadaddon) · [`ResetAddOns`](#c_addonsresetaddons) · [`ResetDisabledAddOns`](#c_addonsresetdisabledaddons) · [`SaveAddOns`](#c_addonssaveaddons) · [`SetAddonVersionCheck`](#c_addonssetaddonversioncheck)

**Events:** [`ADDONS_UNLOADING`](events-1.md#addons_unloading) · [`ADDON_LOADED`](events-1.md#addon_loaded) · [`SAVED_VARIABLES_TOO_LARGE`](events-2.md#saved_variables_too_large)

**Types:** [`AddOnInfo`](#addoninfo) · [`AddOnLoadableInfo`](#addonloadableinfo)

## Functions

### C_AddOns.DisableAddOn

```lua
C_AddOns.DisableAddOn(name, character)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `character` | `cstring` | default `"0"` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.DisableAllAddOns

```lua
C_AddOns.DisableAllAddOns(character?)
```

| Argument | Type | Notes |
|---|---|---|
| `character` | `cstring` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.DoesAddOnExist

```lua
exists = C_AddOns.DoesAddOnExist(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.DoesAddOnHaveLoadError

```lua
hadError = C_AddOns.DoesAddOnHaveLoadError(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `hadError` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.EnableAddOn

```lua
C_AddOns.EnableAddOn(name, character)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `character` | `cstring` | default `"0"` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.EnableAllAddOns

```lua
C_AddOns.EnableAllAddOns(character?)
```

| Argument | Type | Notes |
|---|---|---|
| `character` | `cstring` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnDependencies

```lua
deps, ... = C_AddOns.GetAddOnDependencies(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `deps` | `cstring` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1`

### C_AddOns.GetAddOnEnableState

```lua
state = C_AddOns.GetAddOnEnableState(name, character)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `character` | `cstring` | default `"0"` |

| Returns | Type | Notes |
|---|---|---|
| `state` | [`AddOnEnableState`](types.md#enumaddonenablestate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnInfo

```lua
name, title, notes, loadable, reason, security = C_AddOns.GetAddOnInfo(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `title` | `cstring` |  |
| `notes` | `cstring` |  |
| `loadable` | `bool` |  |
| `reason` | `cstring` |  |
| `security` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnInterfaceVersion

```lua
interfaceVersion = C_AddOns.GetAddOnInterfaceVersion(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `interfaceVersion` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnLocalTable

```lua
table = C_AddOns.GetAddOnLocalTable(name)
```

Returns the addon table (passed as the second argument of ... to files) for any addon that opts in through setting AllowAddOnTableAccess: 1 in the toc file. Insecure code cannot query addon tables from Blizzard addons.

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `table` | `LuaValueVariant` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnMetadata

```lua
value = C_AddOns.GetAddOnMetadata(name, variable)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `variable` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnName

```lua
name = C_AddOns.GetAddOnName(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnNotes

```lua
notes = C_AddOns.GetAddOnNotes(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `notes` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnOptionalDependencies

```lua
deps, ... = C_AddOns.GetAddOnOptionalDependencies(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `deps` | `cstring` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1`

### C_AddOns.GetAddOnSecurity

```lua
security = C_AddOns.GetAddOnSecurity(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `security` | [`AddOnSecurityStatus`](types.md#enumaddonsecuritystatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetAddOnTitle

```lua
title = C_AddOns.GetAddOnTitle(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `title` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.GetNumAddOns

```lua
numAddOns = C_AddOns.GetNumAddOns()
```

| Returns | Type | Notes |
|---|---|---|
| `numAddOns` | `number` |  |

### C_AddOns.GetScriptsDisallowedForBeta

```lua
disallowed = C_AddOns.GetScriptsDisallowedForBeta()
```

| Returns | Type | Notes |
|---|---|---|
| `disallowed` | `bool` |  |

### C_AddOns.IsAddOnDefaultEnabled

```lua
defaultEnabled = C_AddOns.IsAddOnDefaultEnabled(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `defaultEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.IsAddOnLoadable

```lua
loadable, reason = C_AddOns.IsAddOnLoadable(name, character, demandLoaded)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |
| `character` | `cstring` | default `"0"` |
| `demandLoaded` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `loadable` | `bool` |  |
| `reason` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.IsAddOnLoaded

```lua
loadedOrLoading, loaded = C_AddOns.IsAddOnLoaded(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `loadedOrLoading` | `bool` |  |
| `loaded` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.IsAddOnLoadOnDemand

```lua
loadOnDemand = C_AddOns.IsAddOnLoadOnDemand(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `loadOnDemand` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.IsAddonVersionCheckEnabled

```lua
isEnabled = C_AddOns.IsAddonVersionCheckEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_AddOns.LoadAddOn

```lua
loaded?, value? = C_AddOns.LoadAddOn(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `loaded` | `bool` | nilable |
| `value` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOns.ResetAddOns

```lua
C_AddOns.ResetAddOns()
```

### C_AddOns.ResetDisabledAddOns

```lua
C_AddOns.ResetDisabledAddOns()
```

### C_AddOns.SaveAddOns

```lua
C_AddOns.SaveAddOns()
```

### C_AddOns.SetAddonVersionCheck

```lua
C_AddOns.SetAddonVersionCheck(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AddOnInfo

Structure · from [AddOns](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `title` | `cstring` |  |
| `notes` | `cstring` |  |
| `loadable` | `bool` |  |
| `reason` | `cstring` |  |
| `security` | `cstring` |  |

### AddOnLoadableInfo

Structure · from [AddOns](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `loadable` | `bool` |  |
| `reason` | `cstring` |  |
