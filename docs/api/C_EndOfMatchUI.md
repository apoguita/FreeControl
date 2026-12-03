# C_EndOfMatchUI

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [EndOfMatchUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EndOfMatchUIDocumentation.lua)

**Functions:** [`GetEndOfMatchDetails`](#c_endofmatchuigetendofmatchdetails)

**Events:** [`SHOW_END_OF_MATCH_UI`](events-2.md#show_end_of_match_ui)

**Types:** [`Enum.EndOfMatchType`](#enumendofmatchtype) · [`Enum.MatchDetailType`](#enummatchdetailtype) · [`MatchDetail`](#matchdetail) · [`MatchDetails`](#matchdetails)

## Functions

### C_EndOfMatchUI.GetEndOfMatchDetails

```lua
matchDetails? = C_EndOfMatchUI.GetEndOfMatchDetails()
```

| Returns | Type | Notes |
|---|---|---|
| `matchDetails` | [`MatchDetails`](#matchdetails) | nilable |

## Types

### Enum.EndOfMatchType

Enumeration · from [EndOfMatchUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EndOfMatchUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Plunderstorm` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.MatchDetailType

Enumeration · from [EndOfMatchUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EndOfMatchUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Placement` | `0` |  |
| `Kills` | `1` |  |
| `PlunderAcquired` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### MatchDetail

Structure · from [EndOfMatchUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EndOfMatchUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | [`MatchDetailType`](#enummatchdetailtype) |  |
| `value` | `number` |  |

### MatchDetails

Structure · from [EndOfMatchUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EndOfMatchUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `matchType` | [`EndOfMatchType`](#enumendofmatchtype) |  |
| `matchEnded` | `bool` |  |
| `detailsList` | `table`&lt;[`MatchDetail`](#matchdetail)&gt; |  |
