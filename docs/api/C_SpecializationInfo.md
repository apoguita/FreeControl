# C_SpecializationInfo

[API index](README.md)

Namespace · 31 functions on WoW Forever, 31 documented by Blizzard

Blizzard system [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua)

**Functions:** [`CanPlayerUsePVPTalentUI`](#c_specializationinfocanplayerusepvptalentui) · [`CanPlayerUseTalentSpecUI`](#c_specializationinfocanplayerusetalentspecui) · [`CanPlayerUseTalentUI`](#c_specializationinfocanplayerusetalentui) · [`GetActiveSpecGroup`](#c_specializationinfogetactivespecgroup) · [`GetAllClassIDs`](#c_specializationinfogetallclassids) · [`GetAllSelectedPvpTalentIDs`](#c_specializationinfogetallselectedpvptalentids) · [`GetClassIDFromSpecID`](#c_specializationinfogetclassidfromspecid) · [`GetCombatConfigIDForSpecGroup`](#c_specializationinfogetcombatconfigidforspecgroup) · [`GetInspectSelectedPvpTalent`](#c_specializationinfogetinspectselectedpvptalent) · [`GetInspectSpecialization`](#c_specializationinfogetinspectspecialization) · [`GetNumSpecializationsForClassID`](#c_specializationinfogetnumspecializationsforclassid) · [`GetPvpTalentAlertStatus`](#c_specializationinfogetpvptalentalertstatus) · [`GetPvpTalentInfo`](#c_specializationinfogetpvptalentinfo) · [`GetPvpTalentSlotInfo`](#c_specializationinfogetpvptalentslotinfo) · [`GetPvpTalentSlotUnlockLevel`](#c_specializationinfogetpvptalentslotunlocklevel) · [`GetPvpTalentUnlockLevel`](#c_specializationinfogetpvptalentunlocklevel) · [`GetSpecialization`](#c_specializationinfogetspecialization) · [`GetSpecializationInfo`](#c_specializationinfogetspecializationinfo) · [`GetSpecializationMasterySpells`](#c_specializationinfogetspecializationmasteryspells) · [`GetSpecIDs`](#c_specializationinfogetspecids) · [`GetSpellsDisplay`](#c_specializationinfogetspellsdisplay) · [`GetTalentInfo`](#c_specializationinfogettalentinfo) · [`HasPlayerEarnedATalentPoint`](#c_specializationinfohasplayerearnedatalentpoint) · [`IsInitialized`](#c_specializationinfoisinitialized) · [`IsPvpTalentLocked`](#c_specializationinfoispvptalentlocked) · [`IsSpecSelectionEnabled`](#c_specializationinfoisspecselectionenabled) · [`MatchesCurrentSpecSet`](#c_specializationinfomatchescurrentspecset) · [`SetActiveSpecGroup`](#c_specializationinfosetactivespecgroup) · [`SetPetSpecialization`](#c_specializationinfosetpetspecialization) · [`SetPvpTalentLocked`](#c_specializationinfosetpvptalentlocked) · [`SetSpecialization`](#c_specializationinfosetspecialization)

**Events:** [`ACTIVE_TALENT_GROUP_CHANGED`](events-1.md#active_talent_group_changed) · [`CONFIRM_PET_UNLEARN`](events-1.md#confirm_pet_unlearn) · [`CONFIRM_TALENT_WIPE`](events-1.md#confirm_talent_wipe) · [`PET_SPECIALIZATION_CHANGED`](events-2.md#pet_specialization_changed) · [`PLAYER_LEARN_PVP_TALENT_FAILED`](events-2.md#player_learn_pvp_talent_failed) · [`PLAYER_LEARN_TALENT_FAILED`](events-2.md#player_learn_talent_failed) · [`PLAYER_PVP_TALENT_UPDATE`](events-2.md#player_pvp_talent_update) · [`PLAYER_TALENT_UPDATE`](events-2.md#player_talent_update) · [`SPEC_INVOLUNTARILY_CHANGED`](events-2.md#spec_involuntarily_changed) · [`TALENTS_INVOLUNTARILY_RESET`](events-2.md#talents_involuntarily_reset)

**Types:** [`PvpTalentInfo`](#pvptalentinfo) · [`PvpTalentSlotInfo`](#pvptalentslotinfo) · [`SpecializationInfoOutput`](#specializationinfooutput) · [`SpecializationInfoQuery`](#specializationinfoquery) · [`TalentInfoQuery`](#talentinfoquery) · [`TalentInfoResult`](#talentinforesult)

## Functions

### C_SpecializationInfo.CanPlayerUsePVPTalentUI

```lua
canUse, failureReason = C_SpecializationInfo.CanPlayerUsePVPTalentUI()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_SpecializationInfo.CanPlayerUseTalentSpecUI

```lua
canUse, failureReason = C_SpecializationInfo.CanPlayerUseTalentSpecUI()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_SpecializationInfo.CanPlayerUseTalentUI

```lua
canUse, failureReason = C_SpecializationInfo.CanPlayerUseTalentUI()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_SpecializationInfo.GetActiveSpecGroup

```lua
groupIndex = C_SpecializationInfo.GetActiveSpecGroup(isInspect?, isPet?)
```

| Argument | Type | Notes |
|---|---|---|
| `isInspect` | `bool` | optional |
| `isPet` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `groupIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetAllClassIDs

```lua
allClassIDs = C_SpecializationInfo.GetAllClassIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `allClassIDs` | `table`&lt;`number`&gt; |  |

### C_SpecializationInfo.GetAllSelectedPvpTalentIDs

```lua
selectedPvpTalentIDs = C_SpecializationInfo.GetAllSelectedPvpTalentIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `selectedPvpTalentIDs` | `table`&lt;`number`&gt; |  |

### C_SpecializationInfo.GetClassIDFromSpecID

```lua
classID? = C_SpecializationInfo.GetClassIDFromSpecID(specID)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `classID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetCombatConfigIDForSpecGroup

```lua
configID? = C_SpecializationInfo.GetCombatConfigIDForSpecGroup(groupIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `groupIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `configID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetInspectSelectedPvpTalent

```lua
selectedTalentID? = C_SpecializationInfo.GetInspectSelectedPvpTalent(inspectedUnit, talentIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inspectedUnit` | `UnitToken` |  |
| `talentIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `selectedTalentID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetInspectSpecialization

```lua
specializationID = C_SpecializationInfo.GetInspectSpecialization(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

Flags: `SecretWhenUnitIdentityRestricted` `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetNumSpecializationsForClassID

```lua
specCount = C_SpecializationInfo.GetNumSpecializationsForClassID(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetPvpTalentAlertStatus

```lua
hasUnspentSlot, hasNewTalent = C_SpecializationInfo.GetPvpTalentAlertStatus()
```

| Returns | Type | Notes |
|---|---|---|
| `hasUnspentSlot` | `bool` |  |
| `hasNewTalent` | `bool` |  |

### C_SpecializationInfo.GetPvpTalentInfo

```lua
talentInfo? = C_SpecializationInfo.GetPvpTalentInfo(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `talentInfo` | [`PvpTalentInfo`](#pvptalentinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetPvpTalentSlotInfo

```lua
slotInfo? = C_SpecializationInfo.GetPvpTalentSlotInfo(talentIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `talentIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `slotInfo` | [`PvpTalentSlotInfo`](#pvptalentslotinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetPvpTalentSlotUnlockLevel

```lua
requiredLevel? = C_SpecializationInfo.GetPvpTalentSlotUnlockLevel(talentIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `talentIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `requiredLevel` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetPvpTalentUnlockLevel

```lua
requiredLevel? = C_SpecializationInfo.GetPvpTalentUnlockLevel(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `requiredLevel` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpecialization

```lua
specializationIndex = C_SpecializationInfo.GetSpecialization(isInspect?, isPet?, specGroupIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `isInspect` | `bool` | optional |
| `isPet` | `bool` | optional |
| `specGroupIndex` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `specializationIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpecializationInfo

```lua
specId, name?, description?, icon?, role?, primaryStat?, pointsSpent, background?, previewPointsSpent, isUnlocked = C_SpecializationInfo.GetSpecializationInfo(specializationIndex, isInspect, isPet, inspectTarget?, sex?, groupIndex?, classID?)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationIndex` | `luaIndex` |  |
| `isInspect` | `bool` | default `false` |
| `isPet` | `bool` | default `false` |
| `inspectTarget` | `string` | optional |
| `sex` | `number` | optional |
| `groupIndex` | `luaIndex` | optional |
| `classID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `specId` | `number` | default `0` |
| `name` | `string` | nilable |
| `description` | `string` | nilable |
| `icon` | `fileID` | nilable |
| `role` | `string` | nilable |
| `primaryStat` | `luaIndex` | nilable |
| `pointsSpent` | `number` | default `0` |
| `background` | `string` | nilable |
| `previewPointsSpent` | `number` | default `0` |
| `isUnlocked` | `bool` | default `true` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpecializationMasterySpells

```lua
spellIDs = C_SpecializationInfo.GetSpecializationMasterySpells(specializationIndex, isInspect?, isPet?)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationIndex` | `luaIndex` |  |
| `isInspect` | `bool` | optional |
| `isPet` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpecIDs

```lua
specIDs = C_SpecializationInfo.GetSpecIDs(specSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `specSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpellsDisplay

```lua
spellID = C_SpecializationInfo.GetSpellsDisplay(specializationID)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetTalentInfo

```lua
result? = C_SpecializationInfo.GetTalentInfo(query)
```

| Argument | Type | Notes |
|---|---|---|
| `query` | [`TalentInfoQuery`](#talentinfoquery) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`TalentInfoResult`](#talentinforesult) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.HasPlayerEarnedATalentPoint

```lua
hasEarned = C_SpecializationInfo.HasPlayerEarnedATalentPoint()
```

| Returns | Type | Notes |
|---|---|---|
| `hasEarned` | `bool` |  |

### C_SpecializationInfo.IsInitialized

```lua
isSpecializationDataInitialized = C_SpecializationInfo.IsInitialized()
```

| Returns | Type | Notes |
|---|---|---|
| `isSpecializationDataInitialized` | `bool` |  |

### C_SpecializationInfo.IsPvpTalentLocked

```lua
locked = C_SpecializationInfo.IsPvpTalentLocked(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.IsSpecSelectionEnabled

```lua
enabled = C_SpecializationInfo.IsSpecSelectionEnabled(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.MatchesCurrentSpecSet

```lua
matches = C_SpecializationInfo.MatchesCurrentSpecSet(specSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `specSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.SetActiveSpecGroup

```lua
C_SpecializationInfo.SetActiveSpecGroup(groupIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `groupIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.SetPetSpecialization

```lua
C_SpecializationInfo.SetPetSpecialization(specIndex, petNumber?)
```

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` |  |
| `petNumber` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.SetPvpTalentLocked

```lua
C_SpecializationInfo.SetPvpTalentLocked(talentID, locked)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `locked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.SetSpecialization

```lua
success = C_SpecializationInfo.SetSpecialization(specIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### PvpTalentInfo

Structure · from [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `name` | `string` |  |
| `icon` | `number` |  |
| `selected` | `bool` |  |
| `available` | `bool` |  |
| `spellID` | `number` |  |
| `unlocked` | `bool` |  |
| `known` | `bool` |  |
| `grantedByAura` | `bool` |  |
| `dependenciesUnmet` | `bool` |  |
| `dependenciesUnmetReason` | `string` | nilable |

### PvpTalentSlotInfo

Structure · from [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `level` | `number` |  |
| `selectedTalentID` | `number` | nilable |
| `availableTalentIDs` | `table`&lt;`number`&gt; |  |

### SpecializationInfoOutput

Structure · from [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `specId` | `number` | default `0` |
| `name` | `string` | nilable |
| `description` | `string` | nilable |
| `icon` | `fileID` | nilable |
| `role` | `string` | nilable |
| `primaryStat` | `luaIndex` | nilable |
| `pointsSpent` | `number` | default `0` |
| `background` | `string` | nilable |
| `previewPointsSpent` | `number` | default `0` |
| `isUnlocked` | `bool` | default `true` |

### SpecializationInfoQuery

Structure · from [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `specializationIndex` | `luaIndex` |  |
| `isInspect` | `bool` | default `false` |
| `isPet` | `bool` | default `false` |
| `inspectTarget` | `string` | nilable |
| `sex` | `number` | nilable |
| `groupIndex` | `luaIndex` | nilable |
| `classID` | `number` | nilable |

### TalentInfoQuery

Structure · from [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `groupIndex` | `luaIndex` | nilable |
| `isInspect` | `bool` | default `false` |
| `tier` | `luaIndex` | nilable |
| `column` | `luaIndex` | nilable |
| `target` | `UnitToken` | nilable |
| `specializationIndex` | `luaIndex` | nilable |
| `talentIndex` | `luaIndex` | nilable |
| `isPet` | `bool` | default `false` |

### TalentInfoResult

Structure · from [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `talentID` | `number` | default `0` |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `tier` | `luaIndex` |  |
| `column` | `luaIndex` |  |
| `selected` | `bool` | default `false` |
| `available` | `bool` | default `false` |
| `spellID` | `number` | default `0` |
| `isPVPTalentUnlocked` | `bool` | default `false` |
| `known` | `bool` | default `false` |
| `grantedByAura` | `bool` | default `false` |
| `rank` | `luaIndex` |  |
| `maxRank` | `luaIndex` |  |
| `meetsPrereq` | `bool` | default `false` |
| `previewRank` | `luaIndex` |  |
| `meetsPreviewPrereq` | `bool` | default `false` |
| `isExceptional` | `bool` | default `false` |
| `hasGoldBorder` | `bool` | default `false` |
