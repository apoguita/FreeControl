# C_ProfSpecs

[API index](README.md)

Namespace · 27 functions on WoW Forever, 27 documented by Blizzard

Blizzard system [ProfessionSpecUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionSpecUIDocumentation.lua)

**Functions:** [`CanRefundPath`](#c_profspecscanrefundpath) · [`CanUnlockTab`](#c_profspecscanunlocktab) · [`GetChildrenForPath`](#c_profspecsgetchildrenforpath) · [`GetConfigIDForSkillLine`](#c_profspecsgetconfigidforskillline) · [`GetCurrencyInfoForSkillLine`](#c_profspecsgetcurrencyinfoforskillline) · [`GetDefaultSpecSkillLine`](#c_profspecsgetdefaultspecskillline) · [`GetDescriptionForPath`](#c_profspecsgetdescriptionforpath) · [`GetDescriptionForPerk`](#c_profspecsgetdescriptionforperk) · [`GetEntryIDForPerk`](#c_profspecsgetentryidforperk) · [`GetNewSpecReminderProfName`](#c_profspecsgetnewspecreminderprofname) · [`GetPerksForPath`](#c_profspecsgetperksforpath) · [`GetRootPathForTab`](#c_profspecsgetrootpathfortab) · [`GetSourceTextForPath`](#c_profspecsgetsourcetextforpath) · [`GetSpecTabIDsForSkillLine`](#c_profspecsgetspectabidsforskillline) · [`GetSpecTabInfo`](#c_profspecsgetspectabinfo) · [`GetSpendCurrencyForPath`](#c_profspecsgetspendcurrencyforpath) · [`GetSpendEntryForPath`](#c_profspecsgetspendentryforpath) · [`GetStateForPath`](#c_profspecsgetstateforpath) · [`GetStateForPerk`](#c_profspecsgetstateforperk) · [`GetStateForTab`](#c_profspecsgetstatefortab) · [`GetTabInfo`](#c_profspecsgettabinfo) · [`GetUnlockEntryForPath`](#c_profspecsgetunlockentryforpath) · [`GetUnlockRankForPerk`](#c_profspecsgetunlockrankforperk) · [`ShouldShowPointsReminder`](#c_profspecsshouldshowpointsreminder) · [`ShouldShowPointsReminderForSkillLine`](#c_profspecsshouldshowpointsreminderforskillline) · [`ShouldShowSpecTab`](#c_profspecsshouldshowspectab) · [`SkillLineHasSpecialization`](#c_profspecsskilllinehasspecialization)

**Events:** [`SKILL_LINE_SPECS_RANKS_CHANGED`](events-2.md#skill_line_specs_ranks_changed) · [`SKILL_LINE_SPECS_UNLOCKED`](events-2.md#skill_line_specs_unlocked)

## Functions

### C_ProfSpecs.CanRefundPath

```lua
canRefund = C_ProfSpecs.CanRefundPath(pathID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canRefund` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.CanUnlockTab

```lua
canUnlock = C_ProfSpecs.CanUnlockTab(tabTreeID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `tabTreeID` | `number` |  |
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canUnlock` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetChildrenForPath

```lua
childIDs = C_ProfSpecs.GetChildrenForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `childIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetConfigIDForSkillLine

```lua
configID = C_ProfSpecs.GetConfigIDForSkillLine(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetCurrencyInfoForSkillLine

```lua
info = C_ProfSpecs.GetCurrencyInfoForSkillLine(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`SpecializationCurrencyInfo`](types-2.md#specializationcurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetDefaultSpecSkillLine

```lua
defaultSpecSkillLine? = C_ProfSpecs.GetDefaultSpecSkillLine()
```

| Returns | Type | Notes |
|---|---|---|
| `defaultSpecSkillLine` | `number` | nilable |

### C_ProfSpecs.GetDescriptionForPath

```lua
description = C_ProfSpecs.GetDescriptionForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetDescriptionForPerk

```lua
description = C_ProfSpecs.GetDescriptionForPerk(perkID)
```

| Argument | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetEntryIDForPerk

```lua
entryID = C_ProfSpecs.GetEntryIDForPerk(perkID)
```

| Argument | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetNewSpecReminderProfName

```lua
profName? = C_ProfSpecs.GetNewSpecReminderProfName()
```

| Returns | Type | Notes |
|---|---|---|
| `profName` | `cstring` | nilable |

### C_ProfSpecs.GetPerksForPath

```lua
perkInfos = C_ProfSpecs.GetPerksForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `perkInfos` | `table`&lt;[`SpecPerkInfo`](types-2.md#specperkinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetRootPathForTab

```lua
rootPathID? = C_ProfSpecs.GetRootPathForTab(tabTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `tabTreeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rootPathID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetSourceTextForPath

```lua
sourceText = C_ProfSpecs.GetSourceTextForPath(pathID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sourceText` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetSpecTabIDsForSkillLine

```lua
specTabIDs = C_ProfSpecs.GetSpecTabIDsForSkillLine(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specTabIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetSpecTabInfo

```lua
specTabInfo = C_ProfSpecs.GetSpecTabInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `specTabInfo` | [`SpecializationTabInfo`](types-2.md#specializationtabinfo) |  |

### C_ProfSpecs.GetSpendCurrencyForPath

```lua
currencyID? = C_ProfSpecs.GetSpendCurrencyForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currencyID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetSpendEntryForPath

```lua
entryID = C_ProfSpecs.GetSpendEntryForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetStateForPath

```lua
state = C_ProfSpecs.GetStateForPath(pathID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `state` | [`ProfessionsSpecPathState`](types.md#enumprofessionsspecpathstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetStateForPerk

```lua
state = C_ProfSpecs.GetStateForPerk(perkID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `state` | [`ProfessionsSpecPerkState`](types.md#enumprofessionsspecperkstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetStateForTab

```lua
tabInfo = C_ProfSpecs.GetStateForTab(tabTreeID, configID)
```

| Argument | Type | Notes |
|---|---|---|
| `tabTreeID` | `number` |  |
| `configID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `tabInfo` | [`ProfessionsSpecTabState`](types.md#enumprofessionsspectabstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetTabInfo

```lua
tabInfo? = C_ProfSpecs.GetTabInfo(tabTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `tabTreeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `tabInfo` | [`ProfTabInfo`](types-2.md#proftabinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetUnlockEntryForPath

```lua
entryID = C_ProfSpecs.GetUnlockEntryForPath(pathID)
```

| Argument | Type | Notes |
|---|---|---|
| `pathID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.GetUnlockRankForPerk

```lua
unlockRank? = C_ProfSpecs.GetUnlockRankForPerk(perkID)
```

| Argument | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `unlockRank` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.ShouldShowPointsReminder

```lua
showReminder = C_ProfSpecs.ShouldShowPointsReminder()
```

| Returns | Type | Notes |
|---|---|---|
| `showReminder` | `bool` |  |

### C_ProfSpecs.ShouldShowPointsReminderForSkillLine

```lua
showReminder = C_ProfSpecs.ShouldShowPointsReminderForSkillLine(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `showReminder` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ProfSpecs.ShouldShowSpecTab

```lua
showSpecTab = C_ProfSpecs.ShouldShowSpecTab()
```

| Returns | Type | Notes |
|---|---|---|
| `showSpecTab` | `bool` |  |

### C_ProfSpecs.SkillLineHasSpecialization

```lua
hasSpecialization = C_ProfSpecs.SkillLineHasSpecialization(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSpecialization` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
