# C_XMLUtil

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [XMLUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/XMLUtilDocumentation.lua)

**Functions:** [`GetTemplateInfo`](#c_xmlutilgettemplateinfo) · [`GetTemplates`](#c_xmlutilgettemplates)

**Types:** [`XMLTemplateInfo`](#xmltemplateinfo) · [`XMLTemplateKeyValue`](#xmltemplatekeyvalue) · [`XMLTemplateListInfo`](#xmltemplatelistinfo)

## Functions

### C_XMLUtil.GetTemplateInfo

```lua
info = C_XMLUtil.GetTemplateInfo(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`XMLTemplateInfo`](#xmltemplateinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_XMLUtil.GetTemplates

```lua
templates = C_XMLUtil.GetTemplates()
```

| Returns | Type | Notes |
|---|---|---|
| `templates` | `table`&lt;[`XMLTemplateListInfo`](#xmltemplatelistinfo)&gt; |  |

## Types

### XMLTemplateInfo

Structure · from [XMLUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/XMLUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `width` | `number` |  |
| `height` | `number` |  |
| `keyValues` | `table`&lt;[`XMLTemplateKeyValue`](#xmltemplatekeyvalue)&gt; |  |
| `inherits` | `cstring` | nilable |
| `sourceLocation` | `string` |  |

### XMLTemplateKeyValue

Structure · from [XMLUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/XMLUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `key` | `cstring` |  |
| `keyType` | `cstring` |  |
| `type` | `cstring` |  |
| `value` | `cstring` |  |

### XMLTemplateListInfo

Structure · from [XMLUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/XMLUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `type` | `cstring` |  |
