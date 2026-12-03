# Secure snippets: what restricted code may call

[API index](README.md)

Secure handler snippets (the Lua strings run by `SecureHandlerWrapScript`, `_onclick`, `_onstate-*`, `_childupdate`, `Execute`, ...) run in a restricted environment. This page lists what that environment contains, read from Blizzard's own source at the pinned revision: [RestrictedEnvironment.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua), [RestrictedExecution.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedExecution.lua) and [RestrictedFrames.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua). Anything not listed here is nil inside a snippet. Where a name is an alias for a client API, the page says whether that API exists on Forever (per wowless).

Values coming back from these functions are scrubbed: tables are copied into restricted tables, and anything other than strings, numbers, booleans, nil and frame handles becomes nil.

## Lua functions

From `RESTRICTED_FUNCTIONS_SCOPE` in [RestrictedEnvironment.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua):

* `math`: the whole `math` library table (read-only copy).
* `string`: the whole `string` library table (read-only copy).
* `select`, `tonumber`, `tostring`, `rawtype` (= `type`), `format`, `gmatch`, `gsub`, `strbyte`, `strchar`, `strcmputf8i`, `strconcat`, `strfind`, `strjoin`, `strlen`, `strlenutf8`, `strlower`, `strmatch`, `strrep`, `strrev`, `strsplit`, `strsub`, `strtrim`, `strupper`, `abs`, `acos`, `asin`, `atan`, `atan2`, `ceil`, `cos`, `deg`, `exp`, `floor`, `frexp`, `ldexp`, `log`, `log10`, `max`, `min`, `mod`, `rad`, `random`, `sin`, `tan`

Restricted-table helpers from [RestrictedExecution.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedExecution.lua) (snippets cannot use plain tables; these work on restricted tables):

* `newtable` (= `rtable.newtable`), `copytable` (= `rtable.copytable`), `pairs` (= `rtable.pairs`), `ipairs` (= `rtable.ipairs`), `next` (= `rtable.next`), `unpack` (= `rtable.unpack`), `wipe` (= `rtable.wipe`), `tinsert` (= `rtable.insert`), `tremove` (= `rtable.remove`), `type` (= `rtable.type`), `rtgsub` (= `rtable.rtgsub`)
* `table.` `maxn` (= `rtable.maxn`), `insert` (= `rtable.insert`), `remove` (= `rtable.remove`), `sort` (= `rtable.sort`), `concat` (= `rtable.concat`), `wipe` (= `rtable.wipe`), `new` (= `rtable.newtable`)

## Game-state functions (direct)

Copied from the global environment by name (`DIRECT_MACRO_CONDITIONAL_NAMES`). They behave exactly like the normal API:

