# C_SecureTransfer

[API index](README.md)

Namespace · 15 functions on WoW Forever, 14 documented by Blizzard

Blizzard system [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua)

**Functions:** [`AcceptTrade`](#c_securetransferaccepttrade) · [`Cancel`](#c_securetransfercancel) · [`CompleteHousingPurchase`](#c_securetransfercompletehousingpurchase) · [`CompleteHousingVCPurchase`](#c_securetransfercompletehousingvcpurchase) · [`GetHousingPurchaseCost`](#c_securetransfergethousingpurchasecost) · [`GetHousingPurchaseQuantity`](#c_securetransfergethousingpurchasequantity) · [`GetHousingVCPurchaseProductID`](#c_securetransfergethousingvcpurchaseproductid) · [`GetMailInfo`](#c_securetransfergetmailinfo) · [`GetMailReceiveInfo`](#c_securetransfergetmailreceiveinfo) · [`GetMailSendInfo`](#c_securetransfergetmailsendinfo) · [`GetTradePartner`](#c_securetransfergettradepartner) · [`SendMail`](#c_securetransfersendmail) · [`ShouldShowTradeOfferWarning`](#c_securetransfershouldshowtradeofferwarning) · [`ShouldShowTradeRMTWarning`](#c_securetransfershouldshowtradermtwarning) · [`TakeMailMoney`](#c_securetransfertakemailmoney)

**Events:** [`SECURE_TRANSFER_CANCEL`](events-2.md#secure_transfer_cancel) · [`SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE`](events-2.md#secure_transfer_confirm_housing_purchase) · [`SECURE_TRANSFER_CONFIRM_SEND_MAIL`](events-2.md#secure_transfer_confirm_send_mail) · [`SECURE_TRANSFER_CONFIRM_TAKE_MAIL_MONEY`](events-2.md#secure_transfer_confirm_take_mail_money) · [`SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT`](events-2.md#secure_transfer_confirm_trade_accept) · [`SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION`](events-2.md#secure_transfer_housing_currency_purchase_confirmation)

**Types:** [`MailReceiveInfo`](#mailreceiveinfo) · [`MailSendInfo`](#mailsendinfo)

## Functions

### C_SecureTransfer.AcceptTrade

```lua
C_SecureTransfer.AcceptTrade()
```

Flags: `HasRestrictions`

### C_SecureTransfer.Cancel

```lua
C_SecureTransfer.Cancel()
```

Flags: `HasRestrictions`

### C_SecureTransfer.CompleteHousingPurchase

```lua
C_SecureTransfer.CompleteHousingPurchase()
```

Flags: `HasRestrictions`

### C_SecureTransfer.CompleteHousingVCPurchase

```lua
C_SecureTransfer.CompleteHousingVCPurchase()
```

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingPurchaseCost

```lua
totalCost = C_SecureTransfer.GetHousingPurchaseCost()
```

| Returns | Type | Notes |
|---|---|---|
| `totalCost` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingPurchaseQuantity

```lua
quantity = C_SecureTransfer.GetHousingPurchaseQuantity()
```

| Returns | Type | Notes |
|---|---|---|
| `quantity` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingVCPurchaseProductID

```lua
productID = C_SecureTransfer.GetHousingVCPurchaseProductID()
```

| Returns | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetMailInfo

```lua
mailInfo = C_SecureTransfer.GetMailInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `mailInfo` | `C_SecureTransfer.MailInfo` |  |

**Not in Blizzard's docs**

### C_SecureTransfer.GetMailReceiveInfo

```lua
mailInfo = C_SecureTransfer.GetMailReceiveInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `mailInfo` | [`MailReceiveInfo`](#mailreceiveinfo) |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetMailSendInfo

```lua
mailInfo = C_SecureTransfer.GetMailSendInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `mailInfo` | [`MailSendInfo`](#mailsendinfo) |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetTradePartner

```lua
name? = C_SecureTransfer.GetTradePartner()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |

Flags: `HasRestrictions`

### C_SecureTransfer.SendMail

```lua
C_SecureTransfer.SendMail()
```

Flags: `HasRestrictions`

### C_SecureTransfer.ShouldShowTradeOfferWarning

```lua
shouldShow = C_SecureTransfer.ShouldShowTradeOfferWarning()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.ShouldShowTradeRMTWarning

```lua
shouldShow = C_SecureTransfer.ShouldShowTradeRMTWarning()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.TakeMailMoney

```lua
C_SecureTransfer.TakeMailMoney()
```

Flags: `HasRestrictions`

## Types

### MailReceiveInfo

Structure · from [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `sender` | `string` |  |
| `money` | `number` |  |

### MailSendInfo

Structure · from [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `target` | `string` |  |
| `sendMoney` | `number` |  |
