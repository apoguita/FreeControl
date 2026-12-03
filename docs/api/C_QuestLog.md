# C_QuestLog

[API index](README.md)

Namespace · 93 functions on WoW Forever, 93 documented by Blizzard

Blizzard system [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

**Functions:** [`AbandonQuest`](#c_questlogabandonquest) · [`AddQuestWatch`](#c_questlogaddquestwatch) · [`AddWorldQuestWatch`](#c_questlogaddworldquestwatch) · [`CanAbandonQuest`](#c_questlogcanabandonquest) · [`DoesQuestAwardReputationWithFaction`](#c_questlogdoesquestawardreputationwithfaction) · [`GetAbandonQuest`](#c_questloggetabandonquest) · [`GetAbandonQuestItems`](#c_questloggetabandonquestitems) · [`GetActivePreyQuest`](#c_questloggetactivepreyquest) · [`GetActiveThreatMaps`](#c_questloggetactivethreatmaps) · [`GetAllCompletedQuestIDs`](#c_questloggetallcompletedquestids) · [`GetBountiesForMapID`](#c_questloggetbountiesformapid) · [`GetBountySetInfoForMapID`](#c_questloggetbountysetinfoformapid) · [`GetDistanceSqToQuest`](#c_questloggetdistancesqtoquest) · [`GetHeaderIndexForQuest`](#c_questloggetheaderindexforquest) · [`GetInfo`](#c_questloggetinfo) · [`GetLogIndexForQuestID`](#c_questloggetlogindexforquestid) · [`GetMapForQuestPOIs`](#c_questloggetmapforquestpois) · [`GetMaxNumQuests`](#c_questloggetmaxnumquests) · [`GetMaxNumQuestsCanAccept`](#c_questloggetmaxnumquestscanaccept) · [`GetNextWaypoint`](#c_questloggetnextwaypoint) · [`GetNextWaypointForMap`](#c_questloggetnextwaypointformap) · [`GetNextWaypointText`](#c_questloggetnextwaypointtext) · [`GetNumQuestLogEntries`](#c_questloggetnumquestlogentries) · [`GetNumQuestObjectives`](#c_questloggetnumquestobjectives) · [`GetNumQuestWatches`](#c_questloggetnumquestwatches) · [`GetNumWorldQuestWatches`](#c_questloggetnumworldquestwatches) · [`GetQuestAdditionalHighlights`](#c_questloggetquestadditionalhighlights) · [`GetQuestDetailsTheme`](#c_questloggetquestdetailstheme) · [`GetQuestDifficultyLevel`](#c_questloggetquestdifficultylevel) · [`GetQuestIDForLogIndex`](#c_questloggetquestidforlogindex) · [`GetQuestIDForQuestWatchIndex`](#c_questloggetquestidforquestwatchindex) · [`GetQuestIDForWorldQuestWatchIndex`](#c_questloggetquestidforworldquestwatchindex) · [`GetQuestLogMajorFactionReputationRewards`](#c_questloggetquestlogmajorfactionreputationrewards) · [`GetQuestLogPortraitGiver`](#c_questloggetquestlogportraitgiver) · [`GetQuestObjectives`](#c_questloggetquestobjectives) · [`GetQuestRewardCurrencies`](#c_questloggetquestrewardcurrencies) · [`GetQuestRewardCurrencyInfo`](#c_questloggetquestrewardcurrencyinfo) · [`GetQuestsOnMap`](#c_questloggetquestsonmap) · [`GetQuestTagInfo`](#c_questloggetquesttaginfo) · [`GetQuestTimers`](#c_questloggetquesttimers) · [`GetQuestType`](#c_questloggetquesttype) · [`GetQuestWatchType`](#c_questloggetquestwatchtype) · [`GetRequiredMoney`](#c_questloggetrequiredmoney) · [`GetSelectedQuest`](#c_questloggetselectedquest) · [`GetSuggestedGroupSize`](#c_questloggetsuggestedgroupsize) · [`GetTimeAllowed`](#c_questloggettimeallowed) · [`GetTitleForLogIndex`](#c_questloggettitleforlogindex) · [`GetTitleForQuestID`](#c_questloggettitleforquestid) · [`GetTrivialRange`](#c_questloggettrivialrange) · [`GetZoneStoryInfo`](#c_questloggetzonestoryinfo) · [`HasActiveThreats`](#c_questloghasactivethreats) · [`IsAccountQuest`](#c_questlogisaccountquest) · [`IsComplete`](#c_questlogiscomplete) · [`IsEliteQuest`](#c_questlogiselitequest) · [`IsFailed`](#c_questlogisfailed) · [`IsImportantQuest`](#c_questlogisimportantquest) · [`IsMetaQuest`](#c_questlogismetaquest) · [`IsOnMap`](#c_questlogisonmap) · [`IsOnQuest`](#c_questlogisonquest) · [`IsPushableQuest`](#c_questlogispushablequest) · [`IsQuestBounty`](#c_questlogisquestbounty) · [`IsQuestCalling`](#c_questlogisquestcalling) · [`IsQuestCriteriaForBounty`](#c_questlogisquestcriteriaforbounty) · [`IsQuestDisabledForSession`](#c_questlogisquestdisabledforsession) · [`IsQuestFlaggedCompleted`](#c_questlogisquestflaggedcompleted) · [`IsQuestFlaggedCompletedOnAccount`](#c_questlogisquestflaggedcompletedonaccount) · [`IsQuestFromContentPush`](#c_questlogisquestfromcontentpush) · [`IsQuestInvasion`](#c_questlogisquestinvasion) · [`IsQuestReplayable`](#c_questlogisquestreplayable) · [`IsQuestReplayedRecently`](#c_questlogisquestreplayedrecently) · [`IsQuestTask`](#c_questlogisquesttask) · [`IsQuestTrivial`](#c_questlogisquesttrivial) · [`IsRepeatableQuest`](#c_questlogisrepeatablequest) · [`IsThreatQuest`](#c_questlogisthreatquest) · [`IsUnitOnQuest`](#c_questlogisunitonquest) · [`IsWorldQuest`](#c_questlogisworldquest) · [`QuestCanHaveWarModeBonus`](#c_questlogquestcanhavewarmodebonus) · [`QuestContainsFirstTimeRepBonusForPlayer`](#c_questlogquestcontainsfirsttimerepbonusforplayer) · [`QuestHasQuestSessionBonus`](#c_questlogquesthasquestsessionbonus) · [`QuestHasWarModeBonus`](#c_questlogquesthaswarmodebonus) · [`QuestIgnoresAccountCompletedFiltering`](#c_questlogquestignoresaccountcompletedfiltering) · [`ReadyForTurnIn`](#c_questlogreadyforturnin) · [`RemoveQuestWatch`](#c_questlogremovequestwatch) · [`RemoveWorldQuestWatch`](#c_questlogremoveworldquestwatch) · [`RequestLoadQuestByID`](#c_questlogrequestloadquestbyid) · [`SetAbandonQuest`](#c_questlogsetabandonquest) · [`SetMapForQuestPOIs`](#c_questlogsetmapforquestpois) · [`SetSelectedQuest`](#c_questlogsetselectedquest) · [`ShouldDisplayTimeRemaining`](#c_questlogshoulddisplaytimeremaining) · [`ShouldShowQuestRewards`](#c_questlogshouldshowquestrewards) · [`SortQuestWatches`](#c_questlogsortquestwatches) · [`UnitIsRelatedToActiveQuest`](#c_questlogunitisrelatedtoactivequest) · [`UpdateCampaignHeaders`](#c_questlogupdatecampaignheaders)

**Events:** [`QUESTLINE_UPDATE`](events-2.md#questline_update) · [`QUEST_ACCEPTED`](events-2.md#quest_accepted) · [`QUEST_AUTOCOMPLETE`](events-2.md#quest_autocomplete) · [`QUEST_COMPLETE`](events-2.md#quest_complete) · [`QUEST_DATA_LOAD_RESULT`](events-2.md#quest_data_load_result) · [`QUEST_DETAIL`](events-2.md#quest_detail) · [`QUEST_LOG_CRITERIA_UPDATE`](events-2.md#quest_log_criteria_update) · [`QUEST_LOG_UPDATE`](events-2.md#quest_log_update) · [`QUEST_POI_UPDATE`](events-2.md#quest_poi_update) · [`QUEST_REMOVED`](events-2.md#quest_removed) · [`QUEST_TURNED_IN`](events-2.md#quest_turned_in) · [`QUEST_WATCH_LIST_CHANGED`](events-2.md#quest_watch_list_changed) · [`QUEST_WATCH_UPDATE`](events-2.md#quest_watch_update) · [`TASK_PROGRESS_UPDATE`](events-2.md#task_progress_update) · [`TREASURE_PICKER_CACHE_FLUSH`](events-2.md#treasure_picker_cache_flush) · [`WAYPOINT_UPDATE`](events-2.md#waypoint_update) · [`WORLD_QUEST_COMPLETED_BY_SPELL`](events-2.md#world_quest_completed_by_spell)

**Types:** [`Enum.MapOverlayDisplayLocation`](#enummapoverlaydisplaylocation) · [`Enum.QuestFrequency`](#enumquestfrequency) · [`Enum.QuestTag`](#enumquesttag) · [`Enum.QuestWatchType`](#enumquestwatchtype) · [`Enum.WorldQuestQuality`](#enumworldquestquality) · [`QuestInfo`](#questinfo) · [`QuestObjectiveInfo`](#questobjectiveinfo) · [`QuestTagInfo`](#questtaginfo) · [`QuestTheme`](#questtheme) · [`QuestTimerInfo`](#questtimerinfo)

## Functions

### C_QuestLog.AbandonQuest

```lua
C_QuestLog.AbandonQuest()
```

### C_QuestLog.AddQuestWatch

```lua
wasWatched = C_QuestLog.AddQuestWatch(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `wasWatched` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.AddWorldQuestWatch

```lua
wasWatched = C_QuestLog.AddWorldQuestWatch(questID, watchType?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `watchType` | [`QuestWatchType`](#enumquestwatchtype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `wasWatched` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.CanAbandonQuest

```lua
canAbandon = C_QuestLog.CanAbandonQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canAbandon` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.DoesQuestAwardReputationWithFaction

```lua
awardsReputation = C_QuestLog.DoesQuestAwardReputationWithFaction(questID, targetFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `targetFactionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `awardsReputation` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetAbandonQuest

```lua
questID = C_QuestLog.GetAbandonQuest()
```

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

### C_QuestLog.GetAbandonQuestItems

```lua
itemIDs = C_QuestLog.GetAbandonQuestItems()
```

| Returns | Type | Notes |
|---|---|---|
| `itemIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing`

### C_QuestLog.GetActivePreyQuest

```lua
questID = C_QuestLog.GetActivePreyQuest()
```

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `MayReturnNothing`

### C_QuestLog.GetActiveThreatMaps

```lua
uiMapIDs = C_QuestLog.GetActiveThreatMaps()
```

| Returns | Type | Notes |
|---|---|---|
| `uiMapIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing`

### C_QuestLog.GetAllCompletedQuestIDs

```lua
quests = C_QuestLog.GetAllCompletedQuestIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `quests` | `table`&lt;`number`&gt; |  |

### C_QuestLog.GetBountiesForMapID

```lua
bounties? = C_QuestLog.GetBountiesForMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `bounties` | `table`&lt;[`BountyInfo`](types.md#bountyinfo)&gt; | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetBountySetInfoForMapID

```lua
displayLocation, lockQuestID, bountySetID, isActivitySet = C_QuestLog.GetBountySetInfoForMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `displayLocation` | [`MapOverlayDisplayLocation`](#enummapoverlaydisplaylocation) |  |
| `lockQuestID` | `number` |  |
| `bountySetID` | `number` |  |
| `isActivitySet` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetDistanceSqToQuest

```lua
distanceSq, onContinent = C_QuestLog.GetDistanceSqToQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `distanceSq` | `number` |  |
| `onContinent` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetHeaderIndexForQuest

```lua
index? = C_QuestLog.GetHeaderIndexForQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `index` | `luaIndex` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetInfo

```lua
info? = C_QuestLog.GetInfo(questLogIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`QuestInfo`](#questinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetLogIndexForQuestID

```lua
questLogIndex? = C_QuestLog.GetLogIndexForQuestID(questID)
```

Only returns a log index for actual quests, not headers

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetMapForQuestPOIs

```lua
uiMapID = C_QuestLog.GetMapForQuestPOIs()
```

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

### C_QuestLog.GetMaxNumQuests

```lua
maxNumQuests = C_QuestLog.GetMaxNumQuests()
```

This is the maximum number of quests a player can be on, including hidden quests, world quests, emissaries etc

| Returns | Type | Notes |
|---|---|---|
| `maxNumQuests` | `number` |  |

### C_QuestLog.GetMaxNumQuestsCanAccept

```lua
maxNumQuestsCanAccept = C_QuestLog.GetMaxNumQuestsCanAccept()
```

This is the maximum number of standard quests a player can accept. These are quests that are normally visible in the quest log.

| Returns | Type | Notes |
|---|---|---|
| `maxNumQuestsCanAccept` | `number` |  |

### C_QuestLog.GetNextWaypoint

```lua
mapID, x, y = C_QuestLog.GetNextWaypoint(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetNextWaypointForMap

```lua
x, y = C_QuestLog.GetNextWaypointForMap(questID, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetNextWaypointText

```lua
waypointText = C_QuestLog.GetNextWaypointText(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `waypointText` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetNumQuestLogEntries

```lua
numShownEntries, numQuests = C_QuestLog.GetNumQuestLogEntries()
```

| Returns | Type | Notes |
|---|---|---|
| `numShownEntries` | `number` |  |
| `numQuests` | `number` |  |

### C_QuestLog.GetNumQuestObjectives

```lua
leaderboardCount = C_QuestLog.GetNumQuestObjectives(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `leaderboardCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetNumQuestWatches

```lua
numQuestWatches = C_QuestLog.GetNumQuestWatches()
```

| Returns | Type | Notes |
|---|---|---|
| `numQuestWatches` | `number` |  |

### C_QuestLog.GetNumWorldQuestWatches

```lua
numQuestWatches = C_QuestLog.GetNumWorldQuestWatches()
```

| Returns | Type | Notes |
|---|---|---|
| `numQuestWatches` | `number` |  |

### C_QuestLog.GetQuestAdditionalHighlights

```lua
uiMapID, worldQuests, worldQuestsElite, dungeons, treasures = C_QuestLog.GetQuestAdditionalHighlights(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `worldQuests` | `bool` |  |
| `worldQuestsElite` | `bool` |  |
| `dungeons` | `bool` |  |
| `treasures` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestDetailsTheme

```lua
theme? = C_QuestLog.GetQuestDetailsTheme(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `theme` | [`QuestTheme`](#questtheme) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestDifficultyLevel

```lua
level = C_QuestLog.GetQuestDifficultyLevel(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestIDForLogIndex

```lua
questID? = C_QuestLog.GetQuestIDForLogIndex(questLogIndex)
```

Only returns a questID for actual quests, not headers

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestIDForQuestWatchIndex

```lua
questID? = C_QuestLog.GetQuestIDForQuestWatchIndex(questWatchIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questWatchIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestIDForWorldQuestWatchIndex

```lua
questID? = C_QuestLog.GetQuestIDForWorldQuestWatchIndex(questWatchIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questWatchIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestLogMajorFactionReputationRewards

```lua
reputationRewards = C_QuestLog.GetQuestLogMajorFactionReputationRewards(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `reputationRewards` | `table`&lt;[`QuestRewardReputationInfo`](types-2.md#questrewardreputationinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestLogPortraitGiver

```lua
portraitGiver, portraitGiverText, portraitGiverName, portraitGiverMount, portraitGiverModelSceneID? = C_QuestLog.GetQuestLogPortraitGiver(questLogIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `portraitGiver` | `number` |  |
| `portraitGiverText` | `cstring` |  |
| `portraitGiverName` | `cstring` |  |
| `portraitGiverMount` | `number` |  |
| `portraitGiverModelSceneID` | `number` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestObjectives

```lua
objectives = C_QuestLog.GetQuestObjectives(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `objectives` | `table`&lt;[`QuestObjectiveInfo`](#questobjectiveinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestRewardCurrencies

```lua
questRewardCurrencies = C_QuestLog.GetQuestRewardCurrencies(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questRewardCurrencies` | `table`&lt;[`QuestRewardCurrencyInfo`](types-2.md#questrewardcurrencyinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestRewardCurrencyInfo

```lua
questRewardCurrencyInfo? = C_QuestLog.GetQuestRewardCurrencyInfo(questID, currencyIndex, isChoice)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `currencyIndex` | `luaIndex` |  |
| `isChoice` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `questRewardCurrencyInfo` | [`QuestRewardCurrencyInfo`](types-2.md#questrewardcurrencyinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestsOnMap

```lua
quests = C_QuestLog.GetQuestsOnMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `quests` | `table`&lt;[`QuestPOIMapInfo`](types-2.md#questpoimapinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestTagInfo

```lua
info? = C_QuestLog.GetQuestTagInfo(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`QuestTagInfo`](#questtaginfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestTimers

```lua
questTimers = C_QuestLog.GetQuestTimers()
```

| Returns | Type | Notes |
|---|---|---|
| `questTimers` | `table`&lt;[`QuestTimerInfo`](#questtimerinfo)&gt; |  |

### C_QuestLog.GetQuestType

```lua
questType? = C_QuestLog.GetQuestType(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questType` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestWatchType

```lua
watchType? = C_QuestLog.GetQuestWatchType(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `watchType` | [`QuestWatchType`](#enumquestwatchtype) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetRequiredMoney

```lua
requiredMoney = C_QuestLog.GetRequiredMoney(questID?)
```

Uses the selected quest if no questID is provided

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `requiredMoney` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetSelectedQuest

```lua
questID = C_QuestLog.GetSelectedQuest()
```

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

### C_QuestLog.GetSuggestedGroupSize

```lua
suggestedGroupSize = C_QuestLog.GetSuggestedGroupSize(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `suggestedGroupSize` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetTimeAllowed

```lua
totalTime, elapsedTime = C_QuestLog.GetTimeAllowed(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `totalTime` | `number` |  |
| `elapsedTime` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetTitleForLogIndex

```lua
title? = C_QuestLog.GetTitleForLogIndex(questLogIndex)
```

Returns a valid title for anything that is in the quest log.

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `title` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetTitleForQuestID

```lua
title? = C_QuestLog.GetTitleForQuestID(questID)
```

Only returns a valid title for quests, header titles cannot be discovered using this.

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `title` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetTrivialRange

```lua
range = C_QuestLog.GetTrivialRange()
```

| Returns | Type | Notes |
|---|---|---|
| `range` | `number` |  |

### C_QuestLog.GetZoneStoryInfo

```lua
achievementID, storyMapID = C_QuestLog.GetZoneStoryInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `storyMapID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.HasActiveThreats

```lua
hasActiveThreats = C_QuestLog.HasActiveThreats()
```

| Returns | Type | Notes |
|---|---|---|
| `hasActiveThreats` | `bool` |  |

### C_QuestLog.IsAccountQuest

```lua
isAccountQuest = C_QuestLog.IsAccountQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAccountQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsComplete

```lua
isComplete = C_QuestLog.IsComplete(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isComplete` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsEliteQuest

```lua
isEliteQuest = C_QuestLog.IsEliteQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEliteQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsFailed

```lua
isFailed = C_QuestLog.IsFailed(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFailed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsImportantQuest

```lua
isImportant = C_QuestLog.IsImportantQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isImportant` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsMetaQuest

```lua
isMeta = C_QuestLog.IsMetaQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isMeta` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsOnMap

```lua
onMap, hasLocalPOI = C_QuestLog.IsOnMap(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `onMap` | `bool` |  |
| `hasLocalPOI` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsOnQuest

```lua
isOnQuest = C_QuestLog.IsOnQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isOnQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsPushableQuest

```lua
isPushable = C_QuestLog.IsPushableQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPushable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestBounty

```lua
isBounty = C_QuestLog.IsQuestBounty(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isBounty` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestCalling

```lua
isCalling = C_QuestLog.IsQuestCalling(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCalling` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestCriteriaForBounty

```lua
isCriteriaForBounty = C_QuestLog.IsQuestCriteriaForBounty(questID, bountyQuestID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `bountyQuestID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCriteriaForBounty` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestDisabledForSession

```lua
isDisabled = C_QuestLog.IsQuestDisabledForSession(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestFlaggedCompleted

```lua
isCompleted = C_QuestLog.IsQuestFlaggedCompleted(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCompleted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestFlaggedCompletedOnAccount

```lua
isCompletedOnAccount = C_QuestLog.IsQuestFlaggedCompletedOnAccount(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCompletedOnAccount` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestFromContentPush

```lua
isFromContentPush = C_QuestLog.IsQuestFromContentPush(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFromContentPush` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestInvasion

```lua
isInvasion = C_QuestLog.IsQuestInvasion(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isInvasion` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestReplayable

```lua
isReplayable = C_QuestLog.IsQuestReplayable(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isReplayable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestReplayedRecently

```lua
recentlyReplayed = C_QuestLog.IsQuestReplayedRecently(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `recentlyReplayed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestTask

```lua
isTask = C_QuestLog.IsQuestTask(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTask` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestTrivial

```lua
isTrivial = C_QuestLog.IsQuestTrivial(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTrivial` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsRepeatableQuest

```lua
isRepeatable = C_QuestLog.IsRepeatableQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRepeatable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsThreatQuest

```lua
isThreat = C_QuestLog.IsThreatQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isThreat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsUnitOnQuest

```lua
isOnQuest = C_QuestLog.IsUnitOnQuest(unit, questID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isOnQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsWorldQuest

```lua
isWorldQuest = C_QuestLog.IsWorldQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isWorldQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestCanHaveWarModeBonus

```lua
hasBonus = C_QuestLog.QuestCanHaveWarModeBonus(questID)
```

Tests whether a quest is eligible for warmode bonuses (e.g. most world quests, some daily quests

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasBonus` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestContainsFirstTimeRepBonusForPlayer

```lua
questContainsFirstTimeRepBonusForPlayer = C_QuestLog.QuestContainsFirstTimeRepBonusForPlayer(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questContainsFirstTimeRepBonusForPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestHasQuestSessionBonus

```lua
hasBonus = C_QuestLog.QuestHasQuestSessionBonus(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasBonus` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestHasWarModeBonus

```lua
hasBonus = C_QuestLog.QuestHasWarModeBonus(questID)
```

Tests whether a quest in the player's quest log that is eligible for warmode bonuses (see 'QuestCanHaveWarModeBOnus') has been completed in warmode (including accepting it)

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasBonus` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestIgnoresAccountCompletedFiltering

```lua
questIgnoresAccountCompletedFiltering = C_QuestLog.QuestIgnoresAccountCompletedFiltering(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questIgnoresAccountCompletedFiltering` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.ReadyForTurnIn

```lua
readyForTurnIn? = C_QuestLog.ReadyForTurnIn(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `readyForTurnIn` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.RemoveQuestWatch

```lua
wasRemoved = C_QuestLog.RemoveQuestWatch(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `wasRemoved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.RemoveWorldQuestWatch

```lua
wasRemoved = C_QuestLog.RemoveWorldQuestWatch(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `wasRemoved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.RequestLoadQuestByID

```lua
C_QuestLog.RequestLoadQuestByID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.SetAbandonQuest

```lua
C_QuestLog.SetAbandonQuest()
```

### C_QuestLog.SetMapForQuestPOIs

```lua
C_QuestLog.SetMapForQuestPOIs(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.SetSelectedQuest

```lua
C_QuestLog.SetSelectedQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.ShouldDisplayTimeRemaining

```lua
displayTimeRemaining = C_QuestLog.ShouldDisplayTimeRemaining(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `displayTimeRemaining` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.ShouldShowQuestRewards

```lua
shouldShow = C_QuestLog.ShouldShowQuestRewards(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.SortQuestWatches

```lua
C_QuestLog.SortQuestWatches()
```

### C_QuestLog.UnitIsRelatedToActiveQuest

```lua
isRelatedToActiveQuest = C_QuestLog.UnitIsRelatedToActiveQuest(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRelatedToActiveQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.UpdateCampaignHeaders

```lua
C_QuestLog.UpdateCampaignHeaders()
```

## Types

### Enum.MapOverlayDisplayLocation

Enumeration · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `BottomLeft` | `1` |  |
| `TopLeft` | `2` |  |
| `BottomRight` | `3` |  |
| `TopRight` | `4` |  |
| `Hidden` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.QuestFrequency

Enumeration · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `Daily` | `1` |  |
| `Weekly` | `2` |  |
| `ResetByScheduler` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.QuestTag

Enumeration · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Group` | `1` |  |
| `PvP` | `41` |  |
| `Raid` | `62` |  |
| `Dungeon` | `81` |  |
| `Legendary` | `83` |  |
| `Heroic` | `85` |  |
| `Raid10` | `88` |  |
| `Raid25` | `89` |  |
| `Scenario` | `98` |  |
| `Account` | `102` |  |
| `CombatAlly` | `266` |  |
| `Delve` | `288` |  |

NumValues 12, MinValue 1, MaxValue 288

### Enum.QuestWatchType

Enumeration · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Automatic` | `0` |  |
| `Manual` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.WorldQuestQuality

Enumeration · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Common` | `0` |  |
| `Rare` | `1` |  |
| `Epic` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### QuestInfo

Structure · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `questLogIndex` | `luaIndex` |  |
| `questID` | `number` |  |
| `campaignID` | `number` | nilable |
| `level` | `number` |  |
| `difficultyLevel` | `number` |  |
| `suggestedGroup` | `number` |  |
| `frequency` | [`QuestFrequency`](#enumquestfrequency) | nilable |
| `isHeader` | `bool` |  |
| `useMinimalHeader` | `bool` |  |
| `sortAsNormalQuest` | `bool` |  |
| `isCollapsed` | `bool` |  |
| `startEvent` | `bool` |  |
| `isTask` | `bool` |  |
| `isBounty` | `bool` |  |
| `isStory` | `bool` |  |
| `isScaling` | `bool` |  |
| `isOnMap` | `bool` |  |
| `hasLocalPOI` | `bool` |  |
| `isHidden` | `bool` |  |
| `isAutoComplete` | `bool` |  |
| `overridesSortOrder` | `bool` |  |
| `readyForTranslation` | `bool` | default `true` |
| `isInternalOnly` | `bool` |  |
| `isAbandonOnDisable` | `bool` |  |
| `headerSortKey` | `number` | nilable |
| `questClassification` | [`QuestClassification`](types.md#enumquestclassification) |  |

### QuestObjectiveInfo

Structure · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `type` | `string` |  |
| `finished` | `bool` |  |
| `numFulfilled` | `number` |  |
| `numRequired` | `number` |  |
| `objectiveType` | `QuestObjectiveType` | nilable |

### QuestTagInfo

Structure · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `tagName` | `cstring` |  |
| `tagID` | `number` |  |
| `worldQuestType` | `number` | nilable |
| `quality` | [`WorldQuestQuality`](#enumworldquestquality) | nilable |
| `tradeskillLineID` | `number` | nilable |
| `isElite` | `bool` | nilable |
| `displayExpiration` | `bool` | nilable |

### QuestTheme

Structure · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `background` | `textureAtlas` |  |
| `seal` | `textureAtlas` |  |
| `signature` | `cstring` |  |
| `poiIcon` | `textureAtlas` |  |
| `mapPinInfo` | [`UIMapPinInfo`](types-2.md#uimappininfo) | nilable |

### QuestTimerInfo

Structure · from [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `questTimer` | `number` |  |