| Snippet name | Client API |
|---|---|
| `SecureCmdOptionParse` | [`SecureCmdOptionParse`](globals.md#securecmdoptionparse) |
| `GetShapeshiftForm` | [`GetShapeshiftForm`](globals.md#getshapeshiftform) |
| `IsStealthed` | [`IsStealthed`](globals.md#isstealthed) |
| `UnitExists` | [`UnitExists`](globals-2.md#unitexists) |
| `UnitIsDead` | [`UnitIsDead`](globals-2.md#unitisdead) |
| `UnitIsGhost` | [`UnitIsGhost`](globals-2.md#unitisghost) |
| `UnitPlayerOrPetInParty` | [`UnitPlayerOrPetInParty`](globals-2.md#unitplayerorpetinparty) |
| `UnitPlayerOrPetInRaid` | [`UnitPlayerOrPetInRaid`](globals-2.md#unitplayerorpetinraid) |
| `IsRightAltKeyDown` | [`IsRightAltKeyDown`](globals.md#isrightaltkeydown) |
| `IsLeftAltKeyDown` | [`IsLeftAltKeyDown`](globals.md#isleftaltkeydown) |
| `IsAltKeyDown` | [`IsAltKeyDown`](globals.md#isaltkeydown) |
| `IsRightControlKeyDown` | [`IsRightControlKeyDown`](globals.md#isrightcontrolkeydown) |
| `IsLeftControlKeyDown` | [`IsLeftControlKeyDown`](globals.md#isleftcontrolkeydown) |
| `IsControlKeyDown` | [`IsControlKeyDown`](globals.md#iscontrolkeydown) |
| `IsLeftShiftKeyDown` | [`IsLeftShiftKeyDown`](globals.md#isleftshiftkeydown) |
| `IsRightShiftKeyDown` | [`IsRightShiftKeyDown`](globals.md#isrightshiftkeydown) |
| `IsShiftKeyDown` | [`IsShiftKeyDown`](globals.md#isshiftkeydown) |
| `IsModifierKeyDown` | [`IsModifierKeyDown`](globals.md#ismodifierkeydown) |
| `IsModifiedClick` | [`IsModifiedClick`](globals.md#ismodifiedclick) |
| `GetMouseButtonClicked` | [`GetMouseButtonClicked`](globals.md#getmousebuttonclicked) |
| `IsMounted` | [`IsMounted`](globals.md#ismounted) |
| `IsSwimming` | [`IsSwimming`](globals.md#isswimming) |
| `IsSubmerged` | [`IsSubmerged`](globals.md#issubmerged) |
| `IsFlying` | [`IsFlying`](globals.md#isflying) |
| `IsFlyableArea` | [`IsFlyableArea`](globals.md#isflyablearea) |
| `IsAdvancedFlyableArea` | [`IsAdvancedFlyableArea`](globals.md#isadvancedflyablearea) |
| `IsDrivableArea` | [`IsDrivableArea`](globals.md#isdrivablearea) |
| `IsIndoors` | [`IsIndoors`](globals.md#isindoors) |
| `IsOutdoors` | [`IsOutdoors`](globals.md#isoutdoors) |
| `CanExitVehicle` | [`CanExitVehicle`](globals.md#canexitvehicle) |

## Game-state functions (wrapped)

Defined on `ENV` and wrapped so their results are scrubbed.

| Snippet name | What it calls |
|---|---|
| `FindSpellBookSlotBySpellID` | [`FindSpellBookSlotBySpellID`](globals.md#findspellbookslotbyspellid) |
| `GetActionBarPage` | [`C_ActionBar.GetActionBarPage`](C_ActionBar.md#c_actionbargetactionbarpage) |
| `GetBindingKey` | [`GetBindingKey`](globals.md#getbindingkey) |
| `GetBonusBarIndex` | [`C_ActionBar.GetBonusBarIndex`](C_ActionBar.md#c_actionbargetbonusbarindex) |
| `GetBonusBarOffset` | [`C_ActionBar.GetBonusBarOffset`](C_ActionBar.md#c_actionbargetbonusbaroffset) |
| `GetMultiCastTotemSpells` | [`GetMultiCastTotemSpells`](globals.md#getmulticasttotemspells) |
| `GetOverrideBarIndex` | [`C_ActionBar.GetOverrideBarIndex`](C_ActionBar.md#c_actionbargetoverridebarindex) |
| `GetTempShapeshiftBarIndex` | [`C_ActionBar.GetTempShapeshiftBarIndex`](C_ActionBar.md#c_actionbargettempshapeshiftbarindex) |
| `GetVehicleBarIndex` | [`C_ActionBar.GetVehicleBarIndex`](C_ActionBar.md#c_actionbargetvehiclebarindex) |
| `HasAction` | [`C_ActionBar.HasAction`](C_ActionBar.md#c_actionbarhasaction) |
| `HasBonusActionBar` | [`C_ActionBar.HasBonusActionBar`](C_ActionBar.md#c_actionbarhasbonusactionbar) |
| `HasExtraActionBar` | [`C_ActionBar.HasExtraActionBar`](C_ActionBar.md#c_actionbarhasextraactionbar) |
| `HasOverrideActionBar` | [`C_ActionBar.HasOverrideActionBar`](C_ActionBar.md#c_actionbarhasoverrideactionbar) |
| `HasTempShapeshiftActionBar` | [`C_ActionBar.HasTempShapeshiftActionBar`](C_ActionBar.md#c_actionbarhastempshapeshiftactionbar) |
| `HasVehicleActionBar` | [`C_ActionBar.HasVehicleActionBar`](C_ActionBar.md#c_actionbarhasvehicleactionbar) |
| `IsHarmfulItem` | [`C_Item.IsHarmfulItem`](C_Item.md#c_itemisharmfulitem) |
| `IsHelpfulItem` | [`C_Item.IsHelpfulItem`](C_Item.md#c_itemishelpfulitem) |
| `IsPressHoldReleaseSpell` | [`C_Spell.IsPressHoldReleaseSpell`](C_Spell.md#c_spellispressholdreleasespell) |
| `IsSpellHarmful` | [`C_Spell.IsSpellHarmful`](C_Spell.md#c_spellisspellharmful) |
| `IsSpellHelpful` | [`C_Spell.IsSpellHelpful`](C_Spell.md#c_spellisspellhelpful) |
| `UnitTargetsVehicleInRaidUI` | [`UnitTargetsVehicleInRaidUI`](globals-2.md#unittargetsvehicleinraidui) |
| `GetActionInfo(...)` | [`GetActionInfo`](globals.md#getactioninfo) ([RestrictedEnvironment.lua:172](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L172)) |
| `IsGamePadEnabled()` | [`C_GamePad.IsEnabled`](C_GamePad.md#c_gamepadisenabled) ([RestrictedEnvironment.lua:176](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L176)) |
| `GetGamePadState()` | [`C_GamePad.GetDeviceMappedState`](C_GamePad.md#c_gamepadgetdevicemappedstate) ([RestrictedEnvironment.lua:180](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L180)) |
| `PlayerCanAttack(unit)` | [`UnitCanAttack`](globals-2.md#unitcanattack) ([RestrictedEnvironment.lua:184](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L184)) |
| `PlayerCanAssist(unit)` | [`UnitCanAssist`](globals-2.md#unitcanassist) ([RestrictedEnvironment.lua:188](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L188)) |
| `PlayerIsChanneling()` | [`UnitChannelInfo`](globals-2.md#unitchannelinfo) ([RestrictedEnvironment.lua:192](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L192)) |
| `PlayerPetSummary()` | [`UnitCreatureFamily`](globals-2.md#unitcreaturefamily), [`UnitName`](globals-2.md#unitname) ([RestrictedEnvironment.lua:196](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L196)) |
| `PlayerInCombat()` | [`UnitAffectingCombat`](globals-2.md#unitaffectingcombat) ([RestrictedEnvironment.lua:200](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L200)) |
| `PlayerInGroup()` | [`IsInGroup`](globals.md#isingroup), [`IsInRaid`](globals.md#isinraid) ([RestrictedEnvironment.lua:204](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L204)) |
| `UnitHasVehicleUI(unit)` | [`UnitCanAssist`](globals-2.md#unitcanassist), [`UnitHasVehicleUI`](globals-2.md#unithasvehicleui) ([RestrictedEnvironment.lua:209](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L209)) |
| `GetTransmogOutfitIndex(outfitID)` | [`C_TransmogOutfitInfo.GetOutfitInfo`](C_TransmogOutfitInfo.md#c_transmogoutfitinfogetoutfitinfo) ([RestrictedEnvironment.lua:216](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L216)) |
| `print(...)` | global Lua function `print` ([RestrictedEnvironment.lua:237](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L237)) |
| `RegisterStateDriver(frameHandle, ...)` | global Lua function `RegisterStateDriver` ([RestrictedEnvironment.lua:241](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L241)) |
| `UnregisterStateDriver(frameHandle, ...)` | global Lua function `UnregisterStateDriver` ([RestrictedEnvironment.lua:245](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L245)) |
| `RegisterAttributeDriver(frameHandle, ...)` | global Lua function `RegisterAttributeDriver` ([RestrictedEnvironment.lua:249](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L249)) |
| `UnregisterAttributeDriver(frameHandle, ...)` | global Lua function `UnregisterAttributeDriver` ([RestrictedEnvironment.lua:253](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L253)) |
| `RegisterUnitWatch(frameHandle, ...)` | global Lua function `RegisterUnitWatch` ([RestrictedEnvironment.lua:257](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L257)) |
| `UnregisterUnitWatch(frameHandle, ...)` | global Lua function `UnregisterUnitWatch` ([RestrictedEnvironment.lua:261](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L261)) |
| `UnitWatchRegistered(frameHandle, ...)` | global Lua function `UnitWatchRegistered` ([RestrictedEnvironment.lua:265](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedEnvironment.lua#L265)) |

<details><summary>Source of the wrapped functions</summary>

```lua
function ENV.GetActionInfo(...)
	return scrubActionInfo(GetActionInfo(...));
end

function ENV.IsGamePadEnabled()
	return C_GamePad.IsEnabled();
end

function ENV.GetGamePadState()
	return C_GamePad.GetDeviceMappedState();
end

function ENV.PlayerCanAttack(unit)
	return UnitCanAttack("player", unit)
end

function ENV.PlayerCanAssist(unit)
	return UnitCanAssist("player", unit)
end

function ENV.PlayerIsChanneling()
	return (UnitChannelInfo("player") ~= nil)
end

function ENV.PlayerPetSummary()
	return UnitCreatureFamily("pet"), (UnitName("pet"))
end

function ENV.PlayerInCombat()
	return UnitAffectingCombat("player") or UnitAffectingCombat("pet")
end

function ENV.PlayerInGroup()
	return (IsInRaid() and "raid")
		or (IsInGroup() and "party")
end

function ENV.UnitHasVehicleUI(unit)
	unit = tostring(unit);
	return UnitHasVehicleUI(unit) and
		(UnitCanAssist("player", unit:gsub("(%D+)(%d*)", "%1pet%2")) and true) or
		(UnitCanAssist("player", unit) and false);
end

function ENV.GetTransmogOutfitIndex(outfitID)
	local outfitInfo = C_TransmogOutfitInfo.GetOutfitInfo(outfitID);

	if outfitInfo then
		return outfitInfo.playerFacingOutfitIndex;
	else
		return nil;
	end
end

function ENV.print(...)
	_G.print(ScrubOutboundValues(...));
end

function ENV.RegisterStateDriver(frameHandle, ...)
	_G.RegisterStateDriver(GetFrameHandleFrame(frameHandle), scrub(...));
end

function ENV.UnregisterStateDriver(frameHandle, ...)
	_G.UnregisterStateDriver(GetFrameHandleFrame(frameHandle), scrub(...));
end

function ENV.RegisterAttributeDriver(frameHandle, ...)
	_G.RegisterAttributeDriver(GetFrameHandleFrame(frameHandle), scrub(...));
end

function ENV.UnregisterAttributeDriver(frameHandle, ...)
	_G.UnregisterAttributeDriver(GetFrameHandleFrame(frameHandle), scrub(...));
end

function ENV.RegisterUnitWatch(frameHandle, ...)
	_G.RegisterUnitWatch(GetFrameHandleFrame(frameHandle), scrub(...));
end

function ENV.UnregisterUnitWatch(frameHandle, ...)
	_G.UnregisterUnitWatch(GetFrameHandleFrame(frameHandle));
end

function ENV.UnitWatchRegistered(frameHandle, ...)
	return _G.UnitWatchRegistered(GetFrameHandleFrame(frameHandle));
end
```

</details>

## Frame handle methods

Frames reach snippets as handles (`self`, `owner`, `control`, `self:GetFrameRef(...)`). From [RestrictedFrames.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua), a handle has exactly these methods (67). In combat most of them only work on protected frames; `GetName`, `GetObjectType`, `IsObjectType` and `IsProtected` work on any handle.

### GETTER methods

| Method | Source |
|---|---|
| `handle:GetName()` | [RestrictedFrames.lua:104](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L104) |
| `handle:GetID()` | [RestrictedFrames.lua:108](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L108) |
| `handle:IsShown()` | [RestrictedFrames.lua:112](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L112) |
| `handle:IsVisible()` | [RestrictedFrames.lua:116](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L116) |
| `handle:GetWidth()` | [RestrictedFrames.lua:120](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L120) |
| `handle:GetHeight()` | [RestrictedFrames.lua:124](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L124) |
| `handle:GetScale()` | [RestrictedFrames.lua:128](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L128) |
| `handle:GetEffectiveScale()` | [RestrictedFrames.lua:132](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L132) |
| `handle:GetRect()` | [RestrictedFrames.lua:136](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L136) |
| `handle:GetFrameLevel()` | [RestrictedFrames.lua:147](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L147) |
| `handle:GetFrameStrata()` | [RestrictedFrames.lua:151](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L151) |
| `handle:IsMouseEnabled()` | [RestrictedFrames.lua:155](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L155) |
| `handle:IsMouseClickEnabled()` | [RestrictedFrames.lua:159](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L159) |
| `handle:IsMouseMotionEnabled()` | [RestrictedFrames.lua:163](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L163) |
| `handle:IsKeyboardEnabled()` | [RestrictedFrames.lua:167](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L167) |
| `handle:IsGamePadButtonEnabled()` | [RestrictedFrames.lua:171](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L171) |
| `handle:IsGamePadStickEnabled()` | [RestrictedFrames.lua:175](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L175) |
| `handle:GetObjectType()` | [RestrictedFrames.lua:179](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L179) |
| `handle:IsObjectType(ot)` | [RestrictedFrames.lua:183](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L183) |
| `handle:IsProtected()` | [RestrictedFrames.lua:187](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L187) |
| `handle:GetAttribute(name)` | [RestrictedFrames.lua:192](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L192) |
| `handle:GetFrameRef(label)` | [RestrictedFrames.lua:205](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L205) |
| `handle:GetEffectiveAttribute(name, button, prefix, suffix)` | [RestrictedFrames.lua:217](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L217) |
| `handle:GetChildren()` | [RestrictedFrames.lua:292](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L292) |
| `handle:GetChildList(tbl)` | [RestrictedFrames.lua:296](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L296) |
| `handle:GetParent()` | [RestrictedFrames.lua:300](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L300) |
| `handle:GetMousePosition()` | [RestrictedFrames.lua:307](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L307) |
| `handle:IsUnderMouse(recursive)` | [RestrictedFrames.lua:360](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L360) |
| `handle:GetNumPoints()` | [RestrictedFrames.lua:371](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L371) |
| `handle:GetPoint(i)` | [RestrictedFrames.lua:375](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L375) |

### SETTER methods and actions

| Method | Source |
|---|---|
| `handle:Show(skipAttr)` | [RestrictedFrames.lua:394](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L394) |
| `handle:Hide(skipAttr)` | [RestrictedFrames.lua:402](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L402) |
| `handle:SetID(id)` | [RestrictedFrames.lua:410](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L410) |
| `handle:SetWidth(width)` | [RestrictedFrames.lua:414](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L414) |
| `handle:SetHeight(height)` | [RestrictedFrames.lua:418](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L418) |
| `handle:SetScale(scale)` | [RestrictedFrames.lua:422](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L422) |
| `handle:SetAlpha(alpha)` | [RestrictedFrames.lua:426](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L426) |
| `handle:ClearAllPoints()` | [RestrictedFrames.lua:442](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L442) |
| `handle:SetPoint(point, relframe, relpoint, xofs, yofs)` | [RestrictedFrames.lua:446](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L446) |
| `handle:SetAllPoints(relframe)` | [RestrictedFrames.lua:500](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L500) |
| `handle:SetAttribute(name, value)` | [RestrictedFrames.lua:522](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L522) |
| `handle:ClearBindings()` | [RestrictedFrames.lua:537](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L537) |
| `handle:ClearBinding(key)` | [RestrictedFrames.lua:541](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L541) |
| `handle:SetBindingClick(priority, key, name, button)` | [RestrictedFrames.lua:545](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L545) |
| `handle:SetBinding(priority, key, action)` | [RestrictedFrames.lua:564](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L564) |
| `handle:SetBindingSpell(priority, key, spell)` | [RestrictedFrames.lua:572](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L572) |
| `handle:SetBindingMacro(priority, key, macro)` | [RestrictedFrames.lua:580](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L580) |
| `handle:SetBindingItem(priority, key, item)` | [RestrictedFrames.lua:590](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L590) |
| `handle:Raise()` | [RestrictedFrames.lua:598](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L598) |
| `handle:Lower()` | [RestrictedFrames.lua:602](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L602) |
| `handle:SetFrameLevel(level)` | [RestrictedFrames.lua:606](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L606) |
| `handle:SetFrameStrata(strata)` | [RestrictedFrames.lua:610](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L610) |
| `handle:SetParent(handle)` | [RestrictedFrames.lua:614](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L614) |
| `handle:EnableMouse(isEnabled)` | [RestrictedFrames.lua:631](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L631) |
| `handle:EnableKeyboard(isEnabled)` | [RestrictedFrames.lua:635](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L635) |
| `handle:EnableGamePadButton(isEnabled)` | [RestrictedFrames.lua:639](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L639) |
| `handle:EnableGamePadStick(isEnabled)` | [RestrictedFrames.lua:643](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L643) |
| `handle:RegisterAutoHide(duration)` | [RestrictedFrames.lua:647](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L647) |
| `handle:UnregisterAutoHide()` | [RestrictedFrames.lua:651](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L651) |
| `handle:AddToAutoHide(handle)` | [RestrictedFrames.lua:655](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L655) |

### Type specific methods

| Method | Source |
|---|---|
| `handle:Disable()` | [RestrictedFrames.lua:673](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L673) |
| `handle:Enable()` | [RestrictedFrames.lua:682](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L682) |

### Control handle methods

| Method | Source |
|---|---|
| `handle:Run(body, ...)` | [RestrictedFrames.lua:705](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L705) |
| `handle:RunFor(otherHandle, body, ...)` | [RestrictedFrames.lua:725](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L725) |
| `handle:RunAttribute(snippetAttr, ...)` | [RestrictedFrames.lua:743](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L743) |
| `handle:ChildUpdate(snippetid, message)` | [RestrictedFrames.lua:795](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L795) |
| `handle:CallMethod(methodName, ...)` | [RestrictedFrames.lua:819](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L819) |

<details><summary>Source of the handle methods</summary>

```lua
function HANDLE:GetName()
	return scrub(LOCAL_CHECK_Frame.GetName(GetUnprotectedHandleFrame(self)));
end

function HANDLE:GetID()
	return scrub(LOCAL_CHECK_Frame.GetID(GetHandleFrame(self)));
end

function HANDLE:IsShown()
	return scrub(LOCAL_CHECK_Frame.IsShown(GetHandleFrame(self)));
end

function HANDLE:IsVisible()
	return scrub(LOCAL_CHECK_Frame.IsVisible(GetHandleFrame(self)));
end

function HANDLE:GetWidth()
	return scrub(LOCAL_CHECK_Frame.GetWidth(GetHandleFrame(self)));
end

function HANDLE:GetHeight()
	return scrub(LOCAL_CHECK_Frame.GetHeight(GetHandleFrame(self)));
end

function HANDLE:GetScale()
	return scrub(LOCAL_CHECK_Frame.GetScale(GetHandleFrame(self)));
end

function HANDLE:GetEffectiveScale()
	return scrub(LOCAL_CHECK_Frame.GetEffectiveScale(GetHandleFrame(self)))
end

function HANDLE:GetRect()
	local frame = GetHandleFrame(self);
	if LOCAL_CHECK_Frame.IsAnchoringRestricted(frame) then
		return nil;
	end

	return scrub(LOCAL_CHECK_Frame.GetRect(frame));
end

function HANDLE:GetFrameLevel()
	return scrub(LOCAL_CHECK_Frame.GetFrameLevel(GetHandleFrame(self)));
end

function HANDLE:GetFrameStrata()
	return scrub(LOCAL_CHECK_Frame.GetFrameStrata(GetHandleFrame(self)));
end

function HANDLE:IsMouseEnabled()
	return scrub(LOCAL_CHECK_Frame.IsMouseEnabled(GetHandleFrame(self)));
end

function HANDLE:IsMouseClickEnabled()
	return scrub(LOCAL_CHECK_Frame.IsMouseClickEnabled(GetHandleFrame(self)));
end

function HANDLE:IsMouseMotionEnabled()
	return scrub(LOCAL_CHECK_Frame.IsMouseMotionEnabled(GetHandleFrame(self)));
end

function HANDLE:IsKeyboardEnabled()
	return scrub(LOCAL_CHECK_Frame.IsKeyboardEnabled(GetHandleFrame(self)));
end

function HANDLE:IsGamePadButtonEnabled()
	return scrub(LOCAL_CHECK_Frame.IsGamePadButtonEnabled(GetHandleFrame(self)));
end

function HANDLE:IsGamePadStickEnabled()
	return scrub(LOCAL_CHECK_Frame.IsGamePadStickEnabled(GetHandleFrame(self)));
end

function HANDLE:GetObjectType()
	return LOCAL_CHECK_Frame.GetObjectType(GetUnprotectedHandleFrame(self))
end

function HANDLE:IsObjectType(ot)
	return LOCAL_CHECK_Frame.IsObjectType(GetUnprotectedHandleFrame(self), tostring(ot))
end

function HANDLE:IsProtected()
	return LOCAL_CHECK_Frame.IsProtected(GetUnprotectedHandleFrame(self));
end

function HANDLE:GetAttribute(name)
	if (type(name) ~= "string" or name:match("^_")) then
		return;
	end
	local val = LOCAL_CHECK_Frame.GetAttribute(GetHandleFrame(self), name)
	local tv = type(val);
	if (tv == "userdata" and IsFrameHandle(val)) then
		return val;
	else
		return scrub(val);
	end
end

function HANDLE:GetFrameRef(label)
	if (type(label) ~= "string") then
		return;
	end
	local val = LOCAL_CHECK_Frame.GetAttribute(GetHandleFrame(self), "frameref-" .. label);
	local tv = type(val);
	if (tv == "userdata" and IsFrameHandle(val)) then
		return val;
	end
	return nil;
end

function HANDLE:GetEffectiveAttribute(name, button, prefix, suffix)
	if (type(name) ~= "string" or name:match("^_")) then
		return;
	end
	if (button ~= nil) then button = tostring(button) end
	if (prefix ~= nil) then
		prefix = tostring(prefix)
		if (prefix:match("^_")) then
			prefix = nil;
		end
	end
	if (suffix ~= nil) then suffix = tostring(suffix) end
	local val = SecureButton_GetModifiedAttribute(GetHandleFrame(self), name, button, prefix, suffix);
	local tv = type(val);
	if (tv == "userdata" and IsFrameHandle(val)) then
		return val;
	else
		return scrub(val);
	end
end

function HANDLE:GetChildren()
	return FrameHandleMapper(not InCombatLockdown(), LOCAL_CHECK_Frame.GetChildren(GetHandleFrame(self)));
end

function HANDLE:GetChildList(tbl)
	return FrameHandleInserter(not InCombatLockdown(), tbl, LOCAL_CHECK_Frame.GetChildren(GetHandleFrame(self)));
end

function HANDLE:GetParent()
	return FrameHandleMapper(not InCombatLockdown(), LOCAL_CHECK_Frame.GetParent(GetHandleFrame(self)));
end

function HANDLE:GetMousePosition()
	local frame = GetHandleFrame(self);
	local x, y = GetCursorPosition()
	local l, b, w, h = scrub(LOCAL_CHECK_Frame.GetRect(frame))
	if (not w or not h or w == 0 or h == 0) then return nil; end
	local e = scrub(LOCAL_CHECK_Frame.GetEffectiveScale(frame));
	if not e then return nil; end
	x, y = x / e, y / e;
	x = x - l
	y = y - b
	if x < 0 or x > w or y < 0 or y > h then
		return nil
	else
		return x / w, y / h
	end
end

function HANDLE:IsUnderMouse(recursive)
	local frame = GetHandleFrame(self);
	local cursorX, cursorY = GetCursorPosition();
	if CheckUnderMouse(frame, cursorX, cursorY) then
		return true;
	elseif recursive then
		return RF_CheckUnderMouse(cursorX, cursorY, LOCAL_CHECK_Frame.GetChildren(frame));
	end
	return false;
end

function HANDLE:GetNumPoints()
	return scrub(LOCAL_CHECK_Frame.GetNumPoints(GetHandleFrame(self)));
end

function HANDLE:GetPoint(i)
	local frame = GetHandleFrame(self);
	if LOCAL_CHECK_Frame.IsAnchoringRestricted(frame) then
		return nil;
	end

	local point, relativeFrame, relative, dx, dy = scrub(LOCAL_CHECK_Frame.GetPoint(frame, i));
	local handle;
	if (relativeFrame) then
		handle = FrameHandleMapper(not InCombatLockdown(), relativeFrame);
	end
	if (handle or not relativeFrame) then
		return point, handle, relative, dx, dy;
	end
end

function HANDLE:Show(skipAttr)
	local frame = GetHandleFrame(self);
	LOCAL_CHECK_Frame.Show(frame);
	if (not skipAttr) then
		LOCAL_CHECK_Frame.SetAttribute(frame, "statehidden", nil);
	end
end

function HANDLE:Hide(skipAttr)
	local frame = GetHandleFrame(self);
	LOCAL_CHECK_Frame.Hide(frame);
	if (not skipAttr) then
		LOCAL_CHECK_Frame.SetAttribute(frame, "statehidden", true);
	end
end

function HANDLE:SetID(id)
	LOCAL_CHECK_Frame.SetID(GetHandleFrame(self), tonumber(id) or 0);
end

function HANDLE:SetWidth(width)
	LOCAL_CHECK_Frame.SetWidth(GetHandleFrame(self), tonumber(width));
end

function HANDLE:SetHeight(height)
	LOCAL_CHECK_Frame.SetHeight(GetHandleFrame(self), tonumber(height));
end

function HANDLE:SetScale(scale)
	LOCAL_CHECK_Frame.SetScale(GetHandleFrame(self), tonumber(scale));
end

function HANDLE:SetAlpha(alpha)
	LOCAL_CHECK_Frame.SetAlpha(GetHandleFrame(self), tonumber(alpha));
end

function HANDLE:ClearAllPoints()
	LOCAL_CHECK_Frame.ClearAllPoints(GetHandleFrame(self));
end

function HANDLE:SetPoint(point, relframe, relpoint, xofs, yofs)
	if (type(relpoint) == "number") then
		relpoint, xofs, yofs = nil, relpoint, xofs;
	end
	if (relpoint == nil) then
		relpoint = point;
	end
	if ((xofs == nil) and (yofs == nil)) then
		xofs, yofs = 0, 0;
	else
		xofs, yofs = tonumber(xofs), tonumber(yofs);
	end
	if (not _set_points[point]) then
		error("Invalid point '" .. tostring(point) .. "'");
		return;
	end
	if (not _set_points[relpoint]) then
		error("Invalid relative point '" .. tostring(relpoint) .. "'");
		return;
	end
	if (not (xofs and yofs)) then
		error("Invalid offset");
		return
	end

	local frame = GetHandleFrame(self);

	local realrelframe = nil;
	if (type(relframe) == "userdata") then
		-- **MUST** be protected
		realrelframe = GetFrameHandleFrame(relframe, true, true);
		if (not realrelframe) then
			error("Invalid relative frame handle");
			return;
		end
	elseif ((relframe == nil) or (relframe == "$screen")) then
		realrelframe = nil;
	elseif (relframe == "$cursor") then
		local cx, cy = GetCursorPosition();
		local eff = LOCAL_CHECK_Frame.GetEffectiveScale(frame);
		xofs = xofs + (cx / eff);
		yofs = yofs + (cy / eff);
		relpoint = "BOTTOMLEFT";
		realrelframe = nil;
	elseif (relframe == "$parent") then
		realrelframe = LOCAL_CHECK_Frame.GetParent(frame);
	else
		error("Invalid relative frame id '" .. tostring(relframe) .. "'");
		return;
	end

	LOCAL_CHECK_Frame.SetPoint(frame, point, realrelframe, relpoint, xofs, yofs);
end

function HANDLE:SetAllPoints(relframe)
	local frame = GetHandleFrame(self);

	local realrelframe = nil;
	if (type(relframe) == "userdata") then
		realrelframe = GetFrameHandleFrame(relframe, true, true);
		if (not realrelframe) then
			error("Invalid relative frame handle");
			return;
		end
	elseif ((relframe == nil) or (relframe == "$screen")) then
		realrelframe = nil;
	elseif (relframe == "$parent") then
		realrelframe = LOCAL_CHECK_Frame.GetParent(frame);
	else
		error("Invalid relative frame id '" .. tostring(relframe) .. "'");
		return;
	end

	LOCAL_CHECK_Frame.SetAllPoints(frame, realrelframe);
end

function HANDLE:SetAttribute(name, value)
	if (type(name) ~= "string" or name:match("^_")) then
		error("Invalid attribute name");
		return;
	end
	local tv = type(value);
	if (tv ~= "string" and tv ~= "nil" and tv ~= "number" and tv ~= "boolean") then
		if (not (tv == "userdata" and IsFrameHandle(value))) then
			error("Invalid attribute value");
			return;
		end
	end
	LOCAL_CHECK_Frame.SetAttribute(GetHandleFrame(self), name, value);
end

function HANDLE:ClearBindings()
	ClearOverrideBindings(GetHandleFrame(self));
end

function HANDLE:ClearBinding(key)
	SetOverrideBinding(GetHandleFrame(self), true, key, nil);
end

function HANDLE:SetBindingClick(priority, key, name, button)
	local tn = type(name);
	if (tn == "userdata") then
		if (IsFrameHandle(name)) then
			name = name:GetName();
			tn = type(name);
		end
	end
	if (tn ~= "string" or name:match(":")) then
		error("Invalid click target name");
		return;
	end
	if ((button ~= nil) and type(button) ~= "string") then
		error("Invalid button name");
		return;
	end
	SetOverrideBindingClick(GetHandleFrame(self), priority, key, name, button);
end

function HANDLE:SetBinding(priority, key, action)
	if (action ~= nil and type(action) ~= "string") then
		error("Invalid binding action");
		return;
	end
	SetOverrideBinding(GetHandleFrame(self), priority, key, action);
end

function HANDLE:SetBindingSpell(priority, key, spell)
	if (type(spell) ~= "string") then
		error("Invalid binding spell");
		return;
	end
	SetOverrideBindingSpell(GetHandleFrame(self), priority, key, spell);
end

function HANDLE:SetBindingMacro(priority, key, macro)
	if (type(macro) == "number") then
		macro = tostring(macro);
	elseif (type(macro) ~= "string") then
		error("Invalid binding macro");
		return;
	end
	SetOverrideBindingMacro(GetHandleFrame(self), priority, key, macro);
end

function HANDLE:SetBindingItem(priority, key, item)
	if (type(item) ~= "string") then
		error("Invalid binding item");
		return;
	end
	SetOverrideBindingItem(GetHandleFrame(self), priority, key, item);
end

function HANDLE:Raise()
	LOCAL_CHECK_Frame.Raise(GetHandleFrame(self));
end

function HANDLE:Lower()
	LOCAL_CHECK_Frame.Lower(GetHandleFrame(self));
end

function HANDLE:SetFrameLevel(level)
	LOCAL_CHECK_Frame.SetFrameLevel(GetHandleFrame(self), tonumber(level));
end

function HANDLE:SetFrameStrata(strata)
	LOCAL_CHECK_Frame.SetFrameStrata(GetHandleFrame(self), tostring(strata));
end

function HANDLE:SetParent(handle)
	local parent = nil;
	if (handle ~= nil) then
		if (type(handle) ~= "userdata") then
			error("Invalid frame handle for SetParent");
			return;
		end
		parent = GetFrameHandleFrame(handle, true, true);
		if (not parent) then
			error("Invalid frame handle for SetParent");
			return;
		end
	end

	LOCAL_CHECK_Frame.SetParent(GetHandleFrame(self), parent);
end

function HANDLE:EnableMouse(isEnabled)
	LOCAL_CHECK_Frame.EnableMouse(GetHandleFrame(self), (isEnabled and true) or false);
end

function HANDLE:EnableKeyboard(isEnabled)
	LOCAL_CHECK_Frame.EnableKeyboard(GetHandleFrame(self), (isEnabled and true) or false);
end

function HANDLE:EnableGamePadButton(isEnabled)
	LOCAL_CHECK_Frame.EnableGamePadButton(GetHandleFrame(self), (isEnabled and true) or false);
end

function HANDLE:EnableGamePadStick(isEnabled)
	LOCAL_CHECK_Frame.EnableGamePadStick(GetHandleFrame(self), (isEnabled and true) or false);
end

function HANDLE:RegisterAutoHide(duration)
	RegisterAutoHide(GetHandleFrame(self), tonumber(duration));
end

function HANDLE:UnregisterAutoHide()
	UnregisterAutoHide(GetHandleFrame(self));
end

function HANDLE:AddToAutoHide(handle)
	if (type(handle) ~= "userdata") then
		error("Invalid frame handle for AddToAutoHide");
		return;
	end

	local child = GetFrameHandleFrame(handle, true, true);
	if (not child) then
		error("Invalid frame handle for AddToAutoHide");
		return;
	end

	AddToAutoHide(GetHandleFrame(self), child);
end

function HANDLE:Disable()
	local frame = GetHandleFrame(self);
	if (not LOCAL_CHECK_Frame.IsObjectType(frame, "Button")) then
		error("Frame is not a Button");
		return;
	end
	LOCAL_CHECK_Button.Disable(frame);
end

function HANDLE:Enable()
	local frame = GetHandleFrame(self);
	if (not LOCAL_CHECK_Frame.IsObjectType(frame, "Button")) then
		error("Frame is not a Button");
		return;
	end
	LOCAL_CHECK_Button.Enable(frame);
end

function HANDLE:Run(body, ...)
	local frame = GetHandleFrame(self);
	if (not frame) then
		error("Invalid control handle");
		return;
	end
	if (type(body) ~= "string") then
		error("Invalid function body");
		return;
	end
	local env = GetManagedEnvironment(frame, true);
	local selfHandle = GetFrameHandle(frame, true);
	if (not selfHandle) then
		-- NOTE: This should never actually happen since the frame must
		-- be protected to have an environment or control!
		return;
	end
	return scrub(CallRestrictedClosure(frame, "self,...", env, self, body, self, ...));
end

function HANDLE:RunFor(otherHandle, body, ...)
	local frame = GetHandleFrame(self);
	if (not frame) then
		error("Invalid control handle");
		return;
	end
	if ((otherHandle ~= nil) and (not IsFrameHandle(otherHandle))) then
		error("Invalid handle for other frame");
		return;
	end
	if (type(body) ~= "string") then
		error("Invalid function body");
		return;
	end
	local env = GetManagedEnvironment(frame, true);
	return scrub(CallRestrictedClosure(frame, "self,...", env, self, body, otherHandle, ...));
end

function HANDLE:RunAttribute(snippetAttr, ...)
	local frame = GetHandleFrame(self);
	if (not frame) then
		error("Invalid control handle");
		return;
	end
	if (type(snippetAttr) ~= "string") then
		error("Invalid snippet attribute");
		return;
	end
	local body = LOCAL_CHECK_Frame.GetAttribute(frame, snippetAttr);
	if (type(body) ~= "string") then
		error("Invalid snippet body");
		return;
	end
	local env = GetManagedEnvironment(frame, true);
	local selfHandle = GetFrameHandle(frame, true);
	if (not selfHandle) then
		-- NOTE: This should never actually happen since the frame must
		-- be protected to have an environment or control!
		return
	end
	return scrub(CallRestrictedClosure(frame, "self,...", env, self, body, self, ...));
end

function HANDLE:ChildUpdate(snippetid, message)
	local frame = GetHandleFrame(self);
	if (not frame) then
		error("Invalid control handle");
		return;
	end
	local env = GetManagedEnvironment(frame, true);
	ChildUpdate_Helper(env, self, snippetid, message, LOCAL_CHECK_Frame.GetChildren(frame));
end

function HANDLE:CallMethod(methodName, ...)
	local frame = GetHandleFrame(self);
	if (not frame) then
		error("Invalid control handle");
		return;
	end
	if (type(methodName) ~= "string") then
		error("Method name must be a string");
		return;
	end
	-- Use a pcall wrapper here to ensure that execution continues
	-- regardless
	local ok, err = securecall(pcall, CallMethod_inner, frame, methodName, scrub(...));
	if (err) then
		SoftError(err);
	end
end
```

</details>
