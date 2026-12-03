# C_ResearchInfo

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua)

**Functions:** [`GetDigSitesForMap`](#c_researchinfogetdigsitesformap)

**Events:** [`ARCHAEOLOGY_CLOSED`](events-1.md#archaeology_closed) · [`ARCHAEOLOGY_FIND_COMPLETE`](events-1.md#archaeology_find_complete) · [`ARCHAEOLOGY_SURVEY_CAST`](events-1.md#archaeology_survey_cast) · [`ARCHAEOLOGY_TOGGLE`](events-1.md#archaeology_toggle) · [`ARTIFACT_DIGSITE_COMPLETE`](events-1.md#artifact_digsite_complete) · [`RESEARCH_ARTIFACT_COMPLETE`](events-2.md#research_artifact_complete) · [`RESEARCH_ARTIFACT_DIG_SITE_UPDATED`](events-2.md#research_artifact_dig_site_updated) · [`RESEARCH_ARTIFACT_UPDATE`](events-2.md#research_artifact_update)

**Types:** [`DigSiteMapInfo`](#digsitemapinfo)

## Functions

### C_ResearchInfo.GetDigSitesForMap

```lua
digSites = C_ResearchInfo.GetDigSitesForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `digSites` | `table`&lt;[`DigSiteMapInfo`](#digsitemapinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### DigSiteMapInfo

Structure · from [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `researchSiteID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `poiBlobID` | `number` |  |
| `textureIndex` | `number` |  |
