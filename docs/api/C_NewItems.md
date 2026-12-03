# C_NewItems

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [NewItems](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NewItemsDocumentation.lua)

**Functions:** [`ClearAll`](#c_newitemsclearall) · [`IsNewItem`](#c_newitemsisnewitem) · [`RemoveNewItem`](#c_newitemsremovenewitem)

## Functions

### C_NewItems.ClearAll

```lua
C_NewItems.ClearAll()
```

### C_NewItems.IsNewItem

```lua
isNew = C_NewItems.IsNewItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isNew` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NewItems.RemoveNewItem

```lua
C_NewItems.RemoveNewItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
