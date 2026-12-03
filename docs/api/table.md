# table

[API index](README.md)

Lua standard library (as exposed by the client) · 23 functions on WoW Forever, 12 documented by Blizzard

Blizzard system [LuaTableExtensions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaTableExtensionsDocumentation.lua)

**Functions:** [`concat`](#tableconcat) · [`contains`](#tablecontains) · [`count`](#tablecount) · [`create`](#tablecreate) · [`foreach`](#tableforeach) · [`foreachi`](#tableforeachi) · [`freeze`](#tablefreeze) · [`getcountinfo`](#tablegetcountinfo) · [`getn`](#tablegetn) · [`indexof`](#tableindexof) · [`insert`](#tableinsert) · [`isempty`](#tableisempty) · [`isfrozen`](#tableisfrozen) · [`keys`](#tablekeys) · [`maxn`](#tablemaxn) · [`remove`](#tableremove) · [`removemulti`](#tableremovemulti) · [`removeunordered`](#tableremoveunordered) · [`removevalue`](#tableremovevalue) · [`setn`](#tablesetn) · [`sort`](#tablesort) · [`values`](#tablevalues) · [`wipe`](#tablewipe)

## Functions

### table.concat

```lua
table.concat(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.contains

```lua
containsValue = table.contains(table, value?)
```

Returns true if any value in the table compares equal to the specified value.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to search. |
| `value` | `any` | optional; The value for which to search. |

| Returns | Type | Notes |
|---|---|---|
| `containsValue` | `bool` | True if any entry in the table has the specified value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.count

```lua
count = table.count(table)
```

Returns the number of entries in the table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table whose entries will be counted. |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` | The number of entries in the table. |

Flags: `SecretWhenLuaTableHasSecretKeys` `SecretArguments=AllowedWhenUntainted`

### table.create

```lua
table = table.create(arraySizeHint, nodeSizeHint)
```

Creates an empty table with storage preallocated for the specified number of array and non-array entries.

| Argument | Type | Notes |
|---|---|---|
| `arraySizeHint` | `number` | The number of array entries for which to preallocate storage. |
| `nodeSizeHint` | `number` | default `0`; The number of non-array entries for which to preallocate storage. |

| Returns | Type | Notes |
|---|---|---|
| `table` | `table` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.foreach

```lua
table.foreach(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.foreachi

```lua
table.foreachi(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.freeze

```lua
frozen = table.freeze(table)
```

Marks a supplied table as frozen, preventing any modifications to its contents, or replacement of its metatable. If the table has a pre-existing metatable with a '__newindex' table or function, assignments will pass through without raising errors. For tainted code, only tables created by the same addon making this function call are permitted to be frozen.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to freeze. |

| Returns | Type | Notes |
|---|---|---|
| `frozen` | `table` | The supplied table, passed through. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.getcountinfo

```lua
numEntries, numPositiveIntegerKeys, maxPositiveIntegerKey = table.getcountinfo(table)
```

Returns detailed information about the number and distribution of entries in the table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to inspect. |

| Returns | Type | Notes |
|---|---|---|
| `numEntries` | `number` | The total number of entries in the table. |
| `numPositiveIntegerKeys` | `number` | The number of entries with positive integral keys. |
| `maxPositiveIntegerKey` | `number` | The largest positive integral key in the table, or zero if no such keys were found. |

Flags: `SecretWhenLuaTableHasSecretKeys` `SecretArguments=AllowedWhenUntainted`

### table.getn

```lua
table.getn(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.indexof

```lua
index? = table.indexof(table, value?)
```

Returns the first integer index whose value compares equal to the specified value, searching consecutively from index 1 until the first nil value.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to search. |
| `value` | `any` | optional; The value for which to search. |

| Returns | Type | Notes |
|---|---|---|
| `index` | `number` | nilable; The first matching index, or nil if no match is found. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.insert

```lua
table.insert(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.isempty

```lua
empty = table.isempty(table)
```

Returns true if the table contains no entries.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` |  |

| Returns | Type | Notes |
|---|---|---|
| `empty` | `bool` | True if the table contains no entries; otherwise false. |

Flags: `SecretWhenLuaTableHasSecretKeys` `SecretArguments=AllowedWhenUntainted`

### table.isfrozen

```lua
frozen = table.isfrozen(table)
```

Returns true if a table has been marked as frozen.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table to inspect. |

| Returns | Type | Notes |
|---|---|---|
| `frozen` | `bool` | True if the table has been made read-only; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.keys

```lua
keys = table.keys(table)
```

Returns an array containing the keys of the specified table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table whose keys will be returned. |

| Returns | Type | Notes |
|---|---|---|
| `keys` | `any` | An array containing the table's keys. The order of the returned keys is unspecified. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.maxn

```lua
table.maxn(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.remove

```lua
table.remove(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.removemulti

```lua
table.removemulti(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.removeunordered

```lua
value? = table.removeunordered(table, index?)
```

Removes the value at the specified integer index by replacing it with the last value in the array and shortening the array by one element. The order of values in the array is not preserved.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table from which to remove a value. |
| `index` | `number` | optional; The integer index of the value to remove. If omitted, the last value is removed. |

| Returns | Type | Notes |
|---|---|---|
| `value` | `any` | nilable; The removed value, or nil if the index is outside the array bounds. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.removevalue

```lua
removedCount = table.removevalue(table, value?)
```

Removes all values equal to the specified value from the array portion of a table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table from which to remove values. |
| `value` | `any` | optional; The value to remove. |

| Returns | Type | Notes |
|---|---|---|
| `removedCount` | `number` | The number of values removed. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.setn

```lua
table.setn(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.sort

```lua
table.sort(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### table.values

```lua
values = table.values(table)
```

Returns an array containing the values of the specified table.

| Argument | Type | Notes |
|---|---|---|
| `table` | `table` | The table whose values will be returned. |

| Returns | Type | Notes |
|---|---|---|
| `values` | `any` | An array containing the table's values. The order of the returned values is unspecified. |

Flags: `SecretArguments=AllowedWhenUntainted`

### table.wipe

```lua
table.wipe(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**
