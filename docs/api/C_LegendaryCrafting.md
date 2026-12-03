# C_LegendaryCrafting

[API index](README.md)

Namespace · 20 functions on WoW Forever, 20 documented by Blizzard

Blizzard system [LegendaryCrafting](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LegendaryCraftingDocumentation.lua)

**Functions:** [`CloseRuneforgeInteraction`](#c_legendarycraftingcloseruneforgeinteraction) · [`CraftRuneforgeLegendary`](#c_legendarycraftingcraftruneforgelegendary) · [`GetRuneforgeItemPreviewInfo`](#c_legendarycraftinggetruneforgeitempreviewinfo) · [`GetRuneforgeLegendaryComponentInfo`](#c_legendarycraftinggetruneforgelegendarycomponentinfo) · [`GetRuneforgeLegendaryCost`](#c_legendarycraftinggetruneforgelegendarycost) · [`GetRuneforgeLegendaryCraftSpellID`](#c_legendarycraftinggetruneforgelegendarycraftspellid) · [`GetRuneforgeLegendaryCurrencies`](#c_legendarycraftinggetruneforgelegendarycurrencies) · [`GetRuneforgeLegendaryUpgradeCost`](#c_legendarycraftinggetruneforgelegendaryupgradecost) · [`GetRuneforgeModifierInfo`](#c_legendarycraftinggetruneforgemodifierinfo) · [`GetRuneforgeModifiers`](#c_legendarycraftinggetruneforgemodifiers) · [`GetRuneforgePowerInfo`](#c_legendarycraftinggetruneforgepowerinfo) · [`GetRuneforgePowers`](#c_legendarycraftinggetruneforgepowers) · [`GetRuneforgePowersByClassSpecAndCovenant`](#c_legendarycraftinggetruneforgepowersbyclassspecandcovenant) · [`GetRuneforgePowerSlots`](#c_legendarycraftinggetruneforgepowerslots) · [`IsRuneforgeLegendary`](#c_legendarycraftingisruneforgelegendary) · [`IsRuneforgeLegendaryMaxLevel`](#c_legendarycraftingisruneforgelegendarymaxlevel) · [`IsUpgradeItemValidForRuneforgeLegendary`](#c_legendarycraftingisupgradeitemvalidforruneforgelegendary) · [`IsValidRuneforgeBaseItem`](#c_legendarycraftingisvalidruneforgebaseitem) · [`MakeRuneforgeCraftDescription`](#c_legendarycraftingmakeruneforgecraftdescription) · [`UpgradeRuneforgeLegendary`](#c_legendarycraftingupgraderuneforgelegendary)

**Events:** [`NEW_RUNEFORGE_POWER_ADDED`](events-2.md#new_runeforge_power_added) · [`RUNEFORGE_LEGENDARY_CRAFTING_CLOSED`](events-2.md#runeforge_legendary_crafting_closed) · [`RUNEFORGE_LEGENDARY_CRAFTING_OPENED`](events-2.md#runeforge_legendary_crafting_opened) · [`RUNEFORGE_POWER_INFO_UPDATED`](events-2.md#runeforge_power_info_updated)

## Functions

### C_LegendaryCrafting.CloseRuneforgeInteraction

```lua
C_LegendaryCrafting.CloseRuneforgeInteraction()
```

### C_LegendaryCrafting.CraftRuneforgeLegendary

```lua
C_LegendaryCrafting.CraftRuneforgeLegendary(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | [`RuneforgeLegendaryCraftDescription`](types-2.md#runeforgelegendarycraftdescription) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeItemPreviewInfo

```lua
info? = C_LegendaryCrafting.GetRuneforgeItemPreviewInfo(baseItem, runeforgePowerID?, modifiers?)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation` (`ItemLocationMixin`) |  |
| `runeforgePowerID` | `number` | optional |
| `modifiers` | `table`&lt;`number`&gt; | optional |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`RuneforgeItemPreviewInfo`](types-2.md#runeforgeitempreviewinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeLegendaryComponentInfo

```lua
componentInfo = C_LegendaryCrafting.GetRuneforgeLegendaryComponentInfo(runeforgeLegendary)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `componentInfo` | [`RuneforgeLegendaryComponentInfo`](types-2.md#runeforgelegendarycomponentinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeLegendaryCost

```lua
cost = C_LegendaryCrafting.GetRuneforgeLegendaryCost(baseItem)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `cost` | `table`&lt;[`CurrencyCost`](types.md#currencycost)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeLegendaryCraftSpellID

```lua
spellID = C_LegendaryCrafting.GetRuneforgeLegendaryCraftSpellID()
```

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

### C_LegendaryCrafting.GetRuneforgeLegendaryCurrencies

```lua
currencies = C_LegendaryCrafting.GetRuneforgeLegendaryCurrencies()
```

| Returns | Type | Notes |
|---|---|---|
| `currencies` | `table`&lt;`number`&gt; |  |

### C_LegendaryCrafting.GetRuneforgeLegendaryUpgradeCost

```lua
cost = C_LegendaryCrafting.GetRuneforgeLegendaryUpgradeCost(runeforgeLegendary, upgradeItem)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation` (`ItemLocationMixin`) |  |
| `upgradeItem` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `cost` | `table`&lt;[`CurrencyCost`](types.md#currencycost)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeModifierInfo

```lua
name, description = C_LegendaryCrafting.GetRuneforgeModifierInfo(baseItem, powerID?, addedModifierIndex, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation` (`ItemLocationMixin`) |  |
| `powerID` | `number` | optional |
| `addedModifierIndex` | `luaIndex` |  |
| `modifiers` | `table`&lt;`number`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `table`&lt;`string`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgeModifiers

```lua
modifiedReagentItemIDs = C_LegendaryCrafting.GetRuneforgeModifiers()
```

| Returns | Type | Notes |
|---|---|---|
| `modifiedReagentItemIDs` | `table`&lt;`number`&gt; |  |

### C_LegendaryCrafting.GetRuneforgePowerInfo

```lua
power = C_LegendaryCrafting.GetRuneforgePowerInfo(runeforgePowerID)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgePowerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `power` | [`RuneforgePower`](types-2.md#runeforgepower) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgePowers

```lua
primaryRuneforgePowerIDs, otherRuneforgePowerIDs = C_LegendaryCrafting.GetRuneforgePowers(baseItem?, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation` (`ItemLocationMixin`) | optional |
| `filter` | [`RuneforgePowerFilter`](types-2.md#enumruneforgepowerfilter) | optional |

| Returns | Type | Notes |
|---|---|---|
| `primaryRuneforgePowerIDs` | `table`&lt;`number`&gt; |  |
| `otherRuneforgePowerIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgePowersByClassSpecAndCovenant

```lua
runeforgePowerIDs = C_LegendaryCrafting.GetRuneforgePowersByClassSpecAndCovenant(classID?, specID?, covenantID?, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` | optional |
| `specID` | `number` | optional |
| `covenantID` | `number` | optional |
| `filter` | [`RuneforgePowerFilter`](types-2.md#enumruneforgepowerfilter) | optional |

| Returns | Type | Notes |
|---|---|---|
| `runeforgePowerIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.GetRuneforgePowerSlots

```lua
slotNames = C_LegendaryCrafting.GetRuneforgePowerSlots(runeforgePowerID)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgePowerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `slotNames` | `table`&lt;`cstring`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.IsRuneforgeLegendary

```lua
isRuneforgeLegendary = C_LegendaryCrafting.IsRuneforgeLegendary(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isRuneforgeLegendary` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.IsRuneforgeLegendaryMaxLevel

```lua
isMaxLevel = C_LegendaryCrafting.IsRuneforgeLegendaryMaxLevel(runeforgeLegendary)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isMaxLevel` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.IsUpgradeItemValidForRuneforgeLegendary

```lua
isValid = C_LegendaryCrafting.IsUpgradeItemValidForRuneforgeLegendary(runeforgeLegendary, upgradeItem)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation` (`ItemLocationMixin`) |  |
| `upgradeItem` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.IsValidRuneforgeBaseItem

```lua
isValid = C_LegendaryCrafting.IsValidRuneforgeBaseItem(baseItem)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.MakeRuneforgeCraftDescription

```lua
description = C_LegendaryCrafting.MakeRuneforgeCraftDescription(baseItem, runeforgePowerID, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation` (`ItemLocationMixin`) |  |
| `runeforgePowerID` | `number` |  |
| `modifiers` | `table`&lt;`number`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | [`RuneforgeLegendaryCraftDescription`](types-2.md#runeforgelegendarycraftdescription) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LegendaryCrafting.UpgradeRuneforgeLegendary

```lua
C_LegendaryCrafting.UpgradeRuneforgeLegendary(runeforgeLegendary, upgradeItem)
```

| Argument | Type | Notes |
|---|---|---|
| `runeforgeLegendary` | `ItemLocation` (`ItemLocationMixin`) |  |
| `upgradeItem` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
