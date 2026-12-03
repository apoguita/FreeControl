# C_PlayerChoice

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

**Functions:** [`GetCurrentPlayerChoiceInfo`](#c_playerchoicegetcurrentplayerchoiceinfo) · [`GetNumRerolls`](#c_playerchoicegetnumrerolls) · [`GetRemainingTime`](#c_playerchoicegetremainingtime) · [`IsWaitingForPlayerChoiceResponse`](#c_playerchoiceiswaitingforplayerchoiceresponse) · [`OnUIClosed`](#c_playerchoiceonuiclosed) · [`RequestRerollPlayerChoice`](#c_playerchoicerequestrerollplayerchoice) · [`SendPlayerChoiceResponse`](#c_playerchoicesendplayerchoiceresponse)

**Events:** [`PLAYER_CHOICE_CLOSE`](events-2.md#player_choice_close) · [`PLAYER_CHOICE_UPDATE`](events-2.md#player_choice_update)

**Types:** [`Enum.PlayerChoiceRarity`](#enumplayerchoicerarity) · [`PlayerChoiceInfo`](#playerchoiceinfo) · [`PlayerChoiceOptionButtonInfo`](#playerchoiceoptionbuttoninfo) · [`PlayerChoiceOptionInfo`](#playerchoiceoptioninfo) · [`PlayerChoiceOptionRewardInfo`](#playerchoiceoptionrewardinfo) · [`PlayerChoiceRewardCurrencyInfo`](#playerchoicerewardcurrencyinfo) · [`PlayerChoiceRewardItemInfo`](#playerchoicerewarditeminfo) · [`PlayerChoiceRewardReputationInfo`](#playerchoicerewardreputationinfo)

## Functions

### C_PlayerChoice.GetCurrentPlayerChoiceInfo

```lua
choiceInfo = C_PlayerChoice.GetCurrentPlayerChoiceInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `choiceInfo` | [`PlayerChoiceInfo`](#playerchoiceinfo) |  |

Flags: `MayReturnNothing`

### C_PlayerChoice.GetNumRerolls

```lua
numRerolls = C_PlayerChoice.GetNumRerolls()
```

| Returns | Type | Notes |
|---|---|---|
| `numRerolls` | `number` |  |

### C_PlayerChoice.GetRemainingTime

```lua
remainingTime? = C_PlayerChoice.GetRemainingTime()
```

| Returns | Type | Notes |
|---|---|---|
| `remainingTime` | `number` | nilable |

### C_PlayerChoice.IsWaitingForPlayerChoiceResponse

```lua
isWaitingForResponse = C_PlayerChoice.IsWaitingForPlayerChoiceResponse()
```

| Returns | Type | Notes |
|---|---|---|
| `isWaitingForResponse` | `bool` |  |

### C_PlayerChoice.OnUIClosed

```lua
C_PlayerChoice.OnUIClosed()
```

### C_PlayerChoice.RequestRerollPlayerChoice

```lua
C_PlayerChoice.RequestRerollPlayerChoice()
```

### C_PlayerChoice.SendPlayerChoiceResponse

```lua
C_PlayerChoice.SendPlayerChoiceResponse(responseID)
```

| Argument | Type | Notes |
|---|---|---|
| `responseID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.PlayerChoiceRarity

Enumeration · from [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Common` | `0` |  |
| `Uncommon` | `1` |  |
| `Rare` | `2` |  |
| `Epic` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### PlayerChoiceInfo

Structure · from [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `objectGUID` | `WOWGUID` |  |
| `choiceID` | `number` |  |
| `questionText` | `string` |  |
| `pendingChoiceText` | `string` |  |
| `uiTextureKit` | `textureKit` |  |
| `hideWarboardHeader` | `bool` |  |
| `keepOpenAfterChoice` | `bool` |  |
| `requiresSelection` | `bool` |  |
| `hideAnswerArt` | `bool` |  |
| `playerChoiceLayout` | [`PlayerChoiceLayout`](types.md#enumplayerchoicelayout) |  |
| `options` | `table`&lt;[`PlayerChoiceOptionInfo`](#playerchoiceoptioninfo)&gt; |  |
| `soundKitID` | `number` | nilable |
| `closeUISoundKitID` | `number` | nilable |

### PlayerChoiceOptionButtonInfo

Structure · from [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `text` | `string` |  |
| `disabled` | `bool` |  |
| `showCheckmark` | `bool` |  |
| `hideButtonShowText` | `bool` |  |
| `selected` | `bool` |  |
| `confirmation` | `string` | nilable |
| `tooltip` | `string` | nilable |
| `rewardQuestID` | `number` | nilable |
| `soundKitID` | `number` | nilable |
| `listText` | `string` | nilable |

### PlayerChoiceOptionInfo

Structure · from [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `description` | `string` |  |
| `header` | `string` |  |
| `choiceArtID` | `number` |  |
| `desaturatedArt` | `bool` |  |
| `disabledOption` | `bool` |  |
| `hasRewards` | `bool` |  |
| `rewardInfo` | [`PlayerChoiceOptionRewardInfo`](#playerchoiceoptionrewardinfo) |  |
| `uiTextureKit` | `textureKit` |  |
| `maxStacks` | `number` |  |
| `buttons` | `table`&lt;[`PlayerChoiceOptionButtonInfo`](#playerchoiceoptionbuttoninfo)&gt; |  |
| `widgetSetID` | `number` | nilable |
| `spellID` | `number` | nilable |
| `rarity` | [`PlayerChoiceRarity`](#enumplayerchoicerarity) | nilable |
| `typeArtID` | `number` | nilable |
| `headerIconAtlasElement` | `string` | nilable |
| `subHeader` | `string` | nilable |
| `consolidateWidgets` | `bool` |  |

### PlayerChoiceOptionRewardInfo

Structure · from [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currencyRewards` | `table`&lt;[`PlayerChoiceRewardCurrencyInfo`](#playerchoicerewardcurrencyinfo)&gt; |  |
| `itemRewards` | `table`&lt;[`PlayerChoiceRewardItemInfo`](#playerchoicerewarditeminfo)&gt; |  |
| `repRewards` | `table`&lt;[`PlayerChoiceRewardReputationInfo`](#playerchoicerewardreputationinfo)&gt; |  |

### PlayerChoiceRewardCurrencyInfo

Structure · from [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currencyId` | `number` |  |
| `name` | `string` |  |
| `currencyTexture` | `number` |  |
| `quantity` | `number` |  |
| `isCurrencyContainer` | `bool` |  |

### PlayerChoiceRewardItemInfo

Structure · from [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemId` | `number` |  |
| `name` | `string` |  |
| `quantity` | `number` |  |

### PlayerChoiceRewardReputationInfo

Structure · from [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `factionId` | `number` |  |
| `quantity` | `number` |  |
