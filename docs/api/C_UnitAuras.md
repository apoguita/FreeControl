# C_UnitAuras

[API index](README.md)

Namespace · 38 functions on WoW Forever, 38 documented by Blizzard

Blizzard system [UnitAuras](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitAuraDocumentation.lua)

**Functions:** [`AddAuraSound`](#c_unitaurasaddaurasound) · [`AddBlockedAura`](#c_unitaurasaddblockedaura) · [`AddPrivateAuraAnchor`](#c_unitaurasaddprivateauraanchor) · [`AuraIsBigDefensive`](#c_unitaurasauraisbigdefensive) · [`AuraIsPrivate`](#c_unitaurasauraisprivate) · [`CancelAuraByInstanceID`](#c_unitaurascancelaurabyinstanceid) · [`ClearBlockedAuras`](#c_unitaurasclearblockedauras) · [`DoesAuraHaveExpirationTime`](#c_unitaurasdoesaurahaveexpirationtime) · [`GetAuraApplicationDisplayCount`](#c_unitaurasgetauraapplicationdisplaycount) · [`GetAuraBaseDuration`](#c_unitaurasgetaurabaseduration) · [`GetAuraCasterGUID`](#c_unitaurasgetauracasterguid) · [`GetAuraDataByAuraInstanceID`](#c_unitaurasgetauradatabyaurainstanceid) · [`GetAuraDataByIndex`](#c_unitaurasgetauradatabyindex) · [`GetAuraDataBySlot`](#c_unitaurasgetauradatabyslot) · [`GetAuraDataBySpellName`](#c_unitaurasgetauradatabyspellname) · [`GetAuraDispelTypeColor`](#c_unitaurasgetauradispeltypecolor) · [`GetAuraDuration`](#c_unitaurasgetauraduration) · [`GetAuraSlots`](#c_unitaurasgetauraslots) · [`GetBuffDataByIndex`](#c_unitaurasgetbuffdatabyindex) · [`GetCooldownAuraBySpellID`](#c_unitaurasgetcooldownaurabyspellid) · [`GetDebuffDataByIndex`](#c_unitaurasgetdebuffdatabyindex) · [`GetGroupBuffVisualAlerts`](#c_unitaurasgetgroupbuffvisualalerts) · [`GetHiddenGroupBuffs`](#c_unitaurasgethiddengroupbuffs) · [`GetPlayerAuraBySpellID`](#c_unitaurasgetplayeraurabyspellid) · [`GetRefreshCarryOverDuration`](#c_unitaurasgetrefreshcarryoverduration) · [`GetRefreshExtendedDuration`](#c_unitaurasgetrefreshextendedduration) · [`GetUnitAuraBySpellID`](#c_unitaurasgetunitaurabyspellid) · [`GetUnitAuraInstanceIDs`](#c_unitaurasgetunitaurainstanceids) · [`GetUnitAuras`](#c_unitaurasgetunitauras) · [`IsAuraFilteredOutByInstanceID`](#c_unitaurasisaurafilteredoutbyinstanceid) · [`RemoveAuraSound`](#c_unitaurasremoveaurasound) · [`RemovePrivateAuraAnchor`](#c_unitaurasremoveprivateauraanchor) · [`ResetAuraDataProvider`](#c_unitaurasresetauradataprovider) · [`SetGroupBuffVisualAlerts`](#c_unitaurassetgroupbuffvisualalerts) · [`SetHiddenGroupBuffs`](#c_unitaurassethiddengroupbuffs) · [`SetPrivateWarningTextAnchor`](#c_unitaurassetprivatewarningtextanchor) · [`SwitchAuraDataProvider`](#c_unitaurasswitchauradataprovider) · [`WantsAlteredForm`](#c_unitauraswantsalteredform)

**Events:** [`AURA_DATA_PROVIDER_SWITCH`](events-1.md#aura_data_provider_switch) · [`GROUP_BUFF_VISUAL_ALERTS_CHANGED`](events-1.md#group_buff_visual_alerts_changed) · [`HIDDEN_GROUP_BUFFS_CHANGED`](events-1.md#hidden_group_buffs_changed) · [`UNIT_AURA`](events-2.md#unit_aura) · [`UNIT_AURA_BLOCKED`](events-2.md#unit_aura_blocked) · [`UNIT_AURA_BLOCK_LIST_CLEARED`](events-2.md#unit_aura_block_list_cleared)

## Functions

### C_UnitAuras.AddAuraSound

```lua
auraSoundID? = C_UnitAuras.AddAuraSound(trigger, sound)
```

Registers a sound for an aura event. The sound is stopped after five seconds of playback. The throttleSeconds value must be between 0 and 5 seconds, inclusive.

| Argument | Type | Notes |
|---|---|---|
| `trigger` | [`UnitAuraSoundTrigger`](types-2.md#enumunitaurasoundtrigger) |  |
| `sound` | [`UnitAuraSoundInfo`](types-2.md#unitaurasoundinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `auraSoundID` | `number` | nilable |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.AddBlockedAura

```lua
C_UnitAuras.AddBlockedAura(unit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.AddPrivateAuraAnchor

```lua
anchorID? = C_UnitAuras.AddPrivateAuraAnchor(args)
```

| Argument | Type | Notes |
|---|---|---|
| `args` | [`AddPrivateAuraAnchorArgs`](types.md#addprivateauraanchorargs) |  |

| Returns | Type | Notes |
|---|---|---|
| `anchorID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.AuraIsBigDefensive

```lua
isBigDefensive = C_UnitAuras.AuraIsBigDefensive(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isBigDefensive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.AuraIsPrivate

```lua
isPrivate = C_UnitAuras.AuraIsPrivate(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPrivate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.CancelAuraByInstanceID

```lua
C_UnitAuras.CancelAuraByInstanceID(unit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | `NeverSecret` |
| `auraInstanceID` | `number` |  |

Flags: `RequiresUnitAuraAccess` `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.ClearBlockedAuras

```lua
C_UnitAuras.ClearBlockedAuras(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.DoesAuraHaveExpirationTime

```lua
hasExpirationTime = C_UnitAuras.DoesAuraHaveExpirationTime(auraInstanceUnit, auraInstanceID)
```

Returns true if an aura instance will expire after a certain amount of time.

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasExpirationTime` | `bool` |  |

Flags: `RequiresUnitAuraAccess` `RequiresValidUnitAuraInstance` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraApplicationDisplayCount

```lua
count = C_UnitAuras.GetAuraApplicationDisplayCount(auraInstanceUnit, auraInstanceID, minDisplayCount, maxDisplayCount?)
```

Formats a string for displaying the number of applications an aura has present.

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `minDisplayCount` | `number` | default `2`; `NeverSecret`; Minimum number of applications required; if the application count is below this figure an empty string will be returned. |
| `maxDisplayCount` | `number` | optional; `NeverSecret`; Maximum number of applications allowed; if the application count is above this figure then the string '*' will be returned. |

| Returns | Type | Notes |
|---|---|---|
| `count` | `string` |  |

Flags: `RequiresUnitAuraAccess` `RequiresValidUnitAuraInstance` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraBaseDuration

```lua
newDuration? = C_UnitAuras.GetAuraBaseDuration(auraInstanceUnit, auraInstanceID, spellID?)
```

Returns the base duration of the given spell (or aura). Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `spellID` | `SpellIdentifier` | optional |

| Returns | Type | Notes |
|---|---|---|
| `newDuration` | `number` | nilable |

Flags: `RequiresUnitAuraAccess` `RequiresValidUnitAuraInstance` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetAuraCasterGUID

```lua
casterGUID? = C_UnitAuras.GetAuraCasterGUID(auraInstanceUnit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `casterGUID` | `WOWGUID` | nilable |

Flags: `RequiresUnitAuraAccess` `RequiresValidUnitAuraInstance` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetAuraDataByAuraInstanceID

```lua
aura? = C_UnitAuras.GetAuraDataByAuraInstanceID(unit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | `NeverSecret` |
| `auraInstanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `aura` | `AuraData` | nilable |

Flags: `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDataByIndex

```lua
aura? = C_UnitAuras.GetAuraDataByIndex(unit, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `aura` | `AuraData` | nilable |

Flags: `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDataBySlot

```lua
aura? = C_UnitAuras.GetAuraDataBySlot(unit, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | `NeverSecret` |
| `slot` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `aura` | `AuraData` | nilable |

Flags: `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDataBySpellName

```lua
aura? = C_UnitAuras.GetAuraDataBySpellName(unit, spellName, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | `NeverSecret` |
| `spellName` | `cstring` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `aura` | `AuraData` | nilable |

Flags: `SecretWhenUnitAuraRestricted` `RequiresNonSecretAura` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDispelTypeColor

```lua
dispelTypeColor = C_UnitAuras.GetAuraDispelTypeColor(auraInstanceUnit, auraInstanceID, curve)
```

Queries the dispel type associated with an aura instance and remaps it to a color via a curve, with the dispel type ID used as the 'x' value.

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `curve` | `LuaColorCurveObject` |  |

| Returns | Type | Notes |
|---|---|---|
| `dispelTypeColor` | `colorRGBA` (`ColorMixin`) |  |

Flags: `RequiresUnitAuraAccess` `RequiresValidUnitAuraInstance` `SecretWhenUnitAuraRestricted` `SecretWhenCurveSecret` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraDuration

```lua
duration = C_UnitAuras.GetAuraDuration(auraInstanceUnit, auraInstanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `RequiresUnitAuraAccess` `RequiresValidUnitAuraInstance` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetAuraSlots

```lua
outContinuationToken?, slots, ... = C_UnitAuras.GetAuraSlots(unit, filter?, maxSlots?, continuationToken?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `filter` | `AuraFilters` | optional |
| `maxSlots` | `number` | optional |
| `continuationToken` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `outContinuationToken` | `number` | nilable |
| `slots` | `number` | repeats (stride index 1) |

Flags: `RequiresUnitAuraAccess` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1`

### C_UnitAuras.GetBuffDataByIndex

```lua
aura? = C_UnitAuras.GetBuffDataByIndex(unit, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `aura` | `AuraData` | nilable |

Flags: `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetCooldownAuraBySpellID

```lua
cooldownSpellID? = C_UnitAuras.GetCooldownAuraBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `cooldownSpellID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetDebuffDataByIndex

```lua
aura? = C_UnitAuras.GetDebuffDataByIndex(unit, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `aura` | `AuraData` | nilable |

Flags: `RequiresUnitAuraAccess` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetGroupBuffVisualAlerts

```lua
visualAlerts = C_UnitAuras.GetGroupBuffVisualAlerts()
```

Returns the alerts passed to SetGroupBuffVisualAlerts plus an entry for every linked rank spell of those group buffs.

| Returns | Type | Notes |
|---|---|---|
| `visualAlerts` | `table`&lt;[`GroupBuffVisualAlertInfo`](types-2.md#groupbuffvisualalertinfo)&gt; |  |

### C_UnitAuras.GetHiddenGroupBuffs

```lua
spellIDs = C_UnitAuras.GetHiddenGroupBuffs()
```

Returns the spell IDs passed to SetHiddenGroupBuffs plus every linked rank spell of those group buffs.

| Returns | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

### C_UnitAuras.GetPlayerAuraBySpellID

```lua
aura? = C_UnitAuras.GetPlayerAuraBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `aura` | `AuraData` | nilable |

Flags: `SecretWhenUnitAuraRestricted` `RequiresNonSecretAura` `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetRefreshCarryOverDuration

```lua
newDuration? = C_UnitAuras.GetRefreshCarryOverDuration(auraInstanceUnit, auraInstanceID, spellID?)
```

Returns the client-predicted amount of time that a new spellcast of the same spell would carry over to the new application of that aura. Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `spellID` | `SpellIdentifier` | optional |

| Returns | Type | Notes |
|---|---|---|
| `newDuration` | `number` | nilable |

Flags: `RequiresUnitAuraAccess` `RequiresValidUnitAuraInstance` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetRefreshExtendedDuration

```lua
newDuration? = C_UnitAuras.GetRefreshExtendedDuration(auraInstanceUnit, auraInstanceID, spellID?)
```

Returns the client-predicted new duration of this aura if it were cast again right now. Takes an optional spellID to use as the new duration if that cannot be derived from the aura, if that value isn't supplied the aura's spellID will be used

| Argument | Type | Notes |
|---|---|---|
| `auraInstanceUnit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |
| `spellID` | `SpellIdentifier` | optional |

| Returns | Type | Notes |
|---|---|---|
| `newDuration` | `number` | nilable |

Flags: `RequiresUnitAuraAccess` `RequiresValidUnitAuraInstance` `SecretWhenUnitAuraRestricted` `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetUnitAuraBySpellID

```lua
aura? = C_UnitAuras.GetUnitAuraBySpellID(unit, spellID)
```

Returns the first instance of an aura on a unit matching a given spell ID. Returns nil if no such aura is found. Additionally can return nil if querying a unit that is not visible (eg. party members on other maps).

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | `NeverSecret` |
| `spellID` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `aura` | `AuraData` | nilable |

Flags: `SecretWhenUnitAuraRestricted` `RequiresNonSecretAura` `SecretArguments=AllowedWhenTainted`

### C_UnitAuras.GetUnitAuraInstanceIDs

```lua
auraInstanceIDs = C_UnitAuras.GetUnitAuraInstanceIDs(unit, filter, maxCount?, sortRule, sortDirection)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | `NeverSecret` |
| `filter` | `AuraFilters` |  |
| `maxCount` | `number` | optional |
| `sortRule` | [`UnitAuraSortRule`](types-2.md#enumunitaurasortrule) | default `"Unsorted"` |
| `sortDirection` | [`UnitAuraSortDirection`](types-2.md#enumunitaurasortdirection) | default `"Normal"` |

| Returns | Type | Notes |
|---|---|---|
| `auraInstanceIDs` | `table`&lt;`number`&gt; |  |

Flags: `RequiresUnitAuraAccess` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.GetUnitAuras

```lua
auras = C_UnitAuras.GetUnitAuras(unit, filter, maxCount?, sortRule, sortDirection)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` | `NeverSecret` |
| `filter` | `AuraFilters` |  |
| `maxCount` | `number` | optional |
| `sortRule` | [`UnitAuraSortRule`](types-2.md#enumunitaurasortrule) | default `"Unsorted"` |
| `sortDirection` | [`UnitAuraSortDirection`](types-2.md#enumunitaurasortdirection) | default `"Normal"` |

| Returns | Type | Notes |
|---|---|---|
| `auras` | `table`&lt;`AuraData`&gt; | `ConditionalSecretContents` |

Flags: `RequiresUnitAuraAccess` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.IsAuraFilteredOutByInstanceID

```lua
isFiltered = C_UnitAuras.IsAuraFilteredOutByInstanceID(unit, auraInstanceID, filter)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |
| `filter` | `AuraFilters` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFiltered` | `bool` |  |

Flags: `RequiresUnitAuraAccess` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.RemoveAuraSound

```lua
C_UnitAuras.RemoveAuraSound(auraSoundID)
```

| Argument | Type | Notes |
|---|---|---|
| `auraSoundID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.RemovePrivateAuraAnchor

```lua
C_UnitAuras.RemovePrivateAuraAnchor(anchorID)
```

| Argument | Type | Notes |
|---|---|---|
| `anchorID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.ResetAuraDataProvider

```lua
C_UnitAuras.ResetAuraDataProvider()
```

### C_UnitAuras.SetGroupBuffVisualAlerts

```lua
C_UnitAuras.SetGroupBuffVisualAlerts(visualAlerts)
```

| Argument | Type | Notes |
|---|---|---|
| `visualAlerts` | `table`&lt;[`GroupBuffVisualAlertInfo`](types-2.md#groupbuffvisualalertinfo)&gt; | `NeverSecretContents` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.SetHiddenGroupBuffs

```lua
C_UnitAuras.SetHiddenGroupBuffs(spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; | `NeverSecretContents` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.SetPrivateWarningTextAnchor

```lua
C_UnitAuras.SetPrivateWarningTextAnchor(parent, anchor?)
```

| Argument | Type | Notes |
|---|---|---|
| `parent` | `SimpleFrame` |  |
| `anchor` | [`AnchorBinding`](types.md#anchorbinding) | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UnitAuras.SwitchAuraDataProvider

```lua
C_UnitAuras.SwitchAuraDataProvider()
```

### C_UnitAuras.WantsAlteredForm

```lua
wantsAlteredForm = C_UnitAuras.WantsAlteredForm(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `wantsAlteredForm` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
