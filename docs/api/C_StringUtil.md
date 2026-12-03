# C_StringUtil

[API index](README.md)

Namespace · 15 functions on WoW Forever, 15 documented by Blizzard

Blizzard system [StringUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StringUtilDocumentation.lua)

**Functions:** [`CreateAbbreviatedNumberFormatter`](#c_stringutilcreateabbreviatednumberformatter) · [`CreateNumericRuleFormatter`](#c_stringutilcreatenumericruleformatter) · [`CreateSecondsFormatter`](#c_stringutilcreatesecondsformatter) · [`EscapeDecimalNonPrintables`](#c_stringutilescapedecimalnonprintables) · [`EscapeLuaFormatString`](#c_stringutilescapeluaformatstring) · [`EscapeLuaPatterns`](#c_stringutilescapeluapatterns) · [`EscapeQuotedCodes`](#c_stringutilescapequotedcodes) · [`FloorToNearestString`](#c_stringutilfloortoneareststring) · [`GetDefaultAbbreviationBreakpoints`](#c_stringutilgetdefaultabbreviationbreakpoints) · [`RemoveContiguousSpaces`](#c_stringutilremovecontiguousspaces) · [`RoundToNearestString`](#c_stringutilroundtoneareststring) · [`StripHyperlinks`](#c_stringutilstriphyperlinks) · [`StripTextureMarkupForLooseFiles`](#c_stringutilstriptexturemarkupforloosefiles) · [`TruncateWhenZero`](#c_stringutiltruncatewhenzero) · [`WrapString`](#c_stringutilwrapstring)

**Types:** [`StripHyperlinkOptions`](#striphyperlinkoptions)

## Functions

### C_StringUtil.CreateAbbreviatedNumberFormatter

```lua
formatter = C_StringUtil.CreateAbbreviatedNumberFormatter()
```

Creates a numeric formatter that converts numbers to abbreviated strings, eg. 123456 -&gt; '123k'.

| Returns | Type | Notes |
|---|---|---|
| `formatter` | `AbbreviatedNumberFormatter` |  |

### C_StringUtil.CreateNumericRuleFormatter

```lua
formatter = C_StringUtil.CreateNumericRuleFormatter()
```

Creates a numeric formatter that converts numbers to strings with flexible rulesets.

| Returns | Type | Notes |
|---|---|---|
| `formatter` | `NumericRuleFormatter` |  |

### C_StringUtil.CreateSecondsFormatter

```lua
formatter = C_StringUtil.CreateSecondsFormatter()
```

Creates a numeric formatter that converts numbers measuring durations in seconds to strings, eg. 93 -&gt; '1m 33s'.

| Returns | Type | Notes |
|---|---|---|
| `formatter` | `SecondsFormatter` |  |

### C_StringUtil.EscapeDecimalNonPrintables

```lua
escapedText = C_StringUtil.EscapeDecimalNonPrintables(text)
```

Returns a string with ASCII control characters (except , , and 	) and invalid UTF-8 bytes replaced by decimal escape sequences (e.g. \127).

| Argument | Type | Notes |
|---|---|---|
| `text` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `escapedText` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.EscapeLuaFormatString

```lua
escapedText = C_StringUtil.EscapeLuaFormatString(text)
```

Returns a string with Lua format string tokens ('%') escaped.

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `escapedText` | `stringView` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.EscapeLuaPatterns

```lua
escapedText = C_StringUtil.EscapeLuaPatterns(text)
```

Returns a string with all Lua pattern characters escaped.

| Argument | Type | Notes |
|---|---|---|
| `text` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `escapedText` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.EscapeQuotedCodes

```lua
escaped = C_StringUtil.EscapeQuotedCodes(text)
```

Returns a string with all quoted code sequences ('\|' characters) escaped.

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `escaped` | `stringView` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.FloorToNearestString

```lua
text = C_StringUtil.FloorToNearestString(number)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.GetDefaultAbbreviationBreakpoints

```lua
breakpoints = C_StringUtil.GetDefaultAbbreviationBreakpoints(locale?)
```

| Argument | Type | Notes |
|---|---|---|
| `locale` | [`WowLocale`](C_LFGList.md#wowlocale) | optional |

| Returns | Type | Notes |
|---|---|---|
| `breakpoints` | `table`&lt;[`NumberAbbreviationBreakpoint`](types-2.md#numberabbreviationbreakpoint)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StringUtil.RemoveContiguousSpaces

```lua
trimmedText = C_StringUtil.RemoveContiguousSpaces(text, maxAllowedSpaces)
```

Returns a string with all contiguous occurrences of ASCII space characters truncated.

| Argument | Type | Notes |
|---|---|---|
| `text` | `stringView` |  |
| `maxAllowedSpaces` | `number` | `NeverSecret`; Maximum number of permitted contiguous space characters; excessive spaces will be truncated to this count. |

| Returns | Type | Notes |
|---|---|---|
| `trimmedText` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.RoundToNearestString

```lua
text = C_StringUtil.RoundToNearestString(number)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.StripHyperlinks

```lua
stripped = C_StringUtil.StripHyperlinks(text, maintainColor, maintainBrackets, stripNewlines, maintainAtlases, maintainTextures)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `maintainColor` | `bool` | default `false`; If true, preserve all '\|c' and '\|r' quoted code sequences. |
| `maintainBrackets` | `bool` | default `false`; If true, preserve all '[' and ']' characters. |
| `stripNewlines` | `bool` | default `false`; If true, remove all '\|n' quoted code sequences. |
| `maintainAtlases` | `bool` | default `false`; If true, preserve all balanced '\|A' and '\|a' quoted code sequences. |
| `maintainTextures` | `bool` | default `false`; If true, preserve all balanced '\|T' and '\|t' quoted code sequences. |

| Returns | Type | Notes |
|---|---|---|
| `stripped` | `stringView` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.StripTextureMarkupForLooseFiles

```lua
stripped = C_StringUtil.StripTextureMarkupForLooseFiles(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `stripped` | `stringView` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.TruncateWhenZero

```lua
text = C_StringUtil.TruncateWhenZero(number)
```

Formats the given number to a string as an integer (rounding down). If the integer is zero, returns an empty string.

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.WrapString

```lua
text = C_StringUtil.WrapString(infix, prefix?, suffix?)
```

Returns a string with 'prefix' and 'suffix' joined to 'infix' iif 'infix' is not an empty string. Else, an empty string is returned.

| Argument | Type | Notes |
|---|---|---|
| `infix` | `stringView` |  |
| `prefix` | `stringView` | optional |
| `suffix` | `stringView` | optional |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

## Types

### StripHyperlinkOptions

Structure · from [StringUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StringUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `maintainColor` | `bool` | default `false`; If true, preserve all '\|c' and '\|r' quoted code sequences. |
| `maintainBrackets` | `bool` | default `false`; If true, preserve all '[' and ']' characters. |
| `stripNewlines` | `bool` | default `false`; If true, remove all '\|n' quoted code sequences. |
| `maintainAtlases` | `bool` | default `false`; If true, preserve all balanced '\|A' and '\|a' quoted code sequences. |
| `maintainTextures` | `bool` | default `false`; If true, preserve all balanced '\|T' and '\|t' quoted code sequences. |
