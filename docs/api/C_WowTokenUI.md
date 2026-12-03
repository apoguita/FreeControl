# C_WowTokenUI

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua)

**Functions:** [`ShouldDisplayInAuctionHouse`](#c_wowtokenuishoulddisplayinauctionhouse) · [`StartTokenSell`](#c_wowtokenuistarttokensell)

**Events:** [`TOKEN_AUCTION_SOLD`](events-2.md#token_auction_sold) · [`TOKEN_BUY_CONFIRM_REQUIRED`](events-2.md#token_buy_confirm_required) · [`TOKEN_BUY_RESULT`](events-2.md#token_buy_result) · [`TOKEN_CAN_VETERAN_BUY_UPDATE`](events-2.md#token_can_veteran_buy_update) · [`TOKEN_DISTRIBUTIONS_UPDATED`](events-2.md#token_distributions_updated) · [`TOKEN_MARKET_PRICE_UPDATED`](events-2.md#token_market_price_updated) · [`TOKEN_REDEEM_BALANCE_UPDATED`](events-2.md#token_redeem_balance_updated) · [`TOKEN_REDEEM_CONFIRM_REQUIRED`](events-2.md#token_redeem_confirm_required) · [`TOKEN_REDEEM_FRAME_SHOW`](events-2.md#token_redeem_frame_show) · [`TOKEN_REDEEM_GAME_TIME_UPDATED`](events-2.md#token_redeem_game_time_updated) · [`TOKEN_REDEEM_RESULT`](events-2.md#token_redeem_result) · [`TOKEN_SELL_CONFIRMED`](events-2.md#token_sell_confirmed) · [`TOKEN_SELL_CONFIRM_REQUIRED`](events-2.md#token_sell_confirm_required) · [`TOKEN_SELL_RESULT`](events-2.md#token_sell_result) · [`TOKEN_STATUS_CHANGED`](events-2.md#token_status_changed)

## Functions

### C_WowTokenUI.ShouldDisplayInAuctionHouse

```lua
displayInAH = C_WowTokenUI.ShouldDisplayInAuctionHouse()
```

| Returns | Type | Notes |
|---|---|---|
| `displayInAH` | `bool` |  |

### C_WowTokenUI.StartTokenSell

```lua
C_WowTokenUI.StartTokenSell(tokenGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `tokenGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
