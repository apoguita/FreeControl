# C_ActionBar

[API index](README.md)

Namespace · 73 functions on WoW Forever, 72 documented by Blizzard

Blizzard system [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua)

**Functions:** [`EnableActionRangeCheck`](#c_actionbarenableactionrangecheck) · [`FindAssistedCombatActionButtons`](#c_actionbarfindassistedcombatactionbuttons) · [`FindFlyoutActionButtons`](#c_actionbarfindflyoutactionbuttons) · [`FindPetActionButtons`](#c_actionbarfindpetactionbuttons) · [`FindSpellActionButtons`](#c_actionbarfindspellactionbuttons) · [`ForceUpdateAction`](#c_actionbarforceupdateaction) · [`GetActionAutocast`](#c_actionbargetactionautocast) · [`GetActionBarPage`](#c_actionbargetactionbarpage) · [`GetActionChargeDuration`](#c_actionbargetactionchargeduration) · [`GetActionCharges`](#c_actionbargetactioncharges) · [`GetActionCooldown`](#c_actionbargetactioncooldown) · [`GetActionCooldownDuration`](#c_actionbargetactioncooldownduration) · [`GetActionDisplayCount`](#c_actionbargetactiondisplaycount) · [`GetActionLossOfControlCooldownDuration`](#c_actionbargetactionlossofcontrolcooldownduration) · [`GetActionLossOfControlCooldownInfo`](#c_actionbargetactionlossofcontrolcooldowninfo) · [`GetActionText`](#c_actionbargetactiontext) · [`GetActionTexture`](#c_actionbargetactiontexture) · [`GetActionUseCount`](#c_actionbargetactionusecount) · [`GetBonusBarIndex`](#c_actionbargetbonusbarindex) · [`GetBonusBarIndexForSlot`](#c_actionbargetbonusbarindexforslot) · [`GetBonusBarOffset`](#c_actionbargetbonusbaroffset) · [`GetExtraBarIndex`](#c_actionbargetextrabarindex) · [`GetItemActionOnEquipSpellID`](#c_actionbargetitemactiononequipspellid) · [`GetMultiCastBarIndex`](#c_actionbargetmulticastbarindex) · [`GetOverrideBarIndex`](#c_actionbargetoverridebarindex) · [`GetOverrideBarSkin`](#c_actionbargetoverridebarskin) · [`GetPetActionPetBarIndices`](#c_actionbargetpetactionpetbarindices) · [`GetProfessionQuality`](#c_actionbargetprofessionquality) · [`GetProfessionQualityInfo`](#c_actionbargetprofessionqualityinfo) · [`GetSpell`](#c_actionbargetspell) · [`GetTempShapeshiftBarIndex`](#c_actionbargettempshapeshiftbarindex) · [`GetVehicleBarIndex`](#c_actionbargetvehiclebarindex) · [`HasAction`](#c_actionbarhasaction) · [`HasAssistedCombatActionButtons`](#c_actionbarhasassistedcombatactionbuttons) · [`HasBonusActionBar`](#c_actionbarhasbonusactionbar) · [`HasExtraActionBar`](#c_actionbarhasextraactionbar) · [`HasFlyoutActionButtons`](#c_actionbarhasflyoutactionbuttons) · [`HasOverrideActionBar`](#c_actionbarhasoverrideactionbar) · [`HasPetActionButtons`](#c_actionbarhaspetactionbuttons) · [`HasPetActionPetBarIndices`](#c_actionbarhaspetactionpetbarindices) · [`HasRangeRequirements`](#c_actionbarhasrangerequirements) · [`HasSpellActionButtons`](#c_actionbarhasspellactionbuttons) · [`HasTempShapeshiftActionBar`](#c_actionbarhastempshapeshiftactionbar) · [`HasVehicleActionBar`](#c_actionbarhasvehicleactionbar) · [`IsActionInRange`](#c_actionbarisactioninrange) · [`IsAssistedCombatAction`](#c_actionbarisassistedcombataction) · [`IsAttackAction`](#c_actionbarisattackaction) · [`IsAutoCastPetAction`](#c_actionbarisautocastpetaction) · [`IsAutoRepeatAction`](#c_actionbarisautorepeataction) · [`IsConsumableAction`](#c_actionbarisconsumableaction) · [`IsCurrentAction`](#c_actionbariscurrentaction) · [`IsEnabledAutoCastPetAction`](#c_actionbarisenabledautocastpetaction) · [`IsEquippedAction`](#c_actionbarisequippedaction) · [`IsEquippedGearOutfitAction`](#c_actionbarisequippedgearoutfitaction) · [`IsHarmfulAction`](#c_actionbarisharmfulaction) · [`IsHelpfulAction`](#c_actionbarishelpfulaction) · [`IsHighestSpellRank`](#c_actionbarishighestspellrank) · [`IsInterruptAction`](#c_actionbarisinterruptaction) · [`IsItemAction`](#c_actionbarisitemaction) · [`IsMacroActionWithShowTooltip`](#c_actionbarismacroactionwithshowtooltip) · [`IsOnBarOrSpecialBar`](#c_actionbarisonbarorspecialbar) · [`IsPossessBarVisible`](#c_actionbarispossessbarvisible) · [`IsStackableAction`](#c_actionbarisstackableaction) · [`IsUsableAction`](#c_actionbarisusableaction) · [`PutActionInSlot`](#c_actionbarputactioninslot) · [`RegisterActionUIButton`](#c_actionbarregisteractionuibutton) · [`SetActionBarPage`](#c_actionbarsetactionbarpage) · [`ShouldOverrideBarShowHealthBar`](#c_actionbarshouldoverridebarshowhealthbar) · [`ShouldOverrideBarShowManaBar`](#c_actionbarshouldoverridebarshowmanabar) · [`ShouldShowKeyring`](#c_actionbarshouldshowkeyring) · [`ToggleAutoCastPetAction`](#c_actionbartoggleautocastpetaction) · [`UnregisterActionUIButton`](#c_actionbarunregisteractionuibutton) · [`UsesActionText`](#c_actionbarusesactiontext)

**Events:** [`ACTIONBAR_HIDEGRID`](events-1.md#actionbar_hidegrid) · [`ACTIONBAR_PAGE_CHANGED`](events-1.md#actionbar_page_changed) · [`ACTIONBAR_SHOWGRID`](events-1.md#actionbar_showgrid) · [`ACTIONBAR_SHOW_BOTTOMLEFT`](events-1.md#actionbar_show_bottomleft) · [`ACTIONBAR_SLOT_CHANGED`](events-1.md#actionbar_slot_changed) · [`ACTIONBAR_UPDATE_COOLDOWN`](events-1.md#actionbar_update_cooldown) · [`ACTIONBAR_UPDATE_STATE`](events-1.md#actionbar_update_state) · [`ACTIONBAR_UPDATE_USABLE`](events-1.md#actionbar_update_usable) · [`ACTION_RANGE_CHECK_UPDATE`](events-1.md#action_range_check_update) · [`ACTION_USABLE_CHANGED`](events-1.md#action_usable_changed) · [`PET_BAR_UPDATE`](events-2.md#pet_bar_update) · [`UPDATE_BONUS_ACTIONBAR`](events-2.md#update_bonus_actionbar) · [`UPDATE_EXTRA_ACTIONBAR`](events-2.md#update_extra_actionbar) · [`UPDATE_MULTI_CAST_ACTIONBAR`](events-2.md#update_multi_cast_actionbar) · [`UPDATE_OVERRIDE_ACTIONBAR`](events-2.md#update_override_actionbar)

**Types:** [`Enum.ActionBarSet`](#enumactionbarset)

## Functions

### C_ActionBar.EnableActionRangeCheck

```lua
C_ActionBar.EnableActionRangeCheck(actionID, enable)
```

Used in conjunction with ActionRangeCheckUpdate to inform the UI when an action goes in or out of range with its current target.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `enable` | `bool` | True if changes in range for the action should dispatch ActionRangeCheckUpdate. False if the action no longer needs the event. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.FindAssistedCombatActionButtons

```lua
slots = C_ActionBar.FindAssistedCombatActionButtons(setToSearch)
```

Returns the list of action bar slots that contain the Assisted Combat action spell.

| Argument | Type | Notes |
|---|---|---|
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"` |

| Returns | Type | Notes |
|---|---|---|
| `slots` | `table`&lt;`luaIndex`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.FindFlyoutActionButtons

```lua
slots = C_ActionBar.FindFlyoutActionButtons(flyoutID, setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"` |

| Returns | Type | Notes |
|---|---|---|
| `slots` | `table`&lt;`luaIndex`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.FindPetActionButtons

```lua
slots = C_ActionBar.FindPetActionButtons(petActionID, setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `petActionID` | `number` |  |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"` |

| Returns | Type | Notes |
|---|---|---|
| `slots` | `table`&lt;`luaIndex`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.FindSpellActionButtons

```lua
slots = C_ActionBar.FindSpellActionButtons(spellID, setToSearch)
```

Returns the list of action bar slots that contain a specified spell.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` | Expects a base spell, so if a spell is overridden the base ID should be provided. |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"`; `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `slots` | `table`&lt;`luaIndex`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_ActionBar.ForceUpdateAction

```lua
C_ActionBar.ForceUpdateAction(slotID, suppressEvents)
```

Force updates some internals for an action button slot.

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |
| `suppressEvents` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionAutocast

```lua
autocastAllowed, autocastEnabled = C_ActionBar.GetActionAutocast(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `autocastAllowed` | `bool` |  |
| `autocastEnabled` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionBarPage

```lua
currentPage = C_ActionBar.GetActionBarPage()
```

| Returns | Type | Notes |
|---|---|---|
| `currentPage` | `luaIndex` |  |

### C_ActionBar.GetActionChargeDuration

```lua
duration = C_ActionBar.GetActionChargeDuration(actionID)
```

Returns a duration object describing the active recharge time for an action.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionCharges

```lua
chargeInfo = C_ActionBar.GetActionCharges(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `chargeInfo` | [`SpellChargeInfo`](types-2.md#spellchargeinfo) |  |

Flags: `RequiresValidActionSlot` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionCooldown

```lua
cooldownInfo = C_ActionBar.GetActionCooldown(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `cooldownInfo` | [`SpellCooldownInfo`](types-2.md#spellcooldowninfo) |  |

Flags: `RequiresValidActionSlot` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionCooldownDuration

```lua
duration = C_ActionBar.GetActionCooldownDuration(actionID, ignoreGCD)
```

Returns a duration object describing the active cooldown duration for an action.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `ignoreGCD` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionDisplayCount

```lua
displayCount = C_ActionBar.GetActionDisplayCount(actionID, maxDisplayCount, replacementString)
```

Depending on the action type, return a string that is either the use count or number of charges. If value is beyond the display count parameter, returns the replacementString (defaults to '*').

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `maxDisplayCount` | `number` | default `9999` |
| `replacementString` | `cstring` | default `"*"` |

| Returns | Type | Notes |
|---|---|---|
| `displayCount` | `string` |  |

Flags: `RequiresValidActionSlot` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionLossOfControlCooldownDuration

```lua
duration = C_ActionBar.GetActionLossOfControlCooldownDuration(actionID)
```

Returns a duration object describing the active loss of control cooldown duration for an action.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionLossOfControlCooldownInfo

```lua
lossOfControlInfo = C_ActionBar.GetActionLossOfControlCooldownInfo(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `lossOfControlInfo` | [`SpellLossOfControlInfo`](types-2.md#spelllossofcontrolinfo) |  |

Flags: `RequiresValidActionSlot` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionText

```lua
text = C_ActionBar.GetActionText(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `MayReturnNothing` `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionTexture

```lua
textureFileID = C_ActionBar.GetActionTexture(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `textureFileID` | `fileID` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetActionUseCount

```lua
count = C_ActionBar.GetActionUseCount(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `RequiresValidActionSlot` `SecretWhenCooldownsRestricted` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetBonusBarIndex

```lua
bonusBarIndex = C_ActionBar.GetBonusBarIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `bonusBarIndex` | `luaIndex` |  |

### C_ActionBar.GetBonusBarIndexForSlot

```lua
bonusBarIndex? = C_ActionBar.GetBonusBarIndexForSlot(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `bonusBarIndex` | `luaIndex` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetBonusBarOffset

```lua
bonusBarOffset = C_ActionBar.GetBonusBarOffset()
```

| Returns | Type | Notes |
|---|---|---|
| `bonusBarOffset` | `number` |  |

### C_ActionBar.GetExtraBarIndex

```lua
extraBarIndex = C_ActionBar.GetExtraBarIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `extraBarIndex` | `luaIndex` |  |

### C_ActionBar.GetItemActionOnEquipSpellID

```lua
onEquipSpellID? = C_ActionBar.GetItemActionOnEquipSpellID(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `onEquipSpellID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetMultiCastBarIndex

```lua
multiCastBarIndex = C_ActionBar.GetMultiCastBarIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `multiCastBarIndex` | `luaIndex` |  |

### C_ActionBar.GetOverrideBarIndex

```lua
overrideBarIndex = C_ActionBar.GetOverrideBarIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `overrideBarIndex` | `luaIndex` |  |

### C_ActionBar.GetOverrideBarSkin

```lua
textureFileID? = C_ActionBar.GetOverrideBarSkin()
```

| Returns | Type | Notes |
|---|---|---|
| `textureFileID` | `fileID` | nilable |

### C_ActionBar.GetPetActionPetBarIndices

```lua
slots = C_ActionBar.GetPetActionPetBarIndices(petActionID, setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `petActionID` | `number` |  |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"` |

| Returns | Type | Notes |
|---|---|---|
| `slots` | `table`&lt;`luaIndex`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetProfessionQuality

```lua
quality? = C_ActionBar.GetProfessionQuality(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `quality` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetProfessionQualityInfo

```lua
info? = C_ActionBar.GetProfessionQualityInfo(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo`](types.md#craftingqualityinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetSpell

```lua
spellID = C_ActionBar.GetSpell(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.GetTempShapeshiftBarIndex

```lua
tempShapeshiftBarIndex = C_ActionBar.GetTempShapeshiftBarIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `tempShapeshiftBarIndex` | `luaIndex` |  |

### C_ActionBar.GetVehicleBarIndex

```lua
vehicleBarIndex = C_ActionBar.GetVehicleBarIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `vehicleBarIndex` | `luaIndex` |  |

### C_ActionBar.HasAction

```lua
hasAction = C_ActionBar.HasAction(actionID)
```

Returns true if an actionbar slot is populated with an action.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasAction` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasAssistedCombatActionButtons

```lua
hasButtons = C_ActionBar.HasAssistedCombatActionButtons(setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"` |

| Returns | Type | Notes |
|---|---|---|
| `hasButtons` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasBonusActionBar

```lua
hasBonusActionBar = C_ActionBar.HasBonusActionBar()
```

| Returns | Type | Notes |
|---|---|---|
| `hasBonusActionBar` | `bool` |  |

### C_ActionBar.HasExtraActionBar

```lua
hasExtraActionBar = C_ActionBar.HasExtraActionBar()
```

| Returns | Type | Notes |
|---|---|---|
| `hasExtraActionBar` | `bool` |  |

### C_ActionBar.HasFlyoutActionButtons

```lua
hasFlyoutActionButtons = C_ActionBar.HasFlyoutActionButtons(flyoutID, setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"` |

| Returns | Type | Notes |
|---|---|---|
| `hasFlyoutActionButtons` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasOverrideActionBar

```lua
hasOverrideActionBar = C_ActionBar.HasOverrideActionBar()
```

| Returns | Type | Notes |
|---|---|---|
| `hasOverrideActionBar` | `bool` |  |

### C_ActionBar.HasPetActionButtons

```lua
hasPetActionButtons = C_ActionBar.HasPetActionButtons(petActionID, setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `petActionID` | `number` |  |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"` |

| Returns | Type | Notes |
|---|---|---|
| `hasPetActionButtons` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasPetActionPetBarIndices

```lua
hasPetActionPetBarIndices = C_ActionBar.HasPetActionPetBarIndices(petActionID, setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `petActionID` | `number` |  |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"` |

| Returns | Type | Notes |
|---|---|---|
| `hasPetActionPetBarIndices` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasRangeRequirements

```lua
hasRangeRequirements = C_ActionBar.HasRangeRequirements(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasRangeRequirements` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.HasSpellActionButtons

```lua
hasSpellActionButtons = C_ActionBar.HasSpellActionButtons(spellID, setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"`; `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `hasSpellActionButtons` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ActionBar.HasTempShapeshiftActionBar

```lua
hasTempShapeshiftActionBar = C_ActionBar.HasTempShapeshiftActionBar()
```

| Returns | Type | Notes |
|---|---|---|
| `hasTempShapeshiftActionBar` | `bool` |  |

### C_ActionBar.HasVehicleActionBar

```lua
hasVehicleActionBar = C_ActionBar.HasVehicleActionBar()
```

| Returns | Type | Notes |
|---|---|---|
| `hasVehicleActionBar` | `bool` |  |

### C_ActionBar.IsActionInRange

```lua
isInRange? = C_ActionBar.IsActionInRange(actionID, target?)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `target` | `UnitToken` | optional |

| Returns | Type | Notes |
|---|---|---|
| `isInRange` | `bool` | nilable; If nil, range cannot be determined (eg. no target is available). |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsAssistedCombatAction

```lua
isAssistedCombatAction = C_ActionBar.IsAssistedCombatAction(slotID)
```

Returns whether the given action button contains the Assisted Combat action spell.

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAssistedCombatAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsAttackAction

```lua
isAttackAction = C_ActionBar.IsAttackAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAttackAction` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsAutoCastPetAction

```lua
isAutoCastPetAction = C_ActionBar.IsAutoCastPetAction(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAutoCastPetAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsAutoRepeatAction

```lua
isAutoRepeatAction = C_ActionBar.IsAutoRepeatAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAutoRepeatAction` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsConsumableAction

```lua
isConsumableAction = C_ActionBar.IsConsumableAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isConsumableAction` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsCurrentAction

```lua
isCurrentAction = C_ActionBar.IsCurrentAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCurrentAction` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsEnabledAutoCastPetAction

```lua
isEnabledAutoCastPetAction = C_ActionBar.IsEnabledAutoCastPetAction(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEnabledAutoCastPetAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsEquippedAction

```lua
isEquippedAction = C_ActionBar.IsEquippedAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEquippedAction` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsEquippedGearOutfitAction

```lua
isEquippedGearOutfitAction = C_ActionBar.IsEquippedGearOutfitAction(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEquippedGearOutfitAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsHarmfulAction

```lua
isHarmful = C_ActionBar.IsHarmfulAction(actionID, useNeutral)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `useNeutral` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHarmful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsHelpfulAction

```lua
isHelpful = C_ActionBar.IsHelpfulAction(actionID, useNeutral)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |
| `useNeutral` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHelpful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsHighestSpellRank

```lua
isHighestRank = C_ActionBar.IsHighestSpellRank(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHighestRank` | `boolean` |  |

**Not in Blizzard's docs**

### C_ActionBar.IsInterruptAction

```lua
isInterruptAction = C_ActionBar.IsInterruptAction(slotID)
```

Returns whether the given action button contains a spell that can interrupt spellcasting.

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isInterruptAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsItemAction

```lua
isItemAction = C_ActionBar.IsItemAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isItemAction` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsMacroActionWithShowTooltip

```lua
isMacroActionWithShowTooltip = C_ActionBar.IsMacroActionWithShowTooltip(actionID)
```

Returns whether the given action button contains a macro with an explicit #showtooltip directive.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isMacroActionWithShowTooltip` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsOnBarOrSpecialBar

```lua
isOnBarOrSpecialBar = C_ActionBar.IsOnBarOrSpecialBar(spellID, setToSearch)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |
| `setToSearch` | [`ActionBarSet`](#enumactionbarset) | default `"All"`; `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `isOnBarOrSpecialBar` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ActionBar.IsPossessBarVisible

```lua
isPossessBarVisible = C_ActionBar.IsPossessBarVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `isPossessBarVisible` | `bool` |  |

### C_ActionBar.IsStackableAction

```lua
isStackableAction = C_ActionBar.IsStackableAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isStackableAction` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.IsUsableAction

```lua
isUsable, isLackingResources = C_ActionBar.IsUsableAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUsable` | `bool` |  |
| `isLackingResources` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.PutActionInSlot

```lua
C_ActionBar.PutActionInSlot(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.RegisterActionUIButton

```lua
C_ActionBar.RegisterActionUIButton(checkboxFrame, actionID, cooldownFrame)
```

| Argument | Type | Notes |
|---|---|---|
| `checkboxFrame` | `SimpleCheckbox` |  |
| `actionID` | `luaIndex` |  |
| `cooldownFrame` | `CooldownFrame` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.SetActionBarPage

```lua
C_ActionBar.SetActionBarPage(pageIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `pageIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.ShouldOverrideBarShowHealthBar

```lua
showHealthBar = C_ActionBar.ShouldOverrideBarShowHealthBar()
```

| Returns | Type | Notes |
|---|---|---|
| `showHealthBar` | `bool` |  |

### C_ActionBar.ShouldOverrideBarShowManaBar

```lua
showManaBar = C_ActionBar.ShouldOverrideBarShowManaBar()
```

| Returns | Type | Notes |
|---|---|---|
| `showManaBar` | `bool` |  |

### C_ActionBar.ShouldShowKeyring

```lua
isKeyringEnabled = C_ActionBar.ShouldShowKeyring()
```

| Returns | Type | Notes |
|---|---|---|
| `isKeyringEnabled` | `bool` |  |

### C_ActionBar.ToggleAutoCastPetAction

```lua
C_ActionBar.ToggleAutoCastPetAction(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.UnregisterActionUIButton

```lua
C_ActionBar.UnregisterActionUIButton(checkboxFrame)
```

| Argument | Type | Notes |
|---|---|---|
| `checkboxFrame` | `SimpleCheckbox` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ActionBar.UsesActionText

```lua
usesActionText = C_ActionBar.UsesActionText(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `usesActionText` | `bool` |  |

Flags: `RequiresValidActionSlot` `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.ActionBarSet

Enumeration · from [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Mkb` | `1` |  |
| `Gamepad` | `2` |  |
| `All` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3
