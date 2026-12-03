# C_TaskQuest

[API index](README.md)

Namespace · 12 functions on WoW Forever, 12 documented by Blizzard

Blizzard system [QuestTaskInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestTaskInfoDocumentation.lua)

**Functions:** [`DoesMapShowTaskQuestObjectives`](#c_taskquestdoesmapshowtaskquestobjectives) · [`GetQuestInfoByQuestID`](#c_taskquestgetquestinfobyquestid) · [`GetQuestLocation`](#c_taskquestgetquestlocation) · [`GetQuestProgressBarInfo`](#c_taskquestgetquestprogressbarinfo) · [`GetQuestsOnMap`](#c_taskquestgetquestsonmap) · [`GetQuestTimeLeftMinutes`](#c_taskquestgetquesttimeleftminutes) · [`GetQuestTimeLeftSeconds`](#c_taskquestgetquesttimeleftseconds) · [`GetQuestUIWidgetSetByType`](#c_taskquestgetquestuiwidgetsetbytype) · [`GetQuestZoneID`](#c_taskquestgetquestzoneid) · [`GetThreatQuests`](#c_taskquestgetthreatquests) · [`IsActive`](#c_taskquestisactive) · [`RequestPreloadRewardData`](#c_taskquestrequestpreloadrewarddata)

## Functions

### C_TaskQuest.DoesMapShowTaskQuestObjectives

```lua
showsTaskQuestObjectives = C_TaskQuest.DoesMapShowTaskQuestObjectives(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `showsTaskQuestObjectives` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestInfoByQuestID

```lua
questTitle, factionID?, capped?, displayAsObjective? = C_TaskQuest.GetQuestInfoByQuestID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questTitle` | `cstring` |  |
| `factionID` | `number` | nilable |
| `capped` | `bool` | nilable |
| `displayAsObjective` | `bool` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestLocation

```lua
locationX, locationY = C_TaskQuest.GetQuestLocation(questID, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `locationX` | `number` |  |
| `locationY` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestProgressBarInfo

```lua
progress = C_TaskQuest.GetQuestProgressBarInfo(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestsOnMap

```lua
taskPOIs = C_TaskQuest.GetQuestsOnMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `taskPOIs` | `table`&lt;[`QuestPOIMapInfo`](types-2.md#questpoimapinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestTimeLeftMinutes

```lua
minutesLeft = C_TaskQuest.GetQuestTimeLeftMinutes(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `minutesLeft` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestTimeLeftSeconds

```lua
secondsLeft = C_TaskQuest.GetQuestTimeLeftSeconds(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `secondsLeft` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestUIWidgetSetByType

```lua
widgetSet = C_TaskQuest.GetQuestUIWidgetSetByType(questID, type)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `type` | [`MapIconUIWidgetSetType`](types.md#enummapiconuiwidgetsettype) |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetSet` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestZoneID

```lua
uiMapID = C_TaskQuest.GetQuestZoneID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetThreatQuests

```lua
quests = C_TaskQuest.GetThreatQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `quests` | `table`&lt;`number`&gt; |  |

### C_TaskQuest.IsActive

```lua
active = C_TaskQuest.IsActive(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.RequestPreloadRewardData

```lua
C_TaskQuest.RequestPreloadRewardData(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
