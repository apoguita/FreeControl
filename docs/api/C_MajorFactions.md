# C_MajorFactions

[API index](README.md)

Namespace · 14 functions on WoW Forever, 14 documented by Blizzard

Blizzard system [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua)

**Functions:** [`GetCurrentRenownLevel`](#c_majorfactionsgetcurrentrenownlevel) · [`GetMajorFactionData`](#c_majorfactionsgetmajorfactiondata) · [`GetMajorFactionIDs`](#c_majorfactionsgetmajorfactionids) · [`GetMajorFactionProgressionInfo`](#c_majorfactionsgetmajorfactionprogressioninfo) · [`GetMajorFactionRenownInfo`](#c_majorfactionsgetmajorfactionrenowninfo) · [`GetRenownLevels`](#c_majorfactionsgetrenownlevels) · [`GetRenownNPCFactionID`](#c_majorfactionsgetrenownnpcfactionid) · [`GetRenownRewardsForLevel`](#c_majorfactionsgetrenownrewardsforlevel) · [`GetTotalReputationForRenownLevel`](#c_majorfactionsgettotalreputationforrenownlevel) · [`HasMaximumRenown`](#c_majorfactionshasmaximumrenown) · [`IsMajorFactionHiddenFromExpansionPage`](#c_majorfactionsismajorfactionhiddenfromexpansionpage) · [`IsWeeklyRenownCapped`](#c_majorfactionsisweeklyrenowncapped) · [`ShouldDisplayMajorFactionAsJourney`](#c_majorfactionsshoulddisplaymajorfactionasjourney) · [`ShouldUseJourneyRewardTrack`](#c_majorfactionsshouldusejourneyrewardtrack)

**Events:** [`MAJOR_FACTION_INTERACTION_ENDED`](events-2.md#major_faction_interaction_ended) · [`MAJOR_FACTION_INTERACTION_STARTED`](events-2.md#major_faction_interaction_started) · [`MAJOR_FACTION_RENOWN_LEVEL_CHANGED`](events-2.md#major_faction_renown_level_changed) · [`MAJOR_FACTION_UNLOCKED`](events-2.md#major_faction_unlocked)

**Types:** [`MajorFactionData`](#majorfactiondata) · [`MajorFactionProgressionInfo`](#majorfactionprogressioninfo) · [`MajorFactionRenownInfo`](#majorfactionrenowninfo) · [`MajorFactionRenownLevelInfo`](#majorfactionrenownlevelinfo) · [`MajorFactionRenownRewardInfo`](#majorfactionrenownrewardinfo) · [`RenownHighlightInfo`](#renownhighlightinfo)

## Functions

### C_MajorFactions.GetCurrentRenownLevel

```lua
level = C_MajorFactions.GetCurrentRenownLevel(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetMajorFactionData

```lua
data? = C_MajorFactions.GetMajorFactionData(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`MajorFactionData`](#majorfactiondata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetMajorFactionIDs

```lua
majorFactionIDs = C_MajorFactions.GetMajorFactionIDs(expansionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `majorFactionIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetMajorFactionProgressionInfo

```lua
data? = C_MajorFactions.GetMajorFactionProgressionInfo(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`MajorFactionProgressionInfo`](#majorfactionprogressioninfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetMajorFactionRenownInfo

```lua
data? = C_MajorFactions.GetMajorFactionRenownInfo(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`MajorFactionRenownInfo`](#majorfactionrenowninfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetRenownLevels

```lua
levels = C_MajorFactions.GetRenownLevels(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `levels` | `table`&lt;[`MajorFactionRenownLevelInfo`](#majorfactionrenownlevelinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetRenownNPCFactionID

```lua
renownNPCFactionID = C_MajorFactions.GetRenownNPCFactionID()
```

| Returns | Type | Notes |
|---|---|---|
| `renownNPCFactionID` | `number` |  |

### C_MajorFactions.GetRenownRewardsForLevel

```lua
rewards = C_MajorFactions.GetRenownRewardsForLevel(majorFactionID, renownLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |
| `renownLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rewards` | `table`&lt;[`MajorFactionRenownRewardInfo`](#majorfactionrenownrewardinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetTotalReputationForRenownLevel

```lua
totalReputation = C_MajorFactions.GetTotalReputationForRenownLevel(majorFactionID, renownLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |
| `renownLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `totalReputation` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.HasMaximumRenown

```lua
hasMaxRenown = C_MajorFactions.HasMaximumRenown(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasMaxRenown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.IsMajorFactionHiddenFromExpansionPage

```lua
isHidden = C_MajorFactions.IsMajorFactionHiddenFromExpansionPage(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isHidden` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.IsWeeklyRenownCapped

```lua
isWeeklyCapped = C_MajorFactions.IsWeeklyRenownCapped(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isWeeklyCapped` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.ShouldDisplayMajorFactionAsJourney

```lua
shouldDisplayMajorFactionAsJourney = C_MajorFactions.ShouldDisplayMajorFactionAsJourney(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `shouldDisplayMajorFactionAsJourney` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.ShouldUseJourneyRewardTrack

```lua
shouldUseJourneyRewardTrack = C_MajorFactions.ShouldUseJourneyRewardTrack(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `shouldUseJourneyRewardTrack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### MajorFactionData

Structure · from [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `highlights` | `table`&lt;[`RenownHighlightInfo`](#renownhighlightinfo)&gt; |  |
| `factionID` | `number` |  |
| `expansionID` | `number` |  |
| `bountySetID` | `number` |  |
| `isUnlocked` | `bool` |  |
| `useJourneyUnlockToast` | `bool` |  |
| `hideRenownLevelUpToast` | `bool` |  |
| `unlockDescription` | `cstring` | nilable |
| `uiPriority` | `number` |  |
| `renownLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `renownReputationEarned` | `number` |  |
| `renownLevelThreshold` | `number` |  |
| `textureKit` | `textureKit` |  |
| `celebrationSoundKit` | `number` |  |
| `renownFanfareSoundKitID` | `number` |  |
| `factionFontColor` | [`DBColorExport`](types.md#dbcolorexport) | nilable |
| `renownTrackLevelEffectID` | `number` | nilable |
| `playerCompanionID` | `number` | nilable |

### MajorFactionProgressionInfo

Structure · from [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `renownLevel` | `number` |  |
| `previousWeekProgressiveMaxLevel` | `number` |  |
| `currentWeekProgressiveMaxLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `renownReputationEarned` | `number` |  |
| `renownLevelThreshold` | `number` |  |
| `weekNumber` | `number` |  |

### MajorFactionRenownInfo

Structure · from [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `renownLevel` | `number` |  |
| `renownReputationEarned` | `number` |  |
| `renownLevelThreshold` | `number` |  |

### MajorFactionRenownLevelInfo

Structure · from [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |
| `level` | `number` |  |
| `locked` | `bool` |  |
| `isMilestone` | `bool` |  |
| `isCapstone` | `bool` |  |

### MajorFactionRenownRewardInfo

Structure · from [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `renownRewardID` | `number` |  |
| `uiOrder` | `number` |  |
| `isAccountUnlock` | `bool` |  |
| `itemID` | `number` | nilable |
| `spellID` | `number` | nilable |
| `mountID` | `number` | nilable |
| `transmogID` | `number` | nilable |
| `transmogSetID` | `number` | nilable |
| `titleMaskID` | `number` | nilable |
| `transmogIllusionSourceID` | `number` | nilable |
| `icon` | `fileID` | nilable |
| `name` | `cstring` | nilable |
| `description` | `cstring` | nilable |
| `toastDescription` | `cstring` | nilable |
| `rewardType` | `number` | nilable |
| `isCollected` | `bool` | nilable |

### RenownHighlightInfo

Structure · from [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `title` | `cstring` |  |
| `description` | `cstring` |  |
| `level` | `number` |  |
