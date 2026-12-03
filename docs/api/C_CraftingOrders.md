# C_CraftingOrders

[API index](README.md)

Namespace · 36 functions on WoW Forever, 36 documented by Blizzard

Blizzard system [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua)

**Functions:** [`AreOrderNotesDisabled`](#c_craftingordersareordernotesdisabled) · [`CalculateCraftingOrderPostingFee`](#c_craftingorderscalculatecraftingorderpostingfee) · [`CancelOrder`](#c_craftingorderscancelorder) · [`CanOrderSkillAbility`](#c_craftingorderscanorderskillability) · [`ClaimOrder`](#c_craftingordersclaimorder) · [`CloseCrafterCraftingOrders`](#c_craftingordersclosecraftercraftingorders) · [`CloseCustomerCraftingOrders`](#c_craftingordersclosecustomercraftingorders) · [`FulfillOrder`](#c_craftingordersfulfillorder) · [`GetClaimedOrder`](#c_craftingordersgetclaimedorder) · [`GetCrafterBuckets`](#c_craftingordersgetcrafterbuckets) · [`GetCrafterOrders`](#c_craftingordersgetcrafterorders) · [`GetCraftingOrderTime`](#c_craftingordersgetcraftingordertime) · [`GetCustomerCategories`](#c_craftingordersgetcustomercategories) · [`GetCustomerOptions`](#c_craftingordersgetcustomeroptions) · [`GetCustomerOrders`](#c_craftingordersgetcustomerorders) · [`GetDefaultOrdersSkillLine`](#c_craftingordersgetdefaultordersskillline) · [`GetMyOrders`](#c_craftingordersgetmyorders) · [`GetNumFavoriteCustomerOptions`](#c_craftingordersgetnumfavoritecustomeroptions) · [`GetOrderClaimInfo`](#c_craftingordersgetorderclaiminfo) · [`GetPersonalOrdersInfo`](#c_craftingordersgetpersonalordersinfo) · [`HasFavoriteCustomerOptions`](#c_craftingordershasfavoritecustomeroptions) · [`IsCustomerOptionFavorited`](#c_craftingordersiscustomeroptionfavorited) · [`ListMyOrders`](#c_craftingorderslistmyorders) · [`OpenCrafterCraftingOrders`](#c_craftingordersopencraftercraftingorders) · [`OpenCustomerCraftingOrders`](#c_craftingordersopencustomercraftingorders) · [`OrderCanBeRecrafted`](#c_craftingordersordercanberecrafted) · [`ParseCustomerOptions`](#c_craftingordersparsecustomeroptions) · [`PlaceNewOrder`](#c_craftingordersplaceneworder) · [`RejectOrder`](#c_craftingordersrejectorder) · [`ReleaseOrder`](#c_craftingordersreleaseorder) · [`RequestCrafterOrders`](#c_craftingordersrequestcrafterorders) · [`RequestCustomerOrders`](#c_craftingordersrequestcustomerorders) · [`SetCustomerOptionFavorited`](#c_craftingorderssetcustomeroptionfavorited) · [`ShouldShowCraftingOrderTab`](#c_craftingordersshouldshowcraftingordertab) · [`SkillLineHasOrders`](#c_craftingordersskilllinehasorders) · [`UpdateIgnoreList`](#c_craftingordersupdateignorelist)

**Events:** [`CRAFTINGORDERS_CAN_REQUEST`](events-1.md#craftingorders_can_request) · [`CRAFTINGORDERS_CLAIMED_ORDER_ADDED`](events-1.md#craftingorders_claimed_order_added) · [`CRAFTINGORDERS_CLAIMED_ORDER_REMOVED`](events-1.md#craftingorders_claimed_order_removed) · [`CRAFTINGORDERS_CLAIMED_ORDER_UPDATED`](events-1.md#craftingorders_claimed_order_updated) · [`CRAFTINGORDERS_CLAIM_ORDER_RESPONSE`](events-1.md#craftingorders_claim_order_response) · [`CRAFTINGORDERS_CRAFT_ORDER_RESPONSE`](events-1.md#craftingorders_craft_order_response) · [`CRAFTINGORDERS_CUSTOMER_FAVORITES_CHANGED`](events-1.md#craftingorders_customer_favorites_changed) · [`CRAFTINGORDERS_CUSTOMER_OPTIONS_PARSED`](events-1.md#craftingorders_customer_options_parsed) · [`CRAFTINGORDERS_DISPLAY_CRAFTER_FULFILLED_MSG`](events-1.md#craftingorders_display_crafter_fulfilled_msg) · [`CRAFTINGORDERS_FULFILL_ORDER_RESPONSE`](events-1.md#craftingorders_fulfill_order_response) · [`CRAFTINGORDERS_HIDE_CRAFTER`](events-1.md#craftingorders_hide_crafter) · [`CRAFTINGORDERS_HIDE_CUSTOMER`](events-1.md#craftingorders_hide_customer) · [`CRAFTINGORDERS_ORDER_CANCEL_RESPONSE`](events-1.md#craftingorders_order_cancel_response) · [`CRAFTINGORDERS_ORDER_PLACEMENT_RESPONSE`](events-1.md#craftingorders_order_placement_response) · [`CRAFTINGORDERS_REJECT_ORDER_RESPONSE`](events-1.md#craftingorders_reject_order_response) · [`CRAFTINGORDERS_RELEASE_ORDER_RESPONSE`](events-1.md#craftingorders_release_order_response) · [`CRAFTINGORDERS_SHOW_CRAFTER`](events-1.md#craftingorders_show_crafter) · [`CRAFTINGORDERS_SHOW_CUSTOMER`](events-1.md#craftingorders_show_customer) · [`CRAFTINGORDERS_UNEXPECTED_ERROR`](events-1.md#craftingorders_unexpected_error) · [`CRAFTINGORDERS_UPDATE_CUSTOMER_NAME`](events-1.md#craftingorders_update_customer_name) · [`CRAFTINGORDERS_UPDATE_ORDER_COUNT`](events-1.md#craftingorders_update_order_count) · [`CRAFTINGORDERS_UPDATE_PERSONAL_ORDER_COUNTS`](events-1.md#craftingorders_update_personal_order_counts) · [`CRAFTINGORDERS_UPDATE_REWARDS`](events-1.md#craftingorders_update_rewards) · [`CRAFTING_HOUSE_DISABLED`](events-1.md#crafting_house_disabled)

**Types:** [`CraftingOrderRequestInfo`](#craftingorderrequestinfo) · [`CraftingOrderRequestMyOrdersInfo`](#craftingorderrequestmyordersinfo)

## Functions

### C_CraftingOrders.AreOrderNotesDisabled

```lua
areNotesDisabled = C_CraftingOrders.AreOrderNotesDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `areNotesDisabled` | `bool` |  |

### C_CraftingOrders.CalculateCraftingOrderPostingFee

```lua
deposit = C_CraftingOrders.CalculateCraftingOrderPostingFee(skillLineAbilityID, orderType, orderDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |
| `orderType` | [`CraftingOrderType`](types.md#enumcraftingordertype) |  |
| `orderDuration` | [`CraftingOrderDuration`](types.md#enumcraftingorderduration) |  |

| Returns | Type | Notes |
|---|---|---|
| `deposit` | `WOWMONEY` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.CancelOrder

```lua
C_CraftingOrders.CancelOrder(orderID)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.CanOrderSkillAbility

```lua
canOrder = C_CraftingOrders.CanOrderSkillAbility(skillLineAbilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canOrder` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ClaimOrder

```lua
C_CraftingOrders.ClaimOrder(orderID, profession)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `profession` | [`Profession`](types.md#enumprofession) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.CloseCrafterCraftingOrders

```lua
C_CraftingOrders.CloseCrafterCraftingOrders()
```

### C_CraftingOrders.CloseCustomerCraftingOrders

```lua
C_CraftingOrders.CloseCustomerCraftingOrders()
```

### C_CraftingOrders.FulfillOrder

```lua
C_CraftingOrders.FulfillOrder(orderID, crafterNote, profession)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `crafterNote` | `string` |  |
| `profession` | [`Profession`](types.md#enumprofession) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.GetClaimedOrder

```lua
order? = C_CraftingOrders.GetClaimedOrder()
```

| Returns | Type | Notes |
|---|---|---|
| `order` | [`CraftingOrderInfo`](types.md#craftingorderinfo) | nilable |

### C_CraftingOrders.GetCrafterBuckets

```lua
buckets = C_CraftingOrders.GetCrafterBuckets()
```

| Returns | Type | Notes |
|---|---|---|
| `buckets` | `table`&lt;[`CraftingOrderBucketInfo`](types.md#craftingorderbucketinfo)&gt; |  |

### C_CraftingOrders.GetCrafterOrders

```lua
orders = C_CraftingOrders.GetCrafterOrders()
```

| Returns | Type | Notes |
|---|---|---|
| `orders` | `table`&lt;[`CraftingOrderInfo`](types.md#craftingorderinfo)&gt; |  |

### C_CraftingOrders.GetCraftingOrderTime

```lua
time = C_CraftingOrders.GetCraftingOrderTime()
```

| Returns | Type | Notes |
|---|---|---|
| `time` | `BigUInteger` |  |

### C_CraftingOrders.GetCustomerCategories

```lua
categories = C_CraftingOrders.GetCustomerCategories()
```

| Returns | Type | Notes |
|---|---|---|
| `categories` | `table`&lt;[`CraftingOrderCustomerCategory`](types.md#craftingordercustomercategory)&gt; |  |

### C_CraftingOrders.GetCustomerOptions

```lua
results = C_CraftingOrders.GetCustomerOptions(params)
```

| Argument | Type | Notes |
|---|---|---|
| `params` | [`CraftingOrderCustomerSearchParams`](types.md#craftingordercustomersearchparams) |  |

| Returns | Type | Notes |
|---|---|---|
| `results` | [`CraftingOrderCustomerSearchResults`](types.md#craftingordercustomersearchresults) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.GetCustomerOrders

```lua
customerOrders = C_CraftingOrders.GetCustomerOrders()
```

| Returns | Type | Notes |
|---|---|---|
| `customerOrders` | `table`&lt;[`CraftingOrderInfo`](types.md#craftingorderinfo)&gt; |  |

### C_CraftingOrders.GetDefaultOrdersSkillLine

```lua
skillLineID? = C_CraftingOrders.GetDefaultOrdersSkillLine()
```

| Returns | Type | Notes |
|---|---|---|
| `skillLineID` | `number` | nilable |

### C_CraftingOrders.GetMyOrders

```lua
myOrders = C_CraftingOrders.GetMyOrders()
```

| Returns | Type | Notes |
|---|---|---|
| `myOrders` | `table`&lt;[`CraftingOrderInfo`](types.md#craftingorderinfo)&gt; |  |

### C_CraftingOrders.GetNumFavoriteCustomerOptions

```lua
numFavorites = C_CraftingOrders.GetNumFavoriteCustomerOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `numFavorites` | `BigUInteger` |  |

### C_CraftingOrders.GetOrderClaimInfo

```lua
claimInfo = C_CraftingOrders.GetOrderClaimInfo(profession)
```

| Argument | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](types.md#enumprofession) |  |

| Returns | Type | Notes |
|---|---|---|
| `claimInfo` | [`CraftingOrderClaimsRemainingInfo`](types.md#craftingorderclaimsremaininginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.GetPersonalOrdersInfo

```lua
infos = C_CraftingOrders.GetPersonalOrdersInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `infos` | `table`&lt;[`CraftingOrderPersonalOrdersInfo`](types.md#craftingorderpersonalordersinfo)&gt; |  |

### C_CraftingOrders.HasFavoriteCustomerOptions

```lua
hasFavorites = C_CraftingOrders.HasFavoriteCustomerOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_CraftingOrders.IsCustomerOptionFavorited

```lua
favorited = C_CraftingOrders.IsCustomerOptionFavorited(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `favorited` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ListMyOrders

```lua
C_CraftingOrders.ListMyOrders(request)
```

| Argument | Type | Notes |
|---|---|---|
| `request` | [`CraftingOrderRequestMyOrdersInfo`](#craftingorderrequestmyordersinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.OpenCrafterCraftingOrders

```lua
C_CraftingOrders.OpenCrafterCraftingOrders()
```

### C_CraftingOrders.OpenCustomerCraftingOrders

```lua
C_CraftingOrders.OpenCustomerCraftingOrders()
```

### C_CraftingOrders.OrderCanBeRecrafted

```lua
recraftable = C_CraftingOrders.OrderCanBeRecrafted(orderID)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |

| Returns | Type | Notes |
|---|---|---|
| `recraftable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ParseCustomerOptions

```lua
C_CraftingOrders.ParseCustomerOptions()
```

### C_CraftingOrders.PlaceNewOrder

```lua
C_CraftingOrders.PlaceNewOrder(orderInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `orderInfo` | [`NewCraftingOrderInfo`](types-2.md#newcraftingorderinfo) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.RejectOrder

```lua
C_CraftingOrders.RejectOrder(orderID, crafterNote, profession)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `crafterNote` | `string` |  |
| `profession` | [`Profession`](types.md#enumprofession) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ReleaseOrder

```lua
C_CraftingOrders.ReleaseOrder(orderID, profession)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `profession` | [`Profession`](types.md#enumprofession) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.RequestCrafterOrders

```lua
C_CraftingOrders.RequestCrafterOrders(request)
```

| Argument | Type | Notes |
|---|---|---|
| `request` | [`CraftingOrderRequestInfo`](#craftingorderrequestinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.RequestCustomerOrders

```lua
C_CraftingOrders.RequestCustomerOrders(request)
```

| Argument | Type | Notes |
|---|---|---|
| `request` | [`CraftingOrderRequestInfo`](#craftingorderrequestinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.SetCustomerOptionFavorited

```lua
C_CraftingOrders.SetCustomerOptionFavorited(recipeID, favorited)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `favorited` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ShouldShowCraftingOrderTab

```lua
showTab = C_CraftingOrders.ShouldShowCraftingOrderTab()
```

| Returns | Type | Notes |
|---|---|---|
| `showTab` | `bool` |  |

### C_CraftingOrders.SkillLineHasOrders

```lua
hasOrders = C_CraftingOrders.SkillLineHasOrders(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasOrders` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.UpdateIgnoreList

```lua
C_CraftingOrders.UpdateIgnoreList()
```

## Types

### CraftingOrderRequestInfo

Structure · from [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `orderType` | [`CraftingOrderType`](types.md#enumcraftingordertype) |  |
| `selectedSkillLineAbility` | `number` | nilable |
| `searchFavorites` | `bool` |  |
| `initialNonPublicSearch` | `bool` |  |
| `primarySort` | [`CraftingOrderSortInfo`](types.md#craftingordersortinfo) |  |
| `secondarySort` | [`CraftingOrderSortInfo`](types.md#craftingordersortinfo) |  |
| `forCrafter` | `bool` |  |
| `offset` | `number` |  |
| `callback` | [`CraftingOrderRequestCallback`](types.md#craftingorderrequestcallback) |  |
| `profession` | [`Profession`](types.md#enumprofession) | nilable |

### CraftingOrderRequestMyOrdersInfo

Structure · from [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `primarySort` | [`CraftingOrderSortInfo`](types.md#craftingordersortinfo) |  |
| `secondarySort` | [`CraftingOrderSortInfo`](types.md#craftingordersortinfo) |  |
| `offset` | `number` |  |
| `callback` | [`CraftingOrderRequestMyOrdersCallback`](types.md#craftingorderrequestmyorderscallback) |  |
