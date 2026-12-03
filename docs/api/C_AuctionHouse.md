# C_AuctionHouse

[API index](README.md)

Namespace · 86 functions on WoW Forever, 86 documented by Blizzard

Blizzard system [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

**Functions:** [`CalculateCommodityDeposit`](#c_auctionhousecalculatecommoditydeposit) · [`CalculateItemDeposit`](#c_auctionhousecalculateitemdeposit) · [`CanCancelAuction`](#c_auctionhousecancancelauction) · [`CancelAuction`](#c_auctionhousecancelauction) · [`CancelCommoditiesPurchase`](#c_auctionhousecancelcommoditiespurchase) · [`CancelSell`](#c_auctionhousecancelsell) · [`CloseAuctionHouse`](#c_auctionhousecloseauctionhouse) · [`ConfirmCommoditiesPurchase`](#c_auctionhouseconfirmcommoditiespurchase) · [`ConfirmPostCommodity`](#c_auctionhouseconfirmpostcommodity) · [`ConfirmPostItem`](#c_auctionhouseconfirmpostitem) · [`FavoritesAreAvailable`](#c_auctionhousefavoritesareavailable) · [`GetAuctionInfoByID`](#c_auctionhousegetauctioninfobyid) · [`GetAuctionItemSubClasses`](#c_auctionhousegetauctionitemsubclasses) · [`GetAvailablePostCount`](#c_auctionhousegetavailablepostcount) · [`GetBidInfo`](#c_auctionhousegetbidinfo) · [`GetBids`](#c_auctionhousegetbids) · [`GetBidType`](#c_auctionhousegetbidtype) · [`GetBrowseResults`](#c_auctionhousegetbrowseresults) · [`GetCancelCost`](#c_auctionhousegetcancelcost) · [`GetCommoditySearchResultInfo`](#c_auctionhousegetcommoditysearchresultinfo) · [`GetCommoditySearchResultsQuantity`](#c_auctionhousegetcommoditysearchresultsquantity) · [`GetExtraBrowseInfo`](#c_auctionhousegetextrabrowseinfo) · [`GetFilterGroups`](#c_auctionhousegetfiltergroups) · [`GetItemCommodityStatus`](#c_auctionhousegetitemcommoditystatus) · [`GetItemKeyFromItem`](#c_auctionhousegetitemkeyfromitem) · [`GetItemKeyInfo`](#c_auctionhousegetitemkeyinfo) · [`GetItemKeyRequiredLevel`](#c_auctionhousegetitemkeyrequiredlevel) · [`GetItemKeySampleLink`](#c_auctionhousegetitemkeysamplelink) · [`GetItemSearchResultInfo`](#c_auctionhousegetitemsearchresultinfo) · [`GetItemSearchResultsQuantity`](#c_auctionhousegetitemsearchresultsquantity) · [`GetMaxBidItemBid`](#c_auctionhousegetmaxbiditembid) · [`GetMaxBidItemBuyout`](#c_auctionhousegetmaxbiditembuyout) · [`GetMaxCommoditySearchResultPrice`](#c_auctionhousegetmaxcommoditysearchresultprice) · [`GetMaxItemSearchResultBid`](#c_auctionhousegetmaxitemsearchresultbid) · [`GetMaxItemSearchResultBuyout`](#c_auctionhousegetmaxitemsearchresultbuyout) · [`GetMaxOwnedAuctionBid`](#c_auctionhousegetmaxownedauctionbid) · [`GetMaxOwnedAuctionBuyout`](#c_auctionhousegetmaxownedauctionbuyout) · [`GetNumBids`](#c_auctionhousegetnumbids) · [`GetNumBidTypes`](#c_auctionhousegetnumbidtypes) · [`GetNumCommoditySearchResults`](#c_auctionhousegetnumcommoditysearchresults) · [`GetNumItemSearchResults`](#c_auctionhousegetnumitemsearchresults) · [`GetNumOwnedAuctions`](#c_auctionhousegetnumownedauctions) · [`GetNumOwnedAuctionTypes`](#c_auctionhousegetnumownedauctiontypes) · [`GetNumReplicateItems`](#c_auctionhousegetnumreplicateitems) · [`GetOwnedAuctionInfo`](#c_auctionhousegetownedauctioninfo) · [`GetOwnedAuctions`](#c_auctionhousegetownedauctions) · [`GetOwnedAuctionType`](#c_auctionhousegetownedauctiontype) · [`GetQuoteDurationRemaining`](#c_auctionhousegetquotedurationremaining) · [`GetReplicateItemBattlePetInfo`](#c_auctionhousegetreplicateitembattlepetinfo) · [`GetReplicateItemInfo`](#c_auctionhousegetreplicateiteminfo) · [`GetReplicateItemLink`](#c_auctionhousegetreplicateitemlink) · [`GetReplicateItemTimeLeft`](#c_auctionhousegetreplicateitemtimeleft) · [`GetTimeLeftBandInfo`](#c_auctionhousegettimeleftbandinfo) · [`HasFavorites`](#c_auctionhousehasfavorites) · [`HasFullBidResults`](#c_auctionhousehasfullbidresults) · [`HasFullBrowseResults`](#c_auctionhousehasfullbrowseresults) · [`HasFullCommoditySearchResults`](#c_auctionhousehasfullcommoditysearchresults) · [`HasFullItemSearchResults`](#c_auctionhousehasfullitemsearchresults) · [`HasFullOwnedAuctionResults`](#c_auctionhousehasfullownedauctionresults) · [`HasMaxFavorites`](#c_auctionhousehasmaxfavorites) · [`HasSearchResults`](#c_auctionhousehassearchresults) · [`IsFavoriteItem`](#c_auctionhouseisfavoriteitem) · [`IsSellItemValid`](#c_auctionhouseissellitemvalid) · [`IsThrottledMessageSystemReady`](#c_auctionhouseisthrottledmessagesystemready) · [`MakeItemKey`](#c_auctionhousemakeitemkey) · [`PlaceBid`](#c_auctionhouseplacebid) · [`PostCommodity`](#c_auctionhousepostcommodity) · [`PostItem`](#c_auctionhousepostitem) · [`QueryBids`](#c_auctionhousequerybids) · [`QueryOwnedAuctions`](#c_auctionhousequeryownedauctions) · [`RefreshCommoditySearchResults`](#c_auctionhouserefreshcommoditysearchresults) · [`RefreshItemSearchResults`](#c_auctionhouserefreshitemsearchresults) · [`ReplicateItems`](#c_auctionhousereplicateitems) · [`RequestMoreBrowseResults`](#c_auctionhouserequestmorebrowseresults) · [`RequestMoreCommoditySearchResults`](#c_auctionhouserequestmorecommoditysearchresults) · [`RequestMoreItemSearchResults`](#c_auctionhouserequestmoreitemsearchresults) · [`RequestOwnedAuctionBidderInfo`](#c_auctionhouserequestownedauctionbidderinfo) · [`SearchForFavorites`](#c_auctionhousesearchforfavorites) · [`SearchForItemKeys`](#c_auctionhousesearchforitemkeys) · [`SendBrowseQuery`](#c_auctionhousesendbrowsequery) · [`SendSearchQuery`](#c_auctionhousesendsearchquery) · [`SendSellSearchQuery`](#c_auctionhousesendsellsearchquery) · [`SetFavoriteItem`](#c_auctionhousesetfavoriteitem) · [`ShouldAutoPopulatePrice`](#c_auctionhouseshouldautopopulateprice) · [`StartCommoditiesPurchase`](#c_auctionhousestartcommoditiespurchase) · [`SupportsCopperValues`](#c_auctionhousesupportscoppervalues)

**Events:** [`AUCTION_CANCELED`](events-1.md#auction_canceled) · [`AUCTION_HOUSE_AUCTIONS_EXPIRED`](events-1.md#auction_house_auctions_expired) · [`AUCTION_HOUSE_AUCTION_CREATED`](events-1.md#auction_house_auction_created) · [`AUCTION_HOUSE_BROWSE_FAILURE`](events-1.md#auction_house_browse_failure) · [`AUCTION_HOUSE_BROWSE_RESULTS_ADDED`](events-1.md#auction_house_browse_results_added) · [`AUCTION_HOUSE_BROWSE_RESULTS_UPDATED`](events-1.md#auction_house_browse_results_updated) · [`AUCTION_HOUSE_CLOSED`](events-1.md#auction_house_closed) · [`AUCTION_HOUSE_DISABLED`](events-1.md#auction_house_disabled) · [`AUCTION_HOUSE_FAVORITES_UPDATED`](events-1.md#auction_house_favorites_updated) · [`AUCTION_HOUSE_ITEM_DELIVERY_DELAY_UPDATE`](events-1.md#auction_house_item_delivery_delay_update) · [`AUCTION_HOUSE_NEW_BID_RECEIVED`](events-1.md#auction_house_new_bid_received) · [`AUCTION_HOUSE_NEW_RESULTS_RECEIVED`](events-1.md#auction_house_new_results_received) · [`AUCTION_HOUSE_POST_ERROR`](events-1.md#auction_house_post_error) · [`AUCTION_HOUSE_POST_WARNING`](events-1.md#auction_house_post_warning) · [`AUCTION_HOUSE_PURCHASE_COMPLETED`](events-1.md#auction_house_purchase_completed) · [`AUCTION_HOUSE_SCRIPT_DEPRECATED`](events-1.md#auction_house_script_deprecated) · [`AUCTION_HOUSE_SHOW`](events-1.md#auction_house_show) · [`AUCTION_HOUSE_SHOW_COMMODITY_WON_NOTIFICATION`](events-1.md#auction_house_show_commodity_won_notification) · [`AUCTION_HOUSE_SHOW_ERROR`](events-1.md#auction_house_show_error) · [`AUCTION_HOUSE_SHOW_FORMATTED_NOTIFICATION`](events-1.md#auction_house_show_formatted_notification) · [`AUCTION_HOUSE_SHOW_NOTIFICATION`](events-1.md#auction_house_show_notification) · [`AUCTION_HOUSE_THROTTLED_MESSAGE_DROPPED`](events-1.md#auction_house_throttled_message_dropped) · [`AUCTION_HOUSE_THROTTLED_MESSAGE_QUEUED`](events-1.md#auction_house_throttled_message_queued) · [`AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED`](events-1.md#auction_house_throttled_message_response_received) · [`AUCTION_HOUSE_THROTTLED_MESSAGE_SENT`](events-1.md#auction_house_throttled_message_sent) · [`AUCTION_HOUSE_THROTTLED_SYSTEM_READY`](events-1.md#auction_house_throttled_system_ready) · [`AUCTION_MULTISELL_FAILURE`](events-1.md#auction_multisell_failure) · [`AUCTION_MULTISELL_START`](events-1.md#auction_multisell_start) · [`AUCTION_MULTISELL_UPDATE`](events-1.md#auction_multisell_update) · [`BIDS_UPDATED`](events-1.md#bids_updated) · [`BID_ADDED`](events-1.md#bid_added) · [`COMMODITY_PRICE_UNAVAILABLE`](events-1.md#commodity_price_unavailable) · [`COMMODITY_PRICE_UPDATED`](events-1.md#commodity_price_updated) · [`COMMODITY_PURCHASED`](events-1.md#commodity_purchased) · [`COMMODITY_PURCHASE_FAILED`](events-1.md#commodity_purchase_failed) · [`COMMODITY_PURCHASE_SUCCEEDED`](events-1.md#commodity_purchase_succeeded) · [`COMMODITY_SEARCH_RESULTS_ADDED`](events-1.md#commodity_search_results_added) · [`COMMODITY_SEARCH_RESULTS_RECEIVED`](events-1.md#commodity_search_results_received) · [`COMMODITY_SEARCH_RESULTS_UPDATED`](events-1.md#commodity_search_results_updated) · [`EXTRA_BROWSE_INFO_RECEIVED`](events-1.md#extra_browse_info_received) · [`ITEM_KEY_ITEM_INFO_RECEIVED`](events-2.md#item_key_item_info_received) · [`ITEM_PURCHASED`](events-2.md#item_purchased) · [`ITEM_SEARCH_RESULTS_ADDED`](events-2.md#item_search_results_added) · [`ITEM_SEARCH_RESULTS_UPDATED`](events-2.md#item_search_results_updated) · [`OWNED_AUCTIONS_UPDATED`](events-2.md#owned_auctions_updated) · [`OWNED_AUCTION_BIDDER_INFO_RECEIVED`](events-2.md#owned_auction_bidder_info_received) · [`REPLICATE_ITEM_LIST_UPDATE`](events-2.md#replicate_item_list_update)

**Types:** [`AuctionHouseBrowseQuery`](#auctionhousebrowsequery) · [`AuctionHouseFilterGroup`](#auctionhousefiltergroup) · [`AuctionHouseItemClassFilter`](#auctionhouseitemclassfilter) · [`AuctionHouseSortType`](#auctionhousesorttype) · [`AuctionInfo`](#auctioninfo) · [`BidInfo`](#bidinfo) · [`BrowseResultInfo`](#browseresultinfo) · [`CommoditySearchResultInfo`](#commoditysearchresultinfo) · [`Enum.AuctionHouseFilterCategory`](#enumauctionhousefiltercategory) · [`Enum.AuctionStatus`](#enumauctionstatus) · [`Enum.ItemCommodityStatus`](#enumitemcommoditystatus) · [`ItemKey`](#itemkey) · [`ItemKeyInfo`](#itemkeyinfo) · [`ItemSearchResultInfo`](#itemsearchresultinfo) · [`OwnedAuctionInfo`](#ownedauctioninfo) · [`ReplicateItemInfo`](#replicateiteminfo)

## Functions

### C_AuctionHouse.CalculateCommodityDeposit

```lua
depositCost? = C_AuctionHouse.CalculateCommodityDeposit(itemID, duration, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `depositCost` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.CalculateItemDeposit

```lua
depositCost? = C_AuctionHouse.CalculateItemDeposit(item, duration, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `depositCost` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.CanCancelAuction

```lua
canCancelAuction = C_AuctionHouse.CanCancelAuction(ownedAuctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canCancelAuction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.CancelAuction

```lua
C_AuctionHouse.CancelAuction(ownedAuctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.CancelCommoditiesPurchase

```lua
C_AuctionHouse.CancelCommoditiesPurchase()
```

### C_AuctionHouse.CancelSell

```lua
C_AuctionHouse.CancelSell()
```

### C_AuctionHouse.CloseAuctionHouse

```lua
C_AuctionHouse.CloseAuctionHouse()
```

### C_AuctionHouse.ConfirmCommoditiesPurchase

```lua
C_AuctionHouse.ConfirmCommoditiesPurchase(itemID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.ConfirmPostCommodity

```lua
C_AuctionHouse.ConfirmPostCommodity(item, duration, quantity, unitPrice)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |
| `unitPrice` | `BigUInteger` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.ConfirmPostItem

```lua
C_AuctionHouse.ConfirmPostItem(item, duration, quantity, bid?, buyout?)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |
| `bid` | `BigUInteger` | optional |
| `buyout` | `BigUInteger` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.FavoritesAreAvailable

```lua
favoritesAreAvailable = C_AuctionHouse.FavoritesAreAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `favoritesAreAvailable` | `bool` |  |

### C_AuctionHouse.GetAuctionInfoByID

```lua
priceInfo? = C_AuctionHouse.GetAuctionInfoByID(auctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `priceInfo` | [`AuctionInfo`](#auctioninfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetAuctionItemSubClasses

```lua
subClasses = C_AuctionHouse.GetAuctionItemSubClasses(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `subClasses` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetAvailablePostCount

```lua
listCount = C_AuctionHouse.GetAvailablePostCount(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `listCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetBidInfo

```lua
bid? = C_AuctionHouse.GetBidInfo(bidIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bidIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `bid` | [`BidInfo`](#bidinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetBids

```lua
bids = C_AuctionHouse.GetBids()
```

| Returns | Type | Notes |
|---|---|---|
| `bids` | `table`&lt;[`BidInfo`](#bidinfo)&gt; |  |

### C_AuctionHouse.GetBidType

```lua
typeItemKey? = C_AuctionHouse.GetBidType(bidTypeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bidTypeIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `typeItemKey` | [`ItemKey`](#itemkey) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetBrowseResults

```lua
browseResults = C_AuctionHouse.GetBrowseResults()
```

| Returns | Type | Notes |
|---|---|---|
| `browseResults` | `table`&lt;[`BrowseResultInfo`](#browseresultinfo)&gt; |  |

### C_AuctionHouse.GetCancelCost

```lua
cancelCost = C_AuctionHouse.GetCancelCost(ownedAuctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `cancelCost` | `BigUInteger` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetCommoditySearchResultInfo

```lua
result? = C_AuctionHouse.GetCommoditySearchResultInfo(itemID, commoditySearchResultIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `commoditySearchResultIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CommoditySearchResultInfo`](#commoditysearchresultinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetCommoditySearchResultsQuantity

```lua
totalQuantity = C_AuctionHouse.GetCommoditySearchResultsQuantity(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `totalQuantity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetExtraBrowseInfo

```lua
extraInfo = C_AuctionHouse.GetExtraBrowseInfo(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `extraInfo` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetFilterGroups

```lua
filterGroups = C_AuctionHouse.GetFilterGroups()
```

| Returns | Type | Notes |
|---|---|---|
| `filterGroups` | `table`&lt;[`AuctionHouseFilterGroup`](#auctionhousefiltergroup)&gt; |  |

### C_AuctionHouse.GetItemCommodityStatus

```lua
isCommodity = C_AuctionHouse.GetItemCommodityStatus(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isCommodity` | [`ItemCommodityStatus`](#enumitemcommoditystatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemKeyFromItem

```lua
itemKey = C_AuctionHouse.GetItemKeyFromItem(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemKeyInfo

```lua
itemKeyInfo? = C_AuctionHouse.GetItemKeyInfo(itemKey, restrictQualityToFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `restrictQualityToFilter` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `itemKeyInfo` | [`ItemKeyInfo`](#itemkeyinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemKeyRequiredLevel

```lua
requiredLevel = C_AuctionHouse.GetItemKeyRequiredLevel(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `requiredLevel` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemKeySampleLink

```lua
sampleItemLink? = C_AuctionHouse.GetItemKeySampleLink(itemKey)
```

Returns a link for an item in this key's results with player-applied enchants, gems and reforges stripped

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `sampleItemLink` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemSearchResultInfo

```lua
result? = C_AuctionHouse.GetItemSearchResultInfo(itemKey, itemSearchResultIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `itemSearchResultIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ItemSearchResultInfo`](#itemsearchresultinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemSearchResultsQuantity

```lua
totalQuantity = C_AuctionHouse.GetItemSearchResultsQuantity(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `totalQuantity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetMaxBidItemBid

```lua
maxBid? = C_AuctionHouse.GetMaxBidItemBid()
```

| Returns | Type | Notes |
|---|---|---|
| `maxBid` | `BigUInteger` | nilable |

### C_AuctionHouse.GetMaxBidItemBuyout

```lua
maxBuyout? = C_AuctionHouse.GetMaxBidItemBuyout()
```

| Returns | Type | Notes |
|---|---|---|
| `maxBuyout` | `BigUInteger` | nilable |

### C_AuctionHouse.GetMaxCommoditySearchResultPrice

```lua
maxUnitPrice? = C_AuctionHouse.GetMaxCommoditySearchResultPrice(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `maxUnitPrice` | `BigUInteger` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetMaxItemSearchResultBid

```lua
maxBid? = C_AuctionHouse.GetMaxItemSearchResultBid(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `maxBid` | `BigUInteger` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetMaxItemSearchResultBuyout

```lua
maxBuyout? = C_AuctionHouse.GetMaxItemSearchResultBuyout(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `maxBuyout` | `BigUInteger` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetMaxOwnedAuctionBid

```lua
maxBid? = C_AuctionHouse.GetMaxOwnedAuctionBid()
```

| Returns | Type | Notes |
|---|---|---|
| `maxBid` | `BigUInteger` | nilable |

### C_AuctionHouse.GetMaxOwnedAuctionBuyout

```lua
maxBuyout? = C_AuctionHouse.GetMaxOwnedAuctionBuyout()
```

| Returns | Type | Notes |
|---|---|---|
| `maxBuyout` | `BigUInteger` | nilable |

### C_AuctionHouse.GetNumBids

```lua
numBids = C_AuctionHouse.GetNumBids()
```

| Returns | Type | Notes |
|---|---|---|
| `numBids` | `number` |  |

### C_AuctionHouse.GetNumBidTypes

```lua
numBidTypes = C_AuctionHouse.GetNumBidTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `numBidTypes` | `number` |  |

### C_AuctionHouse.GetNumCommoditySearchResults

```lua
numSearchResults = C_AuctionHouse.GetNumCommoditySearchResults(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `numSearchResults` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetNumItemSearchResults

```lua
numItemSearchResults = C_AuctionHouse.GetNumItemSearchResults(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `numItemSearchResults` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetNumOwnedAuctions

```lua
numOwnedAuctions = C_AuctionHouse.GetNumOwnedAuctions()
```

| Returns | Type | Notes |
|---|---|---|
| `numOwnedAuctions` | `number` |  |

### C_AuctionHouse.GetNumOwnedAuctionTypes

```lua
numOwnedAuctionTypes = C_AuctionHouse.GetNumOwnedAuctionTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `numOwnedAuctionTypes` | `number` |  |

### C_AuctionHouse.GetNumReplicateItems

```lua
numReplicateItems = C_AuctionHouse.GetNumReplicateItems()
```

| Returns | Type | Notes |
|---|---|---|
| `numReplicateItems` | `number` |  |

### C_AuctionHouse.GetOwnedAuctionInfo

```lua
ownedAuction? = C_AuctionHouse.GetOwnedAuctionInfo(ownedAuctionIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `ownedAuction` | [`OwnedAuctionInfo`](#ownedauctioninfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetOwnedAuctions

```lua
ownedAuctions = C_AuctionHouse.GetOwnedAuctions()
```

| Returns | Type | Notes |
|---|---|---|
| `ownedAuctions` | `table`&lt;[`OwnedAuctionInfo`](#ownedauctioninfo)&gt; |  |

### C_AuctionHouse.GetOwnedAuctionType

```lua
typeItemKey? = C_AuctionHouse.GetOwnedAuctionType(ownedAuctionTypeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionTypeIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `typeItemKey` | [`ItemKey`](#itemkey) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetQuoteDurationRemaining

```lua
quoteDurationSeconds = C_AuctionHouse.GetQuoteDurationRemaining()
```

| Returns | Type | Notes |
|---|---|---|
| `quoteDurationSeconds` | `number` |  |

### C_AuctionHouse.GetReplicateItemBattlePetInfo

```lua
creatureID, displayID = C_AuctionHouse.GetReplicateItemBattlePetInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |
| `displayID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetReplicateItemInfo

```lua
name?, texture?, count, qualityID, usable?, level, levelType?, minBid, minIncrement, buyoutPrice, bidAmount, highBidder?, bidderFullName?, owner?, ownerFullName?, saleStatus, itemID, hasAllInfo? = C_AuctionHouse.GetReplicateItemInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `texture` | `fileID` | nilable |
| `count` | `number` |  |
| `qualityID` | `number` |  |
| `usable` | `bool` | nilable |
| `level` | `number` |  |
| `levelType` | `string` | nilable |
| `minBid` | `BigUInteger` |  |
| `minIncrement` | `BigUInteger` |  |
| `buyoutPrice` | `BigUInteger` |  |
| `bidAmount` | `BigUInteger` |  |
| `highBidder` | `string` | nilable |
| `bidderFullName` | `string` | nilable |
| `owner` | `string` | nilable |
| `ownerFullName` | `string` | nilable |
| `saleStatus` | `number` |  |
| `itemID` | `number` |  |
| `hasAllInfo` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetReplicateItemLink

```lua
itemLink? = C_AuctionHouse.GetReplicateItemLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetReplicateItemTimeLeft

```lua
timeLeft = C_AuctionHouse.GetReplicateItemTimeLeft(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `timeLeft` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetTimeLeftBandInfo

```lua
timeLeftMinSeconds, timeLeftMaxSeconds = C_AuctionHouse.GetTimeLeftBandInfo(timeLeftBand)
```

| Argument | Type | Notes |
|---|---|---|
| `timeLeftBand` | [`AuctionHouseTimeLeftBand`](types.md#enumauctionhousetimeleftband) |  |

| Returns | Type | Notes |
|---|---|---|
| `timeLeftMinSeconds` | `number` |  |
| `timeLeftMaxSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.HasFavorites

```lua
hasFavorites = C_AuctionHouse.HasFavorites()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_AuctionHouse.HasFullBidResults

```lua
hasFullBidResults = C_AuctionHouse.HasFullBidResults()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFullBidResults` | `bool` |  |

### C_AuctionHouse.HasFullBrowseResults

```lua
hasFullBrowseResults = C_AuctionHouse.HasFullBrowseResults()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFullBrowseResults` | `bool` |  |

### C_AuctionHouse.HasFullCommoditySearchResults

```lua
hasFullResults = C_AuctionHouse.HasFullCommoditySearchResults(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasFullResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.HasFullItemSearchResults

```lua
hasFullResults = C_AuctionHouse.HasFullItemSearchResults(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasFullResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.HasFullOwnedAuctionResults

```lua
hasFullOwnedAuctionResults = C_AuctionHouse.HasFullOwnedAuctionResults()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFullOwnedAuctionResults` | `bool` |  |

### C_AuctionHouse.HasMaxFavorites

```lua
hasMaxFavorites = C_AuctionHouse.HasMaxFavorites()
```

| Returns | Type | Notes |
|---|---|---|
| `hasMaxFavorites` | `bool` |  |

### C_AuctionHouse.HasSearchResults

```lua
hasSearchResults = C_AuctionHouse.HasSearchResults(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSearchResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.IsFavoriteItem

```lua
isFavorite = C_AuctionHouse.IsFavoriteItem(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.IsSellItemValid

```lua
valid = C_AuctionHouse.IsSellItemValid(item, displayError)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |
| `displayError` | `bool` | default `true` |

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.IsThrottledMessageSystemReady

```lua
canSendThrottledMessage = C_AuctionHouse.IsThrottledMessageSystemReady()
```

| Returns | Type | Notes |
|---|---|---|
| `canSendThrottledMessage` | `bool` |  |

### C_AuctionHouse.MakeItemKey

```lua
itemKey = C_AuctionHouse.MakeItemKey(itemID, itemLevel, itemSuffix, battlePetSpeciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemLevel` | `number` | default `0` |
| `itemSuffix` | `number` | default `0` |
| `battlePetSpeciesID` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.PlaceBid

```lua
C_AuctionHouse.PlaceBid(auctionID, bidAmount)
```

| Argument | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |
| `bidAmount` | `BigUInteger` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.PostCommodity

```lua
needsConfirmation = C_AuctionHouse.PostCommodity(item, duration, quantity, unitPrice)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |
| `unitPrice` | `BigUInteger` |  |

| Returns | Type | Notes |
|---|---|---|
| `needsConfirmation` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.PostItem

```lua
needsConfirmation = C_AuctionHouse.PostItem(item, duration, quantity, bid?, buyout?)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |
| `bid` | `BigUInteger` | optional |
| `buyout` | `BigUInteger` | optional |

| Returns | Type | Notes |
|---|---|---|
| `needsConfirmation` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.QueryBids

```lua
C_AuctionHouse.QueryBids(sorts, auctionIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `sorts` | `table`&lt;[`AuctionHouseSortType`](#auctionhousesorttype)&gt; |  |
| `auctionIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.QueryOwnedAuctions

```lua
C_AuctionHouse.QueryOwnedAuctions(sorts)
```

| Argument | Type | Notes |
|---|---|---|
| `sorts` | `table`&lt;[`AuctionHouseSortType`](#auctionhousesorttype)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.RefreshCommoditySearchResults

```lua
C_AuctionHouse.RefreshCommoditySearchResults(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.RefreshItemSearchResults

```lua
C_AuctionHouse.RefreshItemSearchResults(itemKey, minLevelFilter?, maxLevelFilter?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `minLevelFilter` | `number` | optional |
| `maxLevelFilter` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.ReplicateItems

```lua
C_AuctionHouse.ReplicateItems()
```

This function should be used in place of an 'allItem' QueryAuctionItems call to query the entire auction house.

### C_AuctionHouse.RequestMoreBrowseResults

```lua
C_AuctionHouse.RequestMoreBrowseResults()
```

### C_AuctionHouse.RequestMoreCommoditySearchResults

```lua
hasFullResults = C_AuctionHouse.RequestMoreCommoditySearchResults(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasFullResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.RequestMoreItemSearchResults

```lua
hasFullResults = C_AuctionHouse.RequestMoreItemSearchResults(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasFullResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.RequestOwnedAuctionBidderInfo

```lua
bidderName = C_AuctionHouse.RequestOwnedAuctionBidderInfo(auctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `bidderName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SearchForFavorites

```lua
C_AuctionHouse.SearchForFavorites(sorts)
```

| Argument | Type | Notes |
|---|---|---|
| `sorts` | `table`&lt;[`AuctionHouseSortType`](#auctionhousesorttype)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SearchForItemKeys

```lua
C_AuctionHouse.SearchForItemKeys(itemKeys, sorts)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKeys` | `table`&lt;[`ItemKey`](#itemkey)&gt; |  |
| `sorts` | `table`&lt;[`AuctionHouseSortType`](#auctionhousesorttype)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SendBrowseQuery

```lua
C_AuctionHouse.SendBrowseQuery(query)
```

| Argument | Type | Notes |
|---|---|---|
| `query` | [`AuctionHouseBrowseQuery`](#auctionhousebrowsequery) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SendSearchQuery

```lua
C_AuctionHouse.SendSearchQuery(itemKey, sorts, separateOwnerItems, minLevelFilter, maxLevelFilter)
```

Search queries are restricted to 100 calls per minute. These should not be used to query the entire auction house. See ReplicateItems

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `sorts` | `table`&lt;[`AuctionHouseSortType`](#auctionhousesorttype)&gt; |  |
| `separateOwnerItems` | `bool` |  |
| `minLevelFilter` | `number` | default `0` |
| `maxLevelFilter` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SendSellSearchQuery

```lua
C_AuctionHouse.SendSellSearchQuery(itemKey, sorts, separateOwnerItems)
```

Search queries are restricted to 100 calls per minute. These should not be used to query the entire auction house. See ReplicateItems. ItemKey should have its iLVL and suffix cleared before calling.

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `sorts` | `table`&lt;[`AuctionHouseSortType`](#auctionhousesorttype)&gt; |  |
| `separateOwnerItems` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SetFavoriteItem

```lua
C_AuctionHouse.SetFavoriteItem(itemKey, setFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `setFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.ShouldAutoPopulatePrice

```lua
shouldAutoPopulatePrice = C_AuctionHouse.ShouldAutoPopulatePrice()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldAutoPopulatePrice` | `bool` |  |

### C_AuctionHouse.StartCommoditiesPurchase

```lua
C_AuctionHouse.StartCommoditiesPurchase(itemID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SupportsCopperValues

```lua
supportsCopperValues = C_AuctionHouse.SupportsCopperValues()
```

| Returns | Type | Notes |
|---|---|---|
| `supportsCopperValues` | `bool` |  |

## Types

### AuctionHouseBrowseQuery

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `searchString` | `string` |  |
| `sorts` | `table`&lt;[`AuctionHouseSortType`](#auctionhousesorttype)&gt; |  |
| `minLevel` | `number` | nilable |
| `maxLevel` | `number` | nilable |
| `filters` | `table`&lt;[`AuctionHouseFilter`](types.md#enumauctionhousefilter)&gt; | nilable |
| `itemClassFilters` | `table`&lt;[`AuctionHouseItemClassFilter`](#auctionhouseitemclassfilter)&gt; | nilable |

### AuctionHouseFilterGroup

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `category` | [`AuctionHouseFilterCategory`](#enumauctionhousefiltercategory) |  |
| `filters` | `table`&lt;[`AuctionHouseFilter`](types.md#enumauctionhousefilter)&gt; |  |

### AuctionHouseItemClassFilter

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `subClassID` | `number` | nilable |
| `inventoryType` | [`InventoryType`](types.md#enuminventorytype) | nilable |

### AuctionHouseSortType

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `sortOrder` | [`AuctionHouseSortOrder`](types.md#enumauctionhousesortorder) |  |
| `reverseSort` | `bool` |  |

### AuctionInfo

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `itemLink` | `string` | nilable |
| `minBid` | `WOWMONEY` | nilable |
| `bidAmount` | `WOWMONEY` | nilable |
| `buyoutAmount` | `WOWMONEY` | nilable |
| `bidder` | `WOWGUID` | nilable |

### BidInfo

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `itemLink` | `string` | nilable |
| `timeLeft` | [`AuctionHouseTimeLeftBand`](types.md#enumauctionhousetimeleftband) |  |
| `minBid` | `BigUInteger` | nilable |
| `bidAmount` | `BigUInteger` | nilable |
| `buyoutAmount` | `BigUInteger` | nilable |
| `bidder` | `WOWGUID` | nilable |

### BrowseResultInfo

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `appearanceLink` | `string` | nilable |
| `totalQuantity` | `number` |  |
| `minPrice` | `BigUInteger` |  |
| `containsOwnerItem` | `bool` |  |

### CommoditySearchResultInfo

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |
| `unitPrice` | `BigUInteger` |  |
| `auctionID` | `number` |  |
| `owners` | `table`&lt;`string`&gt; |  |
| `totalNumberOfOwners` | `number` |  |
| `timeLeftSeconds` | `number` | nilable |
| `numOwnerItems` | `number` |  |
| `containsOwnerItem` | `bool` |  |
| `containsAccountItem` | `bool` |  |

### Enum.AuctionHouseFilterCategory

Enumeration · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Uncategorized` | `0` |  |
| `Equipment` | `1` |  |
| `Rarity` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.AuctionStatus

Enumeration · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Active` | `0` |  |
| `Sold` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ItemCommodityStatus

Enumeration · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unknown` | `0` |  |
| `Item` | `1` |  |
| `Commodity` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### ItemKey

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemLevel` | `number` | default `0` |
| `itemSuffix` | `number` | default `0` |
| `battlePetSpeciesID` | `number` | default `0` |

### ItemKeyInfo

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `battlePetSpeciesID` | `number` |  |
| `itemName` | `string` |  |
| `battlePetLink` | `string` | nilable |
| `appearanceLink` | `string` | nilable |
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |
| `iconFileID` | `number` |  |
| `isPet` | `bool` |  |
| `isCommodity` | `bool` |  |
| `isEquipment` | `bool` |  |

### ItemSearchResultInfo

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `owners` | `table`&lt;`string`&gt; |  |
| `totalNumberOfOwners` | `number` |  |
| `timeLeft` | [`AuctionHouseTimeLeftBand`](types.md#enumauctionhousetimeleftband) |  |
| `auctionID` | `number` |  |
| `quantity` | `number` |  |
| `itemLink` | `string` | nilable |
| `containsOwnerItem` | `bool` |  |
| `containsAccountItem` | `bool` |  |
| `containsSocketedItem` | `bool` |  |
| `bidder` | `WOWGUID` | nilable |
| `minBid` | `BigUInteger` | nilable |
| `bidAmount` | `BigUInteger` | nilable |
| `buyoutAmount` | `BigUInteger` | nilable |
| `timeLeftSeconds` | `number` | nilable |

### OwnedAuctionInfo

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `itemLink` | `string` | nilable |
| `status` | [`AuctionStatus`](#enumauctionstatus) |  |
| `quantity` | `number` |  |
| `timeLeftSeconds` | `number` | nilable |
| `timeLeft` | [`AuctionHouseTimeLeftBand`](types.md#enumauctionhousetimeleftband) | nilable |
| `bidAmount` | `BigUInteger` | nilable |
| `buyoutAmount` | `BigUInteger` | nilable |
| `bidder` | `string` | nilable |

### ReplicateItemInfo

Structure · from [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `texture` | `fileID` | nilable |
| `count` | `number` |  |
| `qualityID` | `number` |  |
| `usable` | `bool` | nilable |
| `level` | `number` |  |
| `levelType` | `string` | nilable |
| `minBid` | `BigUInteger` |  |
| `minIncrement` | `BigUInteger` |  |
| `buyoutPrice` | `BigUInteger` |  |
| `bidAmount` | `BigUInteger` |  |
| `highBidder` | `string` | nilable |
| `bidderFullName` | `string` | nilable |
| `owner` | `string` | nilable |
| `ownerFullName` | `string` | nilable |
| `saleStatus` | `number` |  |
| `itemID` | `number` |  |
| `hasAllInfo` | `bool` | nilable |
