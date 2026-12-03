# C_QuestInfoSystem

[API index](README.md)

Namespace · 9 functions on WoW Forever, 9 documented by Blizzard

Blizzard system [QuestInfoSystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestInfoSystemDocumentation.lua)

**Functions:** [`GetQuestClassification`](#c_questinfosystemgetquestclassification) · [`GetQuestHasShortExpirationWarning`](#c_questinfosystemgetquesthasshortexpirationwarning) · [`GetQuestLogRewardFavor`](#c_questinfosystemgetquestlogrewardfavor) · [`GetQuestRewardCurrencies`](#c_questinfosystemgetquestrewardcurrencies) · [`GetQuestRewardSpellInfo`](#c_questinfosystemgetquestrewardspellinfo) · [`GetQuestRewardSpells`](#c_questinfosystemgetquestrewardspells) · [`GetQuestShouldToastCompletion`](#c_questinfosystemgetquestshouldtoastcompletion) · [`HasQuestRewardCurrencies`](#c_questinfosystemhasquestrewardcurrencies) · [`HasQuestRewardSpells`](#c_questinfosystemhasquestrewardspells)

## Functions

### C_QuestInfoSystem.GetQuestClassification

```lua
classification = C_QuestInfoSystem.GetQuestClassification(questID?, questInfoID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |
| `questInfoID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `classification` | [`QuestClassification`](types.md#enumquestclassification) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestHasShortExpirationWarning

```lua
hasShortExpirationWarning = C_QuestInfoSystem.GetQuestHasShortExpirationWarning(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `hasShortExpirationWarning` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestLogRewardFavor

```lua
amount = C_QuestInfoSystem.GetQuestLogRewardFavor(questID?, clampFavorToCycleCap?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |
| `clampFavorToCycleCap` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestRewardCurrencies

```lua
questRewardCurrencyInfo = C_QuestInfoSystem.GetQuestRewardCurrencies(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `questRewardCurrencyInfo` | `table`&lt;[`QuestRewardCurrencyInfo`](types-2.md#questrewardcurrencyinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestRewardSpellInfo

```lua
info? = C_QuestInfoSystem.GetQuestRewardSpellInfo(questID?, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`QuestRewardSpellInfo`](types-2.md#questrewardspellinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestRewardSpells

```lua
spellIDs = C_QuestInfoSystem.GetQuestRewardSpells(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestShouldToastCompletion

```lua
shouldToast = C_QuestInfoSystem.GetQuestShouldToastCompletion(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `shouldToast` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.HasQuestRewardCurrencies

```lua
hasQuestRewardCurrencies = C_QuestInfoSystem.HasQuestRewardCurrencies(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `hasQuestRewardCurrencies` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.HasQuestRewardSpells

```lua
hasRewardSpells = C_QuestInfoSystem.HasQuestRewardSpells(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `hasRewardSpells` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
