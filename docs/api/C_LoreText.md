# C_LoreText

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [LoreText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LoreTextDocumentation.lua)

**Functions:** [`RequestLoreTextForCampaignID`](#c_loretextrequestloretextforcampaignid)

**Events:** [`LORE_TEXT_UPDATED_CAMPAIGN`](events-2.md#lore_text_updated_campaign)

**Types:** [`LoreTextEntry`](#loretextentry)

## Functions

### C_LoreText.RequestLoreTextForCampaignID

```lua
C_LoreText.RequestLoreTextForCampaignID(campaignID)
```

| Argument | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### LoreTextEntry

Structure · from [LoreText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LoreTextDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `isHeader` | `bool` |  |
