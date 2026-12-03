# C_CurrencyInfo

[API index](README.md)

Namespace · 43 functions on WoW Forever, 43 documented by Blizzard

Blizzard system [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua)

**Functions:** [`CanTransferCurrency`](#c_currencyinfocantransfercurrency) · [`DoesCurrentFilterRequireAccountCurrencyData`](#c_currencyinfodoescurrentfilterrequireaccountcurrencydata) · [`DoesWarModeBonusApply`](#c_currencyinfodoeswarmodebonusapply) · [`ExpandCurrencyList`](#c_currencyinfoexpandcurrencylist) · [`FetchCurrencyDataFromAccountCharacters`](#c_currencyinfofetchcurrencydatafromaccountcharacters) · [`FetchCurrencyTransferTransactions`](#c_currencyinfofetchcurrencytransfertransactions) · [`GetAzeriteCurrencyID`](#c_currencyinfogetazeritecurrencyid) · [`GetBackpackCurrencyInfo`](#c_currencyinfogetbackpackcurrencyinfo) · [`GetBasicCurrencyInfo`](#c_currencyinfogetbasiccurrencyinfo) · [`GetCoinIcon`](#c_currencyinfogetcoinicon) · [`GetCoinText`](#c_currencyinfogetcointext) · [`GetCoinTextureString`](#c_currencyinfogetcointexturestring) · [`GetCostToTransferCurrency`](#c_currencyinfogetcosttotransfercurrency) · [`GetCurrencyContainerInfo`](#c_currencyinfogetcurrencycontainerinfo) · [`GetCurrencyDescription`](#c_currencyinfogetcurrencydescription) · [`GetCurrencyFilter`](#c_currencyinfogetcurrencyfilter) · [`GetCurrencyIDFromLink`](#c_currencyinfogetcurrencyidfromlink) · [`GetCurrencyInfo`](#c_currencyinfogetcurrencyinfo) · [`GetCurrencyInfoFromLink`](#c_currencyinfogetcurrencyinfofromlink) · [`GetCurrencyLink`](#c_currencyinfogetcurrencylink) · [`GetCurrencyListInfo`](#c_currencyinfogetcurrencylistinfo) · [`GetCurrencyListLink`](#c_currencyinfogetcurrencylistlink) · [`GetCurrencyListSize`](#c_currencyinfogetcurrencylistsize) · [`GetDragonIslesSuppliesCurrencyID`](#c_currencyinfogetdragonislessuppliescurrencyid) · [`GetFactionGrantedByCurrency`](#c_currencyinfogetfactiongrantedbycurrency) · [`GetMaxTransferableAmountFromQuantity`](#c_currencyinfogetmaxtransferableamountfromquantity) · [`GetPlayerCurrencyCategoryInfo`](#c_currencyinfogetplayercurrencycategoryinfo) · [`GetWarResourcesCurrencyID`](#c_currencyinfogetwarresourcescurrencyid) · [`IsAccountCharacterCurrencyDataReady`](#c_currencyinfoisaccountcharactercurrencydataready) · [`IsAccountTransferableCurrency`](#c_currencyinfoisaccounttransferablecurrency) · [`IsAccountWideCurrency`](#c_currencyinfoisaccountwidecurrency) · [`IsCurrencyContainer`](#c_currencyinfoiscurrencycontainer) · [`IsCurrencyTransferInProgress`](#c_currencyinfoiscurrencytransferinprogress) · [`IsCurrencyTransferTransactionDataReady`](#c_currencyinfoiscurrencytransfertransactiondataready) · [`PickupCurrency`](#c_currencyinfopickupcurrency) · [`PlayerHasMaxQuantity`](#c_currencyinfoplayerhasmaxquantity) · [`PlayerHasMaxWeeklyQuantity`](#c_currencyinfoplayerhasmaxweeklyquantity) · [`RequestCurrencyDataForAccountCharacters`](#c_currencyinforequestcurrencydataforaccountcharacters) · [`RequestCurrencyFromAccountCharacter`](#c_currencyinforequestcurrencyfromaccountcharacter) · [`SetCurrencyBackpack`](#c_currencyinfosetcurrencybackpack) · [`SetCurrencyBackpackByID`](#c_currencyinfosetcurrencybackpackbyid) · [`SetCurrencyFilter`](#c_currencyinfosetcurrencyfilter) · [`SetCurrencyUnused`](#c_currencyinfosetcurrencyunused)

**Events:** [`ACCOUNT_CHARACTER_CURRENCY_DATA_RECEIVED`](events-1.md#account_character_currency_data_received) · [`ACCOUNT_MONEY`](events-1.md#account_money) · [`CURRENCY_DISPLAY_UPDATE`](events-1.md#currency_display_update) · [`CURRENCY_TRANSFER_FAILED`](events-1.md#currency_transfer_failed) · [`CURRENCY_TRANSFER_INITIATED`](events-1.md#currency_transfer_initiated) · [`CURRENCY_TRANSFER_LOG_UPDATE`](events-1.md#currency_transfer_log_update) · [`CURRENCY_TRANSFER_SUCCESS`](events-1.md#currency_transfer_success) · [`PLAYER_MONEY`](events-2.md#player_money)

**Types:** [`BackpackCurrencyInfo`](#backpackcurrencyinfo) · [`CharacterCurrencyData`](#charactercurrencydata) · [`CurrencyDisplayInfo`](#currencydisplayinfo) · [`CurrencyInfo`](#currencyinfo) · [`CurrencyTransferTransaction`](#currencytransfertransaction) · [`PlayerCurrencyCategoryInfo`](#playercurrencycategoryinfo)

## Functions

### C_CurrencyInfo.CanTransferCurrency

```lua
canTransferCurrency, failureReason? = C_CurrencyInfo.CanTransferCurrency(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canTransferCurrency` | `bool` |  |
| `failureReason` | [`AccountCurrencyTransferResult`](types.md#enumaccountcurrencytransferresult) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.DoesCurrentFilterRequireAccountCurrencyData

```lua
doesCurrentFilterRequireAccountCurrencyData = C_CurrencyInfo.DoesCurrentFilterRequireAccountCurrencyData()
```

| Returns | Type | Notes |
|---|---|---|
| `doesCurrentFilterRequireAccountCurrencyData` | `bool` |  |

### C_CurrencyInfo.DoesWarModeBonusApply

```lua
warModeApplies?, limitOncePerTooltip? = C_CurrencyInfo.DoesWarModeBonusApply(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `warModeApplies` | `bool` | nilable |
| `limitOncePerTooltip` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.ExpandCurrencyList

```lua
C_CurrencyInfo.ExpandCurrencyList(index, expand)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `expand` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.FetchCurrencyDataFromAccountCharacters

```lua
accountCurrencyData = C_CurrencyInfo.FetchCurrencyDataFromAccountCharacters(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `accountCurrencyData` | `table`&lt;[`CharacterCurrencyData`](#charactercurrencydata)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.FetchCurrencyTransferTransactions

```lua
currencyTransferTransactions = C_CurrencyInfo.FetchCurrencyTransferTransactions()
```

| Returns | Type | Notes |
|---|---|---|
| `currencyTransferTransactions` | `table`&lt;[`CurrencyTransferTransaction`](#currencytransfertransaction)&gt; |  |

### C_CurrencyInfo.GetAzeriteCurrencyID

```lua
azeriteCurrencyID = C_CurrencyInfo.GetAzeriteCurrencyID()
```

| Returns | Type | Notes |
|---|---|---|
| `azeriteCurrencyID` | `number` |  |

### C_CurrencyInfo.GetBackpackCurrencyInfo

```lua
info = C_CurrencyInfo.GetBackpackCurrencyInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`BackpackCurrencyInfo`](#backpackcurrencyinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetBasicCurrencyInfo

```lua
info = C_CurrencyInfo.GetBasicCurrencyInfo(currencyType, quantity?)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `quantity` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CurrencyDisplayInfo`](#currencydisplayinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCoinIcon

```lua
result = C_CurrencyInfo.GetCoinIcon(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCoinText

```lua
result = C_CurrencyInfo.GetCoinText(amount, separator)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |
| `separator` | `cstring` | default `", "` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCoinTextureString

```lua
result = C_CurrencyInfo.GetCoinTextureString(amount, fontHeight)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |
| `fontHeight` | `number` | default `14` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCostToTransferCurrency

```lua
totalQuantityConsumed? = C_CurrencyInfo.GetCostToTransferCurrency(currencyID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `totalQuantityConsumed` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyContainerInfo

```lua
info = C_CurrencyInfo.GetCurrencyContainerInfo(currencyType, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `quantity` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CurrencyDisplayInfo`](#currencydisplayinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyDescription

```lua
description = C_CurrencyInfo.GetCurrencyDescription(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyFilter

```lua
filterType = C_CurrencyInfo.GetCurrencyFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `filterType` | [`CurrencyFilterType`](types.md#enumcurrencyfiltertype) |  |

### C_CurrencyInfo.GetCurrencyIDFromLink

```lua
currencyID = C_CurrencyInfo.GetCurrencyIDFromLink(currencyLink)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyLink` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyInfo

```lua
info = C_CurrencyInfo.GetCurrencyInfo(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CurrencyInfo`](#currencyinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyInfoFromLink

```lua
info = C_CurrencyInfo.GetCurrencyInfoFromLink(link)
```

| Argument | Type | Notes |
|---|---|---|
| `link` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CurrencyInfo`](#currencyinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyLink

```lua
link = C_CurrencyInfo.GetCurrencyLink(type, amount?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |
| `amount` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyListInfo

```lua
info = C_CurrencyInfo.GetCurrencyListInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CurrencyInfo`](#currencyinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyListLink

```lua
link = C_CurrencyInfo.GetCurrencyListLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyListSize

```lua
currencyListSize = C_CurrencyInfo.GetCurrencyListSize()
```

| Returns | Type | Notes |
|---|---|---|
| `currencyListSize` | `number` |  |

### C_CurrencyInfo.GetDragonIslesSuppliesCurrencyID

```lua
dragonIslesSuppliesCurrencyID = C_CurrencyInfo.GetDragonIslesSuppliesCurrencyID()
```

| Returns | Type | Notes |
|---|---|---|
| `dragonIslesSuppliesCurrencyID` | `number` |  |

### C_CurrencyInfo.GetFactionGrantedByCurrency

```lua
factionID? = C_CurrencyInfo.GetFactionGrantedByCurrency(currencyID)
```

Gets the faction ID for currency that is immediately converted into reputation with that faction instead.

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `factionID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetMaxTransferableAmountFromQuantity

```lua
maxTransferableAmount? = C_CurrencyInfo.GetMaxTransferableAmountFromQuantity(currencyID, requestedQuantity)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `requestedQuantity` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `maxTransferableAmount` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetPlayerCurrencyCategoryInfo

```lua
info = C_CurrencyInfo.GetPlayerCurrencyCategoryInfo(categoryID, includeAccountWide)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `includeAccountWide` | `bool` | default `true` |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PlayerCurrencyCategoryInfo`](#playercurrencycategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetWarResourcesCurrencyID

```lua
warResourceCurrencyID = C_CurrencyInfo.GetWarResourcesCurrencyID()
```

| Returns | Type | Notes |
|---|---|---|
| `warResourceCurrencyID` | `number` |  |

### C_CurrencyInfo.IsAccountCharacterCurrencyDataReady

```lua
isReady = C_CurrencyInfo.IsAccountCharacterCurrencyDataReady()
```

| Returns | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

### C_CurrencyInfo.IsAccountTransferableCurrency

```lua
isAccountTransferableCurrency = C_CurrencyInfo.IsAccountTransferableCurrency(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAccountTransferableCurrency` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.IsAccountWideCurrency

```lua
isAccountWideCurrency = C_CurrencyInfo.IsAccountWideCurrency(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAccountWideCurrency` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.IsCurrencyContainer

```lua
isCurrencyContainer = C_CurrencyInfo.IsCurrencyContainer(currencyID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCurrencyContainer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.IsCurrencyTransferInProgress

```lua
currencyTransferInProgress = C_CurrencyInfo.IsCurrencyTransferInProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `currencyTransferInProgress` | `bool` |  |

### C_CurrencyInfo.IsCurrencyTransferTransactionDataReady

```lua
isReady = C_CurrencyInfo.IsCurrencyTransferTransactionDataReady()
```

| Returns | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

### C_CurrencyInfo.PickupCurrency

```lua
C_CurrencyInfo.PickupCurrency(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.PlayerHasMaxQuantity

```lua
hasMaxQuantity = C_CurrencyInfo.PlayerHasMaxQuantity(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasMaxQuantity` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.PlayerHasMaxWeeklyQuantity

```lua
hasMaxWeeklyQuantity = C_CurrencyInfo.PlayerHasMaxWeeklyQuantity(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasMaxWeeklyQuantity` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.RequestCurrencyDataForAccountCharacters

```lua
C_CurrencyInfo.RequestCurrencyDataForAccountCharacters()
```

### C_CurrencyInfo.RequestCurrencyFromAccountCharacter

```lua
C_CurrencyInfo.RequestCurrencyFromAccountCharacter(sourceCharacterGUID, currencyID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceCharacterGUID` | `WOWGUID` |  |
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.SetCurrencyBackpack

```lua
C_CurrencyInfo.SetCurrencyBackpack(index, backpack)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `backpack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.SetCurrencyBackpackByID

```lua
C_CurrencyInfo.SetCurrencyBackpackByID(currencyType, backpack)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `backpack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.SetCurrencyFilter

```lua
C_CurrencyInfo.SetCurrencyFilter(filterType)
```

| Argument | Type | Notes |
|---|---|---|
| `filterType` | [`CurrencyFilterType`](types.md#enumcurrencyfiltertype) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.SetCurrencyUnused

```lua
C_CurrencyInfo.SetCurrencyUnused(index, unused)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `unused` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### BackpackCurrencyInfo

Structure · from [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `quantity` | `number` |  |
| `iconFileID` | `fileID` |  |
| `currencyTypesID` | `number` |  |

### CharacterCurrencyData

Structure · from [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |
| `characterName` | `string` |  |
| `fullCharacterName` | `string` |  |
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

### CurrencyDisplayInfo

Structure · from [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
| `icon` | `number` |  |
| `quality` | `number` |  |
| `displayAmount` | `number` |  |
| `actualAmount` | `number` |  |

### CurrencyInfo

Structure · from [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `currencyID` | `number` |  |
| `isHeader` | `bool` |  |
| `isHeaderExpanded` | `bool` |  |
| `currencyListDepth` | `number` |  |
| `isTypeUnused` | `bool` |  |
| `isShowInBackpack` | `bool` |  |
| `quantity` | `number` |  |
| `trackedQuantity` | `number` |  |
| `iconFileID` | `fileID` |  |
| `maxQuantity` | `number` |  |
| `canEarnPerWeek` | `bool` |  |
| `quantityEarnedThisWeek` | `number` |  |
| `isTradeable` | `bool` |  |
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |
| `maxWeeklyQuantity` | `number` |  |
| `totalEarned` | `number` |  |
| `discovered` | `bool` |  |
| `useTotalEarnedForMaxQty` | `bool` |  |
| `isAccountWide` | `bool` |  |
| `isAccountTransferable` | `bool` |  |
| `transferPercentage` | `number` | nilable |
| `rechargingCycleDurationMS` | `number` |  |
| `rechargingAmountPerCycle` | `number` |  |

### CurrencyTransferTransaction

Structure · from [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `sourceCharacterGUID` | `WOWGUID` |  |
| `sourceCharacterName` | `string` | default `""` |
| `fullSourceCharacterName` | `string` | default `""` |
| `destinationCharacterGUID` | `WOWGUID` |  |
| `destinationCharacterName` | `string` | default `""` |
| `fullDestinationCharacterName` | `string` | default `""` |
| `currencyType` | `number` |  |
| `quantityTransferred` | `number` |  |
| `totalQuantityConsumed` | `number` |  |
| `timestamp` | `time_t` |  |

### PlayerCurrencyCategoryInfo

Structure · from [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `categoryName` | `cstring` |  |
| `currencyTypes` | `table`&lt;`number`&gt; |  |
| `childCategories` | `table`&lt;`number`&gt; |  |
