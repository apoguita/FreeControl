# C_PvP

[API index](README.md)

Namespace · 113 functions on WoW Forever, 113 documented by Blizzard

Blizzard system [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

**Functions:** [`ArePvpTalentsUnlocked`](#c_pvparepvptalentsunlocked) · [`AreTrainingGroundsEnabled`](#c_pvparetraininggroundsenabled) · [`CanDisplayDeaths`](#c_pvpcandisplaydeaths) · [`CanDisplayHonorableKills`](#c_pvpcandisplayhonorablekills) · [`CanPlayerUseRatedPVPUI`](#c_pvpcanplayeruseratedpvpui) · [`CanPlayerUseTrainingGroundsUI`](#c_pvpcanplayerusetraininggroundsui) · [`CanSurrenderArena`](#c_pvpcansurrenderarena) · [`CanToggleWarMode`](#c_pvpcantogglewarmode) · [`CanToggleWarModeInArea`](#c_pvpcantogglewarmodeinarea) · [`DoesMatchOutcomeAffectRating`](#c_pvpdoesmatchoutcomeaffectrating) · [`GetActiveBrawlInfo`](#c_pvpgetactivebrawlinfo) · [`GetActiveMatchBracket`](#c_pvpgetactivematchbracket) · [`GetActiveMatchDuration`](#c_pvpgetactivematchduration) · [`GetActiveMatchState`](#c_pvpgetactivematchstate) · [`GetActiveMatchWinner`](#c_pvpgetactivematchwinner) · [`GetArenaCrowdControlDuration`](#c_pvpgetarenacrowdcontrolduration) · [`GetArenaCrowdControlInfo`](#c_pvpgetarenacrowdcontrolinfo) · [`GetArenaRewards`](#c_pvpgetarenarewards) · [`GetArenaSkirmishRewards`](#c_pvpgetarenaskirmishrewards) · [`GetAssignedSpecForBattlefieldQueue`](#c_pvpgetassignedspecforbattlefieldqueue) · [`GetAvailableBrawlInfo`](#c_pvpgetavailablebrawlinfo) · [`GetBattlefieldFlagPosition`](#c_pvpgetbattlefieldflagposition) · [`GetBattlefieldVehicleInfo`](#c_pvpgetbattlefieldvehicleinfo) · [`GetBattlefieldVehicles`](#c_pvpgetbattlefieldvehicles) · [`GetBattlegroundInfo`](#c_pvpgetbattlegroundinfo) · [`GetBrawlRewards`](#c_pvpgetbrawlrewards) · [`GetBrawlSoloRBGMinItemLevel`](#c_pvpgetbrawlsolorbgminitemlevel) · [`GetCustomVictoryStatID`](#c_pvpgetcustomvictorystatid) · [`GetGlobalPvpScalingInfoForSpecID`](#c_pvpgetglobalpvpscalinginfoforspecid) · [`GetHonorRewardInfo`](#c_pvpgethonorrewardinfo) · [`GetLevelUpBattlegrounds`](#c_pvpgetlevelupbattlegrounds) · [`GetMatchPVPStatColumn`](#c_pvpgetmatchpvpstatcolumn) · [`GetMatchPVPStatColumns`](#c_pvpgetmatchpvpstatcolumns) · [`GetNextHonorLevelForReward`](#c_pvpgetnexthonorlevelforreward) · [`GetOutdoorPvPWaitTime`](#c_pvpgetoutdoorpvpwaittime) · [`GetPersonalRatedBGBlitzSpecStats`](#c_pvpgetpersonalratedbgblitzspecstats) · [`GetPersonalRatedSoloShuffleSpecStats`](#c_pvpgetpersonalratedsoloshufflespecstats) · [`GetPostMatchCurrencyRewards`](#c_pvpgetpostmatchcurrencyrewards) · [`GetPostMatchItemRewards`](#c_pvpgetpostmatchitemrewards) · [`GetPVPActiveMatchPersonalRatedInfo`](#c_pvpgetpvpactivematchpersonalratedinfo) · [`GetPVPActiveRatedMatchDeserterPenalty`](#c_pvpgetpvpactiveratedmatchdeserterpenalty) · [`GetPVPSeasonRewardAchievementID`](#c_pvpgetpvpseasonrewardachievementid) · [`GetPvpTalentsUnlockedLevel`](#c_pvpgetpvptalentsunlockedlevel) · [`GetPvpTierID`](#c_pvpgetpvptierid) · [`GetPvpTierInfo`](#c_pvpgetpvptierinfo) · [`GetRandomBGInfo`](#c_pvpgetrandombginfo) · [`GetRandomBGRewards`](#c_pvpgetrandombgrewards) · [`GetRandomEpicBGInfo`](#c_pvpgetrandomepicbginfo) · [`GetRandomEpicBGRewards`](#c_pvpgetrandomepicbgrewards) · [`GetRandomTrainingGroundArenaRewards`](#c_pvpgetrandomtraininggroundarenarewards) · [`GetRandomTrainingGroundBGRewards`](#c_pvpgetrandomtraininggroundbgrewards) · [`GetRatedBGRewards`](#c_pvpgetratedbgrewards) · [`GetRatedSoloRBGMinItemLevel`](#c_pvpgetratedsolorbgminitemlevel) · [`GetRatedSoloRBGRewards`](#c_pvpgetratedsolorbgrewards) · [`GetRatedSoloShuffleMinItemLevel`](#c_pvpgetratedsoloshuffleminitemlevel) · [`GetRatedSoloShuffleRewards`](#c_pvpgetratedsoloshufflerewards) · [`GetRewardItemLevelsByTierEnum`](#c_pvpgetrewarditemlevelsbytierenum) · [`GetScoreInfo`](#c_pvpgetscoreinfo) · [`GetScoreInfoByPlayerGuid`](#c_pvpgetscoreinfobyplayerguid) · [`GetSeasonBestInfo`](#c_pvpgetseasonbestinfo) · [`GetSkirmishInfo`](#c_pvpgetskirmishinfo) · [`GetSpecialEventBrawlInfo`](#c_pvpgetspecialeventbrawlinfo) · [`GetTeamInfo`](#c_pvpgetteaminfo) · [`GetTrainingGrounds`](#c_pvpgettraininggrounds) · [`GetUIDisplaySeason`](#c_pvpgetuidisplayseason) · [`GetWarModeRewardBonus`](#c_pvpgetwarmoderewardbonus) · [`GetWarModeRewardBonusDefault`](#c_pvpgetwarmoderewardbonusdefault) · [`GetWeeklyChestInfo`](#c_pvpgetweeklychestinfo) · [`GetZonePVPInfo`](#c_pvpgetzonepvpinfo) · [`HasArenaSkirmishWinToday`](#c_pvphasarenaskirmishwintoday) · [`HasMatchStarted`](#c_pvphasmatchstarted) · [`HasRandomTrainingGroundArenaWinToday`](#c_pvphasrandomtraininggroundarenawintoday) · [`HasRandomTrainingGroundBGWinToday`](#c_pvphasrandomtraininggroundbgwintoday) · [`IsActiveBattlefield`](#c_pvpisactivebattlefield) · [`IsActiveMatchRegistered`](#c_pvpisactivematchregistered) · [`IsArena`](#c_pvpisarena) · [`IsBattleground`](#c_pvpisbattleground) · [`IsBattlegroundEnlistmentBonusActive`](#c_pvpisbattlegroundenlistmentbonusactive) · [`IsBrawlSoloRBG`](#c_pvpisbrawlsolorbg) · [`IsBrawlSoloShuffle`](#c_pvpisbrawlsoloshuffle) · [`IsInBrawl`](#c_pvpisinbrawl) · [`IsInRatedMatchWithDeserterPenalty`](#c_pvpisinratedmatchwithdeserterpenalty) · [`IsMatchActive`](#c_pvpismatchactive) · [`IsMatchComplete`](#c_pvpismatchcomplete) · [`IsMatchConsideredArena`](#c_pvpismatchconsideredarena) · [`IsMatchFactional`](#c_pvpismatchfactional) · [`IsPVPMap`](#c_pvpispvpmap) · [`IsRatedArena`](#c_pvpisratedarena) · [`IsRatedBattleground`](#c_pvpisratedbattleground) · [`IsRatedMap`](#c_pvpisratedmap) · [`IsRatedSoloRBG`](#c_pvpisratedsolorbg) · [`IsRatedSoloShuffle`](#c_pvpisratedsoloshuffle) · [`IsSoloRBG`](#c_pvpissolorbg) · [`IsSoloShuffle`](#c_pvpissoloshuffle) · [`IsSubZonePVPPOI`](#c_pvpissubzonepvppoi) · [`IsTrainingGroundsArena`](#c_pvpistraininggroundsarena) · [`IsTrainingGroundsBG`](#c_pvpistraininggroundsbg) · [`IsWarModeActive`](#c_pvpiswarmodeactive) · [`IsWarModeDesired`](#c_pvpiswarmodedesired) · [`IsWarModeFeatureEnabled`](#c_pvpiswarmodefeatureenabled) · [`JoinBattlefield`](#c_pvpjoinbattlefield) · [`JoinBrawl`](#c_pvpjoinbrawl) · [`JoinRandomTrainingGroundArena`](#c_pvpjoinrandomtraininggroundarena) · [`JoinRandomTrainingGroundBG`](#c_pvpjoinrandomtraininggroundbg) · [`JoinRatedBGBlitz`](#c_pvpjoinratedbgblitz) · [`JoinTrainingGround`](#c_pvpjointrainingground) · [`RequestCrowdControlSpell`](#c_pvprequestcrowdcontrolspell) · [`SetPVP`](#c_pvpsetpvp) · [`SetWarModeDesired`](#c_pvpsetwarmodedesired) · [`StartSoloRBGWarGameByName`](#c_pvpstartsolorbgwargamebyname) · [`StartSpectatorSoloRBGWarGame`](#c_pvpstartspectatorsolorbgwargame) · [`TogglePVP`](#c_pvptogglepvp) · [`ToggleWarMode`](#c_pvptogglewarmode)

**Events:** [`ARENA_OPPONENT_UPDATE`](events-1.md#arena_opponent_update) · [`ARENA_PREP_OPPONENT_SPECIALIZATIONS`](events-1.md#arena_prep_opponent_specializations) · [`ARENA_SEASON_WORLD_STATE`](events-1.md#arena_season_world_state) · [`BATTLEFIELDS_CLOSED`](events-1.md#battlefields_closed) · [`BATTLEFIELDS_SHOW`](events-1.md#battlefields_show) · [`BATTLEFIELD_AUTO_QUEUE`](events-1.md#battlefield_auto_queue) · [`BATTLEFIELD_AUTO_QUEUE_EJECT`](events-1.md#battlefield_auto_queue_eject) · [`BATTLEFIELD_QUEUE_TIMEOUT`](events-1.md#battlefield_queue_timeout) · [`BATTLEGROUND_OBJECTIVES_UPDATE`](events-1.md#battleground_objectives_update) · [`BATTLEGROUND_POINTS_UPDATE`](events-1.md#battleground_points_update) · [`GDF_SIM_COMPLETE`](events-1.md#gdf_sim_complete) · [`HONOR_LEVEL_UPDATE`](events-1.md#honor_level_update) · [`NOTIFY_PVP_AFK_RESULT`](events-2.md#notify_pvp_afk_result) · [`PLAYER_ENTERING_BATTLEGROUND`](events-2.md#player_entering_battleground) · [`PLAYER_JOINED_PVP_MATCH`](events-2.md#player_joined_pvp_match) · [`PLAYER_PVP_FLAG_CHANGED`](events-2.md#player_pvp_flag_changed) · [`POST_MATCH_CURRENCY_REWARD_UPDATE`](events-2.md#post_match_currency_reward_update) · [`POST_MATCH_ITEM_REWARD_UPDATE`](events-2.md#post_match_item_reward_update) · [`PVPQUEUE_ANYWHERE_SHOW`](events-2.md#pvpqueue_anywhere_show) · [`PVPQUEUE_ANYWHERE_UPDATE_AVAILABLE`](events-2.md#pvpqueue_anywhere_update_available) · [`PVP_BRAWL_INFO_UPDATED`](events-2.md#pvp_brawl_info_updated) · [`PVP_MATCH_ACTIVE`](events-2.md#pvp_match_active) · [`PVP_MATCH_COMPLETE`](events-2.md#pvp_match_complete) · [`PVP_MATCH_INACTIVE`](events-2.md#pvp_match_inactive) · [`PVP_MATCH_STATE_CHANGED`](events-2.md#pvp_match_state_changed) · [`PVP_RATED_STATS_UPDATE`](events-2.md#pvp_rated_stats_update) · [`PVP_REWARDS_UPDATE`](events-2.md#pvp_rewards_update) · [`PVP_ROLE_POPUP_HIDE`](events-2.md#pvp_role_popup_hide) · [`PVP_ROLE_POPUP_SHOW`](events-2.md#pvp_role_popup_show) · [`PVP_ROLE_UPDATE`](events-2.md#pvp_role_update) · [`PVP_SPECIAL_EVENT_INFO_UPDATED`](events-2.md#pvp_special_event_info_updated) · [`PVP_TYPES_ENABLED`](events-2.md#pvp_types_enabled) · [`PVP_VEHICLE_INFO_UPDATED`](events-2.md#pvp_vehicle_info_updated) · [`PVP_WORLDSTATE_UPDATE`](events-2.md#pvp_worldstate_update) · [`TRAINING_GROUNDS_ENABLED_STATUS_UPDATED`](events-2.md#training_grounds_enabled_status_updated) · [`UPDATE_ACTIVE_BATTLEFIELD`](events-2.md#update_active_battlefield) · [`UPDATE_BATTLEFIELD_SCORE`](events-2.md#update_battlefield_score) · [`UPDATE_BATTLEFIELD_STATUS`](events-2.md#update_battlefield_status) · [`WARGAME_INVITE_SENT`](events-2.md#wargame_invite_sent) · [`WARGAME_REQUESTED`](events-2.md#wargame_requested) · [`WARGAME_REQUEST_RESPONSE`](events-2.md#wargame_request_response) · [`WAR_MODE_STATUS_UPDATE`](events-2.md#war_mode_status_update) · [`WORLD_PVP_QUEUE`](events-2.md#world_pvp_queue)

**Types:** [`BattlefieldCurrencyReward`](#battlefieldcurrencyreward) · [`BattlefieldItemReward`](#battlefielditemreward) · [`BattlefieldRewards`](#battlefieldrewards) · [`BattlefieldVehicleInfo`](#battlefieldvehicleinfo) · [`BattlegroundInfo`](#battlegroundinfo) · [`BattlemasterListInfo`](#battlemasterlistinfo) · [`Enum.BrawlType`](#enumbrawltype) · [`Enum.PvPMatchState`](#enumpvpmatchstate) · [`HonorRewardInfo`](#honorrewardinfo) · [`LevelUpBattlegroundInfo`](#levelupbattlegroundinfo) · [`MatchPVPStatColumn`](#matchpvpstatcolumn) · [`PvpBrawlInfo`](#pvpbrawlinfo) · [`PVPPersonalRatedInfo`](#pvppersonalratedinfo) · [`PVPPostMatchCurrencyReward`](#pvppostmatchcurrencyreward) · [`PVPPostMatchItemReward`](#pvppostmatchitemreward) · [`PvpReadyCheckInfo`](#pvpreadycheckinfo) · [`PvpRoleQueueInfo`](#pvprolequeueinfo) · [`PvpScalingData`](#pvpscalingdata) · [`PVPScoreInfo`](#pvpscoreinfo) · [`PVPStatInfo`](#pvpstatinfo) · [`PVPTeamInfo`](#pvpteaminfo) · [`PvpTierInfo`](#pvptierinfo) · [`RandomBGInfo`](#randombginfo) · [`RatedBGBlitzSpecStats`](#ratedbgblitzspecstats) · [`RatedMatchDeserterPenalty`](#ratedmatchdeserterpenalty) · [`RatedSoloShuffleSpecStats`](#ratedsoloshufflespecstats) · [`RoleShortageReward`](#roleshortagereward) · [`WorldPVPBattlegroundInfo`](#worldpvpbattlegroundinfo)

## Functions

### C_PvP.ArePvpTalentsUnlocked

```lua
arePvpTalentsUnlocked = C_PvP.ArePvpTalentsUnlocked()
```

| Returns | Type | Notes |
|---|---|---|
| `arePvpTalentsUnlocked` | `bool` |  |

### C_PvP.AreTrainingGroundsEnabled

```lua
areTrainingGroundsEnabled = C_PvP.AreTrainingGroundsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `areTrainingGroundsEnabled` | `bool` |  |

### C_PvP.CanDisplayDeaths

```lua
canDisplay = C_PvP.CanDisplayDeaths()
```

| Returns | Type | Notes |
|---|---|---|
| `canDisplay` | `bool` |  |

### C_PvP.CanDisplayHonorableKills

```lua
canDisplay = C_PvP.CanDisplayHonorableKills()
```

| Returns | Type | Notes |
|---|---|---|
| `canDisplay` | `bool` |  |

### C_PvP.CanPlayerUseRatedPVPUI

```lua
canUse, failureReason = C_PvP.CanPlayerUseRatedPVPUI()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_PvP.CanPlayerUseTrainingGroundsUI

```lua
canUseTrainingGroundsUI, failureReason = C_PvP.CanPlayerUseTrainingGroundsUI()
```

| Returns | Type | Notes |
|---|---|---|
| `canUseTrainingGroundsUI` | `bool` |  |
| `failureReason` | `string` |  |

### C_PvP.CanSurrenderArena

```lua
CanSurrenderArena = C_PvP.CanSurrenderArena()
```

| Returns | Type | Notes |
|---|---|---|
| `CanSurrenderArena` | `bool` |  |

### C_PvP.CanToggleWarMode

```lua
canTogglePvP = C_PvP.CanToggleWarMode(toggle)
```

| Argument | Type | Notes |
|---|---|---|
| `toggle` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `canTogglePvP` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.CanToggleWarModeInArea

```lua
canTogglePvPInArea = C_PvP.CanToggleWarModeInArea()
```

| Returns | Type | Notes |
|---|---|---|
| `canTogglePvPInArea` | `bool` |  |

### C_PvP.DoesMatchOutcomeAffectRating

```lua
doesAffect = C_PvP.DoesMatchOutcomeAffectRating()
```

| Returns | Type | Notes |
|---|---|---|
| `doesAffect` | `bool` |  |

### C_PvP.GetActiveBrawlInfo

```lua
brawlInfo? = C_PvP.GetActiveBrawlInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `brawlInfo` | [`PvpBrawlInfo`](#pvpbrawlinfo) | nilable |

### C_PvP.GetActiveMatchBracket

```lua
bracket = C_PvP.GetActiveMatchBracket()
```

| Returns | Type | Notes |
|---|---|---|
| `bracket` | `number` |  |

### C_PvP.GetActiveMatchDuration

```lua
seconds = C_PvP.GetActiveMatchDuration()
```

| Returns | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_PvP.GetActiveMatchState

```lua
state = C_PvP.GetActiveMatchState()
```

| Returns | Type | Notes |
|---|---|---|
| `state` | [`PvPMatchState`](#enumpvpmatchstate) |  |

### C_PvP.GetActiveMatchWinner

```lua
winner = C_PvP.GetActiveMatchWinner()
```

| Returns | Type | Notes |
|---|---|---|
| `winner` | `number` |  |

### C_PvP.GetArenaCrowdControlDuration

```lua
duration = C_PvP.GetArenaCrowdControlDuration(playerToken)
```

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetArenaCrowdControlInfo

```lua
spellID, startTime, duration = C_PvP.GetArenaCrowdControlInfo(playerToken)
```

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

Flags: `MayReturnNothing` `SecretWhenLossOfControlInfoRestricted` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetArenaRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetArenaRewards(teamSize)
```

| Argument | Type | Notes |
|---|---|---|
| `teamSize` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetArenaSkirmishRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetArenaSkirmishRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### C_PvP.GetAssignedSpecForBattlefieldQueue

```lua
specializationID? = C_PvP.GetAssignedSpecForBattlefieldQueue(queueID)
```

| Argument | Type | Notes |
|---|---|---|
| `queueID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specializationID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetAvailableBrawlInfo

```lua
brawlInfo? = C_PvP.GetAvailableBrawlInfo()
```

If nil is returned, PVP_BRAWL_INFO_UPDATED event will be sent when the data is ready.

| Returns | Type | Notes |
|---|---|---|
| `brawlInfo` | [`PvpBrawlInfo`](#pvpbrawlinfo) | nilable |

### C_PvP.GetBattlefieldFlagPosition

```lua
uiPosx?, uiPosy?, flagTexture = C_PvP.GetBattlefieldFlagPosition(flagIndex, uiMapId)
```

| Argument | Type | Notes |
|---|---|---|
| `flagIndex` | `luaIndex` |  |
| `uiMapId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiPosx` | `number` | nilable |
| `uiPosy` | `number` | nilable |
| `flagTexture` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBattlefieldVehicleInfo

```lua
info = C_PvP.GetBattlefieldVehicleInfo(vehicleIndex, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `vehicleIndex` | `luaIndex` |  |
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`BattlefieldVehicleInfo`](#battlefieldvehicleinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBattlefieldVehicles

```lua
vehicles = C_PvP.GetBattlefieldVehicles(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `vehicles` | `table`&lt;[`BattlefieldVehicleInfo`](#battlefieldvehicleinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBattlegroundInfo

```lua
battlegroundInfo? = C_PvP.GetBattlegroundInfo(battlegroundIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `battlegroundIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `battlegroundInfo` | [`BattlegroundInfo`](#battlegroundinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBrawlRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus?, hasWon = C_PvP.GetBrawlRewards(brawlType)
```

| Argument | Type | Notes |
|---|---|---|
| `brawlType` | [`BrawlType`](#enumbrawltype) |  |

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |
| `hasWon` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetBrawlSoloRBGMinItemLevel

```lua
minItemLevel = C_PvP.GetBrawlSoloRBGMinItemLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` |  |

### C_PvP.GetCustomVictoryStatID

```lua
statID = C_PvP.GetCustomVictoryStatID()
```

| Returns | Type | Notes |
|---|---|---|
| `statID` | `number` |  |

### C_PvP.GetGlobalPvpScalingInfoForSpecID

```lua
pvpScalingData = C_PvP.GetGlobalPvpScalingInfoForSpecID(specializationID)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `pvpScalingData` | `table`&lt;[`PvpScalingData`](#pvpscalingdata)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetHonorRewardInfo

```lua
info? = C_PvP.GetHonorRewardInfo(honorLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `honorLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HonorRewardInfo`](#honorrewardinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetLevelUpBattlegrounds

```lua
battlefields = C_PvP.GetLevelUpBattlegrounds(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `battlefields` | `table`&lt;[`LevelUpBattlegroundInfo`](#levelupbattlegroundinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetMatchPVPStatColumn

```lua
info? = C_PvP.GetMatchPVPStatColumn(pvpStatID)
```

| Argument | Type | Notes |
|---|---|---|
| `pvpStatID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`MatchPVPStatColumn`](#matchpvpstatcolumn) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetMatchPVPStatColumns

```lua
columns = C_PvP.GetMatchPVPStatColumns()
```

| Returns | Type | Notes |
|---|---|---|
| `columns` | `table`&lt;[`MatchPVPStatColumn`](#matchpvpstatcolumn)&gt; |  |

### C_PvP.GetNextHonorLevelForReward

```lua
nextHonorLevelWithReward? = C_PvP.GetNextHonorLevelForReward(honorLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `honorLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `nextHonorLevelWithReward` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetOutdoorPvPWaitTime

```lua
pvpWaitTime = C_PvP.GetOutdoorPvPWaitTime(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `pvpWaitTime` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetPersonalRatedBGBlitzSpecStats

```lua
specStats? = C_PvP.GetPersonalRatedBGBlitzSpecStats()
```

| Returns | Type | Notes |
|---|---|---|
| `specStats` | [`RatedBGBlitzSpecStats`](#ratedbgblitzspecstats) | nilable |

### C_PvP.GetPersonalRatedSoloShuffleSpecStats

```lua
specStats? = C_PvP.GetPersonalRatedSoloShuffleSpecStats()
```

| Returns | Type | Notes |
|---|---|---|
| `specStats` | [`RatedSoloShuffleSpecStats`](#ratedsoloshufflespecstats) | nilable |

### C_PvP.GetPostMatchCurrencyRewards

```lua
rewards = C_PvP.GetPostMatchCurrencyRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `rewards` | `table`&lt;[`PVPPostMatchCurrencyReward`](#pvppostmatchcurrencyreward)&gt; |  |

### C_PvP.GetPostMatchItemRewards

```lua
rewards = C_PvP.GetPostMatchItemRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `rewards` | `table`&lt;[`PVPPostMatchItemReward`](#pvppostmatchitemreward)&gt; |  |

### C_PvP.GetPVPActiveMatchPersonalRatedInfo

```lua
info? = C_PvP.GetPVPActiveMatchPersonalRatedInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PVPPersonalRatedInfo`](#pvppersonalratedinfo) | nilable |

### C_PvP.GetPVPActiveRatedMatchDeserterPenalty

```lua
deserterPenalty? = C_PvP.GetPVPActiveRatedMatchDeserterPenalty()
```

| Returns | Type | Notes |
|---|---|---|
| `deserterPenalty` | [`RatedMatchDeserterPenalty`](#ratedmatchdeserterpenalty) | nilable |

### C_PvP.GetPVPSeasonRewardAchievementID

```lua
achievementID = C_PvP.GetPVPSeasonRewardAchievementID()
```

| Returns | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `MayReturnNothing`

### C_PvP.GetPvpTalentsUnlockedLevel

```lua
unlockLevel = C_PvP.GetPvpTalentsUnlockedLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `unlockLevel` | `number` |  |

### C_PvP.GetPvpTierID

```lua
id? = C_PvP.GetPvpTierID(tierEnum, bracketEnum)
```

| Argument | Type | Notes |
|---|---|---|
| `tierEnum` | `number` |  |
| `bracketEnum` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `id` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetPvpTierInfo

```lua
pvpTierInfo? = C_PvP.GetPvpTierInfo(tierID)
```

| Argument | Type | Notes |
|---|---|---|
| `tierID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `pvpTierInfo` | [`PvpTierInfo`](#pvptierinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetRandomBGInfo

```lua
info = C_PvP.GetRandomBGInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`RandomBGInfo`](#randombginfo) |  |

### C_PvP.GetRandomBGRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetRandomBGRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### C_PvP.GetRandomEpicBGInfo

```lua
info = C_PvP.GetRandomEpicBGInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`RandomBGInfo`](#randombginfo) |  |

### C_PvP.GetRandomEpicBGRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetRandomEpicBGRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### C_PvP.GetRandomTrainingGroundArenaRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetRandomTrainingGroundArenaRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### C_PvP.GetRandomTrainingGroundBGRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetRandomTrainingGroundBGRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### C_PvP.GetRatedBGRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetRatedBGRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### C_PvP.GetRatedSoloRBGMinItemLevel

```lua
minItemLevel = C_PvP.GetRatedSoloRBGMinItemLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` |  |

### C_PvP.GetRatedSoloRBGRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetRatedSoloRBGRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### C_PvP.GetRatedSoloShuffleMinItemLevel

```lua
minItemLevel = C_PvP.GetRatedSoloShuffleMinItemLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` |  |

### C_PvP.GetRatedSoloShuffleRewards

```lua
honor, experience, itemRewards?, currencyRewards?, roleShortageBonus? = C_PvP.GetRatedSoloShuffleRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### C_PvP.GetRewardItemLevelsByTierEnum

```lua
activityItemLevel, weeklyItemLevel = C_PvP.GetRewardItemLevelsByTierEnum(pvpTierEnum)
```

| Argument | Type | Notes |
|---|---|---|
| `pvpTierEnum` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `activityItemLevel` | `number` |  |
| `weeklyItemLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetScoreInfo

```lua
info? = C_PvP.GetScoreInfo(offsetIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PVPScoreInfo`](#pvpscoreinfo) | nilable |

Flags: `SecretInActivePvPMatch` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetScoreInfoByPlayerGuid

```lua
info? = C_PvP.GetScoreInfoByPlayerGuid(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PVPScoreInfo`](#pvpscoreinfo) | nilable |

Flags: `SecretInActivePvPMatch` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetSeasonBestInfo

```lua
tierID, nextTierID? = C_PvP.GetSeasonBestInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `tierID` | `number` |  |
| `nextTierID` | `number` | nilable |

### C_PvP.GetSkirmishInfo

```lua
battlemasterListInfo = C_PvP.GetSkirmishInfo(pvpBracket)
```

| Argument | Type | Notes |
|---|---|---|
| `pvpBracket` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `battlemasterListInfo` | [`BattlemasterListInfo`](#battlemasterlistinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetSpecialEventBrawlInfo

```lua
brawlInfo? = C_PvP.GetSpecialEventBrawlInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `brawlInfo` | [`PvpBrawlInfo`](#pvpbrawlinfo) | nilable |

### C_PvP.GetTeamInfo

```lua
info? = C_PvP.GetTeamInfo(factionIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PVPTeamInfo`](#pvpteaminfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.GetTrainingGrounds

```lua
trainingGrounds = C_PvP.GetTrainingGrounds()
```

| Returns | Type | Notes |
|---|---|---|
| `trainingGrounds` | `table`&lt;[`BattlegroundInfo`](#battlegroundinfo)&gt; |  |

### C_PvP.GetUIDisplaySeason

```lua
uiDisplaySeason = C_PvP.GetUIDisplaySeason()
```

| Returns | Type | Notes |
|---|---|---|
| `uiDisplaySeason` | `number` |  |

### C_PvP.GetWarModeRewardBonus

```lua
rewardBonus = C_PvP.GetWarModeRewardBonus()
```

| Returns | Type | Notes |
|---|---|---|
| `rewardBonus` | `number` |  |

### C_PvP.GetWarModeRewardBonusDefault

```lua
defaultBonus = C_PvP.GetWarModeRewardBonusDefault()
```

| Returns | Type | Notes |
|---|---|---|
| `defaultBonus` | `number` |  |

### C_PvP.GetWeeklyChestInfo

```lua
rewardAchieved, lastWeekRewardAchieved, lastWeekRewardClaimed, pvpTierMaxFromWins = C_PvP.GetWeeklyChestInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `rewardAchieved` | `bool` |  |
| `lastWeekRewardAchieved` | `bool` |  |
| `lastWeekRewardClaimed` | `bool` |  |
| `pvpTierMaxFromWins` | `number` |  |

### C_PvP.GetZonePVPInfo

```lua
pvpType, isSubZonePvP, factionName? = C_PvP.GetZonePVPInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `pvpType` | `cstring` |  |
| `isSubZonePvP` | `bool` |  |
| `factionName` | `cstring` | nilable |

Flags: `MayReturnNothing`

### C_PvP.HasArenaSkirmishWinToday

```lua
hasArenaSkirmishWinToday = C_PvP.HasArenaSkirmishWinToday()
```

| Returns | Type | Notes |
|---|---|---|
| `hasArenaSkirmishWinToday` | `bool` |  |

### C_PvP.HasMatchStarted

```lua
hasStarted = C_PvP.HasMatchStarted()
```

Returns true if a match is either active or complete.

| Returns | Type | Notes |
|---|---|---|
| `hasStarted` | `bool` |  |

### C_PvP.HasRandomTrainingGroundArenaWinToday

```lua
hasRandomTrainingGroundArenaWinToday = C_PvP.HasRandomTrainingGroundArenaWinToday()
```

| Returns | Type | Notes |
|---|---|---|
| `hasRandomTrainingGroundArenaWinToday` | `bool` |  |

### C_PvP.HasRandomTrainingGroundBGWinToday

```lua
hasRandomTrainingGroundBGWinToday = C_PvP.HasRandomTrainingGroundBGWinToday()
```

| Returns | Type | Notes |
|---|---|---|
| `hasRandomTrainingGroundBGWinToday` | `bool` |  |

### C_PvP.IsActiveBattlefield

```lua
isActiveBattlefield = C_PvP.IsActiveBattlefield()
```

| Returns | Type | Notes |
|---|---|---|
| `isActiveBattlefield` | `bool` |  |

### C_PvP.IsActiveMatchRegistered

```lua
registered = C_PvP.IsActiveMatchRegistered()
```

| Returns | Type | Notes |
|---|---|---|
| `registered` | `bool` |  |

### C_PvP.IsArena

```lua
isArena = C_PvP.IsArena()
```

| Returns | Type | Notes |
|---|---|---|
| `isArena` | `bool` |  |

### C_PvP.IsBattleground

```lua
isBattleground = C_PvP.IsBattleground()
```

| Returns | Type | Notes |
|---|---|---|
| `isBattleground` | `bool` |  |

### C_PvP.IsBattlegroundEnlistmentBonusActive

```lua
battlegroundActive, brawlActive = C_PvP.IsBattlegroundEnlistmentBonusActive()
```

| Returns | Type | Notes |
|---|---|---|
| `battlegroundActive` | `bool` |  |
| `brawlActive` | `bool` |  |

### C_PvP.IsBrawlSoloRBG

```lua
isBrawlSoloRBG = C_PvP.IsBrawlSoloRBG()
```

| Returns | Type | Notes |
|---|---|---|
| `isBrawlSoloRBG` | `bool` |  |

### C_PvP.IsBrawlSoloShuffle

```lua
isBrawlSoloShuffle = C_PvP.IsBrawlSoloShuffle()
```

| Returns | Type | Notes |
|---|---|---|
| `isBrawlSoloShuffle` | `bool` |  |

### C_PvP.IsInBrawl

```lua
isInBrawl = C_PvP.IsInBrawl()
```

| Returns | Type | Notes |
|---|---|---|
| `isInBrawl` | `bool` |  |

### C_PvP.IsInRatedMatchWithDeserterPenalty

```lua
isInRatedMatchWithDeserterPenalty = C_PvP.IsInRatedMatchWithDeserterPenalty()
```

| Returns | Type | Notes |
|---|---|---|
| `isInRatedMatchWithDeserterPenalty` | `bool` |  |

### C_PvP.IsMatchActive

```lua
isActive = C_PvP.IsMatchActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### C_PvP.IsMatchComplete

```lua
isComplete = C_PvP.IsMatchComplete()
```

| Returns | Type | Notes |
|---|---|---|
| `isComplete` | `bool` |  |

### C_PvP.IsMatchConsideredArena

```lua
asArena = C_PvP.IsMatchConsideredArena()
```

| Returns | Type | Notes |
|---|---|---|
| `asArena` | `bool` |  |

### C_PvP.IsMatchFactional

```lua
isFactional = C_PvP.IsMatchFactional()
```

| Returns | Type | Notes |
|---|---|---|
| `isFactional` | `bool` |  |

### C_PvP.IsPVPMap

```lua
isPVPMap = C_PvP.IsPVPMap()
```

| Returns | Type | Notes |
|---|---|---|
| `isPVPMap` | `bool` |  |

### C_PvP.IsRatedArena

```lua
isRatedArena = C_PvP.IsRatedArena()
```

| Returns | Type | Notes |
|---|---|---|
| `isRatedArena` | `bool` |  |

### C_PvP.IsRatedBattleground

```lua
isRatedBattleground = C_PvP.IsRatedBattleground()
```

| Returns | Type | Notes |
|---|---|---|
| `isRatedBattleground` | `bool` |  |

### C_PvP.IsRatedMap

```lua
isRatedMap = C_PvP.IsRatedMap()
```

| Returns | Type | Notes |
|---|---|---|
| `isRatedMap` | `bool` |  |

### C_PvP.IsRatedSoloRBG

```lua
isRatedSoloRBG = C_PvP.IsRatedSoloRBG()
```

| Returns | Type | Notes |
|---|---|---|
| `isRatedSoloRBG` | `bool` |  |

### C_PvP.IsRatedSoloShuffle

```lua
isRatedSoloShuffle = C_PvP.IsRatedSoloShuffle()
```

| Returns | Type | Notes |
|---|---|---|
| `isRatedSoloShuffle` | `bool` |  |

### C_PvP.IsSoloRBG

```lua
isSoloRBG = C_PvP.IsSoloRBG()
```

| Returns | Type | Notes |
|---|---|---|
| `isSoloRBG` | `bool` |  |

### C_PvP.IsSoloShuffle

```lua
isSoloShuffle = C_PvP.IsSoloShuffle()
```

| Returns | Type | Notes |
|---|---|---|
| `isSoloShuffle` | `bool` |  |

### C_PvP.IsSubZonePVPPOI

```lua
result = C_PvP.IsSubZonePVPPOI()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_PvP.IsTrainingGroundsArena

```lua
isTrainingGroundsArena = C_PvP.IsTrainingGroundsArena(lfgDungeonsID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonsID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTrainingGroundsArena` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.IsTrainingGroundsBG

```lua
isTrainingGroundsBG = C_PvP.IsTrainingGroundsBG(lfgDungeonsID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonsID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTrainingGroundsBG` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.IsWarModeActive

```lua
warModeActive = C_PvP.IsWarModeActive()
```

| Returns | Type | Notes |
|---|---|---|
| `warModeActive` | `bool` |  |

### C_PvP.IsWarModeDesired

```lua
warModeDesired = C_PvP.IsWarModeDesired()
```

| Returns | Type | Notes |
|---|---|---|
| `warModeDesired` | `bool` |  |

### C_PvP.IsWarModeFeatureEnabled

```lua
warModeEnabled = C_PvP.IsWarModeFeatureEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `warModeEnabled` | `bool` |  |

### C_PvP.JoinBattlefield

```lua
C_PvP.JoinBattlefield(battlemasterListId)
```

| Argument | Type | Notes |
|---|---|---|
| `battlemasterListId` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PvP.JoinBrawl

```lua
C_PvP.JoinBrawl(isSpecialBrawl)
```

| Argument | Type | Notes |
|---|---|---|
| `isSpecialBrawl` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.JoinRandomTrainingGroundArena

```lua
C_PvP.JoinRandomTrainingGroundArena()
```

### C_PvP.JoinRandomTrainingGroundBG

```lua
C_PvP.JoinRandomTrainingGroundBG()
```

### C_PvP.JoinRatedBGBlitz

```lua
C_PvP.JoinRatedBGBlitz()
```

### C_PvP.JoinTrainingGround

```lua
C_PvP.JoinTrainingGround(trainingGroundID)
```

| Argument | Type | Notes |
|---|---|---|
| `trainingGroundID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.RequestCrowdControlSpell

```lua
C_PvP.RequestCrowdControlSpell(playerToken)
```

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.SetPVP

```lua
C_PvP.SetPVP(enablePVP)
```

| Argument | Type | Notes |
|---|---|---|
| `enablePVP` | `bool` | default `false` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PvP.SetWarModeDesired

```lua
C_PvP.SetWarModeDesired(warModeDesired)
```

| Argument | Type | Notes |
|---|---|---|
| `warModeDesired` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PvP.StartSoloRBGWarGameByName

```lua
success = C_PvP.StartSoloRBGWarGameByName(args)
```

| Argument | Type | Notes |
|---|---|---|
| `args` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.StartSpectatorSoloRBGWarGame

```lua
success = C_PvP.StartSpectatorSoloRBGWarGame(opaqueID1, opaqueID2, specifiedMap, tournamentRules)
```

| Argument | Type | Notes |
|---|---|---|
| `opaqueID1` | `number` |  |
| `opaqueID2` | `number` |  |
| `specifiedMap` | `cstring` |  |
| `tournamentRules` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PvP.TogglePVP

```lua
C_PvP.TogglePVP()
```

Flags: `HasRestrictions`

### C_PvP.ToggleWarMode

```lua
C_PvP.ToggleWarMode()
```

Flags: `HasRestrictions`

## Types

### BattlefieldCurrencyReward

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `quantity` | `number` |  |

### BattlefieldItemReward

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `texture` | `fileID` |  |
| `quantity` | `number` |  |

### BattlefieldRewards

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `honor` | `number` |  |
| `experience` | `number` |  |
| `itemRewards` | `table`&lt;[`BattlefieldItemReward`](#battlefielditemreward)&gt; | nilable |
| `currencyRewards` | `table`&lt;[`BattlefieldCurrencyReward`](#battlefieldcurrencyreward)&gt; | nilable |
| `roleShortageBonus` | [`RoleShortageReward`](#roleshortagereward) | nilable |

### BattlefieldVehicleInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `name` | `cstring` |  |
| `isOccupied` | `bool` |  |
| `atlas` | `textureAtlas` |  |
| `textureWidth` | `number` |  |
| `textureHeight` | `number` |  |
| `facing` | `number` |  |
| `isPlayer` | `bool` |  |
| `isAlive` | `bool` |  |
| `shouldDrawBelowPlayerBlips` | `bool` |  |

### BattlegroundInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` | nilable |
| `gameType` | `cstring` |  |
| `shortDescription` | `cstring` |  |
| `longDescription` | `cstring` |  |
| `mapDescription` | `cstring` |  |
| `maxPlayers` | `number` |  |
| `battlegroundID` | `number` | nilable |
| `lfgDungeonID` | `number` | nilable |
| `mapID` | `number` | nilable |
| `isHoliday` | `bool` |  |
| `isRandom` | `bool` |  |
| `canEnter` | `bool` |  |
| `isTrainingGround` | `bool` |  |

### BattlemasterListInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `matchmakingType` | [`PvPMatchmakingType`](types.md#enumpvpmatchmakingtype) |  |
| `minPlayers` | `number` |  |
| `maxPlayers` | `number` |  |
| `icon` | `fileID` |  |
| `longDescription` | `string` |  |
| `shortDescription` | `string` |  |

### Enum.BrawlType

Enumeration · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Battleground` | `1` |  |
| `Arena` | `2` |  |
| `LFG` | `3` |  |
| `SoloShuffle` | `4` |  |
| `SoloRbg` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.PvPMatchState

Enumeration · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Inactive` | `0` |  |
| `Waiting` | `1` |  |
| `StartUp` | `2` |  |
| `Engaged` | `3` |  |
| `PostRound` | `4` |  |
| `Complete` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### HonorRewardInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `honorLevelName` | `string` |  |
| `badgeFileDataID` | `fileID` |  |
| `achievementRewardedID` | `number` |  |

### LevelUpBattlegroundInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `string` |  |
| `isEpic` | `bool` |  |

### MatchPVPStatColumn

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `pvpStatID` | `number` |  |
| `columnHeaderID` | `number` |  |
| `orderIndex` | `number` |  |
| `name` | `string` |  |
| `tooltipTitle` | `string` |  |
| `tooltip` | `string` |  |

### PvpBrawlInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `brawlID` | `number` |  |
| `name` | `string` |  |
| `shortDescription` | `string` |  |
| `longDescription` | `string` |  |
| `canQueue` | `bool` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `groupsAllowed` | `bool` |  |
| `crossFactionAllowed` | `bool` | default `false` |
| `timeLeftUntilNextChange` | `number` | nilable |
| `brawlType` | [`BrawlType`](#enumbrawltype) |  |
| `mapNames` | `table`&lt;`string`&gt; |  |
| `includesAllArenas` | `bool` | default `false` |
| `minItemLevel` | `number` | default `0` |
| `shouldHideRewardIcon` | `bool` | default `false` |

### PVPPersonalRatedInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `personalRating` | `number` |  |
| `bestSeasonRating` | `number` |  |
| `bestWeeklyRating` | `number` |  |
| `seasonPlayed` | `number` |  |
| `seasonWon` | `number` |  |
| `weeklyPlayed` | `number` |  |
| `weeklyWon` | `number` |  |
| `lastWeeksBestRating` | `number` |  |
| `hasWonBracketToday` | `bool` |  |
| `tier` | `number` |  |
| `ranking` | `number` | nilable |
| `roundsSeasonPlayed` | `number` |  |
| `roundsSeasonWon` | `number` |  |
| `roundsWeeklyPlayed` | `number` |  |
| `roundsWeeklyWon` | `number` |  |

### PVPPostMatchCurrencyReward

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `quantityChanged` | `number` |  |

### PVPPostMatchItemReward

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | `string` |  |
| `link` | `string` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `isUpgraded` | `bool` |  |

### PvpReadyCheckInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `roles` | `table`&lt;[`PvpRoleQueueInfo`](#pvprolequeueinfo)&gt; |  |
| `numPlayersAccepted` | `number` |  |
| `numPlayersDeclined` | `number` |  |
| `totalNumPlayers` | `number` |  |

### PvpRoleQueueInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `role` | `cstring` |  |
| `totalRole` | `number` |  |
| `totalAccepted` | `number` |  |
| `totalDeclined` | `number` |  |

### PvpScalingData

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `scalingDataID` | `number` |  |
| `specializationID` | `number` |  |
| `name` | `cstring` |  |
| `value` | `number` |  |

### PVPScoreInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `killingBlows` | `number` |  |
| `honorableKills` | `number` |  |
| `deaths` | `number` |  |
| `honorGained` | `number` |  |
| `faction` | `number` | `NeverSecret` |
| `raceName` | `string` | `NeverSecret` |
| `gender` | `number` | `NeverSecret` |
| `className` | `string` | `NeverSecret` |
| `classToken` | `string` | `NeverSecret` |
| `damageDone` | `number` |  |
| `healingDone` | `number` |  |
| `rating` | `number` |  |
| `ratingChange` | `number` |  |
| `prematchMMR` | `number` |  |
| `mmrChange` | `number` |  |
| `postmatchMMR` | `number` |  |
| `talentSpec` | `string` |  |
| `honorLevel` | `number` | `NeverSecret` |
| `roleAssigned` | `number` |  |
| `stats` | `table`&lt;[`PVPStatInfo`](#pvpstatinfo)&gt; |  |

### PVPStatInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `pvpStatID` | `number` | `NeverSecret` |
| `pvpStatValue` | `number` |  |
| `orderIndex` | `number` | `NeverSecret` |
| `name` | `string` | `NeverSecret` |
| `tooltip` | `string` | `NeverSecret` |
| `iconName` | `string` | `NeverSecret` |

### PVPTeamInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `size` | `number` |  |
| `rating` | `number` |  |
| `ratingNew` | `number` |  |
| `ratingMMR` | `number` |  |

### PvpTierInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `descendRating` | `number` |  |
| `ascendRating` | `number` |  |
| `descendTier` | `number` |  |
| `ascendTier` | `number` |  |
| `pvpTierEnum` | `number` |  |
| `tierIconID` | `fileID` |  |

### RandomBGInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `canQueue` | `bool` |  |
| `bgID` | `number` |  |
| `bgIndex` | `luaIndex` |  |
| `hasRandomWinToday` | `bool` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `name` | `string` |  |

### RatedBGBlitzSpecStats

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `weeklyMostPlayedSpecID` | `number` |  |
| `weeklyMostPlayedSpecGames` | `number` |  |
| `seasonMostPlayedSpecID` | `number` |  |
| `seasonMostPlayedSpecGames` | `number` |  |

### RatedMatchDeserterPenalty

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `personalRatingChange` | `number` |  |
| `queuePenaltySpellID` | `number` |  |
| `queuePenaltyDuration` | `number` |  |

### RatedSoloShuffleSpecStats

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `weeklyMostPlayedSpecID` | `number` |  |
| `weeklyMostPlayedSpecRounds` | `number` |  |
| `seasonMostPlayedSpecID` | `number` |  |
| `seasonMostPlayedSpecRounds` | `number` |  |

### RoleShortageReward

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `validRoles` | `table`&lt;`cstring`&gt; |  |
| `rewardSpellID` | `number` |  |
| `rewardItemID` | `number` |  |

### WorldPVPBattlegroundInfo

Structure · from [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `bgID` | `number` |  |
| `name` | `string` |  |
| `isActive` | `bool` |  |
| `canQueue` | `bool` |  |
| `canEnter` | `bool` |  |
| `startTime` | `time_t` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
