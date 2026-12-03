# C_PlayerInfo

[API index](README.md)

Namespace · 40 functions on WoW Forever, 40 documented by Blizzard

Blizzard system [PlayerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerInfoDocumentation.lua)

Blizzard system [PlayerLocationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerLocationDocumentation.lua)

**Functions:** [`CanPlayerEnterChromieTime`](#c_playerinfocanplayerenterchromietime) · [`CanPlayerUseAreaLoot`](#c_playerinfocanplayerusearealoot) · [`CanPlayerUseMountEquipment`](#c_playerinfocanplayerusemountequipment) · [`CanUseItem`](#c_playerinfocanuseitem) · [`GetAlternateFormInfo`](#c_playerinfogetalternateforminfo) · [`GetClass`](#c_playerinfogetclass) · [`GetContentDifficultyCreatureForPlayer`](#c_playerinfogetcontentdifficultycreatureforplayer) · [`GetContentDifficultyQuestForPlayer`](#c_playerinfogetcontentdifficultyquestforplayer) · [`GetDisplayID`](#c_playerinfogetdisplayid) · [`GetGlidingInfo`](#c_playerinfogetglidinginfo) · [`GetInstancesUnlockedAtLevel`](#c_playerinfogetinstancesunlockedatlevel) · [`GetName`](#c_playerinfogetname) · [`GetNativeDisplayID`](#c_playerinfogetnativedisplayid) · [`GetPetStableCreatureDisplayInfoID`](#c_playerinfogetpetstablecreaturedisplayinfoid) · [`GetPlayerCharacterData`](#c_playerinfogetplayercharacterdata) · [`GetPlayerMythicPlusRatingSummary`](#c_playerinfogetplayermythicplusratingsummary) · [`GetRace`](#c_playerinfogetrace) · [`GetSex`](#c_playerinfogetsex) · [`GUIDIsPlayer`](#c_playerinfoguidisplayer) · [`HasAccountInventoryLock`](#c_playerinfohasaccountinventorylock) · [`HasVisibleInvSlot`](#c_playerinfohasvisibleinvslot) · [`IsAccountBankEnabled`](#c_playerinfoisaccountbankenabled) · [`IsCharacterBankEnabled`](#c_playerinfoischaracterbankenabled) · [`IsConnected`](#c_playerinfoisconnected) · [`IsDisplayRaceNative`](#c_playerinfoisdisplayracenative) · [`IsExpansionLandingPageUnlockedForPlayer`](#c_playerinfoisexpansionlandingpageunlockedforplayer) · [`IsMirrorImage`](#c_playerinfoismirrorimage) · [`IsPlayerEligibleForNPE`](#c_playerinfoisplayereligiblefornpe) · [`IsPlayerEligibleForNPEv2`](#c_playerinfoisplayereligiblefornpev2) · [`IsPlayerInChromieTime`](#c_playerinfoisplayerinchromietime) · [`IsPlayerInRPE`](#c_playerinfoisplayerinrpe) · [`IsPlayerInTimerunningHeroicWorldTier`](#c_playerinfoisplayerintimerunningheroicworldtier) · [`IsPlayerNPERestricted`](#c_playerinfoisplayernperestricted) · [`IsReturningCharacter`](#c_playerinfoisreturningcharacter) · [`IsSelfFoundActive`](#c_playerinfoisselffoundactive) · [`IsTradingPostAvailable`](#c_playerinfoistradingpostavailable) · [`IsTravelersLogAvailable`](#c_playerinfoistravelerslogavailable) · [`IsTutorialsTabAvailable`](#c_playerinfoistutorialstabavailable) · [`ShouldDisplaySurname`](#c_playerinfoshoulddisplaysurname) · [`UnitIsSameServer`](#c_playerinfounitissameserver)

**Types:** [`MythicPlusRatingMapSummary`](#mythicplusratingmapsummary) · [`MythicPlusRatingSummary`](#mythicplusratingsummary)

## Functions

### C_PlayerInfo.CanPlayerEnterChromieTime

```lua
canEnter = C_PlayerInfo.CanPlayerEnterChromieTime()
```

| Returns | Type | Notes |
|---|---|---|
| `canEnter` | `bool` |  |

### C_PlayerInfo.CanPlayerUseAreaLoot

```lua
canUseAreaLoot = C_PlayerInfo.CanPlayerUseAreaLoot()
```

| Returns | Type | Notes |
|---|---|---|
| `canUseAreaLoot` | `bool` |  |

### C_PlayerInfo.CanPlayerUseMountEquipment

```lua
canUseMountEquipment, failureReason = C_PlayerInfo.CanPlayerUseMountEquipment()
```

| Returns | Type | Notes |
|---|---|---|
| `canUseMountEquipment` | `bool` |  |
| `failureReason` | `string` |  |

### C_PlayerInfo.CanUseItem

```lua
isUseable = C_PlayerInfo.CanUseItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUseable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetAlternateFormInfo

```lua
hasAlternateForm, inAlternateForm = C_PlayerInfo.GetAlternateFormInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAlternateForm` | `bool` |  |
| `inAlternateForm` | `bool` |  |

### C_PlayerInfo.GetClass

```lua
className?, classFilename?, classID? = C_PlayerInfo.GetClass(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `className` | `cstring` | nilable |
| `classFilename` | `cstring` | nilable |
| `classID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetContentDifficultyCreatureForPlayer

```lua
difficulty = C_PlayerInfo.GetContentDifficultyCreatureForPlayer(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `difficulty` | [`RelativeContentDifficulty`](types.md#enumrelativecontentdifficulty) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetContentDifficultyQuestForPlayer

```lua
difficulty = C_PlayerInfo.GetContentDifficultyQuestForPlayer(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `difficulty` | [`RelativeContentDifficulty`](types.md#enumrelativecontentdifficulty) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetDisplayID

```lua
displayID = C_PlayerInfo.GetDisplayID()
```

| Returns | Type | Notes |
|---|---|---|
| `displayID` | `number` |  |

### C_PlayerInfo.GetGlidingInfo

```lua
isGliding, canGlide, forwardSpeed = C_PlayerInfo.GetGlidingInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `isGliding` | `bool` |  |
| `canGlide` | `bool` |  |
| `forwardSpeed` | `number` |  |

### C_PlayerInfo.GetInstancesUnlockedAtLevel

```lua
dungeonID = C_PlayerInfo.GetInstancesUnlockedAtLevel(level, isRaid)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `isRaid` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `dungeonID` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetName

```lua
name = C_PlayerInfo.GetName(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetNativeDisplayID

```lua
nativeDisplayID = C_PlayerInfo.GetNativeDisplayID()
```

| Returns | Type | Notes |
|---|---|---|
| `nativeDisplayID` | `number` |  |

### C_PlayerInfo.GetPetStableCreatureDisplayInfoID

```lua
creatureDisplayInfoID = C_PlayerInfo.GetPetStableCreatureDisplayInfoID(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetPlayerCharacterData

```lua
characterData = C_PlayerInfo.GetPlayerCharacterData()
```

| Returns | Type | Notes |
|---|---|---|
| `characterData` | [`PlayerInfoCharacterData`](types-2.md#playerinfocharacterdata) |  |

Flags: `MayReturnNothing`

### C_PlayerInfo.GetPlayerMythicPlusRatingSummary

```lua
ratingSummary = C_PlayerInfo.GetPlayerMythicPlusRatingSummary(playerToken)
```

Returns the players mythic+ rating summary which includes the runs they've completed as well as their current season m+ rating

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `ratingSummary` | [`MythicPlusRatingSummary`](#mythicplusratingsummary) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetRace

```lua
raceID? = C_PlayerInfo.GetRace(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `raceID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetSex

```lua
sex? = C_PlayerInfo.GetSex(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `sex` | [`UnitSex`](types-2.md#enumunitsex) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GUIDIsPlayer

```lua
isPlayer = C_PlayerInfo.GUIDIsPlayer(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.HasAccountInventoryLock

```lua
hasAccountInventoryLock = C_PlayerInfo.HasAccountInventoryLock()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAccountInventoryLock` | `bool` |  |

### C_PlayerInfo.HasVisibleInvSlot

```lua
isVisible = C_PlayerInfo.HasVisibleInvSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.IsAccountBankEnabled

```lua
isAccountBankEnabled = C_PlayerInfo.IsAccountBankEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isAccountBankEnabled` | `bool` |  |

### C_PlayerInfo.IsCharacterBankEnabled

```lua
isCharacterBankEnabled = C_PlayerInfo.IsCharacterBankEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isCharacterBankEnabled` | `bool` |  |

### C_PlayerInfo.IsConnected

```lua
isConnected? = C_PlayerInfo.IsConnected(playerLocation?)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) | optional |

| Returns | Type | Notes |
|---|---|---|
| `isConnected` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.IsDisplayRaceNative

```lua
isDisplayRaceNative = C_PlayerInfo.IsDisplayRaceNative()
```

| Returns | Type | Notes |
|---|---|---|
| `isDisplayRaceNative` | `bool` |  |

### C_PlayerInfo.IsExpansionLandingPageUnlockedForPlayer

```lua
isUnlocked = C_PlayerInfo.IsExpansionLandingPageUnlockedForPlayer(expansionID)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUnlocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.IsMirrorImage

```lua
isMirrorImage = C_PlayerInfo.IsMirrorImage()
```

| Returns | Type | Notes |
|---|---|---|
| `isMirrorImage` | `bool` |  |

### C_PlayerInfo.IsPlayerEligibleForNPE

```lua
isEligible, failureReason = C_PlayerInfo.IsPlayerEligibleForNPE()
```

| Returns | Type | Notes |
|---|---|---|
| `isEligible` | `bool` |  |
| `failureReason` | `string` |  |

### C_PlayerInfo.IsPlayerEligibleForNPEv2

```lua
isEligible, failureReason = C_PlayerInfo.IsPlayerEligibleForNPEv2()
```

| Returns | Type | Notes |
|---|---|---|
| `isEligible` | `bool` |  |
| `failureReason` | `string` |  |

### C_PlayerInfo.IsPlayerInChromieTime

```lua
inChromieTime = C_PlayerInfo.IsPlayerInChromieTime()
```

| Returns | Type | Notes |
|---|---|---|
| `inChromieTime` | `bool` |  |

### C_PlayerInfo.IsPlayerInRPE

```lua
isInRPE = C_PlayerInfo.IsPlayerInRPE()
```

| Returns | Type | Notes |
|---|---|---|
| `isInRPE` | `bool` |  |

### C_PlayerInfo.IsPlayerInTimerunningHeroicWorldTier

```lua
inTimerunningHeroicWorldTier = C_PlayerInfo.IsPlayerInTimerunningHeroicWorldTier()
```

| Returns | Type | Notes |
|---|---|---|
| `inTimerunningHeroicWorldTier` | `bool` |  |

### C_PlayerInfo.IsPlayerNPERestricted

```lua
isRestricted = C_PlayerInfo.IsPlayerNPERestricted()
```

| Returns | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

### C_PlayerInfo.IsReturningCharacter

```lua
isReturning = C_PlayerInfo.IsReturningCharacter()
```

| Returns | Type | Notes |
|---|---|---|
| `isReturning` | `bool` |  |

### C_PlayerInfo.IsSelfFoundActive

```lua
active = C_PlayerInfo.IsSelfFoundActive()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_PlayerInfo.IsTradingPostAvailable

```lua
isAvailable = C_PlayerInfo.IsTradingPostAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_PlayerInfo.IsTravelersLogAvailable

```lua
isAvailable = C_PlayerInfo.IsTravelersLogAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_PlayerInfo.IsTutorialsTabAvailable

```lua
isAvailable = C_PlayerInfo.IsTutorialsTabAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_PlayerInfo.ShouldDisplaySurname

```lua
display = C_PlayerInfo.ShouldDisplaySurname()
```

| Returns | Type | Notes |
|---|---|---|
| `display` | `bool` |  |

### C_PlayerInfo.UnitIsSameServer

```lua
unitIsSameServer = C_PlayerInfo.UnitIsSameServer(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `unitIsSameServer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### MythicPlusRatingMapSummary

Structure · from [PlayerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerInfoDocumentation.lua)

Specific information about a completed mythic plus run.

| Field | Type | Notes |
|---|---|---|
| `challengeModeID` | `number` |  |
| `mapScore` | `number` |  |
| `bestRunLevel` | `number` |  |
| `bestRunDurationMS` | `number` |  |
| `finishedSuccess` | `bool` |  |

### MythicPlusRatingSummary

Structure · from [PlayerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerInfoDocumentation.lua)

The current season rating and well as a list of completed mythic plus runs.

| Field | Type | Notes |
|---|---|---|
| `currentSeasonScore` | `number` |  |
| `runs` | `table`&lt;[`MythicPlusRatingMapSummary`](#mythicplusratingmapsummary)&gt; |  |
