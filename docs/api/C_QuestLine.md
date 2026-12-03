# C_QuestLine

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [QuestLineUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLineInfoDocumentation.lua)

**Functions:** [`GetAvailableQuestLines`](#c_questlinegetavailablequestlines) · [`GetForceVisibleQuests`](#c_questlinegetforcevisiblequests) · [`GetQuestLineInfo`](#c_questlinegetquestlineinfo) · [`GetQuestLineQuests`](#c_questlinegetquestlinequests) · [`IsComplete`](#c_questlineiscomplete) · [`QuestLineIgnoresAccountCompletedFiltering`](#c_questlinequestlineignoresaccountcompletedfiltering) · [`RequestQuestLinesForMap`](#c_questlinerequestquestlinesformap)

**Types:** [`Enum.QuestLineFloorLocation`](#enumquestlinefloorlocation) · [`QuestLineInfo`](#questlineinfo)

## Functions

### C_QuestLine.GetAvailableQuestLines

```lua
questLines = C_QuestLine.GetAvailableQuestLines(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questLines` | `table`&lt;[`QuestLineInfo`](#questlineinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.GetForceVisibleQuests

```lua
questIDs = C_QuestLine.GetForceVisibleQuests(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.GetQuestLineInfo

```lua
questLineInfo? = C_QuestLine.GetQuestLineInfo(questID, uiMapID?, displayableOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `uiMapID` | `number` | optional |
| `displayableOnly` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `questLineInfo` | [`QuestLineInfo`](#questlineinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.GetQuestLineQuests

```lua
questIDs = C_QuestLine.GetQuestLineQuests(questLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `questLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.IsComplete

```lua
isComplete = C_QuestLine.IsComplete(questLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `questLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isComplete` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.QuestLineIgnoresAccountCompletedFiltering

```lua
questLineIgnoresAccountCompletedFiltering = C_QuestLine.QuestLineIgnoresAccountCompletedFiltering(uiMapID, questLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `questLineID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questLineIgnoresAccountCompletedFiltering` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.RequestQuestLinesForMap

```lua
C_QuestLine.RequestQuestLinesForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.QuestLineFloorLocation

Enumeration · from [QuestLineUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLineInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Above` | `0` |  |
| `Below` | `1` |  |
| `Same` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### QuestLineInfo

Structure · from [QuestLineUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLineInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `questLineName` | `cstring` |  |
| `questName` | `cstring` |  |
| `questLineID` | `number` |  |
| `questID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |
| `isHidden` | `bool` |  |
| `isLegendary` | `bool` |  |
| `isLocalStory` | `bool` |  |
| `isDaily` | `bool` |  |
| `isCampaign` | `bool` |  |
| `isImportant` | `bool` |  |
| `isAccountCompleted` | `bool` |  |
| `isCombatAllyQuest` | `bool` |  |
| `isMeta` | `bool` |  |
| `inProgress` | `bool` |  |
| `isQuestStart` | `bool` |  |
| `floorLocation` | [`QuestLineFloorLocation`](#enumquestlinefloorlocation) |  |
| `startMapID` | `number` |  |
