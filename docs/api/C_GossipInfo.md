# C_GossipInfo

[API index](README.md)

Namespace · 20 functions on WoW Forever, 20 documented by Blizzard

Blizzard system [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

**Functions:** [`CloseGossip`](#c_gossipinfoclosegossip) · [`ForceGossip`](#c_gossipinfoforcegossip) · [`GetActiveQuests`](#c_gossipinfogetactivequests) · [`GetAvailableQuests`](#c_gossipinfogetavailablequests) · [`GetCompletedOptionDescriptionString`](#c_gossipinfogetcompletedoptiondescriptionstring) · [`GetCustomGossipDescriptionString`](#c_gossipinfogetcustomgossipdescriptionstring) · [`GetFriendshipReputation`](#c_gossipinfogetfriendshipreputation) · [`GetFriendshipReputationRanks`](#c_gossipinfogetfriendshipreputationranks) · [`GetNumActiveQuests`](#c_gossipinfogetnumactivequests) · [`GetNumAvailableQuests`](#c_gossipinfogetnumavailablequests) · [`GetOptions`](#c_gossipinfogetoptions) · [`GetOptionUIWidgetSetsAndTypesByOptionID`](#c_gossipinfogetoptionuiwidgetsetsandtypesbyoptionid) · [`GetPoiForUiMapID`](#c_gossipinfogetpoiforuimapid) · [`GetPoiInfo`](#c_gossipinfogetpoiinfo) · [`GetText`](#c_gossipinfogettext) · [`RefreshOptions`](#c_gossipinforefreshoptions) · [`SelectActiveQuest`](#c_gossipinfoselectactivequest) · [`SelectAvailableQuest`](#c_gossipinfoselectavailablequest) · [`SelectOption`](#c_gossipinfoselectoption) · [`SelectOptionByIndex`](#c_gossipinfoselectoptionbyindex)

**Events:** [`DYNAMIC_GOSSIP_POI_UPDATED`](events-1.md#dynamic_gossip_poi_updated) · [`GOSSIP_CLOSED`](events-1.md#gossip_closed) · [`GOSSIP_CONFIRM`](events-1.md#gossip_confirm) · [`GOSSIP_CONFIRM_CANCEL`](events-1.md#gossip_confirm_cancel) · [`GOSSIP_ENTER_CODE`](events-1.md#gossip_enter_code) · [`GOSSIP_OPTIONS_REFRESHED`](events-1.md#gossip_options_refreshed) · [`GOSSIP_SHOW`](events-1.md#gossip_show)

**Types:** [`Enum.GossipOptionRewardType`](#enumgossipoptionrewardtype) · [`Enum.GossipOptionStatus`](#enumgossipoptionstatus) · [`Enum.GossipOptionUIWidgetSetTypes`](#enumgossipoptionuiwidgetsettypes) · [`FriendshipReputationInfo`](#friendshipreputationinfo) · [`FriendshipReputationRankInfo`](#friendshipreputationrankinfo) · [`GossipOptionRewardInfo`](#gossipoptionrewardinfo) · [`GossipOptionUIInfo`](#gossipoptionuiinfo) · [`GossipOptionUIWidgetSetAndType`](#gossipoptionuiwidgetsetandtype) · [`GossipPoiInfo`](#gossippoiinfo) · [`GossipQuestUIInfo`](#gossipquestuiinfo)

## Functions

### C_GossipInfo.CloseGossip

```lua
C_GossipInfo.CloseGossip()
```

### C_GossipInfo.ForceGossip

```lua
forceGossip = C_GossipInfo.ForceGossip()
```

| Returns | Type | Notes |
|---|---|---|
| `forceGossip` | `bool` |  |

### C_GossipInfo.GetActiveQuests

```lua
info = C_GossipInfo.GetActiveQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`GossipQuestUIInfo`](#gossipquestuiinfo)&gt; |  |

### C_GossipInfo.GetAvailableQuests

```lua
info = C_GossipInfo.GetAvailableQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`GossipQuestUIInfo`](#gossipquestuiinfo)&gt; |  |

### C_GossipInfo.GetCompletedOptionDescriptionString

```lua
description? = C_GossipInfo.GetCompletedOptionDescriptionString()
```

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` | nilable |

### C_GossipInfo.GetCustomGossipDescriptionString

```lua
description? = C_GossipInfo.GetCustomGossipDescriptionString()
```

| Returns | Type | Notes |
|---|---|---|
| `description` | `string` | nilable |

### C_GossipInfo.GetFriendshipReputation

```lua
reputationInfo = C_GossipInfo.GetFriendshipReputation(friendshipFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `friendshipFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `reputationInfo` | [`FriendshipReputationInfo`](#friendshipreputationinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetFriendshipReputationRanks

```lua
rankInfo = C_GossipInfo.GetFriendshipReputationRanks(friendshipFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `friendshipFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rankInfo` | [`FriendshipReputationRankInfo`](#friendshipreputationrankinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetNumActiveQuests

```lua
numQuests = C_GossipInfo.GetNumActiveQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `numQuests` | `number` |  |

### C_GossipInfo.GetNumAvailableQuests

```lua
numQuests = C_GossipInfo.GetNumAvailableQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `numQuests` | `number` |  |

### C_GossipInfo.GetOptions

```lua
info = C_GossipInfo.GetOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`GossipOptionUIInfo`](#gossipoptionuiinfo)&gt; |  |

### C_GossipInfo.GetOptionUIWidgetSetsAndTypesByOptionID

```lua
gossipOptionUIWidgetSetsAndTypes? = C_GossipInfo.GetOptionUIWidgetSetsAndTypesByOptionID(gossipOptionID)
```

| Argument | Type | Notes |
|---|---|---|
| `gossipOptionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `gossipOptionUIWidgetSetsAndTypes` | `table`&lt;[`GossipOptionUIWidgetSetAndType`](#gossipoptionuiwidgetsetandtype)&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetPoiForUiMapID

```lua
gossipPoiID? = C_GossipInfo.GetPoiForUiMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `gossipPoiID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetPoiInfo

```lua
gossipPoiInfo? = C_GossipInfo.GetPoiInfo(uiMapID, gossipPoiID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `gossipPoiID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `gossipPoiInfo` | [`GossipPoiInfo`](#gossippoiinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetText

```lua
gossipText = C_GossipInfo.GetText()
```

| Returns | Type | Notes |
|---|---|---|
| `gossipText` | `cstring` |  |

### C_GossipInfo.RefreshOptions

```lua
C_GossipInfo.RefreshOptions()
```

### C_GossipInfo.SelectActiveQuest

```lua
C_GossipInfo.SelectActiveQuest(optionID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.SelectAvailableQuest

```lua
C_GossipInfo.SelectAvailableQuest(optionID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.SelectOption

```lua
C_GossipInfo.SelectOption(optionID, text?, confirmed?)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |
| `text` | `cstring` | optional |
| `confirmed` | `bool` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.SelectOptionByIndex

```lua
C_GossipInfo.SelectOptionByIndex(optionID, text?, confirmed?)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |
| `text` | `cstring` | optional |
| `confirmed` | `bool` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.GossipOptionRewardType

Enumeration · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Item` | `0` |  |
| `Currency` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.GossipOptionStatus

Enumeration · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Available` | `0` |  |
| `Unavailable` | `1` |  |
| `Locked` | `2` |  |
| `AlreadyComplete` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.GossipOptionUIWidgetSetTypes

Enumeration · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Modifiers` | `0` |  |
| `Background` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### FriendshipReputationInfo

Structure · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `friendshipFactionID` | `number` |  |
| `standing` | `number` |  |
| `maxRep` | `number` |  |
| `name` | `string` | nilable |
| `text` | `string` |  |
| `texture` | `number` |  |
| `reaction` | `string` |  |
| `reactionThreshold` | `number` |  |
| `nextThreshold` | `number` | nilable |
| `reversedColor` | `bool` |  |
| `overrideColor` | `number` | nilable |

### FriendshipReputationRankInfo

Structure · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currentLevel` | `number` |  |
| `maxLevel` | `number` |  |

### GossipOptionRewardInfo

Structure · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `quantity` | `number` |  |
| `rewardType` | [`GossipOptionRewardType`](#enumgossipoptionrewardtype) |  |
| `context` | `ItemCreationContext` |  |

### GossipOptionUIInfo

Structure · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `gossipOptionID` | `number` | nilable |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `rewards` | `table`&lt;[`GossipOptionRewardInfo`](#gossipoptionrewardinfo)&gt; |  |
| `status` | [`GossipOptionStatus`](#enumgossipoptionstatus) |  |
| `spellID` | `number` | nilable |
| `flags` | `number` |  |
| `overrideIconID` | `fileID` | nilable |
| `selectOptionWhenOnlyOption` | `bool` |  |
| `orderIndex` | `number` |  |
| `failureDescription` | `string` | nilable |

### GossipOptionUIWidgetSetAndType

Structure · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `widgetType` | `number` |  |
| `uiWidgetSetID` | `number` |  |

### GossipPoiInfo

Structure · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `textureIndex` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `inBattleMap` | `bool` |  |

### GossipQuestUIInfo

Structure · from [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `questLevel` | `number` |  |
| `isTrivial` | `bool` |  |
| `frequency` | `number` | nilable |
| `repeatable` | `bool` | nilable |
| `isComplete` | `bool` | nilable |
| `isLegendary` | `bool` |  |
| `isIgnored` | `bool` |  |
| `questID` | `number` |  |
| `isImportant` | `bool` |  |
| `isMeta` | `bool` |  |
| `questInfoID` | `number` |  |
