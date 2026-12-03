# C_GameRules

[API index](README.md)

Namespace · 30 functions on WoW Forever, 30 documented by Blizzard

Blizzard system [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua)

**Functions:** [`AccountHasSDEnabled`](#c_gamerulesaccounthassdenabled) · [`AutoConnectToGameModeRealm`](#c_gamerulesautoconnecttogamemoderealm) · [`DoesGameModeHavePromo`](#c_gamerulesdoesgamemodehavepromo) · [`GetActiveGameMode`](#c_gamerulesgetactivegamemode) · [`GetCurrentEventRealmQueues`](#c_gamerulesgetcurrenteventrealmqueues) · [`GetCurrentGameModeDisplayInfo`](#c_gamerulesgetcurrentgamemodedisplayinfo) · [`GetCurrentGameModeRecordID`](#c_gamerulesgetcurrentgamemoderecordid) · [`GetDisplayedGameModeRecordIDAtIndex`](#c_gamerulesgetdisplayedgamemoderecordidatindex) · [`GetForeverExperiencePreset`](#c_gamerulesgetforeverexperiencepreset) · [`GetGameModeDisplayInfoByRecordID`](#c_gamerulesgetgamemodedisplayinfobyrecordid) · [`GetGameModeGlueScreenName`](#c_gamerulesgetgamemodegluescreenname) · [`GetGameModePromoGlobalString`](#c_gamerulesgetgamemodepromoglobalstring) · [`GetGameRuleAsFloat`](#c_gamerulesgetgameruleasfloat) · [`GetGameRuleAsFrameStrata`](#c_gamerulesgetgameruleasframestrata) · [`GetNumDisplayedGameModes`](#c_gamerulesgetnumdisplayedgamemodes) · [`IsCharacterlessLoginActive`](#c_gamerulesischaracterlessloginactive) · [`IsClassAllowedForGameMode`](#c_gamerulesisclassallowedforgamemode) · [`IsGameModeEnabled`](#c_gamerulesisgamemodeenabled) · [`IsGameRuleActive`](#c_gamerulesisgameruleactive) · [`IsHardcoreActive`](#c_gamerulesishardcoreactive) · [`IsMultiActionBarVisibilityForced`](#c_gamerulesismultiactionbarvisibilityforced) · [`IsPersonalResourceDisplayEnabled`](#c_gamerulesispersonalresourcedisplayenabled) · [`IsPlunderstorm`](#c_gamerulesisplunderstorm) · [`IsSDHDToggleEnabled`](#c_gamerulesissdhdtoggleenabled) · [`IsSelfFoundAllowed`](#c_gamerulesisselffoundallowed) · [`IsStandard`](#c_gamerulesisstandard) · [`IsWoWHack`](#c_gamerulesiswowhack) · [`SetForeverExperiencePresetPostLogin`](#c_gamerulessetforeverexperiencepresetpostlogin) · [`SetForeverExperiencePresetPreLogin`](#c_gamerulessetforeverexperiencepresetprelogin) · [`SetSDHDToggleValue`](#c_gamerulessetsdhdtogglevalue)

**Events:** [`ACTIVE_GAME_MODE_UPDATED`](events-1.md#active_game_mode_updated) · [`AVAILABLE_GAME_MODES_UPDATED`](events-1.md#available_game_modes_updated) · [`EVENT_REALM_QUEUES_UPDATED`](events-1.md#event_realm_queues_updated) · [`GAME_MODE_DISPLAY_INFO_UPDATED`](events-1.md#game_mode_display_info_updated) · [`GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED`](events-1.md#game_mode_display_mode_toggle_disabled) · [`GAME_RULES_CHANGED`](events-1.md#game_rules_changed) · [`SETTINGS_HEADER_TEXT_UPDATE`](events-2.md#settings_header_text_update)

**Types:** [`Enum.ForeverExperiencePreset`](#enumforeverexperiencepreset) · [`Enum.SdToggleUsageLocationUI`](#enumsdtoggleusagelocationui) · [`GameModeDisplayInfo`](#gamemodedisplayinfo)

## Functions

### C_GameRules.AccountHasSDEnabled

```lua
isSDEnabled = C_GameRules.AccountHasSDEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isSDEnabled` | `bool` |  |

### C_GameRules.AutoConnectToGameModeRealm

```lua
C_GameRules.AutoConnectToGameModeRealm(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.DoesGameModeHavePromo

```lua
hasPromo = C_GameRules.DoesGameModeHavePromo(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasPromo` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetActiveGameMode

```lua
gameMode = C_GameRules.GetActiveGameMode()
```

| Returns | Type | Notes |
|---|---|---|
| `gameMode` | `GameMode` |  |

### C_GameRules.GetCurrentEventRealmQueues

```lua
eventRealmQueues = C_GameRules.GetCurrentEventRealmQueues()
```

| Returns | Type | Notes |
|---|---|---|
| `eventRealmQueues` | [`EventRealmQueues`](types.md#enumeventrealmqueues) |  |

### C_GameRules.GetCurrentGameModeDisplayInfo

```lua
info? = C_GameRules.GetCurrentGameModeDisplayInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`GameModeDisplayInfo`](#gamemodedisplayinfo) | nilable |

### C_GameRules.GetCurrentGameModeRecordID

```lua
gameModeRecordID = C_GameRules.GetCurrentGameModeRecordID()
```

| Returns | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

### C_GameRules.GetDisplayedGameModeRecordIDAtIndex

```lua
gameModeRecordID = C_GameRules.GetDisplayedGameModeRecordIDAtIndex(displayIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `displayIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetForeverExperiencePreset

```lua
preset? = C_GameRules.GetForeverExperiencePreset()
```

| Returns | Type | Notes |
|---|---|---|
| `preset` | [`ForeverExperiencePreset`](#enumforeverexperiencepreset) | nilable |

### C_GameRules.GetGameModeDisplayInfoByRecordID

```lua
info? = C_GameRules.GetGameModeDisplayInfoByRecordID(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`GameModeDisplayInfo`](#gamemodedisplayinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetGameModeGlueScreenName

```lua
screenName = C_GameRules.GetGameModeGlueScreenName()
```

| Returns | Type | Notes |
|---|---|---|
| `screenName` | `cstring` |  |

### C_GameRules.GetGameModePromoGlobalString

```lua
promoGlobalString = C_GameRules.GetGameModePromoGlobalString(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `promoGlobalString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetGameRuleAsFloat

```lua
value = C_GameRules.GetGameRuleAsFloat(gameRule, decimalPlaces)
```

Returns the numeric value specified in the Game Rule, multiplied by 0.1 for every decimal place requested

| Argument | Type | Notes |
|---|---|---|
| `gameRule` | `GameRule` |  |
| `decimalPlaces` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetGameRuleAsFrameStrata

```lua
frameStrata = C_GameRules.GetGameRuleAsFrameStrata(gameRule)
```

Returns the value specified in the Game Rule converted to a frame strata

| Argument | Type | Notes |
|---|---|---|
| `gameRule` | `GameRule` |  |

| Returns | Type | Notes |
|---|---|---|
| `frameStrata` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.GetNumDisplayedGameModes

```lua
numDisplayedGameModes = C_GameRules.GetNumDisplayedGameModes()
```

| Returns | Type | Notes |
|---|---|---|
| `numDisplayedGameModes` | `number` |  |

### C_GameRules.IsCharacterlessLoginActive

```lua
active = C_GameRules.IsCharacterlessLoginActive()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsClassAllowedForGameMode

```lua
valid = C_GameRules.IsClassAllowedForGameMode(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.IsGameModeEnabled

```lua
enabled = C_GameRules.IsGameModeEnabled(gameModeRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.IsGameRuleActive

```lua
isActive = C_GameRules.IsGameRuleActive(gameRule)
```

| Argument | Type | Notes |
|---|---|---|
| `gameRule` | `GameRule` |  |

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.IsHardcoreActive

```lua
active = C_GameRules.IsHardcoreActive()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsMultiActionBarVisibilityForced

```lua
valid = C_GameRules.IsMultiActionBarVisibilityForced()
```

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

### C_GameRules.IsPersonalResourceDisplayEnabled

```lua
isPersonalResourceDisplayEnabled = C_GameRules.IsPersonalResourceDisplayEnabled()
```

Checks the game rule as well as nameplateShowSelf

| Returns | Type | Notes |
|---|---|---|
| `isPersonalResourceDisplayEnabled` | `bool` |  |

### C_GameRules.IsPlunderstorm

```lua
active = C_GameRules.IsPlunderstorm()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsSDHDToggleEnabled

```lua
isEnabled = C_GameRules.IsSDHDToggleEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_GameRules.IsSelfFoundAllowed

```lua
active = C_GameRules.IsSelfFoundAllowed()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsStandard

```lua
active = C_GameRules.IsStandard()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.IsWoWHack

```lua
active = C_GameRules.IsWoWHack()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_GameRules.SetForeverExperiencePresetPostLogin

```lua
C_GameRules.SetForeverExperiencePresetPostLogin(preset)
```

| Argument | Type | Notes |
|---|---|---|
| `preset` | [`ForeverExperiencePreset`](#enumforeverexperiencepreset) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.SetForeverExperiencePresetPreLogin

```lua
C_GameRules.SetForeverExperiencePresetPreLogin(preset)
```

| Argument | Type | Notes |
|---|---|---|
| `preset` | [`ForeverExperiencePreset`](#enumforeverexperiencepreset) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GameRules.SetSDHDToggleValue

```lua
C_GameRules.SetSDHDToggleValue(setToSD, usageLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `setToSD` | `bool` |  |
| `usageLocation` | [`SdToggleUsageLocationUI`](#enumsdtoggleusagelocationui) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.ForeverExperiencePreset

Enumeration · from [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Classic` | `0` |  |
| `Enhanced` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.SdToggleUsageLocationUI

Enumeration · from [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `BeforeLogin` | `0` |  |
| `CharacterCreation` | `1` |  |
| `BarberShop` | `2` |  |
| `OptionsMenu` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### GameModeDisplayInfo

Structure · from [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `logo` | `fileID` |  |
| `logoHeight` | `number` |  |
| `logoVerticalOffset` | `number` |  |
| `logoShrunkenHeight` | `number` |  |
| `logoUsesDarkBackdrop` | `bool` |  |
| `characterCreateExtraHeight` | `number` |  |
| `characterCreateOuterBorder` | `fileID` |  |
