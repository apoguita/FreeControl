# C_ConsoleScriptCollection

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [ConsoleScriptCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleScriptCollectionDocumentation.lua)

**Functions:** [`GetCollectionDataByID`](#c_consolescriptcollectiongetcollectiondatabyid) · [`GetCollectionDataByTag`](#c_consolescriptcollectiongetcollectiondatabytag) · [`GetElements`](#c_consolescriptcollectiongetelements) · [`GetScriptData`](#c_consolescriptcollectiongetscriptdata)

**Types:** [`ConsoleScriptCollectionData`](#consolescriptcollectiondata) · [`ConsoleScriptCollectionElementData`](#consolescriptcollectionelementdata) · [`ConsoleScriptData`](#consolescriptdata) · [`ConsoleScriptParameter`](#consolescriptparameter)

## Functions

### C_ConsoleScriptCollection.GetCollectionDataByID

```lua
data? = C_ConsoleScriptCollection.GetCollectionDataByID(collectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `collectionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`ConsoleScriptCollectionData`](#consolescriptcollectiondata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ConsoleScriptCollection.GetCollectionDataByTag

```lua
data? = C_ConsoleScriptCollection.GetCollectionDataByTag(collectionTag)
```

| Argument | Type | Notes |
|---|---|---|
| `collectionTag` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`ConsoleScriptCollectionData`](#consolescriptcollectiondata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ConsoleScriptCollection.GetElements

```lua
elementIDs = C_ConsoleScriptCollection.GetElements(collectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `collectionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `elementIDs` | `table`&lt;[`ConsoleScriptCollectionElementData`](#consolescriptcollectionelementdata)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ConsoleScriptCollection.GetScriptData

```lua
data = C_ConsoleScriptCollection.GetScriptData(consoleScriptID)
```

| Argument | Type | Notes |
|---|---|---|
| `consoleScriptID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`ConsoleScriptData`](#consolescriptdata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ConsoleScriptCollectionData

Structure · from [ConsoleScriptCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleScriptCollectionDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |

### ConsoleScriptCollectionElementData

Structure · from [ConsoleScriptCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleScriptCollectionDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `collectionID` | `number` | nilable |
| `consoleScriptID` | `number` | nilable |

### ConsoleScriptData

Structure · from [ConsoleScriptCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleScriptCollectionDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |
| `help` | `cstring` |  |
| `script` | `cstring` |  |
| `params` | `cstring` |  |
| `isLuaScript` | `bool` |  |

### ConsoleScriptParameter

Structure · from [ConsoleScriptCollection](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleScriptCollectionDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
