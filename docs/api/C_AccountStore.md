# C_AccountStore

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua)

**Functions:** [`BeginPurchase`](#c_accountstorebeginpurchase) · [`GetCategories`](#c_accountstoregetcategories) · [`GetCategoryInfo`](#c_accountstoregetcategoryinfo) · [`GetCategoryItems`](#c_accountstoregetcategoryitems) · [`GetCurrencyAvailable`](#c_accountstoregetcurrencyavailable) · [`GetCurrencyIDForStore`](#c_accountstoregetcurrencyidforstore) · [`GetCurrencyInfo`](#c_accountstoregetcurrencyinfo) · [`GetItemInfo`](#c_accountstoregetiteminfo) · [`GetStoreFrontState`](#c_accountstoregetstorefrontstate) · [`RefundItem`](#c_accountstorerefunditem) · [`RequestStoreFrontInfoUpdate`](#c_accountstorerequeststorefrontinfoupdate)

**Events:** [`ACCOUNT_STORE_CURRENCY_AVAILABLE_UPDATED`](events-1.md#account_store_currency_available_updated) · [`ACCOUNT_STORE_FRONT_UPDATED`](events-1.md#account_store_front_updated) · [`ACCOUNT_STORE_ITEM_INFO_UPDATED`](events-1.md#account_store_item_info_updated) · [`ACCOUNT_STORE_TRANSACTION_ERROR`](events-1.md#account_store_transaction_error) · [`STORE_FRONT_STATE_UPDATED`](events-2.md#store_front_state_updated)

**Types:** [`AccountStoreCategoryInfo`](#accountstorecategoryinfo) · [`AccountStoreCurrencyInfo`](#accountstorecurrencyinfo) · [`AccountStoreItemInfo`](#accountstoreiteminfo)

## Functions

### C_AccountStore.BeginPurchase

```lua
purchaseStarted = C_AccountStore.BeginPurchase(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `purchaseStarted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCategories

```lua
categories = C_AccountStore.GetCategories(storeFrontID)
```

| Argument | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `categories` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCategoryInfo

```lua
info = C_AccountStore.GetCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`AccountStoreCategoryInfo`](#accountstorecategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCategoryItems

```lua
itemIDs = C_AccountStore.GetCategoryItems(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCurrencyAvailable

```lua
amount = C_AccountStore.GetCurrencyAvailable(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCurrencyIDForStore

```lua
currencyID? = C_AccountStore.GetCurrencyIDForStore(storeFrontID)
```

| Argument | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currencyID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCurrencyInfo

```lua
info = C_AccountStore.GetCurrencyInfo(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`AccountStoreCurrencyInfo`](#accountstorecurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetItemInfo

```lua
info? = C_AccountStore.GetItemInfo(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`AccountStoreItemInfo`](#accountstoreiteminfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetStoreFrontState

```lua
state = C_AccountStore.GetStoreFrontState(storeFrontID)
```

| Argument | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `state` | `AccountStoreState` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.RefundItem

```lua
refundStarted = C_AccountStore.RefundItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `refundStarted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.RequestStoreFrontInfoUpdate

```lua
C_AccountStore.RequestStoreFrontInfoUpdate(storeFrontID)
```

| Argument | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AccountStoreCategoryInfo

Structure · from [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `type` | `AccountStoreCategoryType` |  |
| `icon` | `fileID` |  |

### AccountStoreCurrencyInfo

Structure · from [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `amount` | `number` |  |
| `maxQuantity` | `number` | nilable |
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

### AccountStoreItemInfo

Structure · from [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `status` | `AccountStoreItemStatus` |  |
| `mode` | `AccountStoreItemMode` |  |
| `currencyID` | `number` |  |
| `flags` | `AccountStoreItemFlag` |  |
| `customUIModelSceneID` | `number` | nilable |
| `name` | `cstring` |  |
| `description` | `cstring` | nilable |
| `price` | `number` |  |
| `nonrefundable` | `bool` |  |
| `creatureDisplayID` | `number` | nilable |
| `transmogSetID` | `number` | nilable |
| `displayIcon` | `fileID` | nilable |
| `refundSecondsRemaining` | `time_t` | nilable |
