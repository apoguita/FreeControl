# C_Mail

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua)

**Functions:** [`CanCheckInbox`](#c_mailcancheckinbox) · [`GetCraftingOrderMailInfo`](#c_mailgetcraftingordermailinfo) · [`HasInboxMoney`](#c_mailhasinboxmoney) · [`IsCommandPending`](#c_mailiscommandpending) · [`SetOpeningAll`](#c_mailsetopeningall)

**Events:** [`CLOSE_INBOX_ITEM`](events-1.md#close_inbox_item) · [`MAIL_CLOSED`](events-2.md#mail_closed) · [`MAIL_FAILED`](events-2.md#mail_failed) · [`MAIL_INBOX_UPDATE`](events-2.md#mail_inbox_update) · [`MAIL_LOCK_SEND_ITEMS`](events-2.md#mail_lock_send_items) · [`MAIL_OPEN_ALL_CANCELED`](events-2.md#mail_open_all_canceled) · [`MAIL_SEND_INFO_UPDATE`](events-2.md#mail_send_info_update) · [`MAIL_SEND_SUCCESS`](events-2.md#mail_send_success) · [`MAIL_SHOW`](events-2.md#mail_show) · [`MAIL_SUCCESS`](events-2.md#mail_success) · [`MAIL_UNLOCK_SEND_ITEMS`](events-2.md#mail_unlock_send_items) · [`SEND_MAIL_COD_CHANGED`](events-2.md#send_mail_cod_changed) · [`SEND_MAIL_MONEY_CHANGED`](events-2.md#send_mail_money_changed) · [`UPDATE_PENDING_MAIL`](events-2.md#update_pending_mail)

## Functions

### C_Mail.CanCheckInbox

```lua
canCheckInbox, secondsUntilAllowed = C_Mail.CanCheckInbox()
```

| Returns | Type | Notes |
|---|---|---|
| `canCheckInbox` | `bool` |  |
| `secondsUntilAllowed` | `number` |  |

### C_Mail.GetCraftingOrderMailInfo

```lua
info? = C_Mail.GetCraftingOrderMailInfo(inboxIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inboxIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CraftingOrderMailInfo`](types.md#craftingordermailinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Mail.HasInboxMoney

```lua
inboxItemHasMoneyAttached = C_Mail.HasInboxMoney(inboxIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inboxIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `inboxItemHasMoneyAttached` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Mail.IsCommandPending

```lua
isCommandPending = C_Mail.IsCommandPending()
```

| Returns | Type | Notes |
|---|---|---|
| `isCommandPending` | `bool` |  |

### C_Mail.SetOpeningAll

```lua
C_Mail.SetOpeningAll(openingAll)
```

| Argument | Type | Notes |
|---|---|---|
| `openingAll` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
