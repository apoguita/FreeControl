# C_Reputation

[API index](README.md)

Namespace · 27 functions on WoW Forever, 27 documented by Blizzard

Blizzard system [ReputationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReputationInfoDocumentation.lua)

**Functions:** [`AreLegacyReputationsShown`](#c_reputationarelegacyreputationsshown) · [`CollapseAllFactionHeaders`](#c_reputationcollapseallfactionheaders) · [`CollapseFactionHeader`](#c_reputationcollapsefactionheader) · [`ExpandAllFactionHeaders`](#c_reputationexpandallfactionheaders) · [`ExpandFactionHeader`](#c_reputationexpandfactionheader) · [`GetFactionDataByID`](#c_reputationgetfactiondatabyid) · [`GetFactionDataByIndex`](#c_reputationgetfactiondatabyindex) · [`GetFactionParagonInfo`](#c_reputationgetfactionparagoninfo) · [`GetGuildFactionData`](#c_reputationgetguildfactiondata) · [`GetGuildRepExpirationTime`](#c_reputationgetguildrepexpirationtime) · [`GetNumFactions`](#c_reputationgetnumfactions) · [`GetReputationSortType`](#c_reputationgetreputationsorttype) · [`GetSelectedFaction`](#c_reputationgetselectedfaction) · [`GetWatchedFactionData`](#c_reputationgetwatchedfactiondata) · [`IsAccountWideReputation`](#c_reputationisaccountwidereputation) · [`IsFactionActive`](#c_reputationisfactionactive) · [`IsFactionParagon`](#c_reputationisfactionparagon) · [`IsFactionParagonForCurrentPlayer`](#c_reputationisfactionparagonforcurrentplayer) · [`IsMajorFaction`](#c_reputationismajorfaction) · [`RequestFactionParagonPreloadRewardData`](#c_reputationrequestfactionparagonpreloadrewarddata) · [`SetFactionActive`](#c_reputationsetfactionactive) · [`SetLegacyReputationsShown`](#c_reputationsetlegacyreputationsshown) · [`SetReputationSortType`](#c_reputationsetreputationsorttype) · [`SetSelectedFaction`](#c_reputationsetselectedfaction) · [`SetWatchedFactionByID`](#c_reputationsetwatchedfactionbyid) · [`SetWatchedFactionByIndex`](#c_reputationsetwatchedfactionbyindex) · [`ToggleFactionAtWar`](#c_reputationtogglefactionatwar)

**Events:** [`FACTION_STANDING_CHANGED`](events-1.md#faction_standing_changed)

**Types:** [`Enum.ReputationSortType`](#enumreputationsorttype) · [`FactionData`](#factiondata)

## Functions

### C_Reputation.AreLegacyReputationsShown

```lua
areLegacyReputationsShown = C_Reputation.AreLegacyReputationsShown()
```

| Returns | Type | Notes |
|---|---|---|
| `areLegacyReputationsShown` | `bool` |  |

### C_Reputation.CollapseAllFactionHeaders

```lua
C_Reputation.CollapseAllFactionHeaders()
```

### C_Reputation.CollapseFactionHeader

```lua
C_Reputation.CollapseFactionHeader(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.ExpandAllFactionHeaders

```lua
C_Reputation.ExpandAllFactionHeaders()
```

### C_Reputation.ExpandFactionHeader

```lua
C_Reputation.ExpandFactionHeader(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.GetFactionDataByID

```lua
factionData? = C_Reputation.GetFactionDataByID(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `factionData` | [`FactionData`](#factiondata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.GetFactionDataByIndex

```lua
factionData? = C_Reputation.GetFactionDataByIndex(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `factionData` | [`FactionData`](#factiondata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.GetFactionParagonInfo

```lua
currentValue, threshold, rewardQuestID, hasRewardPending, tooLowLevelForParagon, paragonStorageLevel = C_Reputation.GetFactionParagonInfo(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currentValue` | `number` |  |
| `threshold` | `number` |  |
| `rewardQuestID` | `number` |  |
| `hasRewardPending` | `bool` |  |
| `tooLowLevelForParagon` | `bool` |  |
| `paragonStorageLevel` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Reputation.GetGuildFactionData

```lua
guildFactionData? = C_Reputation.GetGuildFactionData()
```

| Returns | Type | Notes |
|---|---|---|
| `guildFactionData` | [`FactionData`](#factiondata) | nilable |

### C_Reputation.GetGuildRepExpirationTime

```lua
expirationTime? = C_Reputation.GetGuildRepExpirationTime()
```

| Returns | Type | Notes |
|---|---|---|
| `expirationTime` | `number` | nilable |

### C_Reputation.GetNumFactions

```lua
numFactions = C_Reputation.GetNumFactions()
```

| Returns | Type | Notes |
|---|---|---|
| `numFactions` | `number` |  |

### C_Reputation.GetReputationSortType

```lua
sortType = C_Reputation.GetReputationSortType()
```

| Returns | Type | Notes |
|---|---|---|
| `sortType` | [`ReputationSortType`](#enumreputationsorttype) |  |

### C_Reputation.GetSelectedFaction

```lua
selectedFactionSortIndex = C_Reputation.GetSelectedFaction()
```

| Returns | Type | Notes |
|---|---|---|
| `selectedFactionSortIndex` | `luaIndex` |  |

### C_Reputation.GetWatchedFactionData

```lua
watchedFactionData? = C_Reputation.GetWatchedFactionData()
```

| Returns | Type | Notes |
|---|---|---|
| `watchedFactionData` | [`FactionData`](#factiondata) | nilable |

### C_Reputation.IsAccountWideReputation

```lua
isAccountWide = C_Reputation.IsAccountWideReputation(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAccountWide` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.IsFactionActive

```lua
isActive = C_Reputation.IsFactionActive(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.IsFactionParagon

```lua
factionIsParagon = C_Reputation.IsFactionParagon(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `factionIsParagon` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.IsFactionParagonForCurrentPlayer

```lua
currentPlayerHasParagon = C_Reputation.IsFactionParagonForCurrentPlayer(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currentPlayerHasParagon` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.IsMajorFaction

```lua
isMajorFaction = C_Reputation.IsMajorFaction(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isMajorFaction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.RequestFactionParagonPreloadRewardData

```lua
C_Reputation.RequestFactionParagonPreloadRewardData(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetFactionActive

```lua
C_Reputation.SetFactionActive(factionSortIndex, setActive)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |
| `setActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetLegacyReputationsShown

```lua
C_Reputation.SetLegacyReputationsShown(showLegacyReputations)
```

| Argument | Type | Notes |
|---|---|---|
| `showLegacyReputations` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetReputationSortType

```lua
C_Reputation.SetReputationSortType(sortType)
```

| Argument | Type | Notes |
|---|---|---|
| `sortType` | [`ReputationSortType`](#enumreputationsorttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetSelectedFaction

```lua
C_Reputation.SetSelectedFaction(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetWatchedFactionByID

```lua
C_Reputation.SetWatchedFactionByID(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetWatchedFactionByIndex

```lua
C_Reputation.SetWatchedFactionByIndex(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.ToggleFactionAtWar

```lua
C_Reputation.ToggleFactionAtWar(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.ReputationSortType

Enumeration · from [ReputationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReputationInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Account` | `1` |  |
| `Character` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### FactionData

Structure · from [ReputationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReputationInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `reaction` | `luaIndex` |  |
| `currentReactionThreshold` | `number` |  |
| `nextReactionThreshold` | `number` |  |
| `currentStanding` | `number` |  |
| `atWarWith` | `bool` |  |
| `canToggleAtWar` | `bool` |  |
| `isChild` | `bool` |  |
| `isHeader` | `bool` |  |
| `isHeaderWithRep` | `bool` |  |
| `isCollapsed` | `bool` |  |
| `isWatched` | `bool` |  |
| `hasBonusRepGain` | `bool` |  |
| `canSetInactive` | `bool` |  |
| `isAccountWide` | `bool` |  |
