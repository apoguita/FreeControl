# C_SpellBook

[API index](README.md)

Namespace · 51 functions on WoW Forever, 51 documented by Blizzard

Blizzard system [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua)

**Functions:** [`AbortSpellIntro`](#c_spellbookabortspellintro) · [`CastSpellBookItem`](#c_spellbookcastspellbookitem) · [`ContainsAnyDisenchantSpell`](#c_spellbookcontainsanydisenchantspell) · [`FindBaseSpellByID`](#c_spellbookfindbasespellbyid) · [`FindFlyoutSlotBySpellID`](#c_spellbookfindflyoutslotbyspellid) · [`FindSpellBookSlotForSpell`](#c_spellbookfindspellbookslotforspell) · [`FindSpellOverrideByID`](#c_spellbookfindspelloverridebyid) · [`GetClassSkillLineInfo`](#c_spellbookgetclassskilllineinfo) · [`GetCurrentLevelSpells`](#c_spellbookgetcurrentlevelspells) · [`GetNumSpellBookSkillLines`](#c_spellbookgetnumspellbookskilllines) · [`GetSkillLineIndexByID`](#c_spellbookgetskilllineindexbyid) · [`GetSpellBookItemAutoCast`](#c_spellbookgetspellbookitemautocast) · [`GetSpellBookItemCastCount`](#c_spellbookgetspellbookitemcastcount) · [`GetSpellBookItemChargeDuration`](#c_spellbookgetspellbookitemchargeduration) · [`GetSpellBookItemCharges`](#c_spellbookgetspellbookitemcharges) · [`GetSpellBookItemCooldown`](#c_spellbookgetspellbookitemcooldown) · [`GetSpellBookItemCooldownDuration`](#c_spellbookgetspellbookitemcooldownduration) · [`GetSpellBookItemDescription`](#c_spellbookgetspellbookitemdescription) · [`GetSpellBookItemInfo`](#c_spellbookgetspellbookiteminfo) · [`GetSpellBookItemLevelLearned`](#c_spellbookgetspellbookitemlevellearned) · [`GetSpellBookItemLink`](#c_spellbookgetspellbookitemlink) · [`GetSpellBookItemLossOfControlCooldownDuration`](#c_spellbookgetspellbookitemlossofcontrolcooldownduration) · [`GetSpellBookItemLossOfControlCooldownInfo`](#c_spellbookgetspellbookitemlossofcontrolcooldowninfo) · [`GetSpellBookItemName`](#c_spellbookgetspellbookitemname) · [`GetSpellBookItemPowerCost`](#c_spellbookgetspellbookitempowercost) · [`GetSpellBookItemSkillLineIndex`](#c_spellbookgetspellbookitemskilllineindex) · [`GetSpellBookItemTexture`](#c_spellbookgetspellbookitemtexture) · [`GetSpellBookItemTradeSkillLink`](#c_spellbookgetspellbookitemtradeskilllink) · [`GetSpellBookItemType`](#c_spellbookgetspellbookitemtype) · [`GetSpellBookSkillLineInfo`](#c_spellbookgetspellbookskilllineinfo) · [`HasPetSpells`](#c_spellbookhaspetspells) · [`IsAutoAttackSpellBookItem`](#c_spellbookisautoattackspellbookitem) · [`IsClassTalentSpellBookItem`](#c_spellbookisclasstalentspellbookitem) · [`IsPvPTalentSpellBookItem`](#c_spellbookispvptalentspellbookitem) · [`IsRangedAutoAttackSpellBookItem`](#c_spellbookisrangedautoattackspellbookitem) · [`IsSpellBookItemHarmful`](#c_spellbookisspellbookitemharmful) · [`IsSpellBookItemHelpful`](#c_spellbookisspellbookitemhelpful) · [`IsSpellBookItemInRange`](#c_spellbookisspellbookiteminrange) · [`IsSpellBookItemLooseFlyoutMember`](#c_spellbookisspellbookitemlooseflyoutmember) · [`IsSpellBookItemLowRank`](#c_spellbookisspellbookitemlowrank) · [`IsSpellBookItemOffSpec`](#c_spellbookisspellbookitemoffspec) · [`IsSpellBookItemPassive`](#c_spellbookisspellbookitempassive) · [`IsSpellBookItemUsable`](#c_spellbookisspellbookitemusable) · [`IsSpellInSpellBook`](#c_spellbookisspellinspellbook) · [`IsSpellKnown`](#c_spellbookisspellknown) · [`IsSpellKnownOrInSpellBook`](#c_spellbookisspellknownorinspellbook) · [`PickupSpellBookItem`](#c_spellbookpickupspellbookitem) · [`SetBarSlotFromIntro`](#c_spellbooksetbarslotfromintro) · [`SetSpellBookItemAutoCastEnabled`](#c_spellbooksetspellbookitemautocastenabled) · [`SpellBookItemHasRange`](#c_spellbookspellbookitemhasrange) · [`ToggleSpellBookItemAutoCast`](#c_spellbooktogglespellbookitemautocast)

**Events:** [`CURRENT_SPELL_CAST_CHANGED`](events-1.md#current_spell_cast_changed) · [`LEARNED_SPELL_IN_SKILL_LINE`](events-2.md#learned_spell_in_skill_line) · [`MAX_SPELL_START_RECOVERY_OFFSET_CHANGED`](events-2.md#max_spell_start_recovery_offset_changed) · [`PLAYER_TOTEM_UPDATE`](events-2.md#player_totem_update) · [`SPELLS_CHANGED`](events-2.md#spells_changed) · [`SPELL_FLYOUT_UPDATE`](events-2.md#spell_flyout_update) · [`SPELL_PUSHED_TO_ACTIONBAR`](events-2.md#spell_pushed_to_actionbar) · [`SPELL_PUSHED_TO_FLYOUT_ON_ACTIONBAR`](events-2.md#spell_pushed_to_flyout_on_actionbar) · [`SPELL_UPDATE_CHARGES`](events-2.md#spell_update_charges) · [`SPELL_UPDATE_COOLDOWN`](events-2.md#spell_update_cooldown) · [`SPELL_UPDATE_ICON`](events-2.md#spell_update_icon) · [`SPELL_UPDATE_USABLE`](events-2.md#spell_update_usable) · [`SPELL_UPDATE_USES`](events-2.md#spell_update_uses) · [`START_AUTOREPEAT_SPELL`](events-2.md#start_autorepeat_spell) · [`STOP_AUTOREPEAT_SPELL`](events-2.md#stop_autorepeat_spell) · [`UPDATE_SHAPESHIFT_COOLDOWN`](events-2.md#update_shapeshift_cooldown) · [`UPDATE_SHAPESHIFT_FORM`](events-2.md#update_shapeshift_form) · [`UPDATE_SHAPESHIFT_FORMS`](events-2.md#update_shapeshift_forms) · [`UPDATE_SHAPESHIFT_USABLE`](events-2.md#update_shapeshift_usable)

**Types:** [`SpellBookItemInfo`](#spellbookiteminfo) · [`SpellBookSkillLineInfo`](#spellbookskilllineinfo)

## Functions

### C_SpellBook.AbortSpellIntro

```lua
C_SpellBook.AbortSpellIntro(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.CastSpellBookItem

```lua
C_SpellBook.CastSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank, targetSelf)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |
| `targetSelf` | `bool` | default `false`; If true, spell will target the current player; Otherwise, targets the player's current target |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.ContainsAnyDisenchantSpell

```lua
contains = C_SpellBook.ContainsAnyDisenchantSpell()
```

Returns true if player knows any Disenchant spells

| Returns | Type | Notes |
|---|---|---|
| `contains` | `bool` |  |

### C_SpellBook.FindBaseSpellByID

```lua
baseSpellID? = C_SpellBook.FindBaseSpellByID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `baseSpellID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.FindFlyoutSlotBySpellID

```lua
flyoutSlot = C_SpellBook.FindFlyoutSlotBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `flyoutSlot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.FindSpellBookSlotForSpell

```lua
spellBookItemSlotIndex, spellBookItemSpellBank = C_SpellBook.FindSpellBookSlotForSpell(spellIdentifier, includeHidden, includeFlyouts, includeFutureSpells, includeOffSpec)
```

If found, returns the first slot position of a SpellBookItem matching the specified spell and criteria

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `includeHidden` | `bool` | default `false`; If true, search includes SpellBookItems that are hidden from the SpellBook UI (ex: spells that have been replaced, are also in a Flyout, etc) |
| `includeFlyouts` | `bool` | default `true`; If true, search includes Flyout SpellBookItems containing the specified spell |
| `includeFutureSpells` | `bool` | default `false`; If true, search includes SpellBookItems for spells that have not yet been learned |
| `includeOffSpec` | `bool` | default `false`; If true, search includes SpellBookItems belonging to non-active specializations; If spell is in active and inactive spec, the active spec slot will always be returned |

| Returns | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.FindSpellOverrideByID

```lua
overrideSpellID? = C_SpellBook.FindSpellOverrideByID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `overrideSpellID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetClassSkillLineInfo

```lua
skillLineInfo = C_SpellBook.GetClassSkillLineInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `skillLineInfo` | [`SpellBookSkillLineInfo`](#spellbookskilllineinfo) |  |

Flags: `MayReturnNothing`

### C_SpellBook.GetCurrentLevelSpells

```lua
spellIDs = C_SpellBook.GetCurrentLevelSpells(level)
```

Returns general, class, and active spec spells that are learned at the specified level

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetNumSpellBookSkillLines

```lua
numSpellBookSkillLines = C_SpellBook.GetNumSpellBookSkillLines()
```

| Returns | Type | Notes |
|---|---|---|
| `numSpellBookSkillLines` | `number` |  |

### C_SpellBook.GetSkillLineIndexByID

```lua
skillIndex? = C_SpellBook.GetSkillLineIndexByID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `skillIndex` | `luaIndex` | nilable; Will be nil if the specified SkillLine could not be found, or if it is not one of the player's tracked skill lines |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemAutoCast

```lua
autoCastAllowed, autoCastEnabled = C_SpellBook.GetSpellBookItemAutoCast(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns nothing if item doesn't exist or isn't a spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `autoCastAllowed` | `bool` | True if this spell is allowed to be auto-cast |
| `autoCastEnabled` | `bool` | True if auto-casting this spell is currently enabled (usually by the player) |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemCastCount

```lua
castCount = C_SpellBook.GetSpellBookItemCastCount(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns number of times a SpellBookItem can be cast, typically based on availability of things like required reagent items; Always returns 0 if item is not found or is not a spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `castCount` | `number` |  |

Flags: `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemChargeDuration

```lua
duration = C_SpellBook.GetSpellBookItemChargeDuration(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns a duration object describing the active recharge time for a spellbook item.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemCharges

```lua
chargeInfo = C_SpellBook.GetSpellBookItemCharges(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns a table of info about the charges of a charge-accumulating SpellBookItem; May return nil if item is not found or is not charge-based

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `chargeInfo` | [`SpellChargeInfo`](types-2.md#spellchargeinfo) |  |

Flags: `MayReturnNothing` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemCooldown

```lua
spellCooldownInfo = C_SpellBook.GetSpellBookItemCooldown(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns nil if item doesn't exist or if this kind of item doesn't display cooldowns (ex: future or offspec spells)

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `spellCooldownInfo` | [`SpellCooldownInfo`](types-2.md#spellcooldowninfo) |  |

Flags: `MayReturnNothing` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemCooldownDuration

```lua
duration = C_SpellBook.GetSpellBookItemCooldownDuration(spellBookItemSlotIndex, spellBookItemSpellBank, ignoreGCD)
```

Returns a duration object describing the active cooldown duration for a spellbook item.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |
| `ignoreGCD` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemDescription

```lua
description = C_SpellBook.GetSpellBookItemDescription(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemInfo

```lua
spellBookItemInfo = C_SpellBook.GetSpellBookItemInfo(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `spellBookItemInfo` | [`SpellBookItemInfo`](#spellbookiteminfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemLevelLearned

```lua
levelLearned = C_SpellBook.GetSpellBookItemLevelLearned(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns the level the spell is learned at; May return a different value if the player is currently Level Linked with another player; Returns 0 if item is not a Spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `levelLearned` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemLink

```lua
spellLink = C_SpellBook.GetSpellBookItemLink(spellBookItemSlotIndex, spellBookItemSpellBank, glyphID?)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |
| `glyphID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `spellLink` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemLossOfControlCooldownDuration

```lua
duration = C_SpellBook.GetSpellBookItemLossOfControlCooldownDuration(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns a duration object describing the active loss of control cooldown duration for a spellbook item.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemLossOfControlCooldownInfo

```lua
lossOfControlInfo = C_SpellBook.GetSpellBookItemLossOfControlCooldownInfo(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns nil if item doesn't exist or if this kind of item doesn't display cooldowns (ex: future or offspec spells)

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `lossOfControlInfo` | [`SpellLossOfControlInfo`](types-2.md#spelllossofcontrolinfo) |  |

Flags: `MayReturnNothing` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemName

```lua
name, subName = C_SpellBook.GetSpellBookItemName(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `subName` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemPowerCost

```lua
powerCosts = C_SpellBook.GetSpellBookItemPowerCost(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns a table containing one or more SpellPowerCostInfos, one for each power type a SpellBookItem costs; May return nil if item is not found or has no resource costs

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `powerCosts` | `table`&lt;[`SpellPowerCostInfo`](types-2.md#spellpowercostinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemSkillLineIndex

```lua
skillLineIndex? = C_SpellBook.GetSpellBookItemSkillLineIndex(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Get the index of the SkillLine this SpellBookItem is part of

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `skillLineIndex` | `luaIndex` | nilable; Will be nil if the specified SpellBookItem doesn't exist or isn't part of a SkillLine |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemTexture

```lua
iconID = C_SpellBook.GetSpellBookItemTexture(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `iconID` | `fileID` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemTradeSkillLink

```lua
spellLink = C_SpellBook.GetSpellBookItemTradeSkillLink(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns nil if SpellBookItem is not associated with a trade skill

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `spellLink` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookItemType

```lua
itemType, actionID, spellID? = C_SpellBook.GetSpellBookItemType(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `itemType` | [`SpellBookItemType`](types-2.md#enumspellbookitemtype) |  |
| `actionID` | `number` | Represents a base spellID for spells, flyoutID for flyouts, or petActionID for pet actions |
| `spellID` | `number` | nilable; May be nil if item is not a spell; Will be the overriding spellID if spell is overriden, otherwise will match actionID |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.GetSpellBookSkillLineInfo

```lua
skillLineInfo = C_SpellBook.GetSpellBookSkillLineInfo(skillLineIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `skillLineInfo` | [`SpellBookSkillLineInfo`](#spellbookskilllineinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.HasPetSpells

```lua
numPetSpells, petNameToken = C_SpellBook.HasPetSpells()
```

Returns nothing if player has no pet spells

| Returns | Type | Notes |
|---|---|---|
| `numPetSpells` | `number` |  |
| `petNameToken` | `string` |  |

Flags: `MayReturnNothing`

### C_SpellBook.IsAutoAttackSpellBookItem

```lua
isAutoAttack = C_SpellBook.IsAutoAttackSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookItem is the player's melee Auto Attack spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isAutoAttack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsClassTalentSpellBookItem

```lua
isClassTalent = C_SpellBook.IsClassTalentSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookItem comes from a Class Talent

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isClassTalent` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsPvPTalentSpellBookItem

```lua
isPvPTalent = C_SpellBook.IsPvPTalentSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookItem comes from a PvP Talent

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isPvPTalent` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsRangedAutoAttackSpellBookItem

```lua
isRangedAutoAttack = C_SpellBook.IsRangedAutoAttackSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookItem is the player's ranged Auto Attack spell (ex: Shoot, Auto Shot, etc)

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isRangedAutoAttack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemHarmful

```lua
isHarmful = C_SpellBook.IsSpellBookItemHarmful(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookIem can be cast on hostile targets

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isHarmful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemHelpful

```lua
isHelpful = C_SpellBook.IsSpellBookItemHelpful(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookIem can be cast on the player or other friendly targets

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isHelpful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemInRange

```lua
inRange? = C_SpellBook.IsSpellBookItemInRange(spellBookItemSlotIndex, spellBookItemSpellBank, targetUnit?)
```

Returns true if the current target is within range of the SpellBookIem; False if out of range; Nil if range check was invalid

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |
| `targetUnit` | `UnitToken` | optional; Optional specific target; If not supplied, player's current target (if any) will be used |

| Returns | Type | Notes |
|---|---|---|
| `inRange` | `bool` | nilable; May be nil if the range check was invalid, ie due to unknown/invalid spell, missing/invalid target, etc |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemLooseFlyoutMember

```lua
isFlyoutMember = C_SpellBook.IsSpellBookItemLooseFlyoutMember(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookItem is represented in a Flyout.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isFlyoutMember` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemLowRank

```lua
isLowRank = C_SpellBook.IsSpellBookItemLowRank(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookItem is a lower rank of a known higher rank spell.  Returns false if there is only a single rank or it is the highest rank known.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isLowRank` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemOffSpec

```lua
isOffSpec = C_SpellBook.IsSpellBookItemOffSpec(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookItem belongs to a non-active class specialization

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isOffSpec` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemPassive

```lua
isPassive = C_SpellBook.IsSpellBookItemPassive(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookItem is a passive spell; Will always return false if it is not a spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isPassive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellBookItemUsable

```lua
isUsable, insufficientPower = C_SpellBook.IsSpellBookItemUsable(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns whether the SpellBookIem is currently castable; Typically based on things like learned status, required resources, etc

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isUsable` | `bool` |  |
| `insufficientPower` | `bool` | True if SpellBookIem is specifically unusable due to insufficient power (ie MANA, RAGE, etc) |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellInSpellBook

```lua
isInSpellBook = C_SpellBook.IsSpellInSpellBook(spellID, spellBank, includeOverrides)
```

Returns true if a spell should be found in the spellbook. This function can also return true for spells that aren't known, such as override spells granted by an aura linked to class talents

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `spellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) | default `"Player"` |
| `includeOverrides` | `bool` | default `true` |

| Returns | Type | Notes |
|---|---|---|
| `isInSpellBook` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellKnown

```lua
isKnown = C_SpellBook.IsSpellKnown(spellID, spellBank)
```

Returns true if a player knows a spell. This function can also return true for spells that aren't in the spellbook, such as temporarily-granted abilities

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `spellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) | default `"Player"` |

| Returns | Type | Notes |
|---|---|---|
| `isKnown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.IsSpellKnownOrInSpellBook

```lua
isKnownOrInSpellBook = C_SpellBook.IsSpellKnownOrInSpellBook(spellID, spellBank, includeOverrides)
```

Returns true if a spell is considered to be known or present in the spellbook

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `spellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) | default `"Player"` |
| `includeOverrides` | `bool` | default `true` |

| Returns | Type | Notes |
|---|---|---|
| `isKnownOrInSpellBook` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.PickupSpellBookItem

```lua
C_SpellBook.PickupSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.SetBarSlotFromIntro

```lua
C_SpellBook.SetBarSlotFromIntro(spellID, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `slotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.SetSpellBookItemAutoCastEnabled

```lua
C_SpellBook.SetSpellBookItemAutoCastEnabled(spellBookItemSlotIndex, spellBookItemSpellBank, enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.SpellBookItemHasRange

```lua
hasRange = C_SpellBook.SpellBookItemHasRange(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if the SpellBookIem has a min and/or max range greater than 0; Will always return false if it is not a spell

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasRange` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpellBook.ToggleSpellBookItemAutoCast

```lua
C_SpellBook.ToggleSpellBookItemAutoCast(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### SpellBookItemInfo

Structure · from [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `actionID` | `number` | Represents a base spellID for spells, flyoutID for flyouts, or petActionID for pet actions |
| `spellID` | `number` | nilable; May be nil if item is not a spell; Will be the overriding spellID if spell is overriden, otherwise will match actionID |
| `itemType` | [`SpellBookItemType`](types-2.md#enumspellbookitemtype) |  |
| `name` | `string` |  |
| `subName` | `string` | May be empty if flyout, or if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |
| `iconID` | `fileID` |  |
| `isPassive` | `bool` | True if the item is a passive spell; Will always be false if it is not a spell |
| `isOffSpec` | `bool` | True if the item belongs to a non-active specialization |
| `skillLineIndex` | `luaIndex` | nilable; Index of the SkillLine this SpellBookItem is part of; Nil this SpellBookItem isn't part of a SkillLine |

### SpellBookSkillLineInfo

Structure · from [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `iconID` | `fileID` |  |
| `itemIndexOffset` | `number` | This value + 1 is the first Spell Book Item slotIndex within this skill line |
| `numSpellBookItems` | `number` |  |
| `isGuild` | `bool` |  |
| `shouldHide` | `bool` |  |
| `specID` | `number` | nilable; Will be nil if this skill line is not associated with a specialization |
| `offSpecID` | `number` | nilable; Will be nil if this skill line is not associated with a non-active specialization |
