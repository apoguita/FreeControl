# C_QuestOffer

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [QuestOffer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestOfferDocumentation.lua)

**Functions:** [`GetHideRequiredItems`](#c_questoffergethiderequireditems) · [`GetQuestOfferMajorFactionReputationRewards`](#c_questoffergetquestoffermajorfactionreputationrewards) · [`GetQuestRequiredCurrencyInfo`](#c_questoffergetquestrequiredcurrencyinfo) · [`GetQuestRewardCurrencyInfo`](#c_questoffergetquestrewardcurrencyinfo)

**Events:** [`QUEST_ACCEPT_CONFIRM`](events-2.md#quest_accept_confirm) · [`QUEST_FINISHED`](events-2.md#quest_finished) · [`QUEST_GREETING`](events-2.md#quest_greeting) · [`QUEST_ITEM_UPDATE`](events-2.md#quest_item_update) · [`QUEST_PROGRESS`](events-2.md#quest_progress)

**Types:** [`QuestRequiredCurrencyInfo`](#questrequiredcurrencyinfo)

## Functions

### C_QuestOffer.GetHideRequiredItems

```lua
hideRequiredItems = C_QuestOffer.GetHideRequiredItems()
```

| Returns | Type | Notes |
|---|---|---|
| `hideRequiredItems` | `bool` |  |

### C_QuestOffer.GetQuestOfferMajorFactionReputationRewards

```lua
reputationRewards = C_QuestOffer.GetQuestOfferMajorFactionReputationRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `reputationRewards` | `table`&lt;[`QuestRewardReputationInfo`](types-2.md#questrewardreputationinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_QuestOffer.GetQuestRequiredCurrencyInfo

```lua
questRequiredCurrencyInfo? = C_QuestOffer.GetQuestRequiredCurrencyInfo(questRewardIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questRewardIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `questRequiredCurrencyInfo` | [`QuestRequiredCurrencyInfo`](#questrequiredcurrencyinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestOffer.GetQuestRewardCurrencyInfo

```lua
questRewardCurrencyInfo? = C_QuestOffer.GetQuestRewardCurrencyInfo(questInfoType, questRewardIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questInfoType` | `cstring` |  |
| `questRewardIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `questRewardCurrencyInfo` | [`QuestRewardCurrencyInfo`](types-2.md#questrewardcurrencyinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### QuestRequiredCurrencyInfo

Structure · from [QuestOffer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestOfferDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `texture` | `fileID` |  |
| `name` | `cstring` |  |
| `currencyID` | `number` |  |
| `quality` | `number` |  |
| `requiredAmount` | `number` |  |
