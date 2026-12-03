# C_ScenarioInfo

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua)

**Functions:** [`GetCriteriaInfo`](#c_scenarioinfogetcriteriainfo) · [`GetCriteriaInfoByStep`](#c_scenarioinfogetcriteriainfobystep) · [`GetDisplayInfo`](#c_scenarioinfogetdisplayinfo) · [`GetJailersTowerTypeString`](#c_scenarioinfogetjailerstowertypestring) · [`GetScenarioIconInfo`](#c_scenarioinfogetscenarioiconinfo) · [`GetScenarioInfo`](#c_scenarioinfogetscenarioinfo) · [`GetScenarioStepInfo`](#c_scenarioinfogetscenariostepinfo) · [`GetTieredEntranceActiveSpells`](#c_scenarioinfogettieredentranceactivespells) · [`GetUnitCriteriaProgressValues`](#c_scenarioinfogetunitcriteriaprogressvalues) · [`IsTieredEntranceScenario`](#c_scenarioinfoistieredentrancescenario)

**Events:** [`JAILERS_TOWER_LEVEL_UPDATE`](events-2.md#jailers_tower_level_update) · [`SCENARIO_BONUS_OBJECTIVE_COMPLETE`](events-2.md#scenario_bonus_objective_complete) · [`SCENARIO_BONUS_VISIBILITY_UPDATE`](events-2.md#scenario_bonus_visibility_update) · [`SCENARIO_COMPLETED`](events-2.md#scenario_completed) · [`SCENARIO_CRITERIA_SHOW_STATE_UPDATE`](events-2.md#scenario_criteria_show_state_update) · [`SCENARIO_CRITERIA_UPDATE`](events-2.md#scenario_criteria_update) · [`SCENARIO_POI_UPDATE`](events-2.md#scenario_poi_update) · [`SCENARIO_SPELL_UPDATE`](events-2.md#scenario_spell_update) · [`SCENARIO_UPDATE`](events-2.md#scenario_update)

**Types:** [`Enum.JailersTowerType`](#enumjailerstowertype) · [`ScenarioCriteriaInfo`](#scenariocriteriainfo) · [`ScenarioDisplayInfo`](#scenariodisplayinfo) · [`ScenarioIconInfo`](#scenarioiconinfo) · [`ScenarioInformation`](#scenarioinformation) · [`ScenarioStepInfo`](#scenariostepinfo) · [`ScenarioStepSpellInfo`](#scenariostepspellinfo)

## Functions

### C_ScenarioInfo.GetCriteriaInfo

```lua
scenarioCriteriaInfo = C_ScenarioInfo.GetCriteriaInfo(criteriaIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `criteriaIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `scenarioCriteriaInfo` | [`ScenarioCriteriaInfo`](#scenariocriteriainfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetCriteriaInfoByStep

```lua
scenarioCriteriaInfo = C_ScenarioInfo.GetCriteriaInfoByStep(stepID, criteriaIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `stepID` | `number` |  |
| `criteriaIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `scenarioCriteriaInfo` | [`ScenarioCriteriaInfo`](#scenariocriteriainfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetDisplayInfo

```lua
info = C_ScenarioInfo.GetDisplayInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ScenarioDisplayInfo`](#scenariodisplayinfo) |  |

Flags: `MayReturnNothing`

### C_ScenarioInfo.GetJailersTowerTypeString

```lua
typeString? = C_ScenarioInfo.GetJailersTowerTypeString(runType)
```

| Argument | Type | Notes |
|---|---|---|
| `runType` | [`JailersTowerType`](#enumjailerstowertype) |  |

| Returns | Type | Notes |
|---|---|---|
| `typeString` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetScenarioIconInfo

```lua
scenarioInfos = C_ScenarioInfo.GetScenarioIconInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `scenarioInfos` | `table`&lt;[`ScenarioIconInfo`](#scenarioiconinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetScenarioInfo

```lua
scenarioInfo = C_ScenarioInfo.GetScenarioInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `scenarioInfo` | [`ScenarioInformation`](#scenarioinformation) |  |

Flags: `MayReturnNothing`

### C_ScenarioInfo.GetScenarioStepInfo

```lua
scenarioStepInfo = C_ScenarioInfo.GetScenarioStepInfo(scenarioStepID?)
```

| Argument | Type | Notes |
|---|---|---|
| `scenarioStepID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `scenarioStepInfo` | [`ScenarioStepInfo`](#scenariostepinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetTieredEntranceActiveSpells

```lua
spellIDs? = C_ScenarioInfo.GetTieredEntranceActiveSpells()
```

Returns list of active challenge spells if inside a tiered entrance scenario

| Returns | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; | nilable |

### C_ScenarioInfo.GetUnitCriteriaProgressValues

```lua
actualValue, percentValue, percentValueString = C_ScenarioInfo.GetUnitCriteriaProgressValues(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `actualValue` | `number` |  |
| `percentValue` | `number` |  |
| `percentValueString` | `string` |  |

Flags: `MayReturnNothing` `SecretWhenUnitIdentityRestricted` `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.IsTieredEntranceScenario

```lua
isTieredEntrance = C_ScenarioInfo.IsTieredEntranceScenario()
```

| Returns | Type | Notes |
|---|---|---|
| `isTieredEntrance` | `bool` |  |

## Types

### Enum.JailersTowerType

Enumeration · from [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TwistingCorridors` | `0` |  |
| `SkoldusHalls` | `1` |  |
| `FractureChambers` | `2` |  |
| `Soulforges` | `3` |  |
| `Coldheart` | `4` |  |
| `Mortregar` | `5` |  |
| `UpperReaches` | `6` |  |
| `ArkobanHall` | `7` |  |
| `TormentChamberJaina` | `8` |  |
| `TormentChamberThrall` | `9` |  |
| `TormentChamberAnduin` | `10` |  |
| `AdamantVaults` | `11` |  |
| `ForgottenCatacombs` | `12` |  |
| `Ossuary` | `13` |  |
| `BossRush` | `14` |  |

NumValues 15, MinValue 0, MaxValue 14

### ScenarioCriteriaInfo

Structure · from [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `description` | `string` |  |
| `criteriaType` | `number` | default `0` |
| `completed` | `bool` | default `false` |
| `quantity` | `number` | default `0` |
| `totalQuantity` | `number` | default `0` |
| `flags` | `number` | default `0` |
| `assetID` | `number` | default `0` |
| `criteriaID` | `number` |  |
| `duration` | `number` | default `0` |
| `elapsed` | `number` | default `0` |
| `failed` | `bool` | default `false` |
| `isWeightedProgress` | `bool` | default `false` |
| `isFormatted` | `bool` | default `false` |
| `quantityString` | `string` |  |

### ScenarioDisplayInfo

Structure · from [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `themeColor` | `colorRGB` (`ColorMixin`) | nilable |
| `startSoundKitID` | `number` | nilable |

### ScenarioIconInfo

Structure · from [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `atlas` | `textureAtlas` |  |
| `description` | `cstring` |  |

### ScenarioInformation

Structure · from [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `currentStage` | `number` |  |
| `numStages` | `number` |  |
| `flags` | `number` |  |
| `isComplete` | `bool` |  |
| `xp` | `number` |  |
| `money` | `number` |  |
| `type` | `number` |  |
| `area` | `string` |  |
| `uiTextureKit` | `textureKit` |  |
| `scenarioID` | `number` |  |

### ScenarioStepInfo

Structure · from [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `description` | `string` |  |
| `numCriteria` | `number` |  |
| `stepFailed` | `bool` |  |
| `isBonusStep` | `bool` |  |
| `isForCurrentStepOnly` | `bool` |  |
| `shouldShowBonusObjective` | `bool` |  |
| `spells` | `table`&lt;[`ScenarioStepSpellInfo`](#scenariostepspellinfo)&gt; |  |
| `weightedProgress` | `number` | nilable |
| `rewardQuestID` | `number` |  |
| `widgetSetID` | `number` | nilable |
| `stepID` | `number` |  |

### ScenarioStepSpellInfo

Structure · from [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `name` | `string` |  |
| `icon` | `number` |  |
