# C_TradeInfo

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua)

**Functions:** [`AddTradeMoney`](#c_tradeinfoaddtrademoney) · [`PickupTradeMoney`](#c_tradeinfopickuptrademoney) · [`SetTradeMoney`](#c_tradeinfosettrademoney) · [`ShouldShowTradeOfferWarning`](#c_tradeinfoshouldshowtradeofferwarning)

**Events:** [`PLAYER_TRADE_CURRENCY`](events-2.md#player_trade_currency) · [`PLAYER_TRADE_MONEY`](events-2.md#player_trade_money) · [`TRADE_ACCEPT_UPDATE`](events-2.md#trade_accept_update) · [`TRADE_CLOSED`](events-2.md#trade_closed) · [`TRADE_CURRENCY_CHANGED`](events-2.md#trade_currency_changed) · [`TRADE_MONEY_CHANGED`](events-2.md#trade_money_changed) · [`TRADE_PLAYER_ITEM_CHANGED`](events-2.md#trade_player_item_changed) · [`TRADE_POTENTIAL_BIND_ENCHANT`](events-2.md#trade_potential_bind_enchant) · [`TRADE_POTENTIAL_REMOVE_TRANSMOG`](events-2.md#trade_potential_remove_transmog) · [`TRADE_REQUEST`](events-2.md#trade_request) · [`TRADE_REQUEST_CANCEL`](events-2.md#trade_request_cancel) · [`TRADE_SHOW`](events-2.md#trade_show) · [`TRADE_TARGET_ITEM_CHANGED`](events-2.md#trade_target_item_changed) · [`TRADE_UPDATE`](events-2.md#trade_update) · [`TRADE_UPDATE_WARNINGS`](events-2.md#trade_update_warnings)

## Functions

### C_TradeInfo.AddTradeMoney

```lua
C_TradeInfo.AddTradeMoney()
```

Adds any cursor-held money to the current trade offer.

Flags: `HasRestrictions`

### C_TradeInfo.PickupTradeMoney

```lua
C_TradeInfo.PickupTradeMoney(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_TradeInfo.SetTradeMoney

```lua
C_TradeInfo.SetTradeMoney(amount)
```

Sets the amount of money in the current trade offer.

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_TradeInfo.ShouldShowTradeOfferWarning

```lua
shouldShow = C_TradeInfo.ShouldShowTradeOfferWarning()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |
