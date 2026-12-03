# C_Spell

[API index](README.md)

Namespace · 71 functions on WoW Forever, 71 documented by Blizzard

Blizzard system [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua)

**Functions:** [`CancelAutoRepeatSpell`](#c_spellcancelautorepeatspell) · [`CancelItemTempEnchantment`](#c_spellcancelitemtempenchantment) · [`CancelSpellByID`](#c_spellcancelspellbyid) · [`DoesSpellExist`](#c_spelldoesspellexist) · [`EnableSpellRangeCheck`](#c_spellenablespellrangecheck) · [`GetAuraStatChanges`](#c_spellgetaurastatchanges) · [`GetBaseSpell`](#c_spellgetbasespell) · [`GetDeadlyDebuffInfo`](#c_spellgetdeadlydebuffinfo) · [`GetItemCooldown`](#c_spellgetitemcooldown) · [`GetItemModifiedAppearancesApplied`](#c_spellgetitemmodifiedappearancesapplied) · [`GetLastCategoryCooldownSource`](#c_spellgetlastcategorycooldownsource) · [`GetMawPowerLinkBySpellID`](#c_spellgetmawpowerlinkbyspellid) · [`GetMawPowerRarityInfoBySpellID`](#c_spellgetmawpowerrarityinfobyspellid) · [`GetOverrideSpell`](#c_spellgetoverridespell) · [`GetSchoolString`](#c_spellgetschoolstring) · [`GetSpellAutoCast`](#c_spellgetspellautocast) · [`GetSpellCastCount`](#c_spellgetspellcastcount) · [`GetSpellChargeDuration`](#c_spellgetspellchargeduration) · [`GetSpellCharges`](#c_spellgetspellcharges) · [`GetSpellCooldown`](#c_spellgetspellcooldown) · [`GetSpellCooldownDuration`](#c_spellgetspellcooldownduration) · [`GetSpellDescription`](#c_spellgetspelldescription) · [`GetSpellDescriptionForItemLocation`](#c_spellgetspelldescriptionforitemlocation) · [`GetSpellDisplayCount`](#c_spellgetspelldisplaycount) · [`GetSpellIDForSpellIdentifier`](#c_spellgetspellidforspellidentifier) · [`GetSpellInfo`](#c_spellgetspellinfo) · [`GetSpellLevelLearned`](#c_spellgetspelllevellearned) · [`GetSpellLink`](#c_spellgetspelllink) · [`GetSpellLossOfControlCooldownDuration`](#c_spellgetspelllossofcontrolcooldownduration) · [`GetSpellLossOfControlCooldownInfo`](#c_spellgetspelllossofcontrolcooldowninfo) · [`GetSpellMaxCumulativeAuraApplications`](#c_spellgetspellmaxcumulativeauraapplications) · [`GetSpellName`](#c_spellgetspellname) · [`GetSpellPowerCost`](#c_spellgetspellpowercost) · [`GetSpellQueueWindow`](#c_spellgetspellqueuewindow) · [`GetSpellSkillLineAbilityRank`](#c_spellgetspellskilllineabilityrank) · [`GetSpellSubtext`](#c_spellgetspellsubtext) · [`GetSpellTexture`](#c_spellgetspelltexture) · [`GetSpellTradeSkillLink`](#c_spellgetspelltradeskilllink) · [`GetTargetSpellID`](#c_spellgettargetspellid) · [`GetVisibilityInfo`](#c_spellgetvisibilityinfo) · [`IsActiveSpell`](#c_spellisactivespell) · [`IsAutoAttackSpell`](#c_spellisautoattackspell) · [`IsAutoRepeatSpell`](#c_spellisautorepeatspell) · [`IsClassTalentSpell`](#c_spellisclasstalentspell) · [`IsConsumableSpell`](#c_spellisconsumablespell) · [`IsCurrentSpell`](#c_spelliscurrentspell) · [`IsExternalDefensive`](#c_spellisexternaldefensive) · [`IsPressHoldReleaseSpell`](#c_spellispressholdreleasespell) · [`IsPriorityAura`](#c_spellispriorityaura) · [`IsPvPTalentSpell`](#c_spellispvptalentspell) · [`IsRangedAutoAttackSpell`](#c_spellisrangedautoattackspell) · [`IsSelfBuff`](#c_spellisselfbuff) · [`IsSpellCrowdControl`](#c_spellisspellcrowdcontrol) · [`IsSpellDataCached`](#c_spellisspelldatacached) · [`IsSpellDisabled`](#c_spellisspelldisabled) · [`IsSpellHarmful`](#c_spellisspellharmful) · [`IsSpellHelpful`](#c_spellisspellhelpful) · [`IsSpellImportant`](#c_spellisspellimportant) · [`IsSpellInRange`](#c_spellisspellinrange) · [`IsSpellPassive`](#c_spellisspellpassive) · [`IsSpellUsable`](#c_spellisspellusable) · [`PickupSpell`](#c_spellpickupspell) · [`PlaceTargetingSpellAtCursor`](#c_spellplacetargetingspellatcursor) · [`RequestLoadSpellData`](#c_spellrequestloadspelldata) · [`SetSpellAutoCastEnabled`](#c_spellsetspellautocastenabled) · [`SpellHasRange`](#c_spellspellhasrange) · [`TargetSpellChecksItemCondition`](#c_spelltargetspellchecksitemcondition) · [`TargetSpellIsEnchanting`](#c_spelltargetspellisenchanting) · [`TargetSpellJumpsUpgradeTrack`](#c_spelltargetspelljumpsupgradetrack) · [`TargetSpellReplacesBonusTree`](#c_spelltargetspellreplacesbonustree) · [`ToggleSpellAutoCast`](#c_spelltogglespellautocast)

**Events:** [`ENCHANT_SPELL_COMPLETED`](events-1.md#enchant_spell_completed) · [`ENCHANT_SPELL_SELECTED`](events-1.md#enchant_spell_selected) · [`SPELL_DATA_LOAD_RESULT`](events-2.md#spell_data_load_result) · [`SPELL_RANGE_CHECK_UPDATE`](events-2.md#spell_range_check_update) · [`SPELL_TEXT_UPDATE`](events-2.md#spell_text_update) · [`UPDATE_SPELL_TARGET_ITEM_CONTEXT`](events-2.md#update_spell_target_item_context)

**Types:** [`DeadlyDebuffInfo`](#deadlydebuffinfo) · [`PowerTypeChange`](#powertypechange) · [`SpellInfo`](#spellinfo)

## Functions

### C_Spell.CancelAutoRepeatSpell

```lua
wasCancelled = C_Spell.CancelAutoRepeatSpell()
```

Cancels the player's active auto repeat spell, if any

| Returns | Type | Notes |
|---|---|---|
| `wasCancelled` | `bool` |  |

Flags: `HasRestrictions`

### C_Spell.CancelItemTempEnchantment

```lua
C_Spell.CancelItemTempEnchantment(weaponSlot, enchantmentType)
```

Cancel a temporary enchantment on an item

| Argument | Type | Notes |
|---|---|---|
| `weaponSlot` | [`WeaponSlot`](types-2.md#enumweaponslot) |  |
| `enchantmentType` | [`ItemEnchantType`](types.md#enumitemenchanttype) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Spell.CancelSpellByID

```lua
C_Spell.CancelSpellByID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Spell.DoesSpellExist

```lua
spellExists = C_Spell.DoesSpellExist(spellIdentifier)
```

Returns true if the spell exists, regardless of whether the player has learned it

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` | Spell ID, name, name(subtext), or link; Using name will always check for an override on that spell |

| Returns | Type | Notes |
|---|---|---|
| `spellExists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.EnableSpellRangeCheck

```lua
C_Spell.EnableSpellRangeCheck(spellIdentifier, enable)
```

Used in conjunction with SpellRangeCheckUpdate to inform the UI when a spell goes in or out of range with the current target.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `enable` | `bool` | True if changes in range for the spell should dispatch SpellRangeCheckUpdate. False if the spell no longer needs the event. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetAuraStatChanges

```lua
healthChange, powerTypeChanges = C_Spell.GetAuraStatChanges(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `healthChange` | `number` |  |
| `powerTypeChanges` | `table`&lt;[`PowerTypeChange`](#powertypechange)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetBaseSpell

```lua
baseSpellID = C_Spell.GetBaseSpell(spellIdentifier, spec)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `spec` | `number` | default `0`; `NeverSecret`; Which Class Specialization to consider, as overrides may vary by Spec; Defaults to player's current Spec |

| Returns | Type | Notes |
|---|---|---|
| `baseSpellID` | `number` | Returns the spellID passed in if there is no override |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.GetDeadlyDebuffInfo

```lua
deadlyDebuffInfo = C_Spell.GetDeadlyDebuffInfo(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `deadlyDebuffInfo` | [`DeadlyDebuffInfo`](#deadlydebuffinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetItemCooldown

```lua
spellCooldownInfo = C_Spell.GetItemCooldown(itemID)
```

Returns nil if the item is not found or on cooldown

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellCooldownInfo` | [`SpellCooldownInfo`](types-2.md#spellcooldowninfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetItemModifiedAppearancesApplied

```lua
itemModifiedAppearanceIDs = C_Spell.GetItemModifiedAppearancesApplied(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetLastCategoryCooldownSource

```lua
spellID?, itemID? = C_Spell.GetLastCategoryCooldownSource(spellCategory)
```

Searches for the most recent spellID and itemID that started a cooldown in this category

| Argument | Type | Notes |
|---|---|---|
| `spellCategory` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable; The most recent spell associated with the category |
| `itemID` | `number` | nilable; The item used to trigger this spell |

Flags: `MayReturnNothing` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetMawPowerLinkBySpellID

```lua
link = C_Spell.GetMawPowerLinkBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetMawPowerRarityInfoBySpellID

```lua
rarityID, rarityBorderAtlas = C_Spell.GetMawPowerRarityInfoBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `rarityID` | `number` |  |
| `rarityBorderAtlas` | `textureAtlas` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetOverrideSpell

```lua
overrideSpellID = C_Spell.GetOverrideSpell(spellIdentifier, spec, onlyKnown, ignoreOverrideSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `spec` | `number` | default `0`; Which Class Specialization to consider, as overrides may vary by Spec; Defaults to player's current Spec |
| `onlyKnown` | `bool` | default `true` |
| `ignoreOverrideSpellID` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `overrideSpellID` | `number` | Returns the spellID passed in if there is no override |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetSchoolString

```lua
result = C_Spell.GetSchoolString(schoolMask)
```

| Argument | Type | Notes |
|---|---|---|
| `schoolMask` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellAutoCast

```lua
autoCastAllowed, autoCastEnabled = C_Spell.GetSpellAutoCast(spellIdentifier)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `autoCastAllowed` | `bool` |  |
| `autoCastEnabled` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellCastCount

```lua
castCount = C_Spell.GetSpellCastCount(spellIdentifier)
```

Returns number of times a spell can be cast, typically based on availability of things like required reagent items; Returns 0 if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `castCount` | `number` |  |

Flags: `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellChargeDuration

```lua
duration = C_Spell.GetSpellChargeDuration(spellIdentifier)
```

Returns a duration object describing the active recharge time for a spell.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellCharges

```lua
chargeInfo = C_Spell.GetSpellCharges(spellIdentifier)
```

Returns a table of info about the charges of a charge-accumulating spell; May return nil if spell is not found or is not charge-based

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `chargeInfo` | [`SpellChargeInfo`](types-2.md#spellchargeinfo) |  |

Flags: `MayReturnNothing` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellCooldown

```lua
spellCooldownInfo = C_Spell.GetSpellCooldown(spellIdentifier)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellCooldownInfo` | [`SpellCooldownInfo`](types-2.md#spellcooldowninfo) |  |

Flags: `MayReturnNothing` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellCooldownDuration

```lua
duration = C_Spell.GetSpellCooldownDuration(spellIdentifier, ignoreGCD)
```

Returns a duration object describing the active cooldown duration for a spell.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `ignoreGCD` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellDescription

```lua
description = C_Spell.GetSpellDescription(spellIdentifier)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellDescriptionForItemLocation

```lua
description = C_Spell.GetSpellDescriptionForItemLocation(spellIdentifier, itemLocation)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellDisplayCount

```lua
displayCount = C_Spell.GetSpellDisplayCount(spellIdentifier, maxDisplayCount, replacementString)
```

Depending on the spell, return a string that is either the use count or number of charges. If value is beyond the display count parameter, returns the replacementString (defaults to '*').

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `maxDisplayCount` | `number` | default `9999` |
| `replacementString` | `cstring` | default `"*"` |

| Returns | Type | Notes |
|---|---|---|
| `displayCount` | `string` |  |

Flags: `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_Spell.GetSpellIDForSpellIdentifier

```lua
spellID = C_Spell.GetSpellIDForSpellIdentifier(spellIdentifier)
```

Meant primarily for getting a spell id from a spell name or link; Returns nothing if spell does not exist

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` | Spell ID, name, name(subtext), or link; Using name will always check for an override on that spell; If passed a spell ID, will return same id as was passed |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellInfo

```lua
spellInfo = C_Spell.GetSpellInfo(spellIdentifier)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` | Spell ID, name, name(subtext), or link; Using name will always check for an override on that spell |

| Returns | Type | Notes |
|---|---|---|
| `spellInfo` | [`SpellInfo`](#spellinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellLevelLearned

```lua
levelLearned = C_Spell.GetSpellLevelLearned(spellIdentifier)
```

Returns the level the spell is learned at; May return a different value if the player is currently Level Linked with another player

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `levelLearned` | `number` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellLink

```lua
spellLink = C_Spell.GetSpellLink(spellIdentifier, glyphID?)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `glyphID` | `number` | optional; `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `spellLink` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellLossOfControlCooldownDuration

```lua
duration = C_Spell.GetSpellLossOfControlCooldownDuration(spellIdentifier)
```

Returns a duration object describing the active loss of control cooldown duration for a spell.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellLossOfControlCooldownInfo

```lua
lossOfControlInfo = C_Spell.GetSpellLossOfControlCooldownInfo(spellIdentifier)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `lossOfControlInfo` | [`SpellLossOfControlInfo`](types-2.md#spelllossofcontrolinfo) |  |

Flags: `MayReturnNothing` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellMaxCumulativeAuraApplications

```lua
cumulativeAura = C_Spell.GetSpellMaxCumulativeAuraApplications(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `cumulativeAura` | `number` |  |

Flags: `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellName

```lua
name = C_Spell.GetSpellName(spellIdentifier)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellPowerCost

```lua
powerCosts = C_Spell.GetSpellPowerCost(spellIdentifier)
```

Returns a table containing one or more SpellPowerCostInfos, one for each power type this spell costs; May return nil if spell is not found or has no resource costs

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `powerCosts` | `table`&lt;[`SpellPowerCostInfo`](types-2.md#spellpowercostinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellQueueWindow

```lua
result = C_Spell.GetSpellQueueWindow()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### C_Spell.GetSpellSkillLineAbilityRank

```lua
rank = C_Spell.GetSpellSkillLineAbilityRank(spellIdentifier)
```

Returns the rank of a spell that corresponds to an ability within a ranked SkillLine (ex: a crafting Recipe); Returns nil if spell is not found, or isn't part of a ranked SkillLine

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `rank` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellSubtext

```lua
subtext = C_Spell.GetSpellSubtext(spellIdentifier)
```

Returns nil if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `subtext` | `string` | May be empty if spell's data isn't loaded yet; Listen for SPELL_TEXT_UPDATE event, or use SpellMixin to load asynchronously |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellTexture

```lua
iconID, originalIconID, conditionalIconID? = C_Spell.GetSpellTexture(spellIdentifier)
```

Returns nothing if spell is not found

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `iconID` | `fileID` |  |
| `originalIconID` | `fileID` |  |
| `conditionalIconID` | `fileID` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetSpellTradeSkillLink

```lua
spellLink = C_Spell.GetSpellTradeSkillLink(spellIdentifier)
```

Returns nil if spell is not associated with a trade skill

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellLink` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Spell.GetTargetSpellID

```lua
spellID = C_Spell.GetTargetSpellID()
```

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

### C_Spell.GetVisibilityInfo

```lua
hasCustom, alwaysShowMine, showForMySpec = C_Spell.GetVisibilityInfo(spellID, visibilityType)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `visibilityType` | [`SpellAuraVisibilityType`](types-2.md#enumspellauravisibilitytype) |  |

| Returns | Type | Notes |
|---|---|---|
| `hasCustom` | `bool` |  |
| `alwaysShowMine` | `bool` |  |
| `showForMySpec` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsActiveSpell

```lua
isActiveSpell = C_Spell.IsActiveSpell(spellIdentifier, targetUnit?)
```

Returns true if the spell is a currently active toggled spell

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `targetUnit` | `UnitToken` | optional; Optional specific target; If not supplied, the player will be used, or their pet if the spell is a pet spell |

| Returns | Type | Notes |
|---|---|---|
| `isActiveSpell` | `bool` |  |

Flags: `SecretWhenUnitAuraRestricted` `SecretWhenUnitIdentityRestricted` `SecretArguments=AllowedWhenTainted`

### C_Spell.IsAutoAttackSpell

```lua
isAutoAttack = C_Spell.IsAutoAttackSpell(spellIdentifier)
```

Returns true if the spell is the player's melee Auto Attack spell

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAutoAttack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsAutoRepeatSpell

```lua
isAutoRepeat = C_Spell.IsAutoRepeatSpell(spellIdentifier)
```

Returns true if the spell is an auto repeat player spell

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAutoRepeat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsClassTalentSpell

```lua
isAutoRepeat = C_Spell.IsClassTalentSpell(spellIdentifier)
```

Returns true if the spell comes from a Class Talent

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAutoRepeat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsConsumableSpell

```lua
consumable = C_Spell.IsConsumableSpell(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `consumable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsCurrentSpell

```lua
isCurrentSpell = C_Spell.IsCurrentSpell(spellIdentifier)
```

Returns true if the spell is currently being cast or is queued to be cast

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCurrentSpell` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsExternalDefensive

```lua
isExternalDefensive = C_Spell.IsExternalDefensive(spellID)
```

Returns true if an aura is considered an external defensive.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isExternalDefensive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsPressHoldReleaseSpell

```lua
isPressHoldRelease = C_Spell.IsPressHoldReleaseSpell(spellIdentifier)
```

Returns true if the spell is an 'empower' type spell that is cast by pressing and holding, with the on-release cast typically being affected by time held

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPressHoldRelease` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsPriorityAura

```lua
isHighPriority = C_Spell.IsPriorityAura(spellID)
```

Returns true if an aura is considered high priority and should be ordered ahead of other auras in the UI.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHighPriority` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsPvPTalentSpell

```lua
isAutoRepeat = C_Spell.IsPvPTalentSpell(spellIdentifier)
```

Returns true if the spell comes from a PvP Talent

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAutoRepeat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsRangedAutoAttackSpell

```lua
isRangedAutoAttack = C_Spell.IsRangedAutoAttackSpell(spellIdentifier)
```

Returns true if the spell is the player's ranged Auto Attack spell (ex: Shoot, Auto Shot, etc)

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRangedAutoAttack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSelfBuff

```lua
hasSelfEffectsOnly = C_Spell.IsSelfBuff(spellID)
```

Returns true if an aura only applies effects to the player, and no other units.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSelfEffectsOnly` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsSpellCrowdControl

```lua
isCrowdControl = C_Spell.IsSpellCrowdControl(spellIdentifier)
```

Returns true if the spell causes a crowd control effect when cast on a valid target.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCrowdControl` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsSpellDataCached

```lua
isCached = C_Spell.IsSpellDataCached(spellIdentifier)
```

Returns true if data for the spell has already been loaded and cached this session

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCached` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.IsSpellDisabled

```lua
disabled = C_Spell.IsSpellDisabled(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellHarmful

```lua
isHarmful = C_Spell.IsSpellHarmful(spellIdentifier)
```

Returns true if the spell can be cast on hostile targets

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHarmful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellHelpful

```lua
isHelpful = C_Spell.IsSpellHelpful(spellIdentifier)
```

Returns true if the spell can be cast on the player or other friendly targets

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHelpful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellImportant

```lua
isImportant = C_Spell.IsSpellImportant(spellIdentifier)
```

Returns true if the spell is considered important. For example a spell that's lethal if not interrupted would be considered important.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isImportant` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellInRange

```lua
inRange? = C_Spell.IsSpellInRange(spellIdentifier, targetUnit?)
```

Returns true if the current target is within range of the spell; False if out of range; Nil if range check was invalid

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `targetUnit` | `UnitToken` | optional; Optional specific target; If not supplied, player's current target (if any) will be used |

| Returns | Type | Notes |
|---|---|---|
| `inRange` | `bool` | nilable; May be nil if the range check was invalid, ie due to unknown/invalid spell, missing/invalid target, etc |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellPassive

```lua
isPassive = C_Spell.IsSpellPassive(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPassive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.IsSpellUsable

```lua
isUsable, insufficientPower = C_Spell.IsSpellUsable(spellIdentifier)
```

Returns whether the spell is currently castable; Typically based on things like learned status, required resources, etc

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUsable` | `bool` |  |
| `insufficientPower` | `bool` | True if spell is specifically unusable due to insufficient power (ie MANA, RAGE, etc) |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.PickupSpell

```lua
C_Spell.PickupSpell(spellIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.PlaceTargetingSpellAtCursor

```lua
C_Spell.PlaceTargetingSpellAtCursor()
```

Flags: `HasRestrictions`

### C_Spell.RequestLoadSpellData

```lua
C_Spell.RequestLoadSpellData(spellIdentifier)
```

Requests data for the spell be loaded; Listen for SPELL_DATA_LOAD_RESULT to be notified when load is finished

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.SetSpellAutoCastEnabled

```lua
C_Spell.SetSpellAutoCastEnabled(spellIdentifier, enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Spell.SpellHasRange

```lua
hasRange = C_Spell.SpellHasRange(spellIdentifier)
```

Returns true if the spell has a min and/or max range greater than 0

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasRange` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Spell.TargetSpellChecksItemCondition

```lua
result = C_Spell.TargetSpellChecksItemCondition()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Spell.TargetSpellIsEnchanting

```lua
isEnchanting = C_Spell.TargetSpellIsEnchanting()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnchanting` | `bool` |  |

### C_Spell.TargetSpellJumpsUpgradeTrack

```lua
jumpsUpgradeTrack = C_Spell.TargetSpellJumpsUpgradeTrack()
```

| Returns | Type | Notes |
|---|---|---|
| `jumpsUpgradeTrack` | `bool` |  |

### C_Spell.TargetSpellReplacesBonusTree

```lua
result = C_Spell.TargetSpellReplacesBonusTree()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Spell.ToggleSpellAutoCast

```lua
C_Spell.ToggleSpellAutoCast(spellIdentifier)
```

Toggles whether spell's autoCast is enabled

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### DeadlyDebuffInfo

Structure · from [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `criticalTimeRemainingMs` | `number` | nilable |
| `criticalStacks` | `number` | nilable |
| `priority` | `number` |  |
| `warningText` | `string` |  |
| `soundKitID` | `number` | nilable |

### PowerTypeChange

Structure · from [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `powerType` | [`PowerType`](types.md#enumpowertype) |  |
| `amount` | `number` |  |

### SpellInfo

Structure · from [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `iconID` | `fileID` | Icon for this spell; If spell has been overriden, this may be the icon for the overriding spell; See originalIconID for spell's non-overriden icon |
| `originalIconID` | `fileID` |  |
| `castTime` | `number` |  |
| `minRange` | `number` |  |
| `maxRange` | `number` |  |
| `spellID` | `number` |  |
