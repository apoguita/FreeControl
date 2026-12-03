# C_StorePublic

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [StorePublic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StorePublicUIDocumentation.lua)

**Functions:** [`DoesGroupHavePurchaseableProducts`](#c_storepublicdoesgrouphavepurchaseableproducts) · [`EventStoreUISetShown`](#c_storepubliceventstoreuisetshown) · [`IsEnabled`](#c_storepublicisenabled)

## Functions

### C_StorePublic.DoesGroupHavePurchaseableProducts

```lua
hasPurchaseableProducts = C_StorePublic.DoesGroupHavePurchaseableProducts(groupID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasPurchaseableProducts` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StorePublic.EventStoreUISetShown

```lua
C_StorePublic.EventStoreUISetShown(newShown, contextKey?)
```

| Argument | Type | Notes |
|---|---|---|
| `newShown` | `bool` |  |
| `contextKey` | `string` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StorePublic.IsEnabled

```lua
enabled = C_StorePublic.IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
