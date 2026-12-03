# C_CampaignInfo

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [WarCampaign](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarCampaignDocumentation.lua)

**Functions:** [`GetAvailableCampaigns`](#c_campaigninfogetavailablecampaigns) · [`GetCampaignChapterInfo`](#c_campaigninfogetcampaignchapterinfo) · [`GetCampaignID`](#c_campaigninfogetcampaignid) · [`GetCampaignInfo`](#c_campaigninfogetcampaigninfo) · [`GetChapterIDs`](#c_campaigninfogetchapterids) · [`GetCurrentChapterID`](#c_campaigninfogetcurrentchapterid) · [`GetFailureReason`](#c_campaigninfogetfailurereason) · [`GetState`](#c_campaigninfogetstate) · [`IsCampaignQuest`](#c_campaigninfoiscampaignquest) · [`SortAsNormalQuest`](#c_campaigninfosortasnormalquest)

**Types:** [`CampaignChapterInfo`](#campaignchapterinfo) · [`CampaignFailureReason`](#campaignfailurereason) · [`CampaignInfo`](#campaigninfo) · [`Enum.CampaignState`](#enumcampaignstate)

## Functions

### C_CampaignInfo.GetAvailableCampaigns

```lua
campaignIDs = C_CampaignInfo.GetAvailableCampaigns()
```

| Returns | Type | Notes |
|---|---|---|
| `campaignIDs` | `table`&lt;`number`&gt; |  |

### C_CampaignInfo.GetCampaignChapterInfo

```lua
campaignChapterInfo? = C_CampaignInfo.GetCampaignChapterInfo(campaignChapterID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignChapterID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `campaignChapterInfo` | [`CampaignChapterInfo`](#campaignchapterinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetCampaignID

```lua
campaignID = C_CampaignInfo.GetCampaignID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetCampaignInfo

```lua
campaignInfo? = C_CampaignInfo.GetCampaignInfo(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `campaignInfo` | [`CampaignInfo`](#campaigninfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetChapterIDs

```lua
chapterIDs? = C_CampaignInfo.GetChapterIDs(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `chapterIDs` | `table`&lt;`number`&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetCurrentChapterID

```lua
currentChapterID? = C_CampaignInfo.GetCurrentChapterID(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currentChapterID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetFailureReason

```lua
failureReason? = C_CampaignInfo.GetFailureReason(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `failureReason` | [`CampaignFailureReason`](#campaignfailurereason) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.GetState

```lua
state = C_CampaignInfo.GetState(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `state` | [`CampaignState`](#enumcampaignstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.IsCampaignQuest

```lua
isCampaignQuest = C_CampaignInfo.IsCampaignQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCampaignQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CampaignInfo.SortAsNormalQuest

```lua
sortAsNormalQuest = C_CampaignInfo.SortAsNormalQuest(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `sortAsNormalQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### CampaignChapterInfo

Structure · from [WarCampaign](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarCampaignDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `rewardQuestID` | `number` |  |

### CampaignFailureReason

Structure · from [WarCampaign](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarCampaignDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `questID` | `number` | nilable |
| `mapID` | `number` | nilable |

### CampaignInfo

Structure · from [WarCampaign](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarCampaignDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `uiTextureKit` | `textureKit` |  |
| `isWarCampaign` | `bool` |  |
| `usesNormalQuestIcons` | `bool` |  |
| `isContainerCampaign` | `bool` |  |
| `sortAsNormalQuest` | `bool` |  |
| `hideFutureChapters` | `bool` |  |

### Enum.CampaignState

Enumeration · from [WarCampaign](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarCampaignDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalid` | `0` |  |
| `Complete` | `1` |  |
| `InProgress` | `2` |  |
| `Stalled` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3
