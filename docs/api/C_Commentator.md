# C_Commentator

[API index](README.md)

Namespace · 144 functions on WoW Forever, 144 documented by Blizzard

Blizzard system [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

**Functions:** [`AddPlayerOverrideName`](#c_commentatoraddplayeroverridename) · [`AddTrackedDefensiveAuras`](#c_commentatoraddtrackeddefensiveauras) · [`AddTrackedOffensiveAuras`](#c_commentatoraddtrackedoffensiveauras) · [`AreTeamsSwapped`](#c_commentatorareteamsswapped) · [`AssignPlayersToTeam`](#c_commentatorassignplayerstoteam) · [`AssignPlayersToTeamInCurrentInstance`](#c_commentatorassignplayerstoteamincurrentinstance) · [`AssignPlayerToTeam`](#c_commentatorassignplayertoteam) · [`CanUseCommentatorCheats`](#c_commentatorcanusecommentatorcheats) · [`ClearCameraTarget`](#c_commentatorclearcameratarget) · [`ClearFollowTarget`](#c_commentatorclearfollowtarget) · [`ClearLookAtTarget`](#c_commentatorclearlookattarget) · [`EnterInstance`](#c_commentatorenterinstance) · [`ExitInstance`](#c_commentatorexitinstance) · [`FindSpectatedUnit`](#c_commentatorfindspectatedunit) · [`FindTeamNameInCurrentInstance`](#c_commentatorfindteamnameincurrentinstance) · [`FindTeamNameInDirectory`](#c_commentatorfindteamnameindirectory) · [`FlushCommentatorHistory`](#c_commentatorflushcommentatorhistory) · [`FollowPlayer`](#c_commentatorfollowplayer) · [`FollowUnit`](#c_commentatorfollowunit) · [`ForceFollowTransition`](#c_commentatorforcefollowtransition) · [`GetAdditionalCameraWeight`](#c_commentatorgetadditionalcameraweight) · [`GetAdditionalCameraWeightByToken`](#c_commentatorgetadditionalcameraweightbytoken) · [`GetAllPlayerOverrideNames`](#c_commentatorgetallplayeroverridenames) · [`GetCamera`](#c_commentatorgetcamera) · [`GetCameraCollision`](#c_commentatorgetcameracollision) · [`GetCameraPosition`](#c_commentatorgetcameraposition) · [`GetCombatEventInfo`](#c_commentatorgetcombateventinfo) · [`GetCommentatorHistory`](#c_commentatorgetcommentatorhistory) · [`GetCommentatorMatchDataState`](#c_commentatorgetcommentatormatchdatastate) · [`GetCurrentMapID`](#c_commentatorgetcurrentmapid) · [`GetDampeningPercent`](#c_commentatorgetdampeningpercent) · [`GetDistanceBeforeForcedHorizontalConvergence`](#c_commentatorgetdistancebeforeforcedhorizontalconvergence) · [`GetDurationToForceHorizontalConvergence`](#c_commentatorgetdurationtoforcehorizontalconvergence) · [`GetExcludeDistance`](#c_commentatorgetexcludedistance) · [`GetHardlockWeight`](#c_commentatorgethardlockweight) · [`GetHorizontalAngleThresholdToSmooth`](#c_commentatorgethorizontalanglethresholdtosmooth) · [`GetIndirectSpellID`](#c_commentatorgetindirectspellid) · [`GetInstanceInfo`](#c_commentatorgetinstanceinfo) · [`GetLookAtLerpAmount`](#c_commentatorgetlookatlerpamount) · [`GetMapInfo`](#c_commentatorgetmapinfo) · [`GetMatchDuration`](#c_commentatorgetmatchduration) · [`GetMaxNumPlayersPerTeam`](#c_commentatorgetmaxnumplayersperteam) · [`GetMaxNumTeams`](#c_commentatorgetmaxnumteams) · [`GetMode`](#c_commentatorgetmode) · [`GetMsToHoldForHorizontalMovement`](#c_commentatorgetmstoholdforhorizontalmovement) · [`GetMsToHoldForVerticalMovement`](#c_commentatorgetmstoholdforverticalmovement) · [`GetMsToSmoothHorizontalChange`](#c_commentatorgetmstosmoothhorizontalchange) · [`GetMsToSmoothVerticalChange`](#c_commentatorgetmstosmoothverticalchange) · [`GetNumMaps`](#c_commentatorgetnummaps) · [`GetNumPlayers`](#c_commentatorgetnumplayers) · [`GetOrCreateSeries`](#c_commentatorgetorcreateseries) · [`GetPlayerAuraInfo`](#c_commentatorgetplayeraurainfo) · [`GetPlayerAuraInfoByUnit`](#c_commentatorgetplayeraurainfobyunit) · [`GetPlayerCooldownInfo`](#c_commentatorgetplayercooldowninfo) · [`GetPlayerCooldownInfoByUnit`](#c_commentatorgetplayercooldowninfobyunit) · [`GetPlayerCrowdControlInfo`](#c_commentatorgetplayercrowdcontrolinfo) · [`GetPlayerCrowdControlInfoByUnit`](#c_commentatorgetplayercrowdcontrolinfobyunit) · [`GetPlayerData`](#c_commentatorgetplayerdata) · [`GetPlayerFlagInfo`](#c_commentatorgetplayerflaginfo) · [`GetPlayerFlagInfoByUnit`](#c_commentatorgetplayerflaginfobyunit) · [`GetPlayerItemCooldownInfo`](#c_commentatorgetplayeritemcooldowninfo) · [`GetPlayerItemCooldownInfoByUnit`](#c_commentatorgetplayeritemcooldowninfobyunit) · [`GetPlayerOverrideName`](#c_commentatorgetplayeroverridename) · [`GetPlayerSpellCharges`](#c_commentatorgetplayerspellcharges) · [`GetPlayerSpellChargesByUnit`](#c_commentatorgetplayerspellchargesbyunit) · [`GetPositionLerpAmount`](#c_commentatorgetpositionlerpamount) · [`GetSmoothFollowTransitioning`](#c_commentatorgetsmoothfollowtransitioning) · [`GetSoftlockWeight`](#c_commentatorgetsoftlockweight) · [`GetSpeedFactor`](#c_commentatorgetspeedfactor) · [`GetStartLocation`](#c_commentatorgetstartlocation) · [`GetTeamColor`](#c_commentatorgetteamcolor) · [`GetTeamColorByUnit`](#c_commentatorgetteamcolorbyunit) · [`GetTimeLeftInMatch`](#c_commentatorgettimeleftinmatch) · [`GetTrackedSpellID`](#c_commentatorgettrackedspellid) · [`GetTrackedSpells`](#c_commentatorgettrackedspells) · [`GetTrackedSpellsByUnit`](#c_commentatorgettrackedspellsbyunit) · [`GetUnitData`](#c_commentatorgetunitdata) · [`GetWargameInfo`](#c_commentatorgetwargameinfo) · [`HasTrackedAuras`](#c_commentatorhastrackedauras) · [`IsSmartCameraLocked`](#c_commentatorissmartcameralocked) · [`IsSpectating`](#c_commentatorisspectating) · [`IsTrackedDefensiveAura`](#c_commentatoristrackeddefensiveaura) · [`IsTrackedOffensiveAura`](#c_commentatoristrackedoffensiveaura) · [`IsTrackedSpell`](#c_commentatoristrackedspell) · [`IsTrackedSpellByUnit`](#c_commentatoristrackedspellbyunit) · [`IsUsingSmartCamera`](#c_commentatorisusingsmartcamera) · [`LookAtPlayer`](#c_commentatorlookatplayer) · [`RemoveAllOverrideNames`](#c_commentatorremovealloverridenames) · [`RemovePlayerOverrideName`](#c_commentatorremoveplayeroverridename) · [`RequestPlayerCooldownInfo`](#c_commentatorrequestplayercooldowninfo) · [`ResetFoVTarget`](#c_commentatorresetfovtarget) · [`ResetSeriesScores`](#c_commentatorresetseriesscores) · [`ResetSettings`](#c_commentatorresetsettings) · [`ResetTrackedAuras`](#c_commentatorresettrackedauras) · [`SendAddonMessage`](#c_commentatorsendaddonmessage) · [`SendAddonMessageLogged`](#c_commentatorsendaddonmessagelogged) · [`SetAdditionalCameraWeight`](#c_commentatorsetadditionalcameraweight) · [`SetAdditionalCameraWeightByToken`](#c_commentatorsetadditionalcameraweightbytoken) · [`SetBlocklistedAuras`](#c_commentatorsetblocklistedauras) · [`SetBlocklistedCooldowns`](#c_commentatorsetblocklistedcooldowns) · [`SetBlocklistedItemCooldowns`](#c_commentatorsetblocklisteditemcooldowns) · [`SetCamera`](#c_commentatorsetcamera) · [`SetCameraCollision`](#c_commentatorsetcameracollision) · [`SetCameraPosition`](#c_commentatorsetcameraposition) · [`SetCheatsEnabled`](#c_commentatorsetcheatsenabled) · [`SetCommentatorHistory`](#c_commentatorsetcommentatorhistory) · [`SetDistanceBeforeForcedHorizontalConvergence`](#c_commentatorsetdistancebeforeforcedhorizontalconvergence) · [`SetDurationToForceHorizontalConvergence`](#c_commentatorsetdurationtoforcehorizontalconvergence) · [`SetExcludeDistance`](#c_commentatorsetexcludedistance) · [`SetFollowCameraSpeeds`](#c_commentatorsetfollowcameraspeeds) · [`SetHardlockWeight`](#c_commentatorsethardlockweight) · [`SetHorizontalAngleThresholdToSmooth`](#c_commentatorsethorizontalanglethresholdtosmooth) · [`SetLookAtLerpAmount`](#c_commentatorsetlookatlerpamount) · [`SetMapAndInstanceIndex`](#c_commentatorsetmapandinstanceindex) · [`SetMouseDisabled`](#c_commentatorsetmousedisabled) · [`SetMoveSpeed`](#c_commentatorsetmovespeed) · [`SetMsToHoldForHorizontalMovement`](#c_commentatorsetmstoholdforhorizontalmovement) · [`SetMsToHoldForVerticalMovement`](#c_commentatorsetmstoholdforverticalmovement) · [`SetMsToSmoothHorizontalChange`](#c_commentatorsetmstosmoothhorizontalchange) · [`SetMsToSmoothVerticalChange`](#c_commentatorsetmstosmoothverticalchange) · [`SetPositionLerpAmount`](#c_commentatorsetpositionlerpamount) · [`SetRequestedDebuffCooldowns`](#c_commentatorsetrequesteddebuffcooldowns) · [`SetRequestedDefensiveCooldowns`](#c_commentatorsetrequesteddefensivecooldowns) · [`SetRequestedItemCooldowns`](#c_commentatorsetrequesteditemcooldowns) · [`SetRequestedOffensiveCooldowns`](#c_commentatorsetrequestedoffensivecooldowns) · [`SetSeriesScore`](#c_commentatorsetseriesscore) · [`SetSeriesScores`](#c_commentatorsetseriesscores) · [`SetSmartCameraLocked`](#c_commentatorsetsmartcameralocked) · [`SetSmoothFollowTransitioning`](#c_commentatorsetsmoothfollowtransitioning) · [`SetSoftlockWeight`](#c_commentatorsetsoftlockweight) · [`SetSpeedFactor`](#c_commentatorsetspeedfactor) · [`SetTargetHeightOffset`](#c_commentatorsettargetheightoffset) · [`SetUseSmartCamera`](#c_commentatorsetusesmartcamera) · [`SnapCameraLookAtPoint`](#c_commentatorsnapcameralookatpoint) · [`SpellUsesItemCharges`](#c_commentatorspellusesitemcharges) · [`StartWargame`](#c_commentatorstartwargame) · [`SwapTeamSides`](#c_commentatorswapteamsides) · [`ToggleCheats`](#c_commentatortogglecheats) · [`UpdateMapInfo`](#c_commentatorupdatemapinfo) · [`UpdatePlayerInfo`](#c_commentatorupdateplayerinfo) · [`ZoomIn`](#c_commentatorzoomin) · [`ZoomIn_Position`](#c_commentatorzoomin_position) · [`ZoomOut`](#c_commentatorzoomout) · [`ZoomOut_Position`](#c_commentatorzoomout_position)

**Events:** [`COMMENTATOR_COMBAT_EVENT`](events-1.md#commentator_combat_event) · [`COMMENTATOR_ENTER_WORLD`](events-1.md#commentator_enter_world) · [`COMMENTATOR_HISTORY_FLUSHED`](events-1.md#commentator_history_flushed) · [`COMMENTATOR_IMMEDIATE_FOV_UPDATE`](events-1.md#commentator_immediate_fov_update) · [`COMMENTATOR_MAP_UPDATE`](events-1.md#commentator_map_update) · [`COMMENTATOR_PLAYER_NAME_OVERRIDE_UPDATE`](events-1.md#commentator_player_name_override_update) · [`COMMENTATOR_PLAYER_UPDATE`](events-1.md#commentator_player_update) · [`COMMENTATOR_RESET_SETTINGS`](events-1.md#commentator_reset_settings) · [`COMMENTATOR_TEAMS_SWAPPED`](events-1.md#commentator_teams_swapped) · [`COMMENTATOR_TEAM_NAME_UPDATE`](events-1.md#commentator_team_name_update)

**Types:** [`CommentatorHistory`](#commentatorhistory) · [`CommentatorMatchDataState`](#commentatormatchdatastate) · [`CommentatorOverrideNameEntry`](#commentatoroverridenameentry) · [`CommentatorPlayerData`](#commentatorplayerdata) · [`CommentatorSeries`](#commentatorseries) · [`CommentatorSeriesTeam`](#commentatorseriesteam) · [`CommentatorTeamDirectoryEntry`](#commentatorteamdirectoryentry) · [`CommentatorTrackedItemCooldown`](#commentatortrackeditemcooldown) · [`CommentatorUnitData`](#commentatorunitdata) · [`Enum.TrackedSpellsResult`](#enumtrackedspellsresult) · [`NameOverrideEntry`](#nameoverrideentry) · [`TeamPlayerRequestedCooldownInfo`](#teamplayerrequestedcooldowninfo)

## Functions

### C_Commentator.AddPlayerOverrideName

```lua
C_Commentator.AddPlayerOverrideName(playerName, overrideName)
```

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `overrideName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AddTrackedDefensiveAuras

```lua
C_Commentator.AddTrackedDefensiveAuras(spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AddTrackedOffensiveAuras

```lua
C_Commentator.AddTrackedOffensiveAuras(spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AreTeamsSwapped

```lua
teamsAreSwapped = C_Commentator.AreTeamsSwapped()
```

| Returns | Type | Notes |
|---|---|---|
| `teamsAreSwapped` | `bool` |  |

### C_Commentator.AssignPlayersToTeam

```lua
C_Commentator.AssignPlayersToTeam(playerName, teamName)
```

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `table`&lt;`string`&gt; |  |
| `teamName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AssignPlayersToTeamInCurrentInstance

```lua
C_Commentator.AssignPlayersToTeamInCurrentInstance(teamIndex, teamName)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `teamName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.AssignPlayerToTeam

```lua
C_Commentator.AssignPlayerToTeam(playerName, teamName)
```

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `teamName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.CanUseCommentatorCheats

```lua
canUseCommentatorCheats = C_Commentator.CanUseCommentatorCheats()
```

| Returns | Type | Notes |
|---|---|---|
| `canUseCommentatorCheats` | `bool` |  |

### C_Commentator.ClearCameraTarget

```lua
C_Commentator.ClearCameraTarget()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.ClearFollowTarget

```lua
C_Commentator.ClearFollowTarget()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.ClearLookAtTarget

```lua
C_Commentator.ClearLookAtTarget(lookAtIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `lookAtIndex` | `luaIndex` | optional |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.EnterInstance

```lua
C_Commentator.EnterInstance()
```

Flags: `RequiresCommentator`

### C_Commentator.ExitInstance

```lua
C_Commentator.ExitInstance()
```

Flags: `RequiresCommentator`

### C_Commentator.FindSpectatedUnit

```lua
playerIndex, teamIndex, isPet = C_Commentator.FindSpectatedUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `playerIndex` | `luaIndex` |  |
| `teamIndex` | `luaIndex` |  |
| `isPet` | `bool` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.FindTeamNameInCurrentInstance

```lua
teamName? = C_Commentator.FindTeamNameInCurrentInstance(teamIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `teamName` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.FindTeamNameInDirectory

```lua
teamName? = C_Commentator.FindTeamNameInDirectory(playerNames)
```

| Argument | Type | Notes |
|---|---|---|
| `playerNames` | `table`&lt;`string`&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `teamName` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.FlushCommentatorHistory

```lua
C_Commentator.FlushCommentatorHistory()
```

### C_Commentator.FollowPlayer

```lua
C_Commentator.FollowPlayer(factionIndex, playerIndex, forceInstantTransition?)
```

| Argument | Type | Notes |
|---|---|---|
| `factionIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `forceInstantTransition` | `bool` | optional |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.FollowUnit

```lua
C_Commentator.FollowUnit(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `string` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.ForceFollowTransition

```lua
C_Commentator.ForceFollowTransition()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.GetAdditionalCameraWeight

```lua
teamIndex, playerIndex = C_Commentator.GetAdditionalCameraWeight()
```

| Returns | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetAdditionalCameraWeightByToken

```lua
weight = C_Commentator.GetAdditionalCameraWeightByToken(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetAllPlayerOverrideNames

```lua
nameEntries = C_Commentator.GetAllPlayerOverrideNames()
```

| Returns | Type | Notes |
|---|---|---|
| `nameEntries` | `table`&lt;[`NameOverrideEntry`](#nameoverrideentry)&gt; |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetCamera

```lua
xPos, yPos, zPos, yaw, pitch, roll, fov = C_Commentator.GetCamera()
```

| Returns | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `zPos` | `number` |  |
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |
| `fov` | `number` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator`

### C_Commentator.GetCameraCollision

```lua
isColliding = C_Commentator.GetCameraCollision()
```

| Returns | Type | Notes |
|---|---|---|
| `isColliding` | `bool` |  |

### C_Commentator.GetCameraPosition

```lua
xPos, yPos, zPos = C_Commentator.GetCameraPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `zPos` | `number` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator`

### C_Commentator.GetCombatEventInfo

```lua
C_Commentator.GetCombatEventInfo()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.GetCommentatorHistory

```lua
history = C_Commentator.GetCommentatorHistory()
```

| Returns | Type | Notes |
|---|---|---|
| `history` | [`CommentatorHistory`](#commentatorhistory) |  |

### C_Commentator.GetCommentatorMatchDataState

```lua
state = C_Commentator.GetCommentatorMatchDataState()
```

| Returns | Type | Notes |
|---|---|---|
| `state` | [`CommentatorMatchDataState`](#commentatormatchdatastate) |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetCurrentMapID

```lua
mapID? = C_Commentator.GetCurrentMapID()
```

| Returns | Type | Notes |
|---|---|---|
| `mapID` | `number` | nilable |

Flags: `RequiresCommentator`

### C_Commentator.GetDampeningPercent

```lua
percentage = C_Commentator.GetDampeningPercent()
```

| Returns | Type | Notes |
|---|---|---|
| `percentage` | `number` |  |

### C_Commentator.GetDistanceBeforeForcedHorizontalConvergence

```lua
distance = C_Commentator.GetDistanceBeforeForcedHorizontalConvergence()
```

| Returns | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

### C_Commentator.GetDurationToForceHorizontalConvergence

```lua
ms = C_Commentator.GetDurationToForceHorizontalConvergence()
```

| Returns | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetExcludeDistance

```lua
excludeDistance = C_Commentator.GetExcludeDistance()
```

| Returns | Type | Notes |
|---|---|---|
| `excludeDistance` | `number` |  |

### C_Commentator.GetHardlockWeight

```lua
weight = C_Commentator.GetHardlockWeight()
```

| Returns | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

### C_Commentator.GetHorizontalAngleThresholdToSmooth

```lua
angle = C_Commentator.GetHorizontalAngleThresholdToSmooth()
```

| Returns | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

### C_Commentator.GetIndirectSpellID

```lua
indirectSpellID = C_Commentator.GetIndirectSpellID(trackedSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackedSpellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `indirectSpellID` | `number` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetInstanceInfo

```lua
mapID, mapName?, status, instanceIDLow, instanceIDHigh = C_Commentator.GetInstanceInfo(mapIndex, instanceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mapIndex` | `luaIndex` |  |
| `instanceIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `mapName` | `string` | nilable |
| `status` | `number` |  |
| `instanceIDLow` | `number` |  |
| `instanceIDHigh` | `number` |  |

Flags: `MayReturnNothing` `RequiresCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetLookAtLerpAmount

```lua
amount = C_Commentator.GetLookAtLerpAmount()
```

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

### C_Commentator.GetMapInfo

```lua
teamSize, minLevel, maxLevel, numInstances = C_Commentator.GetMapInfo(mapIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mapIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `teamSize` | `number` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `numInstances` | `number` |  |

Flags: `MayReturnNothing` `RequiresCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetMatchDuration

```lua
seconds = C_Commentator.GetMatchDuration()
```

| Returns | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_Commentator.GetMaxNumPlayersPerTeam

```lua
maxNumPlayersPerTeam = C_Commentator.GetMaxNumPlayersPerTeam()
```

| Returns | Type | Notes |
|---|---|---|
| `maxNumPlayersPerTeam` | `number` |  |

### C_Commentator.GetMaxNumTeams

```lua
maxNumTeams = C_Commentator.GetMaxNumTeams()
```

| Returns | Type | Notes |
|---|---|---|
| `maxNumTeams` | `number` |  |

### C_Commentator.GetMode

```lua
commentatorMode = C_Commentator.GetMode()
```

| Returns | Type | Notes |
|---|---|---|
| `commentatorMode` | `number` |  |

### C_Commentator.GetMsToHoldForHorizontalMovement

```lua
ms = C_Commentator.GetMsToHoldForHorizontalMovement()
```

| Returns | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetMsToHoldForVerticalMovement

```lua
ms = C_Commentator.GetMsToHoldForVerticalMovement()
```

| Returns | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetMsToSmoothHorizontalChange

```lua
ms = C_Commentator.GetMsToSmoothHorizontalChange()
```

| Returns | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetMsToSmoothVerticalChange

```lua
ms = C_Commentator.GetMsToSmoothVerticalChange()
```

| Returns | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

### C_Commentator.GetNumMaps

```lua
numMaps = C_Commentator.GetNumMaps()
```

| Returns | Type | Notes |
|---|---|---|
| `numMaps` | `number` |  |

### C_Commentator.GetNumPlayers

```lua
numPlayers = C_Commentator.GetNumPlayers(factionIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `numPlayers` | `number` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetOrCreateSeries

```lua
data = C_Commentator.GetOrCreateSeries(teamName1, teamName2)
```

| Argument | Type | Notes |
|---|---|---|
| `teamName1` | `string` |  |
| `teamName2` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`CommentatorSeries`](#commentatorseries) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerAuraInfo

```lua
startTime, duration, enable = C_Commentator.GetPlayerAuraInfo(teamIndex, playerIndex, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerAuraInfoByUnit

```lua
startTime, duration, enable = C_Commentator.GetPlayerAuraInfoByUnit(token, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `UnitToken` |  |
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerCooldownInfo

```lua
startTime, duration, enable = C_Commentator.GetPlayerCooldownInfo(teamIndex, playerIndex, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerCooldownInfoByUnit

```lua
startTime, duration, enable = C_Commentator.GetPlayerCooldownInfoByUnit(unitToken, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerCrowdControlInfo

```lua
spellID, expiration, duration = C_Commentator.GetPlayerCrowdControlInfo(teamIndex, playerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `expiration` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerCrowdControlInfoByUnit

```lua
spellID, expiration, duration = C_Commentator.GetPlayerCrowdControlInfoByUnit(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `expiration` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerData

```lua
info? = C_Commentator.GetPlayerData(teamIndex, playerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CommentatorPlayerData`](#commentatorplayerdata) | nilable |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerFlagInfo

```lua
hasFlag = C_Commentator.GetPlayerFlagInfo(teamIndex, playerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasFlag` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerFlagInfoByUnit

```lua
hasFlag = C_Commentator.GetPlayerFlagInfoByUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasFlag` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerItemCooldownInfo

```lua
startTime, duration, enable = C_Commentator.GetPlayerItemCooldownInfo(teamIndex, playerIndex, itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerItemCooldownInfoByUnit

```lua
startTime, duration, enable = C_Commentator.GetPlayerItemCooldownInfoByUnit(unitToken, itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `bool` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerOverrideName

```lua
overrideName = C_Commentator.GetPlayerOverrideName(originalName)
```

| Argument | Type | Notes |
|---|---|---|
| `originalName` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `overrideName` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerSpellCharges

```lua
charges, maxCharges, startTime, duration = C_Commentator.GetPlayerSpellCharges(teamIndex, playerIndex, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `charges` | `number` |  |
| `maxCharges` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPlayerSpellChargesByUnit

```lua
charges, maxCharges, startTime, duration = C_Commentator.GetPlayerSpellChargesByUnit(unitToken, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `charges` | `number` |  |
| `maxCharges` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing` `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetPositionLerpAmount

```lua
amount = C_Commentator.GetPositionLerpAmount()
```

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

### C_Commentator.GetSmoothFollowTransitioning

```lua
enabled = C_Commentator.GetSmoothFollowTransitioning()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `RequiresActiveCommentator`

### C_Commentator.GetSoftlockWeight

```lua
weight = C_Commentator.GetSoftlockWeight()
```

| Returns | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

### C_Commentator.GetSpeedFactor

```lua
factor = C_Commentator.GetSpeedFactor()
```

| Returns | Type | Notes |
|---|---|---|
| `factor` | `number` |  |

### C_Commentator.GetStartLocation

```lua
pos = C_Commentator.GetStartLocation(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `pos` | `vector3` (`Vector3DMixin`) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTeamColor

```lua
color = C_Commentator.GetTeamColor(teamIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGB` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTeamColorByUnit

```lua
color = C_Commentator.GetTeamColorByUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGB` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTimeLeftInMatch

```lua
timeLeft? = C_Commentator.GetTimeLeftInMatch()
```

| Returns | Type | Notes |
|---|---|---|
| `timeLeft` | `number` | nilable |

### C_Commentator.GetTrackedSpellID

```lua
trackedSpellID = C_Commentator.GetTrackedSpellID(indirectSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `indirectSpellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `trackedSpellID` | `number` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTrackedSpells

```lua
spells?, result = C_Commentator.GetTrackedSpells(teamIndex, playerIndex, category)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `category` | [`TrackedSpellCategory`](types-2.md#enumtrackedspellcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `spells` | `table`&lt;`number`&gt; | nilable |
| `result` | [`TrackedSpellsResult`](#enumtrackedspellsresult) |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetTrackedSpellsByUnit

```lua
spells?, result = C_Commentator.GetTrackedSpellsByUnit(unitToken, category)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `category` | [`TrackedSpellCategory`](types-2.md#enumtrackedspellcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `spells` | `table`&lt;`number`&gt; | nilable |
| `result` | [`TrackedSpellsResult`](#enumtrackedspellsresult) |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetUnitData

```lua
data = C_Commentator.GetUnitData(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`CommentatorUnitData`](#commentatorunitdata) |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.GetWargameInfo

```lua
name, minPlayers, maxPlayers, isArena = C_Commentator.GetWargameInfo(listID)
```

| Argument | Type | Notes |
|---|---|---|
| `listID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `minPlayers` | `number` |  |
| `maxPlayers` | `number` |  |
| `isArena` | `bool` |  |

Flags: `MayReturnNothing` `RequiresCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.HasTrackedAuras

```lua
hasOffensiveAura, hasDefensiveAura = C_Commentator.HasTrackedAuras(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasOffensiveAura` | `bool` |  |
| `hasDefensiveAura` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsSmartCameraLocked

```lua
isSmartCameraLocked = C_Commentator.IsSmartCameraLocked()
```

| Returns | Type | Notes |
|---|---|---|
| `isSmartCameraLocked` | `bool` |  |

### C_Commentator.IsSpectating

```lua
isSpectating = C_Commentator.IsSpectating()
```

| Returns | Type | Notes |
|---|---|---|
| `isSpectating` | `bool` |  |

### C_Commentator.IsTrackedDefensiveAura

```lua
isDefensiveTrigger = C_Commentator.IsTrackedDefensiveAura(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isDefensiveTrigger` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsTrackedOffensiveAura

```lua
isOffensiveTrigger = C_Commentator.IsTrackedOffensiveAura(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isOffensiveTrigger` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsTrackedSpell

```lua
isTracked = C_Commentator.IsTrackedSpell(teamIndex, playerIndex, spellID, category)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `spellID` | `number` |  |
| `category` | [`TrackedSpellCategory`](types-2.md#enumtrackedspellcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `isTracked` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsTrackedSpellByUnit

```lua
isTracked = C_Commentator.IsTrackedSpellByUnit(unitToken, spellID, category)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `spellID` | `number` |  |
| `category` | [`TrackedSpellCategory`](types-2.md#enumtrackedspellcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `isTracked` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.IsUsingSmartCamera

```lua
isUsingSmartCamera = C_Commentator.IsUsingSmartCamera()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingSmartCamera` | `bool` |  |

### C_Commentator.LookAtPlayer

```lua
C_Commentator.LookAtPlayer(factionIndex, playerIndex, lookAtIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `factionIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `lookAtIndex` | `luaIndex` | optional |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.RemoveAllOverrideNames

```lua
C_Commentator.RemoveAllOverrideNames()
```

### C_Commentator.RemovePlayerOverrideName

```lua
C_Commentator.RemovePlayerOverrideName(originalPlayerName)
```

| Argument | Type | Notes |
|---|---|---|
| `originalPlayerName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.RequestPlayerCooldownInfo

```lua
C_Commentator.RequestPlayerCooldownInfo(teamIndex, playerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.ResetFoVTarget

```lua
C_Commentator.ResetFoVTarget()
```

### C_Commentator.ResetSeriesScores

```lua
C_Commentator.ResetSeriesScores(teamName1, teamName2)
```

| Argument | Type | Notes |
|---|---|---|
| `teamName1` | `string` |  |
| `teamName2` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.ResetSettings

```lua
C_Commentator.ResetSettings()
```

### C_Commentator.ResetTrackedAuras

```lua
C_Commentator.ResetTrackedAuras()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.SendAddonMessage

```lua
result = C_Commentator.SendAddonMessage(prefix, message, chatType?, target?)
```

Works the same as C_ChatInfo.SendAddonMessage but accepts secrets and is only allowed when outgoing addon comms are allowed (i.e. on tournament realms)

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring` | optional; ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring` | optional; Only applies for targeted channels |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult`](types-2.md#enumsendaddonmessageresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SendAddonMessageLogged

```lua
result? = C_Commentator.SendAddonMessageLogged(prefix, message, chatType?, target?)
```

Works the same as C_ChatInfo.SendAddonMessageLogged but accepts secrets and is only allowed when outgoing addon comms are allowed (i.e. on tournament realms)

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring` | optional; ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring` | optional; Only applies for targeted channels |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult`](types-2.md#enumsendaddonmessageresult) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetAdditionalCameraWeight

```lua
C_Commentator.SetAdditionalCameraWeight(teamIndex, playerIndex, weight)
```

| Argument | Type | Notes |
|---|---|---|
| `teamIndex` | `luaIndex` |  |
| `playerIndex` | `luaIndex` |  |
| `weight` | `number` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetAdditionalCameraWeightByToken

```lua
C_Commentator.SetAdditionalCameraWeightByToken(unitToken, weight)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `weight` | `number` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetBlocklistedAuras

```lua
C_Commentator.SetBlocklistedAuras(spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetBlocklistedCooldowns

```lua
C_Commentator.SetBlocklistedCooldowns(specID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetBlocklistedItemCooldowns

```lua
C_Commentator.SetBlocklistedItemCooldowns(itemIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `itemIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCamera

```lua
C_Commentator.SetCamera(xPos, yPos, zPos, yaw, pitch, roll, fov)
```

| Argument | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `zPos` | `number` |  |
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |
| `fov` | `number` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCameraCollision

```lua
C_Commentator.SetCameraCollision(collide)
```

| Argument | Type | Notes |
|---|---|---|
| `collide` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCameraPosition

```lua
C_Commentator.SetCameraPosition(xPos, yPos, zPos, snapToLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `zPos` | `number` |  |
| `snapToLocation` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCheatsEnabled

```lua
C_Commentator.SetCheatsEnabled(enableCheats)
```

| Argument | Type | Notes |
|---|---|---|
| `enableCheats` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetCommentatorHistory

```lua
C_Commentator.SetCommentatorHistory(history)
```

| Argument | Type | Notes |
|---|---|---|
| `history` | [`CommentatorHistory`](#commentatorhistory) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetDistanceBeforeForcedHorizontalConvergence

```lua
C_Commentator.SetDistanceBeforeForcedHorizontalConvergence(distance)
```

| Argument | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetDurationToForceHorizontalConvergence

```lua
C_Commentator.SetDurationToForceHorizontalConvergence(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetExcludeDistance

```lua
C_Commentator.SetExcludeDistance(excludeDistance)
```

| Argument | Type | Notes |
|---|---|---|
| `excludeDistance` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetFollowCameraSpeeds

```lua
C_Commentator.SetFollowCameraSpeeds(elasticSpeed, minSpeed)
```

| Argument | Type | Notes |
|---|---|---|
| `elasticSpeed` | `number` |  |
| `minSpeed` | `number` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetHardlockWeight

```lua
C_Commentator.SetHardlockWeight(weight)
```

| Argument | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetHorizontalAngleThresholdToSmooth

```lua
C_Commentator.SetHorizontalAngleThresholdToSmooth(angle)
```

| Argument | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetLookAtLerpAmount

```lua
C_Commentator.SetLookAtLerpAmount(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMapAndInstanceIndex

```lua
C_Commentator.SetMapAndInstanceIndex(mapIndex, instanceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mapIndex` | `luaIndex` |  |
| `instanceIndex` | `luaIndex` |  |

Flags: `RequiresCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMouseDisabled

```lua
C_Commentator.SetMouseDisabled(disabled)
```

| Argument | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMoveSpeed

```lua
C_Commentator.SetMoveSpeed(newSpeed)
```

| Argument | Type | Notes |
|---|---|---|
| `newSpeed` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMsToHoldForHorizontalMovement

```lua
C_Commentator.SetMsToHoldForHorizontalMovement(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMsToHoldForVerticalMovement

```lua
C_Commentator.SetMsToHoldForVerticalMovement(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMsToSmoothHorizontalChange

```lua
C_Commentator.SetMsToSmoothHorizontalChange(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetMsToSmoothVerticalChange

```lua
C_Commentator.SetMsToSmoothVerticalChange(ms)
```

| Argument | Type | Notes |
|---|---|---|
| `ms` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetPositionLerpAmount

```lua
C_Commentator.SetPositionLerpAmount(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetRequestedDebuffCooldowns

```lua
C_Commentator.SetRequestedDebuffCooldowns(specID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetRequestedDefensiveCooldowns

```lua
C_Commentator.SetRequestedDefensiveCooldowns(specID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetRequestedItemCooldowns

```lua
C_Commentator.SetRequestedItemCooldowns(itemIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `itemIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetRequestedOffensiveCooldowns

```lua
C_Commentator.SetRequestedOffensiveCooldowns(specID, spellIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSeriesScore

```lua
C_Commentator.SetSeriesScore(teamName1, teamName2, scoringTeamName, score)
```

| Argument | Type | Notes |
|---|---|---|
| `teamName1` | `string` |  |
| `teamName2` | `string` |  |
| `scoringTeamName` | `string` |  |
| `score` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSeriesScores

```lua
C_Commentator.SetSeriesScores(teamName1, teamName2, score1, score2)
```

| Argument | Type | Notes |
|---|---|---|
| `teamName1` | `string` |  |
| `teamName2` | `string` |  |
| `score1` | `number` |  |
| `score2` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSmartCameraLocked

```lua
C_Commentator.SetSmartCameraLocked(locked)
```

| Argument | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSmoothFollowTransitioning

```lua
C_Commentator.SetSmoothFollowTransitioning(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSoftlockWeight

```lua
C_Commentator.SetSoftlockWeight(weight)
```

| Argument | Type | Notes |
|---|---|---|
| `weight` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetSpeedFactor

```lua
C_Commentator.SetSpeedFactor(factor)
```

| Argument | Type | Notes |
|---|---|---|
| `factor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetTargetHeightOffset

```lua
C_Commentator.SetTargetHeightOffset(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `number` |  |

Flags: `RequiresActiveCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SetUseSmartCamera

```lua
C_Commentator.SetUseSmartCamera(useSmartCamera)
```

| Argument | Type | Notes |
|---|---|---|
| `useSmartCamera` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SnapCameraLookAtPoint

```lua
C_Commentator.SnapCameraLookAtPoint()
```

Flags: `RequiresActiveCommentator`

### C_Commentator.SpellUsesItemCharges

```lua
spellUsesItemCharges = C_Commentator.SpellUsesItemCharges(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellUsesItemCharges` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.StartWargame

```lua
C_Commentator.StartWargame(listID, teamSize, tournamentRules, teamOneCaptain, teamTwoCaptain)
```

| Argument | Type | Notes |
|---|---|---|
| `listID` | `number` |  |
| `teamSize` | `number` |  |
| `tournamentRules` | `bool` |  |
| `teamOneCaptain` | `string` |  |
| `teamTwoCaptain` | `string` |  |

Flags: `RequiresCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.SwapTeamSides

```lua
C_Commentator.SwapTeamSides()
```

### C_Commentator.ToggleCheats

```lua
C_Commentator.ToggleCheats()
```

### C_Commentator.UpdateMapInfo

```lua
C_Commentator.UpdateMapInfo(targetPlayer?)
```

| Argument | Type | Notes |
|---|---|---|
| `targetPlayer` | `string` | optional |

Flags: `RequiresCommentator` `SecretArguments=AllowedWhenUntainted`

### C_Commentator.UpdatePlayerInfo

```lua
C_Commentator.UpdatePlayerInfo()
```

Flags: `RequiresCommentator`

### C_Commentator.ZoomIn

```lua
C_Commentator.ZoomIn()
```

### C_Commentator.ZoomIn_Position

```lua
C_Commentator.ZoomIn_Position(zoomAmount?)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomAmount` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Commentator.ZoomOut

```lua
C_Commentator.ZoomOut()
```

### C_Commentator.ZoomOut_Position

```lua
C_Commentator.ZoomOut_Position(zoomAmount?)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomAmount` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### CommentatorHistory

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `series` | `table`&lt;[`CommentatorSeries`](#commentatorseries)&gt; |  |
| `teamDirectory` | `table`&lt;[`CommentatorTeamDirectoryEntry`](#commentatorteamdirectoryentry)&gt; |  |
| `overrideNameDirectory` | `table`&lt;[`CommentatorOverrideNameEntry`](#commentatoroverridenameentry)&gt; |  |

### CommentatorMatchDataState

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `receivedPlayerInfo` | `bool` |  |
| `setInstancePlayers` | `bool` |  |
| `requestedCooldownInfo` | `bool` |  |
| `requestedPlayerCooldowns` | `table`&lt;[`TeamPlayerRequestedCooldownInfo`](#teamplayerrequestedcooldowninfo)&gt; |  |

### CommentatorOverrideNameEntry

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `originalName` | `string` |  |
| `newName` | `string` |  |

### CommentatorPlayerData

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `name` | `string` |  |
| `faction` | `number` |  |
| `specialization` | `number` |  |
| `damageDone` | `number` |  |
| `damageTaken` | `number` |  |
| `healingDone` | `number` |  |
| `healingTaken` | `number` |  |
| `kills` | `number` |  |
| `deaths` | `number` |  |
| `soloShuffleRoundWins` | `number` |  |
| `soloShuffleRoundLosses` | `number` |  |

### CommentatorSeries

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `teams` | `table`&lt;[`CommentatorSeriesTeam`](#commentatorseriesteam)&gt; |  |

### CommentatorSeriesTeam

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `score` | `number` |  |

### CommentatorTeamDirectoryEntry

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `teamName` | `string` |  |

### CommentatorTrackedItemCooldown

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `category` | [`TrackedSpellCategory`](types-2.md#enumtrackedspellcategory) |  |

### CommentatorUnitData

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `healthMax` | `number` |  |
| `health` | `number` |  |
| `absorbTotal` | `number` |  |
| `isDeadOrGhost` | `bool` |  |
| `isFeignDeath` | `bool` |  |
| `powerTypeToken` | `string` |  |
| `power` | `number` |  |
| `powerMax` | `number` |  |

### Enum.TrackedSpellsResult

Enumeration · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `PlayerNotFound` | `1` |  |
| `NoCooldownInfo` | `2` |  |
| `MismatchedCooldownInfo` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### NameOverrideEntry

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `originalName` | `string` |  |
| `overrideName` | `string` |  |

### TeamPlayerRequestedCooldownInfo

Structure · from [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `teamIndex` | `number` |  |
| `playerIndex` | `number` |  |
| `cooldownsRequested` | `number` |  |
