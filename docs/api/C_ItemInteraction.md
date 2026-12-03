# C_ItemInteraction

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [ItemInteractionUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemInteractionUIDocumentation.lua)

**Functions:** [`ClearPendingItem`](#c_iteminteractionclearpendingitem) · [`CloseUI`](#c_iteminteractioncloseui) · [`GetChargeInfo`](#c_iteminteractiongetchargeinfo) · [`GetItemConversionCurrencyCost`](#c_iteminteractiongetitemconversioncurrencycost) · [`GetItemInteractionInfo`](#c_iteminteractiongetiteminteractioninfo) · [`GetItemInteractionSpellId`](#c_iteminteractiongetiteminteractionspellid) · [`InitializeFrame`](#c_iteminteractioninitializeframe) · [`PerformItemInteraction`](#c_iteminteractionperformiteminteraction) · [`Reset`](#c_iteminteractionreset) · [`SetPendingItem`](#c_iteminteractionsetpendingitem)

**Events:** [`ITEM_INTERACTION_CHARGE_INFO_UPDATED`](events-2.md#item_interaction_charge_info_updated) · [`ITEM_INTERACTION_ITEM_SELECTION_UPDATED`](events-2.md#item_interaction_item_selection_updated)

**Types:** [`ConversionCurrencyCost`](#conversioncurrencycost) · [`ItemInteractionChargeInfo`](#iteminteractionchargeinfo) · [`ItemInteractionFrameInfo`](#iteminteractionframeinfo)

## Functions

### C_ItemInteraction.ClearPendingItem

```lua
C_ItemInteraction.ClearPendingItem()
```

### C_ItemInteraction.CloseUI

```lua
C_ItemInteraction.CloseUI()
```

### C_ItemInteraction.GetChargeInfo

```lua
chargeInfo = C_ItemInteraction.GetChargeInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `chargeInfo` | [`ItemInteractionChargeInfo`](#iteminteractionchargeinfo) |  |

### C_ItemInteraction.GetItemConversionCurrencyCost

```lua
conversionCost = C_ItemInteraction.GetItemConversionCurrencyCost(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `conversionCost` | [`ConversionCurrencyCost`](#conversioncurrencycost) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemInteraction.GetItemInteractionInfo

```lua
info? = C_ItemInteraction.GetItemInteractionInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ItemInteractionFrameInfo`](#iteminteractionframeinfo) | nilable |

### C_ItemInteraction.GetItemInteractionSpellId

```lua
spellId = C_ItemInteraction.GetItemInteractionSpellId()
```

| Returns | Type | Notes |
|---|---|---|
| `spellId` | `number` |  |

### C_ItemInteraction.InitializeFrame

```lua
C_ItemInteraction.InitializeFrame()
```

### C_ItemInteraction.PerformItemInteraction

```lua
C_ItemInteraction.PerformItemInteraction()
```

Flags: `HasRestrictions`

### C_ItemInteraction.Reset

```lua
C_ItemInteraction.Reset()
```

### C_ItemInteraction.SetPendingItem

```lua
success = C_ItemInteraction.SetPendingItem(item?)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ConversionCurrencyCost

Structure · from [ItemInteractionUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemInteractionUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `amount` | `number` |  |

### ItemInteractionChargeInfo

Structure · from [ItemInteractionUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemInteractionUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `newChargeAmount` | `number` |  |
| `rechargeRate` | `number` |  |
| `timeToNextCharge` | `number` |  |

### ItemInteractionFrameInfo

Structure · from [ItemInteractionUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemInteractionUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `openSoundKitID` | `number` |  |
| `closeSoundKitID` | `number` |  |
| `titleText` | `string` |  |
| `tutorialText` | `string` |  |
| `buttonText` | `string` |  |
| `interactionType` | [`UIItemInteractionType`](types-2.md#enumuiiteminteractiontype) |  |
| `flags` | [`UIItemInteractionFlags`](types-2.md#enumuiiteminteractionflags) |  |
| `description` | `string` | nilable |
| `buttonTooltip` | `string` | nilable |
| `confirmationDescription` | `string` | nilable |
| `slotTooltip` | `string` | nilable |
| `cost` | `number` | nilable |
| `currencyTypeId` | `number` | nilable |
| `dropInSlotSoundKitId` | `number` | nilable |
