# string

[API index](README.md)

Lua standard library (as exposed by the client) · 23 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [LuaStringExtensions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaStringExtensionsDocumentation.lua)

**Functions:** [`byte`](#stringbyte) · [`char`](#stringchar) · [`concat`](#stringconcat) · [`contains`](#stringcontains) · [`endswith`](#stringendswith) · [`find`](#stringfind) · [`format`](#stringformat) · [`gfind`](#stringgfind) · [`gmatch`](#stringgmatch) · [`gsub`](#stringgsub) · [`join`](#stringjoin) · [`len`](#stringlen) · [`lower`](#stringlower) · [`ltrim`](#stringltrim) · [`match`](#stringmatch) · [`rep`](#stringrep) · [`reverse`](#stringreverse) · [`rtrim`](#stringrtrim) · [`split`](#stringsplit) · [`startswith`](#stringstartswith) · [`sub`](#stringsub) · [`trim`](#stringtrim) · [`upper`](#stringupper)

## Functions

### string.byte

```lua
string.byte(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.char

```lua
string.char(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.concat

```lua
string.concat(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.contains

```lua
contains = string.contains(str, substring)
```

Returns true if a string contains the specified literal substring.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to search. |
| `substring` | `stringView` | The literal substring for which to search. |

| Returns | Type | Notes |
|---|---|---|
| `contains` | `bool` | True if the string contains the specified substring; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.endswith

```lua
endsWith = string.endswith(str, suffix)
```

Returns true if a string ends with the specified suffix.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to inspect. |
| `suffix` | `stringView` | The suffix for which to search. |

| Returns | Type | Notes |
|---|---|---|
| `endsWith` | `bool` | True if the string ends with the specified suffix; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.find

```lua
string.find(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.format

```lua
string.format(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.gfind

```lua
string.gfind(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.gmatch

```lua
string.gmatch(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.gsub

```lua
string.gsub(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.join

```lua
string.join(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.len

```lua
string.len(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.lower

```lua
string.lower(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.ltrim

```lua
trimmed = string.ltrim(str, characters)
```

Returns a string with all bytes in the specified character set removed from the start.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to trim. |
| `characters` | `stringView` | default `" \\r\\n\\t"`; The set of bytes to remove. |

| Returns | Type | Notes |
|---|---|---|
| `trimmed` | `stringView` | The left-trimmed string. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.match

```lua
string.match(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.rep

```lua
string.rep(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.reverse

```lua
string.reverse(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.rtrim

```lua
trimmed = string.rtrim(str, characters)
```

Returns a string with all bytes in the specified character set removed from the end.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to trim. |
| `characters` | `stringView` | default `" \\r\\n\\t"`; The set of bytes to remove. |

| Returns | Type | Notes |
|---|---|---|
| `trimmed` | `stringView` | The right-trimmed string. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.split

```lua
string.split(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.startswith

```lua
startsWith = string.startswith(str, prefix)
```

Returns true if a string starts with the specified prefix.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to inspect. |
| `prefix` | `stringView` | The prefix for which to search. |

| Returns | Type | Notes |
|---|---|---|
| `startsWith` | `bool` | True if the string starts with the specified prefix; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.sub

```lua
string.sub(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### string.trim

```lua
trimmed = string.trim(str, characters)
```

Returns a string with all bytes in the specified character set removed from both ends.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` | The string to trim. |
| `characters` | `stringView` | default `" \\r\\n\\t"`; The set of bytes to remove. |

| Returns | Type | Notes |
|---|---|---|
| `trimmed` | `stringView` | The trimmed string. |

Flags: `SecretArguments=AllowedWhenUntainted`

### string.upper

```lua
string.upper(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**
