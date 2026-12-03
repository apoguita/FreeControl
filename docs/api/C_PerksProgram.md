# C_PerksProgram

[API index](README.md)

Namespace · 24 functions on WoW Forever, 24 documented by Blizzard

Blizzard system [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua)

**Functions:** [`ClearFrozenPerksVendorItem`](#c_perksprogramclearfrozenperksvendoritem) · [`CloseInteraction`](#c_perksprogramcloseinteraction) · [`GetAvailableCategoryIDs`](#c_perksprogramgetavailablecategoryids) · [`GetAvailableVendorItemIDs`](#c_perksprogramgetavailablevendoritemids) · [`GetCategoryInfo`](#c_perksprogramgetcategoryinfo) · [`GetCurrencyAmount`](#c_perksprogramgetcurrencyamount) · [`GetDraggedPerksVendorItem`](#c_perksprogramgetdraggedperksvendoritem) · [`GetFrozenPerksVendorItemInfo`](#c_perksprogramgetfrozenperksvendoriteminfo) · [`GetPendingChestRewards`](#c_perksprogramgetpendingchestrewards) · [`GetPerksProgramItemDisplayInfo`](#c_perksprogramgetperksprogramitemdisplayinfo) · [`GetTimeRemaining`](#c_perksprogramgettimeremaining) · [`GetVendorItemInfo`](#c_perksprogramgetvendoriteminfo) · [`GetVendorItemInfoRefundTimeLeft`](#c_perksprogramgetvendoriteminforefundtimeleft) · [`IsAttackAnimToggleEnabled`](#c_perksprogramisattackanimtoggleenabled) · [`IsFrozenPerksVendorItem`](#c_perksprogramisfrozenperksvendoritem) · [`IsMountSpecialAnimToggleEnabled`](#c_perksprogramismountspecialanimtoggleenabled) · [`ItemSelectedTelemetry`](#c_perksprogramitemselectedtelemetry) · [`PickupPerksVendorItem`](#c_perksprogrampickupperksvendoritem) · [`RequestCartCheckout`](#c_perksprogramrequestcartcheckout) · [`RequestPendingChestRewards`](#c_perksprogramrequestpendingchestrewards) · [`RequestPurchase`](#c_perksprogramrequestpurchase) · [`RequestRefund`](#c_perksprogramrequestrefund) · [`ResetHeldItemDragAndDrop`](#c_perksprogramresethelditemdraganddrop) · [`SetFrozenPerksVendorItem`](#c_perksprogramsetfrozenperksvendoritem)

**Events:** [`CHEST_REWARDS_UPDATED_FROM_SERVER`](events-1.md#chest_rewards_updated_from_server) · [`PERKS_PROGRAM_ADD_PENDING_SHOP_ITEM`](events-2.md#perks_program_add_pending_shop_item) · [`PERKS_PROGRAM_CLOSE`](events-2.md#perks_program_close) · [`PERKS_PROGRAM_CURRENCY_AWARDED`](events-2.md#perks_program_currency_awarded) · [`PERKS_PROGRAM_CURRENCY_REFRESH`](events-2.md#perks_program_currency_refresh) · [`PERKS_PROGRAM_DATA_REFRESH`](events-2.md#perks_program_data_refresh) · [`PERKS_PROGRAM_DATA_SPECIFIC_ITEM_REFRESH`](events-2.md#perks_program_data_specific_item_refresh) · [`PERKS_PROGRAM_DISABLED`](events-2.md#perks_program_disabled) · [`PERKS_PROGRAM_OPEN`](events-2.md#perks_program_open) · [`PERKS_PROGRAM_PURCHASE_CART_SUCCESS`](events-2.md#perks_program_purchase_cart_success) · [`PERKS_PROGRAM_PURCHASE_SUCCESS`](events-2.md#perks_program_purchase_success) · [`PERKS_PROGRAM_REFUND_SUCCESS`](events-2.md#perks_program_refund_success) · [`PERKS_PROGRAM_REMOVE_PENDING_SHOP_ITEM`](events-2.md#perks_program_remove_pending_shop_item) · [`PERKS_PROGRAM_RESULT_ERROR`](events-2.md#perks_program_result_error) · [`PERKS_PROGRAM_SET_FROZEN_ITEM`](events-2.md#perks_program_set_frozen_item)

**Types:** [`PerksProgramItemDisplayInfo`](#perksprogramitemdisplayinfo) · [`PerksProgramPendingChestRewards`](#perksprogrampendingchestrewards) · [`PerksVendorCategoryInfo`](#perksvendorcategoryinfo) · [`PerksVendorItemInfo`](#perksvendoriteminfo) · [`PerksVendorItemUIGroupInfo`](#perksvendoritemuigroupinfo) · [`PerksVendorSubItemInfo`](#perksvendorsubiteminfo)

## Functions

### C_PerksProgram.ClearFrozenPerksVendorItem

```lua
C_PerksProgram.ClearFrozenPerksVendorItem()
```

### C_PerksProgram.CloseInteraction

```lua
C_PerksProgram.CloseInteraction()
```

### C_PerksProgram.GetAvailableCategoryIDs

```lua
categoryIDs = C_PerksProgram.GetAvailableCategoryIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `categoryIDs` | `table`&lt;`number`&gt; |  |

### C_PerksProgram.GetAvailableVendorItemIDs

```lua
vendorItemIDs = C_PerksProgram.GetAvailableVendorItemIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `vendorItemIDs` | `table`&lt;`number`&gt; |  |

### C_PerksProgram.GetCategoryInfo

```lua
categoryInfo = C_PerksProgram.GetCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryInfo` | [`PerksVendorCategoryInfo`](#perksvendorcategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.GetCurrencyAmount

```lua
currencyAmount = C_PerksProgram.GetCurrencyAmount()
```

| Returns | Type | Notes |
|---|---|---|
| `currencyAmount` | `number` |  |

### C_PerksProgram.GetDraggedPerksVendorItem

```lua
perksVendorItemID = C_PerksProgram.GetDraggedPerksVendorItem()
```

| Returns | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

### C_PerksProgram.GetFrozenPerksVendorItemInfo

```lua
vendorItemInfo = C_PerksProgram.GetFrozenPerksVendorItemInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `vendorItemInfo` | [`PerksVendorItemInfo`](#perksvendoriteminfo) |  |

Flags: `MayReturnNothing`

### C_PerksProgram.GetPendingChestRewards

```lua
pendingRewards = C_PerksProgram.GetPendingChestRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `pendingRewards` | `table`&lt;[`PerksProgramPendingChestRewards`](#perksprogrampendingchestrewards)&gt; |  |

### C_PerksProgram.GetPerksProgramItemDisplayInfo

```lua
item = C_PerksProgram.GetPerksProgramItemDisplayInfo(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `item` | [`PerksProgramItemDisplayInfo`](#perksprogramitemdisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.GetTimeRemaining

```lua
timeRemaining = C_PerksProgram.GetTimeRemaining(vendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `timeRemaining` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.GetVendorItemInfo

```lua
vendorItemInfo = C_PerksProgram.GetVendorItemInfo(vendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `vendorItemInfo` | [`PerksVendorItemInfo`](#perksvendoriteminfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.GetVendorItemInfoRefundTimeLeft

```lua
refundTimeRemaining = C_PerksProgram.GetVendorItemInfoRefundTimeLeft(vendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `refundTimeRemaining` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.IsAttackAnimToggleEnabled

```lua
isAttackAnimToggleEnabled = C_PerksProgram.IsAttackAnimToggleEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isAttackAnimToggleEnabled` | `bool` |  |

### C_PerksProgram.IsFrozenPerksVendorItem

```lua
isFrozen = C_PerksProgram.IsFrozenPerksVendorItem(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFrozen` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.IsMountSpecialAnimToggleEnabled

```lua
isMountSpecialAnimToggleEnabled = C_PerksProgram.IsMountSpecialAnimToggleEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isMountSpecialAnimToggleEnabled` | `bool` |  |

### C_PerksProgram.ItemSelectedTelemetry

```lua
C_PerksProgram.ItemSelectedTelemetry(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.PickupPerksVendorItem

```lua
C_PerksProgram.PickupPerksVendorItem(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.RequestCartCheckout

```lua
C_PerksProgram.RequestCartCheckout(perksVendorItemIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.RequestPendingChestRewards

```lua
C_PerksProgram.RequestPendingChestRewards()
```

### C_PerksProgram.RequestPurchase

```lua
C_PerksProgram.RequestPurchase(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.RequestRefund

```lua
C_PerksProgram.RequestRefund(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.ResetHeldItemDragAndDrop

```lua
C_PerksProgram.ResetHeldItemDragAndDrop()
```

### C_PerksProgram.SetFrozenPerksVendorItem

```lua
C_PerksProgram.SetFrozenPerksVendorItem()
```

## Types

### PerksProgramItemDisplayInfo

Structure · from [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `overrideModelSceneID` | `number` | nilable |
| `creatureDisplayInfoID` | `number` | nilable |
| `mainHandItemModifiedAppearanceID` | `number` | nilable |
| `offHandItemModifiedAppearanceID` | `number` | nilable |

### PerksProgramPendingChestRewards

Structure · from [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `rewardTypeID` | `number` |  |
| `perksVendorItemID` | `number` | nilable |
| `rewardAmount` | `number` |  |
| `monthRewarded` | `string` | nilable |
| `activityMonthID` | `number` |  |
| `thresholdOrderIndex` | `number` |  |

### PerksVendorCategoryInfo

Structure · from [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `displayName` | `cstring` |  |
| `defaultUIModelSceneID` | `number` |  |

### PerksVendorItemInfo

Structure · from [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `perksVendorCategoryID` | `number` |  |
| `description` | `string` |  |
| `timeRemaining` | `time_t` |  |
| `purchased` | `bool` |  |
| `refundable` | `bool` |  |
| `subItemsLoaded` | `bool` |  |
| `isPurchasePending` | `bool` |  |
| `doesNotExpire` | `bool` |  |
| `price` | `number` |  |
| `originalPrice` | `number` | nilable |
| `showSaleBanner` | `bool` |  |
| `perksVendorItemID` | `number` |  |
| `itemID` | `number` |  |
| `iconTexture` | `string` |  |
| `mountID` | `number` |  |
| `mountTypeName` | `string` |  |
| `speciesID` | `number` |  |
| `transmogSetID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `subItems` | `table`&lt;[`PerksVendorSubItemInfo`](#perksvendorsubiteminfo)&gt; |  |
| `uiGroupInfo` | [`PerksVendorItemUIGroupInfo`](#perksvendoritemuigroupinfo) | nilable |
| `invType` | `string` |  |
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |

### PerksVendorItemUIGroupInfo

Structure · from [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |
| `priority` | `number` |  |

### PerksVendorSubItemInfo

Structure · from [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `itemID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `invType` | `string` |  |
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |
