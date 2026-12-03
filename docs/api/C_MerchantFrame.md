# C_MerchantFrame

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [MerchantFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MerchantFrameDocumentation.lua)

**Functions:** [`GetBuybackItemID`](#c_merchantframegetbuybackitemid) · [`GetItemInfo`](#c_merchantframegetiteminfo) · [`GetMerchantCurrencies`](#c_merchantframegetmerchantcurrencies) · [`GetNumJunkItems`](#c_merchantframegetnumjunkitems) · [`IsMerchantItemRefundable`](#c_merchantframeismerchantitemrefundable) · [`IsSellAllJunkEnabled`](#c_merchantframeissellalljunkenabled) · [`SellAllJunkItems`](#c_merchantframesellalljunkitems)

**Events:** [`MERCHANT_CLOSED`](events-2.md#merchant_closed) · [`MERCHANT_FILTER_ITEM_UPDATE`](events-2.md#merchant_filter_item_update) · [`MERCHANT_SHOW`](events-2.md#merchant_show) · [`MERCHANT_UPDATE`](events-2.md#merchant_update)

**Types:** [`MerchantItemInfo`](#merchantiteminfo)

## Functions

### C_MerchantFrame.GetBuybackItemID

```lua
buybackItemID = C_MerchantFrame.GetBuybackItemID(buybackSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `buybackSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `buybackItemID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MerchantFrame.GetItemInfo

```lua
info = C_MerchantFrame.GetItemInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`MerchantItemInfo`](#merchantiteminfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_MerchantFrame.GetMerchantCurrencies

```lua
currencies = C_MerchantFrame.GetMerchantCurrencies()
```

| Returns | Type | Notes |
|---|---|---|
| `currencies` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing`

### C_MerchantFrame.GetNumJunkItems

```lua
numJunkItems = C_MerchantFrame.GetNumJunkItems()
```

| Returns | Type | Notes |
|---|---|---|
| `numJunkItems` | `number` |  |

### C_MerchantFrame.IsMerchantItemRefundable

```lua
refundable = C_MerchantFrame.IsMerchantItemRefundable(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `refundable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MerchantFrame.IsSellAllJunkEnabled

```lua
enabled = C_MerchantFrame.IsSellAllJunkEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_MerchantFrame.SellAllJunkItems

```lua
C_MerchantFrame.SellAllJunkItems()
```

## Types

### MerchantItemInfo

Structure · from [MerchantFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MerchantFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `texture` | `fileID` |  |
| `price` | `number` | default `0` |
| `stackCount` | `number` | default `0` |
| `numAvailable` | `number` | default `0` |
| `isPurchasable` | `bool` | default `false` |
| `isUsable` | `bool` | default `false` |
| `hasExtendedCost` | `bool` | default `false` |
| `currencyID` | `number` | nilable |
| `spellID` | `number` | nilable |
| `isQuestStartItem` | `bool` | default `false` |
