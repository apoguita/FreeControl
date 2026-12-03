# C_Bank

[API index](README.md)

Namespace · 26 functions on WoW Forever, 26 documented by Blizzard

Blizzard system [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua)

**Functions:** [`AreAnyBankTypesViewable`](#c_bankareanybanktypesviewable) · [`AutoDepositItemsIntoBank`](#c_bankautodeposititemsintobank) · [`BankBagTypeAndIDToInvSlot`](#c_bankbankbagtypeandidtoinvslot) · [`CanDepositMoney`](#c_bankcandepositmoney) · [`CanPurchaseBankTab`](#c_bankcanpurchasebanktab) · [`CanUseBank`](#c_bankcanusebank) · [`CanViewBank`](#c_bankcanviewbank) · [`CanWithdrawMoney`](#c_bankcanwithdrawmoney) · [`CloseBankFrame`](#c_bankclosebankframe) · [`DepositMoney`](#c_bankdepositmoney) · [`DoesBankTypeSupportAutoDeposit`](#c_bankdoesbanktypesupportautodeposit) · [`DoesBankTypeSupportMoneyTransfer`](#c_bankdoesbanktypesupportmoneytransfer) · [`FetchBankLockedReason`](#c_bankfetchbanklockedreason) · [`FetchDepositedMoney`](#c_bankfetchdepositedmoney) · [`FetchMaxNumBankTabs`](#c_bankfetchmaxnumbanktabs) · [`FetchNextPurchasableBankTabData`](#c_bankfetchnextpurchasablebanktabdata) · [`FetchNumPurchasedBankTabs`](#c_bankfetchnumpurchasedbanktabs) · [`FetchPurchasedBankTabData`](#c_bankfetchpurchasedbanktabdata) · [`FetchPurchasedBankTabIDs`](#c_bankfetchpurchasedbanktabids) · [`FetchViewableBankTypes`](#c_bankfetchviewablebanktypes) · [`HasMaxBankTabs`](#c_bankhasmaxbanktabs) · [`IsItemAllowedInBankType`](#c_bankisitemallowedinbanktype) · [`PurchaseBankTab`](#c_bankpurchasebanktab) · [`ShouldUsePlayerBagsInBank`](#c_bankshoulduseplayerbagsinbank) · [`UpdateBankTabSettings`](#c_bankupdatebanktabsettings) · [`WithdrawMoney`](#c_bankwithdrawmoney)

**Events:** [`BANKFRAME_CLOSED`](events-1.md#bankframe_closed) · [`BANKFRAME_OPENED`](events-1.md#bankframe_opened) · [`BANK_BAG_SLOT_FLAGS_UPDATED`](events-1.md#bank_bag_slot_flags_updated) · [`BANK_TABS_CHANGED`](events-1.md#bank_tabs_changed) · [`BANK_TAB_SETTINGS_UPDATED`](events-1.md#bank_tab_settings_updated) · [`PLAYERBANKSLOTS_CHANGED`](events-2.md#playerbankslots_changed) · [`PLAYER_ACCOUNT_BANK_TAB_SLOTS_CHANGED`](events-2.md#player_account_bank_tab_slots_changed)

**Types:** [`BankTabData`](#banktabdata) · [`Enum.BankLockedReason`](#enumbanklockedreason) · [`PurchasableBankTabData`](#purchasablebanktabdata)

## Functions

### C_Bank.AreAnyBankTypesViewable

```lua
areAnyBankTypesViewable = C_Bank.AreAnyBankTypesViewable()
```

| Returns | Type | Notes |
|---|---|---|
| `areAnyBankTypesViewable` | `bool` |  |

### C_Bank.AutoDepositItemsIntoBank

```lua
C_Bank.AutoDepositItemsIntoBank(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.BankBagTypeAndIDToInvSlot

```lua
slot? = C_Bank.BankBagTypeAndIDToInvSlot(bankType, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `slot` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanDepositMoney

```lua
canDepositMoney = C_Bank.CanDepositMoney(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `canDepositMoney` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanPurchaseBankTab

```lua
canPurchaseBankTab = C_Bank.CanPurchaseBankTab(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `canPurchaseBankTab` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanUseBank

```lua
canUseBank = C_Bank.CanUseBank(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `canUseBank` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanViewBank

```lua
canViewBank = C_Bank.CanViewBank(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `canViewBank` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanWithdrawMoney

```lua
canWithdrawMoney = C_Bank.CanWithdrawMoney(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `canWithdrawMoney` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CloseBankFrame

```lua
C_Bank.CloseBankFrame()
```

### C_Bank.DepositMoney

```lua
C_Bank.DepositMoney(bankType, amount)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |
| `amount` | `WOWMONEY` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.DoesBankTypeSupportAutoDeposit

```lua
doesBankTypeSupportAutoDeposit = C_Bank.DoesBankTypeSupportAutoDeposit(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `doesBankTypeSupportAutoDeposit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.DoesBankTypeSupportMoneyTransfer

```lua
doesBankTypeSupportMoneyTransfer = C_Bank.DoesBankTypeSupportMoneyTransfer(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `doesBankTypeSupportMoneyTransfer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchBankLockedReason

```lua
reason? = C_Bank.FetchBankLockedReason(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `reason` | [`BankLockedReason`](#enumbanklockedreason) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchDepositedMoney

```lua
amount = C_Bank.FetchDepositedMoney(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchMaxNumBankTabs

```lua
numPurchasedBankTabs = C_Bank.FetchMaxNumBankTabs(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `numPurchasedBankTabs` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchNextPurchasableBankTabData

```lua
nextPurchasableTabData? = C_Bank.FetchNextPurchasableBankTabData(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `nextPurchasableTabData` | [`PurchasableBankTabData`](#purchasablebanktabdata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchNumPurchasedBankTabs

```lua
numPurchasedBankTabs = C_Bank.FetchNumPurchasedBankTabs(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `numPurchasedBankTabs` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchPurchasedBankTabData

```lua
purchasedBankTabData = C_Bank.FetchPurchasedBankTabData(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `purchasedBankTabData` | `table`&lt;[`BankTabData`](#banktabdata)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchPurchasedBankTabIDs

```lua
purchasedBankTabIDs = C_Bank.FetchPurchasedBankTabIDs(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `purchasedBankTabIDs` | `table`&lt;[`BagIndex`](types.md#enumbagindex)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchViewableBankTypes

```lua
viewableBankTypes = C_Bank.FetchViewableBankTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `viewableBankTypes` | `table`&lt;[`BankType`](types.md#enumbanktype)&gt; |  |

### C_Bank.HasMaxBankTabs

```lua
hasMaxBankTabs = C_Bank.HasMaxBankTabs(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasMaxBankTabs` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.IsItemAllowedInBankType

```lua
isItemAllowedInBankType = C_Bank.IsItemAllowedInBankType(bankType, itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isItemAllowedInBankType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.PurchaseBankTab

```lua
C_Bank.PurchaseBankTab(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Bank.ShouldUsePlayerBagsInBank

```lua
shouldUsePlayerBagsInBank = C_Bank.ShouldUsePlayerBagsInBank()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldUsePlayerBagsInBank` | `bool` |  |

### C_Bank.UpdateBankTabSettings

```lua
C_Bank.UpdateBankTabSettings(bankType, tabID, tabName, tabIcon, depositFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |
| `tabID` | [`BagIndex`](types.md#enumbagindex) |  |
| `tabName` | `cstring` |  |
| `tabIcon` | `cstring` |  |
| `depositFlags` | [`BagSlotFlags`](types.md#enumbagslotflags) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.WithdrawMoney

```lua
C_Bank.WithdrawMoney(bankType, amount)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |
| `amount` | `WOWMONEY` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### BankTabData

Structure · from [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `bankType` | [`BankType`](types.md#enumbanktype) |  |
| `name` | `cstring` |  |
| `icon` | `fileID` |  |
| `depositFlags` | [`BagSlotFlags`](types.md#enumbagslotflags) |  |
| `tabCleanupConfirmation` | `cstring` |  |
| `tabNameEditBoxHeader` | `cstring` |  |

### Enum.BankLockedReason

Enumeration · from [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `NoAccountInventoryLock` | `1` |  |
| `BankDisabled` | `2` |  |
| `BankConversionFailed` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### PurchasableBankTabData

Structure · from [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `tabCost` | `BigUInteger` |  |
| `canAfford` | `bool` |  |
| `purchasePromptTitle` | `cstring` |  |
| `purchasePromptBody` | `cstring` |  |
| `purchasePromptConfirmation` | `cstring` |  |
