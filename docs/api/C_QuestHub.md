# C_QuestHub

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [QuestHubUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestHubInfoDocumentation.lua)

**Functions:** [`IsAreaPOICurrentlyRelatedToHub`](#c_questhubisareapoicurrentlyrelatedtohub) · [`IsQuestCurrentlyRelatedToHub`](#c_questhubisquestcurrentlyrelatedtohub)

## Functions

### C_QuestHub.IsAreaPOICurrentlyRelatedToHub

```lua
isRelated = C_QuestHub.IsAreaPOICurrentlyRelatedToHub(areaPoiID, hubAreaPoiID)
```

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `hubAreaPoiID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRelated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestHub.IsQuestCurrentlyRelatedToHub

```lua
isRelated = C_QuestHub.IsQuestCurrentlyRelatedToHub(questID, hubAreaPoiID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `hubAreaPoiID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRelated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
