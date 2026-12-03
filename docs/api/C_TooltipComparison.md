# C_TooltipComparison

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [TooltipComparison](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TooltipComparisonDocumentation.lua)

**Functions:** [`CompareItem`](#c_tooltipcomparisoncompareitem) · [`GetItemComparisonDelta`](#c_tooltipcomparisongetitemcomparisondelta) · [`GetItemComparisonInfo`](#c_tooltipcomparisongetitemcomparisoninfo)

**Events:** [`TOOLTIP_SHOW_ITEM_COMPARISON`](events-2.md#tooltip_show_item_comparison)

**Types:** [`Enum.TooltipComparisonMethod`](#enumtooltipcomparisonmethod) · [`TooltipItemComparisonInfo`](#tooltipitemcomparisoninfo)

## Functions

### C_TooltipComparison.CompareItem

```lua
C_TooltipComparison.CompareItem(comparisonItem, tooltip, anchorFrame?)
```

| Argument | Type | Notes |
|---|---|---|
| `comparisonItem` | `TooltipComparisonItem` |  |
| `tooltip` | `Tooltip` |  |
| `anchorFrame` | `SimpleFrame` | optional |

Flags: `IsProtectedFunction` `SecretArguments=AllowedWhenUntainted`

### C_TooltipComparison.GetItemComparisonDelta

```lua
lines = C_TooltipComparison.GetItemComparisonDelta(comparisonItem, equippedItem, pairedItem?, addPairedStats?)
```

| Argument | Type | Notes |
|---|---|---|
| `comparisonItem` | `TooltipComparisonItem` |  |
| `equippedItem` | `TooltipComparisonItem` |  |
| `pairedItem` | `TooltipComparisonItem` | optional |
| `addPairedStats` | `bool` | optional; Whether the paired item's stats are added or subtracted |

| Returns | Type | Notes |
|---|---|---|
| `lines` | `table`&lt;`string`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TooltipComparison.GetItemComparisonInfo

```lua
info = C_TooltipComparison.GetItemComparisonInfo(comparisonItem)
```

| Argument | Type | Notes |
|---|---|---|
| `comparisonItem` | `TooltipComparisonItem` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`TooltipItemComparisonInfo`](#tooltipitemcomparisoninfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.TooltipComparisonMethod

Enumeration · from [TooltipComparison](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TooltipComparisonDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Single` | `0` |  |
| `WithBothHands` | `1` |  |
| `WithBagMainHandItem` | `2` |  |
| `WithBagOffHandItem` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### TooltipItemComparisonInfo

Structure · from [TooltipComparison](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TooltipComparisonDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `method` | [`TooltipComparisonMethod`](#enumtooltipcomparisonmethod) | default `"Single"` |
| `item` | `TooltipComparisonItem` |  |
| `additionalItems` | `table`&lt;`TooltipComparisonItem`&gt; |  |
