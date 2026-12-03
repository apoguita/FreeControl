# C_AutoComplete

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [AutoComplete](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AutoCompleteDocumentation.lua)

**Functions:** [`GetAutoCompletePresenceID`](#c_autocompletegetautocompletepresenceid) · [`GetAutoCompleteRealms`](#c_autocompletegetautocompleterealms) · [`GetAutoCompleteResults`](#c_autocompletegetautocompleteresults) · [`IsRecognizedName`](#c_autocompleteisrecognizedname)

**Types:** [`AutoCompleteResult`](#autocompleteresult)

## Functions

### C_AutoComplete.GetAutoCompletePresenceID

```lua
presenceID? = C_AutoComplete.GetAutoCompletePresenceID(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `presenceID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AutoComplete.GetAutoCompleteRealms

```lua
realms = C_AutoComplete.GetAutoCompleteRealms()
```

| Returns | Type | Notes |
|---|---|---|
| `realms` | `table`&lt;`string`&gt; |  |

### C_AutoComplete.GetAutoCompleteResults

```lua
results = C_AutoComplete.GetAutoCompleteResults(name, numResults, cursorPosition, allowFullMatch, includeFlags, excludeFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `numResults` | `number` |  |
| `cursorPosition` | `number` |  |
| `allowFullMatch` | `bool` |  |
| `includeFlags` | `number` |  |
| `excludeFlags` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `results` | `table`&lt;[`AutoCompleteResult`](#autocompleteresult)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AutoComplete.IsRecognizedName

```lua
isRecognizedName = C_AutoComplete.IsRecognizedName(name, includeFlags, excludeFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `includeFlags` | `number` |  |
| `excludeFlags` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRecognizedName` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AutoCompleteResult

Structure · from [AutoComplete](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AutoCompleteDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `priority` | [`AutoCompletePriority`](types.md#enumautocompletepriority) |  |
| `bnetID` | `number` |  |
