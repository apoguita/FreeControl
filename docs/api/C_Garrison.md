# C_Garrison

[API index](README.md)

Namespace · 227 functions on WoW Forever, 40 documented by Blizzard

Blizzard system [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

**Functions:** [`AddFollowerToMission`](#c_garrisonaddfollowertomission) · [`AllowMissionStartAboveSoftCap`](#c_garrisonallowmissionstartabovesoftcap) · [`AreMissionFollowerRequirementsMet`](#c_garrisonaremissionfollowerrequirementsmet) · [`AssignFollowerToBuilding`](#c_garrisonassignfollowertobuilding) · [`CancelConstruction`](#c_garrisoncancelconstruction) · [`CanGenerateRecruits`](#c_garrisoncangeneraterecruits) · [`CanOpenMissionChest`](#c_garrisoncanopenmissionchest) · [`CanSetRecruitmentPreference`](#c_garrisoncansetrecruitmentpreference) · [`CanSpellTargetFollowerIDWithAddAbility`](#c_garrisoncanspelltargetfolloweridwithaddability) · [`CanUpgradeGarrison`](#c_garrisoncanupgradegarrison) · [`CastItemSpellOnFollowerAbility`](#c_garrisoncastitemspellonfollowerability) · [`CastSpellOnFollower`](#c_garrisoncastspellonfollower) · [`CastSpellOnFollowerAbility`](#c_garrisoncastspellonfollowerability) · [`CastSpellOnMission`](#c_garrisoncastspellonmission) · [`ClearCompleteTalent`](#c_garrisonclearcompletetalent) · [`CloseArchitect`](#c_garrisonclosearchitect) · [`CloseGarrisonTradeskillNPC`](#c_garrisonclosegarrisontradeskillnpc) · [`CloseMissionNPC`](#c_garrisonclosemissionnpc) · [`CloseRecruitmentNPC`](#c_garrisoncloserecruitmentnpc) · [`CloseTalentNPC`](#c_garrisonclosetalentnpc) · [`CloseTradeskillCrafter`](#c_garrisonclosetradeskillcrafter) · [`GenerateRecruits`](#c_garrisongeneraterecruits) · [`GetAllBonusAbilityEffects`](#c_garrisongetallbonusabilityeffects) · [`GetAllEncounterThreats`](#c_garrisongetallencounterthreats) · [`GetAutoCombatDamageClassValues`](#c_garrisongetautocombatdamageclassvalues) · [`GetAutoMissionBoardState`](#c_garrisongetautomissionboardstate) · [`GetAutoMissionEnvironmentEffect`](#c_garrisongetautomissionenvironmenteffect) · [`GetAutoMissionTargetingInfo`](#c_garrisongetautomissiontargetinginfo) · [`GetAutoMissionTargetingInfoForSpell`](#c_garrisongetautomissiontargetinginfoforspell) · [`GetAutoTroops`](#c_garrisongetautotroops) · [`GetAvailableMissions`](#c_garrisongetavailablemissions) · [`GetAvailableRecruits`](#c_garrisongetavailablerecruits) · [`GetBasicMissionInfo`](#c_garrisongetbasicmissioninfo) · [`GetBuffedFollowersForMission`](#c_garrisongetbuffedfollowersformission) · [`GetBuildingInfo`](#c_garrisongetbuildinginfo) · [`GetBuildingLockInfo`](#c_garrisongetbuildinglockinfo) · [`GetBuildings`](#c_garrisongetbuildings) · [`GetBuildingsForPlot`](#c_garrisongetbuildingsforplot) · [`GetBuildingsForSize`](#c_garrisongetbuildingsforsize) · [`GetBuildingSizes`](#c_garrisongetbuildingsizes) · [`GetBuildingSpecInfo`](#c_garrisongetbuildingspecinfo) · [`GetBuildingTimeRemaining`](#c_garrisongetbuildingtimeremaining) · [`GetBuildingTooltip`](#c_garrisongetbuildingtooltip) · [`GetBuildingUpgradeInfo`](#c_garrisongetbuildingupgradeinfo) · [`GetClassSpecCategoryInfo`](#c_garrisongetclassspeccategoryinfo) · [`GetCombatAllyMission`](#c_garrisongetcombatallymission) · [`GetCombatLogSpellInfo`](#c_garrisongetcombatlogspellinfo) · [`GetCompleteMissions`](#c_garrisongetcompletemissions) · [`GetCompleteTalent`](#c_garrisongetcompletetalent) · [`GetCurrencyTypes`](#c_garrisongetcurrencytypes) · [`GetCurrentCypherEquipmentLevel`](#c_garrisongetcurrentcypherequipmentlevel) · [`GetCurrentGarrTalentTreeFriendshipFactionID`](#c_garrisongetcurrentgarrtalenttreefriendshipfactionid) · [`GetCurrentGarrTalentTreeID`](#c_garrisongetcurrentgarrtalenttreeid) · [`GetCyphersToNextEquipmentLevel`](#c_garrisongetcypherstonextequipmentlevel) · [`GetFollowerAbilities`](#c_garrisongetfollowerabilities) · [`GetFollowerAbilityAtIndex`](#c_garrisongetfollowerabilityatindex) · [`GetFollowerAbilityAtIndexByID`](#c_garrisongetfollowerabilityatindexbyid) · [`GetFollowerAbilityCounterMechanicInfo`](#c_garrisongetfollowerabilitycountermechanicinfo) · [`GetFollowerAbilityCountersForMechanicTypes`](#c_garrisongetfollowerabilitycountersformechanictypes) · [`GetFollowerAbilityDescription`](#c_garrisongetfollowerabilitydescription) · [`GetFollowerAbilityIcon`](#c_garrisongetfollowerabilityicon) · [`GetFollowerAbilityInfo`](#c_garrisongetfollowerabilityinfo) · [`GetFollowerAbilityIsTrait`](#c_garrisongetfollowerabilityistrait) · [`GetFollowerAbilityLink`](#c_garrisongetfollowerabilitylink) · [`GetFollowerAbilityName`](#c_garrisongetfollowerabilityname) · [`GetFollowerActivationCost`](#c_garrisongetfolloweractivationcost) · [`GetFollowerAutoCombatSpells`](#c_garrisongetfollowerautocombatspells) · [`GetFollowerAutoCombatStats`](#c_garrisongetfollowerautocombatstats) · [`GetFollowerBiasForMission`](#c_garrisongetfollowerbiasformission) · [`GetFollowerClassSpec`](#c_garrisongetfollowerclassspec) · [`GetFollowerClassSpecAtlas`](#c_garrisongetfollowerclassspecatlas) · [`GetFollowerClassSpecByID`](#c_garrisongetfollowerclassspecbyid) · [`GetFollowerClassSpecName`](#c_garrisongetfollowerclassspecname) · [`GetFollowerDisplayID`](#c_garrisongetfollowerdisplayid) · [`GetFollowerInfo`](#c_garrisongetfollowerinfo) · [`GetFollowerInfoForBuilding`](#c_garrisongetfollowerinfoforbuilding) · [`GetFollowerIsTroop`](#c_garrisongetfolloweristroop) · [`GetFollowerItemLevelAverage`](#c_garrisongetfolloweritemlevelaverage) · [`GetFollowerItems`](#c_garrisongetfolloweritems) · [`GetFollowerLevel`](#c_garrisongetfollowerlevel) · [`GetFollowerLevelXP`](#c_garrisongetfollowerlevelxp) · [`GetFollowerLink`](#c_garrisongetfollowerlink) · [`GetFollowerLinkByID`](#c_garrisongetfollowerlinkbyid) · [`GetFollowerMissionCompleteInfo`](#c_garrisongetfollowermissioncompleteinfo) · [`GetFollowerMissionTimeLeft`](#c_garrisongetfollowermissiontimeleft) · [`GetFollowerMissionTimeLeftSeconds`](#c_garrisongetfollowermissiontimeleftseconds) · [`GetFollowerModelItems`](#c_garrisongetfollowermodelitems) · [`GetFollowerName`](#c_garrisongetfollowername) · [`GetFollowerNameByID`](#c_garrisongetfollowernamebyid) · [`GetFollowerPortraitIconID`](#c_garrisongetfollowerportraiticonid) · [`GetFollowerPortraitIconIDByID`](#c_garrisongetfollowerportraiticonidbyid) · [`GetFollowerQuality`](#c_garrisongetfollowerquality) · [`GetFollowerQualityTable`](#c_garrisongetfollowerqualitytable) · [`GetFollowerRecentlyGainedAbilityIDs`](#c_garrisongetfollowerrecentlygainedabilityids) · [`GetFollowerRecentlyGainedTraitIDs`](#c_garrisongetfollowerrecentlygainedtraitids) · [`GetFollowers`](#c_garrisongetfollowers) · [`GetFollowerShipments`](#c_garrisongetfollowershipments) · [`GetFollowerSoftCap`](#c_garrisongetfollowersoftcap) · [`GetFollowerSourceTextByID`](#c_garrisongetfollowersourcetextbyid) · [`GetFollowerSpecializationAtIndex`](#c_garrisongetfollowerspecializationatindex) · [`GetFollowersSpellsForMission`](#c_garrisongetfollowersspellsformission) · [`GetFollowerStatus`](#c_garrisongetfollowerstatus) · [`GetFollowersTraitsForMission`](#c_garrisongetfollowerstraitsformission) · [`GetFollowerTraitAtIndex`](#c_garrisongetfollowertraitatindex) · [`GetFollowerTraitAtIndexByID`](#c_garrisongetfollowertraitatindexbyid) · [`GetFollowerTypeByID`](#c_garrisongetfollowertypebyid) · [`GetFollowerTypeByMissionID`](#c_garrisongetfollowertypebymissionid) · [`GetFollowerUnderBiasReason`](#c_garrisongetfollowerunderbiasreason) · [`GetFollowerXP`](#c_garrisongetfollowerxp) · [`GetFollowerXPTable`](#c_garrisongetfollowerxptable) · [`GetFollowerZoneSupportAbilities`](#c_garrisongetfollowerzonesupportabilities) · [`GetGarrisonInfo`](#c_garrisongetgarrisoninfo) · [`GetGarrisonPlotsInstancesForMap`](#c_garrisongetgarrisonplotsinstancesformap) · [`GetGarrisonTalentTreeCurrencyTypes`](#c_garrisongetgarrisontalenttreecurrencytypes) · [`GetGarrisonTalentTreeType`](#c_garrisongetgarrisontalenttreetype) · [`GetGarrisonUpgradeCost`](#c_garrisongetgarrisonupgradecost) · [`GetInProgressMissions`](#c_garrisongetinprogressmissions) · [`GetLandingPageGarrisonType`](#c_garrisongetlandingpagegarrisontype) · [`GetLandingPageItems`](#c_garrisongetlandingpageitems) · [`GetLandingPageShipmentCount`](#c_garrisongetlandingpageshipmentcount) · [`GetLandingPageShipmentInfo`](#c_garrisongetlandingpageshipmentinfo) · [`GetLandingPageShipmentInfoByContainerID`](#c_garrisongetlandingpageshipmentinfobycontainerid) · [`GetLooseShipments`](#c_garrisongetlooseshipments) · [`GetMaxCypherEquipmentLevel`](#c_garrisongetmaxcypherequipmentlevel) · [`GetMissionBonusAbilityEffects`](#c_garrisongetmissionbonusabilityeffects) · [`GetMissionCompleteEncounters`](#c_garrisongetmissioncompleteencounters) · [`GetMissionCost`](#c_garrisongetmissioncost) · [`GetMissionDeploymentInfo`](#c_garrisongetmissiondeploymentinfo) · [`GetMissionDisplayIDs`](#c_garrisongetmissiondisplayids) · [`GetMissionEncounterIconInfo`](#c_garrisongetmissionencountericoninfo) · [`GetMissionLink`](#c_garrisongetmissionlink) · [`GetMissionMaxFollowers`](#c_garrisongetmissionmaxfollowers) · [`GetMissionName`](#c_garrisongetmissionname) · [`GetMissionRewardInfo`](#c_garrisongetmissionrewardinfo) · [`GetMissionSuccessChance`](#c_garrisongetmissionsuccesschance) · [`GetMissionTexture`](#c_garrisongetmissiontexture) · [`GetMissionTimes`](#c_garrisongetmissiontimes) · [`GetMissionUncounteredMechanics`](#c_garrisongetmissionuncounteredmechanics) · [`GetNumActiveFollowers`](#c_garrisongetnumactivefollowers) · [`GetNumFollowerActivationsRemaining`](#c_garrisongetnumfolloweractivationsremaining) · [`GetNumFollowerDailyActivations`](#c_garrisongetnumfollowerdailyactivations) · [`GetNumFollowers`](#c_garrisongetnumfollowers) · [`GetNumFollowersForMechanic`](#c_garrisongetnumfollowersformechanic) · [`GetNumFollowersOnMission`](#c_garrisongetnumfollowersonmission) · [`GetNumPendingShipments`](#c_garrisongetnumpendingshipments) · [`GetNumShipmentCurrencies`](#c_garrisongetnumshipmentcurrencies) · [`GetNumShipmentReagents`](#c_garrisongetnumshipmentreagents) · [`GetOwnedBuildingInfo`](#c_garrisongetownedbuildinginfo) · [`GetOwnedBuildingInfoAbbrev`](#c_garrisongetownedbuildinginfoabbrev) · [`GetPartyBuffs`](#c_garrisongetpartybuffs) · [`GetPartyMentorLevels`](#c_garrisongetpartymentorlevels) · [`GetPartyMissionInfo`](#c_garrisongetpartymissioninfo) · [`GetPendingShipmentInfo`](#c_garrisongetpendingshipmentinfo) · [`GetPlots`](#c_garrisongetplots) · [`GetPlotsForBuilding`](#c_garrisongetplotsforbuilding) · [`GetPossibleFollowersForBuilding`](#c_garrisongetpossiblefollowersforbuilding) · [`GetRecruitAbilities`](#c_garrisongetrecruitabilities) · [`GetRecruiterAbilityCategories`](#c_garrisongetrecruiterabilitycategories) · [`GetRecruiterAbilityList`](#c_garrisongetrecruiterabilitylist) · [`GetRecruitmentPreferences`](#c_garrisongetrecruitmentpreferences) · [`GetShipDeathAnimInfo`](#c_garrisongetshipdeathaniminfo) · [`GetShipmentContainerInfo`](#c_garrisongetshipmentcontainerinfo) · [`GetShipmentItemInfo`](#c_garrisongetshipmentiteminfo) · [`GetShipmentReagentCurrencyInfo`](#c_garrisongetshipmentreagentcurrencyinfo) · [`GetShipmentReagentInfo`](#c_garrisongetshipmentreagentinfo) · [`GetShipmentReagentItemLink`](#c_garrisongetshipmentreagentitemlink) · [`GetSpecChangeCost`](#c_garrisongetspecchangecost) · [`GetTabForPlot`](#c_garrisongettabforplot) · [`GetTalentInfo`](#c_garrisongettalentinfo) · [`GetTalentPointsSpentInTalentTree`](#c_garrisongettalentpointsspentintalenttree) · [`GetTalentTreeIDsByClassID`](#c_garrisongettalenttreeidsbyclassid) · [`GetTalentTreeInfo`](#c_garrisongettalenttreeinfo) · [`GetTalentTreeResetInfo`](#c_garrisongettalenttreeresetinfo) · [`GetTalentTreeTalentPointResearchInfo`](#c_garrisongettalenttreetalentpointresearchinfo) · [`GetTalentUnlockWorldQuest`](#c_garrisongettalentunlockworldquest) · [`HasAdventures`](#c_garrisonhasadventures) · [`HasGarrison`](#c_garrisonhasgarrison) · [`HasShipyard`](#c_garrisonhasshipyard) · [`IsAboveFollowerSoftCap`](#c_garrisonisabovefollowersoftcap) · [`IsAtGarrisonMissionNPC`](#c_garrisonisatgarrisonmissionnpc) · [`IsEnvironmentCountered`](#c_garrisonisenvironmentcountered) · [`IsFollowerCollected`](#c_garrisonisfollowercollected) · [`IsFollowerOnCompletedMission`](#c_garrisonisfolloweroncompletedmission) · [`IsInvasionAvailable`](#c_garrisonisinvasionavailable) · [`IsLandingPageMinimapButtonVisible`](#c_garrisonislandingpageminimapbuttonvisible) · [`IsMechanicFullyCountered`](#c_garrisonismechanicfullycountered) · [`IsOnGarrisonMap`](#c_garrisonisongarrisonmap) · [`IsOnShipmentQuestForNPC`](#c_garrisonisonshipmentquestfornpc) · [`IsOnShipyardMap`](#c_garrisonisonshipyardmap) · [`IsPlayerInGarrison`](#c_garrisonisplayeringarrison) · [`IsTalentConditionMet`](#c_garrisonistalentconditionmet) · [`IsUsingPartyGarrison`](#c_garrisonisusingpartygarrison) · [`IsVisitGarrisonAvailable`](#c_garrisonisvisitgarrisonavailable) · [`MarkMissionComplete`](#c_garrisonmarkmissioncomplete) · [`MissionBonusRoll`](#c_garrisonmissionbonusroll) · [`PlaceBuilding`](#c_garrisonplacebuilding) · [`RecruitFollower`](#c_garrisonrecruitfollower) · [`RegenerateCombatLog`](#c_garrisonregeneratecombatlog) · [`RemoveFollower`](#c_garrisonremovefollower) · [`RemoveFollowerFromBuilding`](#c_garrisonremovefollowerfrombuilding) · [`RemoveFollowerFromMission`](#c_garrisonremovefollowerfrommission) · [`RenameFollower`](#c_garrisonrenamefollower) · [`RequestClassSpecCategoryInfo`](#c_garrisonrequestclassspeccategoryinfo) · [`RequestGarrisonUpgradeable`](#c_garrisonrequestgarrisonupgradeable) · [`RequestLandingPageShipmentInfo`](#c_garrisonrequestlandingpageshipmentinfo) · [`RequestShipmentCreation`](#c_garrisonrequestshipmentcreation) · [`RequestShipmentInfo`](#c_garrisonrequestshipmentinfo) · [`ResearchTalent`](#c_garrisonresearchtalent) · [`RushHealAllFollowers`](#c_garrisonrushhealallfollowers) · [`RushHealFollower`](#c_garrisonrushhealfollower) · [`SearchForFollower`](#c_garrisonsearchforfollower) · [`SetAutoCombatSpellFastForward`](#c_garrisonsetautocombatspellfastforward) · [`SetBuildingActive`](#c_garrisonsetbuildingactive) · [`SetBuildingSpecialization`](#c_garrisonsetbuildingspecialization) · [`SetFollowerFavorite`](#c_garrisonsetfollowerfavorite) · [`SetFollowerInactive`](#c_garrisonsetfollowerinactive) · [`SetRecruitmentPreferences`](#c_garrisonsetrecruitmentpreferences) · [`SetUsingPartyGarrison`](#c_garrisonsetusingpartygarrison) · [`ShouldShowMapTab`](#c_garrisonshouldshowmaptab) · [`ShowFollowerNameInErrorMessage`](#c_garrisonshowfollowernameinerrormessage) · [`StartMission`](#c_garrisonstartmission) · [`SwapBuildings`](#c_garrisonswapbuildings) · [`TargetSpellHasFollowerItemLevelUpgrade`](#c_garrisontargetspellhasfolloweritemlevelupgrade) · [`TargetSpellHasFollowerReroll`](#c_garrisontargetspellhasfollowerreroll) · [`TargetSpellHasFollowerTemporaryAbility`](#c_garrisontargetspellhasfollowertemporaryability) · [`UpgradeBuilding`](#c_garrisonupgradebuilding) · [`UpgradeGarrison`](#c_garrisonupgradegarrison)

**Events:** [`GARRISON_ARCHITECT_CLOSED`](events-1.md#garrison_architect_closed) · [`GARRISON_ARCHITECT_OPENED`](events-1.md#garrison_architect_opened) · [`GARRISON_BUILDING_ACTIVATABLE`](events-1.md#garrison_building_activatable) · [`GARRISON_BUILDING_ACTIVATED`](events-1.md#garrison_building_activated) · [`GARRISON_BUILDING_ERROR`](events-1.md#garrison_building_error) · [`GARRISON_BUILDING_LIST_UPDATE`](events-1.md#garrison_building_list_update) · [`GARRISON_BUILDING_PLACED`](events-1.md#garrison_building_placed) · [`GARRISON_BUILDING_REMOVED`](events-1.md#garrison_building_removed) · [`GARRISON_BUILDING_UPDATE`](events-1.md#garrison_building_update) · [`GARRISON_FOLLOWER_ADDED`](events-1.md#garrison_follower_added) · [`GARRISON_FOLLOWER_CATEGORIES_UPDATED`](events-1.md#garrison_follower_categories_updated) · [`GARRISON_FOLLOWER_DURABILITY_CHANGED`](events-1.md#garrison_follower_durability_changed) · [`GARRISON_FOLLOWER_HEALED`](events-1.md#garrison_follower_healed) · [`GARRISON_FOLLOWER_LIST_UPDATE`](events-1.md#garrison_follower_list_update) · [`GARRISON_FOLLOWER_REMOVED`](events-1.md#garrison_follower_removed) · [`GARRISON_FOLLOWER_UPGRADED`](events-1.md#garrison_follower_upgraded) · [`GARRISON_FOLLOWER_XP_CHANGED`](events-1.md#garrison_follower_xp_changed) · [`GARRISON_HIDE_LANDING_PAGE`](events-1.md#garrison_hide_landing_page) · [`GARRISON_INVASION_AVAILABLE`](events-1.md#garrison_invasion_available) · [`GARRISON_INVASION_UNAVAILABLE`](events-1.md#garrison_invasion_unavailable) · [`GARRISON_LANDINGPAGE_SHIPMENTS`](events-1.md#garrison_landingpage_shipments) · [`GARRISON_MISSION_AREA_BONUS_ADDED`](events-1.md#garrison_mission_area_bonus_added) · [`GARRISON_MISSION_BONUS_ROLL_COMPLETE`](events-1.md#garrison_mission_bonus_roll_complete) · [`GARRISON_MISSION_COMPLETE_RESPONSE`](events-1.md#garrison_mission_complete_response) · [`GARRISON_MISSION_FINISHED`](events-1.md#garrison_mission_finished) · [`GARRISON_MISSION_LIST_UPDATE`](events-1.md#garrison_mission_list_update) · [`GARRISON_MISSION_NPC_CLOSED`](events-1.md#garrison_mission_npc_closed) · [`GARRISON_MISSION_NPC_OPENED`](events-1.md#garrison_mission_npc_opened) · [`GARRISON_MISSION_REWARD_INFO`](events-1.md#garrison_mission_reward_info) · [`GARRISON_MISSION_STARTED`](events-1.md#garrison_mission_started) · [`GARRISON_MONUMENT_CLOSE_UI`](events-1.md#garrison_monument_close_ui) · [`GARRISON_MONUMENT_LIST_LOADED`](events-1.md#garrison_monument_list_loaded) · [`GARRISON_MONUMENT_REPLACED`](events-1.md#garrison_monument_replaced) · [`GARRISON_MONUMENT_SELECTED_TROPHY_ID_LOADED`](events-1.md#garrison_monument_selected_trophy_id_loaded) · [`GARRISON_MONUMENT_SHOW_UI`](events-1.md#garrison_monument_show_ui) · [`GARRISON_RANDOM_MISSION_ADDED`](events-1.md#garrison_random_mission_added) · [`GARRISON_RECALL_PORTAL_LAST_USED_TIME`](events-1.md#garrison_recall_portal_last_used_time) · [`GARRISON_RECALL_PORTAL_USED`](events-1.md#garrison_recall_portal_used) · [`GARRISON_RECRUITMENT_FOLLOWERS_GENERATED`](events-1.md#garrison_recruitment_followers_generated) · [`GARRISON_RECRUITMENT_NPC_CLOSED`](events-1.md#garrison_recruitment_npc_closed) · [`GARRISON_RECRUITMENT_NPC_OPENED`](events-1.md#garrison_recruitment_npc_opened) · [`GARRISON_RECRUITMENT_READY`](events-1.md#garrison_recruitment_ready) · [`GARRISON_RECRUIT_FOLLOWER_RESULT`](events-1.md#garrison_recruit_follower_result) · [`GARRISON_SHIPMENT_RECEIVED`](events-1.md#garrison_shipment_received) · [`GARRISON_SHIPYARD_NPC_CLOSED`](events-1.md#garrison_shipyard_npc_closed) · [`GARRISON_SHIPYARD_NPC_OPENED`](events-1.md#garrison_shipyard_npc_opened) · [`GARRISON_SHOW_LANDING_PAGE`](events-1.md#garrison_show_landing_page) · [`GARRISON_SPEC_GROUPS_CLEARED`](events-1.md#garrison_spec_groups_cleared) · [`GARRISON_SPEC_GROUP_UPDATED`](events-1.md#garrison_spec_group_updated) · [`GARRISON_TALENT_COMPLETE`](events-1.md#garrison_talent_complete) · [`GARRISON_TALENT_EVENT_UPDATE`](events-1.md#garrison_talent_event_update) · [`GARRISON_TALENT_NPC_CLOSED`](events-1.md#garrison_talent_npc_closed) · [`GARRISON_TALENT_NPC_OPENED`](events-1.md#garrison_talent_npc_opened) · [`GARRISON_TALENT_RESEARCH_STARTED`](events-1.md#garrison_talent_research_started) · [`GARRISON_TALENT_UNLOCKS_RESULT`](events-1.md#garrison_talent_unlocks_result) · [`GARRISON_TALENT_UPDATE`](events-1.md#garrison_talent_update) · [`GARRISON_TRADESKILL_NPC_CLOSED`](events-1.md#garrison_tradeskill_npc_closed) · [`GARRISON_UPDATE`](events-1.md#garrison_update) · [`GARRISON_UPGRADEABLE_RESULT`](events-1.md#garrison_upgradeable_result) · [`GARRISON_USE_PARTY_GARRISON_CHANGED`](events-1.md#garrison_use_party_garrison_changed) · [`SHIPMENT_CRAFTER_CLOSED`](events-2.md#shipment_crafter_closed) · [`SHIPMENT_CRAFTER_INFO`](events-2.md#shipment_crafter_info) · [`SHIPMENT_CRAFTER_OPENED`](events-2.md#shipment_crafter_opened) · [`SHIPMENT_CRAFTER_REAGENT_UPDATE`](events-2.md#shipment_crafter_reagent_update) · [`SHIPMENT_UPDATE`](events-2.md#shipment_update)

**Types:** [`AutoCombatDamageClassString`](#autocombatdamageclassstring) · [`AutoCombatResult`](#autocombatresult) · [`AutoCombatSpellInfo`](#autocombatspellinfo) · [`AutoCombatTroopInfo`](#autocombattroopinfo) · [`AutoMissionCombatEventInfo`](#automissioncombateventinfo) · [`AutoMissionEnvironmentEffect`](#automissionenvironmenteffect) · [`AutoMissionEvent`](#automissionevent) · [`AutoMissionRound`](#automissionround) · [`AutoMissionTargetingInfo`](#automissiontargetinginfo) · [`FollowerAutoCombatStatsInfo`](#followerautocombatstatsinfo) · [`FollowerDisplayID`](#followerdisplayid) · [`FollowerMissionCompleteInfo`](#followermissioncompleteinfo) · [`GarrisonAbilityCounterInfo`](#garrisonabilitycounterinfo) · [`GarrisonAbilityInfo`](#garrisonabilityinfo) · [`GarrisonEnemyEncounterInfo`](#garrisonenemyencounterinfo) · [`GarrisonFollowerDeathInfo`](#garrisonfollowerdeathinfo) · [`GarrisonMechanicInfo`](#garrisonmechanicinfo) · [`GarrisonPlotInstanceMapInfo`](#garrisonplotinstancemapinfo) · [`MissionDeploymentInfo`](#missiondeploymentinfo) · [`MissionEncounterIconInfo`](#missionencountericoninfo)

## Functions

### C_Garrison.AddFollowerToMission

```lua
followerAdded = C_Garrison.AddFollowerToMission(missionID, followerID, boardIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `followerID` | `GarrisonFollower` |  |
| `boardIndex` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `followerAdded` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.AllowMissionStartAboveSoftCap

```lua
C_Garrison.AllowMissionStartAboveSoftCap(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.AreMissionFollowerRequirementsMet

```lua
C_Garrison.AreMissionFollowerRequirementsMet(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.AssignFollowerToBuilding

```lua
C_Garrison.AssignFollowerToBuilding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CancelConstruction

```lua
C_Garrison.CancelConstruction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CanGenerateRecruits

```lua
C_Garrison.CanGenerateRecruits(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CanOpenMissionChest

```lua
C_Garrison.CanOpenMissionChest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CanSetRecruitmentPreference

```lua
C_Garrison.CanSetRecruitmentPreference(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CanSpellTargetFollowerIDWithAddAbility

```lua
C_Garrison.CanSpellTargetFollowerIDWithAddAbility(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CanUpgradeGarrison

```lua
C_Garrison.CanUpgradeGarrison(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CastItemSpellOnFollowerAbility

```lua
C_Garrison.CastItemSpellOnFollowerAbility(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CastSpellOnFollower

```lua
C_Garrison.CastSpellOnFollower(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CastSpellOnFollowerAbility

```lua
C_Garrison.CastSpellOnFollowerAbility(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CastSpellOnMission

```lua
C_Garrison.CastSpellOnMission(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.ClearCompleteTalent

```lua
C_Garrison.ClearCompleteTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CloseArchitect

```lua
C_Garrison.CloseArchitect(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CloseGarrisonTradeskillNPC

```lua
C_Garrison.CloseGarrisonTradeskillNPC()
```

**Not in Blizzard's docs**

### C_Garrison.CloseMissionNPC

```lua
C_Garrison.CloseMissionNPC(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CloseRecruitmentNPC

```lua
C_Garrison.CloseRecruitmentNPC(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CloseTalentNPC

```lua
C_Garrison.CloseTalentNPC(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.CloseTradeskillCrafter

```lua
C_Garrison.CloseTradeskillCrafter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GenerateRecruits

```lua
C_Garrison.GenerateRecruits(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetAllBonusAbilityEffects

```lua
C_Garrison.GetAllBonusAbilityEffects(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetAllEncounterThreats

```lua
ret1 = C_Garrison.GetAllEncounterThreats()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### C_Garrison.GetAutoCombatDamageClassValues

```lua
damageClassStrings = C_Garrison.GetAutoCombatDamageClassValues()
```

| Returns | Type | Notes |
|---|---|---|
| `damageClassStrings` | `table`&lt;[`AutoCombatDamageClassString`](#autocombatdamageclassstring)&gt; |  |

### C_Garrison.GetAutoMissionBoardState

```lua
targetInfo = C_Garrison.GetAutoMissionBoardState(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `targetInfo` | `table`&lt;[`AutoMissionTargetingInfo`](#automissiontargetinginfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoMissionEnvironmentEffect

```lua
autoMissionEnvEffect? = C_Garrison.GetAutoMissionEnvironmentEffect(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `autoMissionEnvEffect` | [`AutoMissionEnvironmentEffect`](#automissionenvironmenteffect) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoMissionTargetingInfo

```lua
targetInfo = C_Garrison.GetAutoMissionTargetingInfo(missionID, followerID, casterBoardIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `followerID` | `GarrisonFollower` |  |
| `casterBoardIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `targetInfo` | `table`&lt;[`AutoMissionTargetingInfo`](#automissiontargetinginfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoMissionTargetingInfoForSpell

```lua
targetInfo = C_Garrison.GetAutoMissionTargetingInfoForSpell(missionID, autoCombatSpellID, casterBoardIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `autoCombatSpellID` | `number` |  |
| `casterBoardIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `targetInfo` | `table`&lt;[`AutoMissionTargetingInfo`](#automissiontargetinginfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoTroops

```lua
autoTroopInfo = C_Garrison.GetAutoTroops(followerType)
```

| Argument | Type | Notes |
|---|---|---|
| `followerType` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `autoTroopInfo` | `table`&lt;[`AutoCombatTroopInfo`](#autocombattroopinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAvailableMissions

```lua
C_Garrison.GetAvailableMissions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetAvailableRecruits

```lua
followers = C_Garrison.GetAvailableRecruits()
```

| Returns | Type | Notes |
|---|---|---|
| `followers` | `table` |  |

**Not in Blizzard's docs**

### C_Garrison.GetBasicMissionInfo

```lua
C_Garrison.GetBasicMissionInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuffedFollowersForMission

```lua
C_Garrison.GetBuffedFollowersForMission(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildingInfo

```lua
C_Garrison.GetBuildingInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildingLockInfo

```lua
C_Garrison.GetBuildingLockInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildings

```lua
C_Garrison.GetBuildings(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildingsForPlot

```lua
C_Garrison.GetBuildingsForPlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildingsForSize

```lua
C_Garrison.GetBuildingsForSize(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildingSizes

```lua
ret1 = C_Garrison.GetBuildingSizes()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### C_Garrison.GetBuildingSpecInfo

```lua
C_Garrison.GetBuildingSpecInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildingTimeRemaining

```lua
C_Garrison.GetBuildingTimeRemaining(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildingTooltip

```lua
C_Garrison.GetBuildingTooltip(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetBuildingUpgradeInfo

```lua
C_Garrison.GetBuildingUpgradeInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetClassSpecCategoryInfo

```lua
C_Garrison.GetClassSpecCategoryInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetCombatAllyMission

```lua
C_Garrison.GetCombatAllyMission(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetCombatLogSpellInfo

```lua
spellInfo? = C_Garrison.GetCombatLogSpellInfo(autoCombatSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `autoCombatSpellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellInfo` | [`AutoCombatSpellInfo`](#autocombatspellinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetCompleteMissions

```lua
C_Garrison.GetCompleteMissions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetCompleteTalent

```lua
C_Garrison.GetCompleteTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetCurrencyTypes

```lua
primaryCurrency, secondaryCurrency = C_Garrison.GetCurrencyTypes(garrisonType)
```

| Argument | Type | Notes |
|---|---|---|
| `garrisonType` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `primaryCurrency` | `number` |  |
| `secondaryCurrency` | `number` |  |

**Not in Blizzard's docs**

### C_Garrison.GetCurrentCypherEquipmentLevel

```lua
equipmentLevel = C_Garrison.GetCurrentCypherEquipmentLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `equipmentLevel` | `number` |  |

### C_Garrison.GetCurrentGarrTalentTreeFriendshipFactionID

```lua
currentGarrTalentTreeFriendshipFactionID? = C_Garrison.GetCurrentGarrTalentTreeFriendshipFactionID()
```

| Returns | Type | Notes |
|---|---|---|
| `currentGarrTalentTreeFriendshipFactionID` | `number` | nilable |

### C_Garrison.GetCurrentGarrTalentTreeID

```lua
currentGarrTalentTreeID? = C_Garrison.GetCurrentGarrTalentTreeID()
```

| Returns | Type | Notes |
|---|---|---|
| `currentGarrTalentTreeID` | `number` | nilable |

### C_Garrison.GetCyphersToNextEquipmentLevel

```lua
cyphersToNext? = C_Garrison.GetCyphersToNextEquipmentLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `cyphersToNext` | `number` | nilable |

### C_Garrison.GetFollowerAbilities

```lua
C_Garrison.GetFollowerAbilities(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityAtIndex

```lua
C_Garrison.GetFollowerAbilityAtIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityAtIndexByID

```lua
C_Garrison.GetFollowerAbilityAtIndexByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityCounterMechanicInfo

```lua
C_Garrison.GetFollowerAbilityCounterMechanicInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityCountersForMechanicTypes

```lua
C_Garrison.GetFollowerAbilityCountersForMechanicTypes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityDescription

```lua
C_Garrison.GetFollowerAbilityDescription(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityIcon

```lua
C_Garrison.GetFollowerAbilityIcon(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityInfo

```lua
C_Garrison.GetFollowerAbilityInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityIsTrait

```lua
C_Garrison.GetFollowerAbilityIsTrait(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityLink

```lua
C_Garrison.GetFollowerAbilityLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAbilityName

```lua
C_Garrison.GetFollowerAbilityName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerActivationCost

```lua
C_Garrison.GetFollowerActivationCost(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerAutoCombatSpells

```lua
autoCombatSpells, autoCombatAutoAttack? = C_Garrison.GetFollowerAutoCombatSpells(garrFollowerID, followerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `garrFollowerID` | `GarrisonFollower` |  |
| `followerLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `autoCombatSpells` | `table`&lt;[`AutoCombatSpellInfo`](#autocombatspellinfo)&gt; |  |
| `autoCombatAutoAttack` | [`AutoCombatSpellInfo`](#autocombatspellinfo) | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetFollowerAutoCombatStats

```lua
autoCombatInfo? = C_Garrison.GetFollowerAutoCombatStats(garrFollowerID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrFollowerID` | `GarrisonFollower` |  |

| Returns | Type | Notes |
|---|---|---|
| `autoCombatInfo` | [`FollowerAutoCombatStatsInfo`](#followerautocombatstatsinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetFollowerBiasForMission

```lua
C_Garrison.GetFollowerBiasForMission(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerClassSpec

```lua
C_Garrison.GetFollowerClassSpec(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerClassSpecAtlas

```lua
C_Garrison.GetFollowerClassSpecAtlas(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerClassSpecByID

```lua
C_Garrison.GetFollowerClassSpecByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerClassSpecName

```lua
C_Garrison.GetFollowerClassSpecName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerDisplayID

```lua
C_Garrison.GetFollowerDisplayID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerInfo

```lua
C_Garrison.GetFollowerInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerInfoForBuilding

```lua
C_Garrison.GetFollowerInfoForBuilding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerIsTroop

```lua
C_Garrison.GetFollowerIsTroop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerItemLevelAverage

```lua
C_Garrison.GetFollowerItemLevelAverage(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerItems

```lua
C_Garrison.GetFollowerItems(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerLevel

```lua
C_Garrison.GetFollowerLevel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerLevelXP

```lua
C_Garrison.GetFollowerLevelXP(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerLink

```lua
C_Garrison.GetFollowerLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerLinkByID

```lua
C_Garrison.GetFollowerLinkByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerMissionCompleteInfo

```lua
followerMissionCompleteInfo = C_Garrison.GetFollowerMissionCompleteInfo(followerID)
```

| Argument | Type | Notes |
|---|---|---|
| `followerID` | `GarrisonFollower` |  |

| Returns | Type | Notes |
|---|---|---|
| `followerMissionCompleteInfo` | [`FollowerMissionCompleteInfo`](#followermissioncompleteinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetFollowerMissionTimeLeft

```lua
C_Garrison.GetFollowerMissionTimeLeft(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerMissionTimeLeftSeconds

```lua
C_Garrison.GetFollowerMissionTimeLeftSeconds(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerModelItems

```lua
C_Garrison.GetFollowerModelItems(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerName

```lua
C_Garrison.GetFollowerName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerNameByID

```lua
C_Garrison.GetFollowerNameByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerPortraitIconID

```lua
C_Garrison.GetFollowerPortraitIconID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerPortraitIconIDByID

```lua
C_Garrison.GetFollowerPortraitIconIDByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerQuality

```lua
C_Garrison.GetFollowerQuality(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerQualityTable

```lua
C_Garrison.GetFollowerQualityTable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerRecentlyGainedAbilityIDs

```lua
C_Garrison.GetFollowerRecentlyGainedAbilityIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerRecentlyGainedTraitIDs

```lua
C_Garrison.GetFollowerRecentlyGainedTraitIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowers

```lua
ret1 = C_Garrison.GetFollowers()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### C_Garrison.GetFollowerShipments

```lua
C_Garrison.GetFollowerShipments(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerSoftCap

```lua
ret1 = C_Garrison.GetFollowerSoftCap()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_Garrison.GetFollowerSourceTextByID

```lua
C_Garrison.GetFollowerSourceTextByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerSpecializationAtIndex

```lua
C_Garrison.GetFollowerSpecializationAtIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowersSpellsForMission

```lua
C_Garrison.GetFollowersSpellsForMission(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerStatus

```lua
C_Garrison.GetFollowerStatus(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowersTraitsForMission

```lua
C_Garrison.GetFollowersTraitsForMission(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerTraitAtIndex

```lua
C_Garrison.GetFollowerTraitAtIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerTraitAtIndexByID

```lua
C_Garrison.GetFollowerTraitAtIndexByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerTypeByID

```lua
C_Garrison.GetFollowerTypeByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerTypeByMissionID

```lua
C_Garrison.GetFollowerTypeByMissionID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerUnderBiasReason

```lua
C_Garrison.GetFollowerUnderBiasReason(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerXP

```lua
C_Garrison.GetFollowerXP(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetFollowerXPTable

```lua
ret1 = C_Garrison.GetFollowerXPTable()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### C_Garrison.GetFollowerZoneSupportAbilities

```lua
C_Garrison.GetFollowerZoneSupportAbilities(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetGarrisonInfo

```lua
C_Garrison.GetGarrisonInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetGarrisonPlotsInstancesForMap

```lua
garrisonPlotInstances = C_Garrison.GetGarrisonPlotsInstancesForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `garrisonPlotInstances` | `table`&lt;[`GarrisonPlotInstanceMapInfo`](#garrisonplotinstancemapinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetGarrisonTalentTreeCurrencyTypes

```lua
garrTalentTreeCurrencyType? = C_Garrison.GetGarrisonTalentTreeCurrencyTypes(garrTalentTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `garrTalentTreeCurrencyType` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetGarrisonTalentTreeType

```lua
garrTalentTreeType = C_Garrison.GetGarrisonTalentTreeType(garrTalentTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `garrTalentTreeType` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetGarrisonUpgradeCost

```lua
C_Garrison.GetGarrisonUpgradeCost(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetInProgressMissions

```lua
ret1 = C_Garrison.GetInProgressMissions()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_Garrison.GetLandingPageGarrisonType

```lua
ret1 = C_Garrison.GetLandingPageGarrisonType()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_Garrison.GetLandingPageItems

```lua
C_Garrison.GetLandingPageItems(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetLandingPageShipmentCount

```lua
C_Garrison.GetLandingPageShipmentCount(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetLandingPageShipmentInfo

```lua
C_Garrison.GetLandingPageShipmentInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetLandingPageShipmentInfoByContainerID

```lua
C_Garrison.GetLandingPageShipmentInfoByContainerID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetLooseShipments

```lua
C_Garrison.GetLooseShipments(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMaxCypherEquipmentLevel

```lua
maxEquipmentLevel = C_Garrison.GetMaxCypherEquipmentLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `maxEquipmentLevel` | `number` |  |

### C_Garrison.GetMissionBonusAbilityEffects

```lua
C_Garrison.GetMissionBonusAbilityEffects(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionCompleteEncounters

```lua
encounters = C_Garrison.GetMissionCompleteEncounters(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `encounters` | `table`&lt;[`GarrisonEnemyEncounterInfo`](#garrisonenemyencounterinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetMissionCost

```lua
C_Garrison.GetMissionCost(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionDeploymentInfo

```lua
missionDeploymentInfo = C_Garrison.GetMissionDeploymentInfo(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `missionDeploymentInfo` | [`MissionDeploymentInfo`](#missiondeploymentinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetMissionDisplayIDs

```lua
C_Garrison.GetMissionDisplayIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionEncounterIconInfo

```lua
missionEncounterIconInfo = C_Garrison.GetMissionEncounterIconInfo(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `missionEncounterIconInfo` | [`MissionEncounterIconInfo`](#missionencountericoninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetMissionLink

```lua
C_Garrison.GetMissionLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionMaxFollowers

```lua
C_Garrison.GetMissionMaxFollowers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionName

```lua
C_Garrison.GetMissionName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionRewardInfo

```lua
C_Garrison.GetMissionRewardInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionSuccessChance

```lua
C_Garrison.GetMissionSuccessChance(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionTexture

```lua
C_Garrison.GetMissionTexture(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionTimes

```lua
C_Garrison.GetMissionTimes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetMissionUncounteredMechanics

```lua
C_Garrison.GetMissionUncounteredMechanics(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetNumActiveFollowers

```lua
C_Garrison.GetNumActiveFollowers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetNumFollowerActivationsRemaining

```lua
C_Garrison.GetNumFollowerActivationsRemaining(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetNumFollowerDailyActivations

```lua
C_Garrison.GetNumFollowerDailyActivations(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetNumFollowers

```lua
ret1 = C_Garrison.GetNumFollowers()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_Garrison.GetNumFollowersForMechanic

```lua
C_Garrison.GetNumFollowersForMechanic(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetNumFollowersOnMission

```lua
C_Garrison.GetNumFollowersOnMission(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetNumPendingShipments

```lua
C_Garrison.GetNumPendingShipments(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetNumShipmentCurrencies

```lua
C_Garrison.GetNumShipmentCurrencies(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetNumShipmentReagents

```lua
C_Garrison.GetNumShipmentReagents(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetOwnedBuildingInfo

```lua
C_Garrison.GetOwnedBuildingInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetOwnedBuildingInfoAbbrev

```lua
C_Garrison.GetOwnedBuildingInfoAbbrev(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetPartyBuffs

```lua
C_Garrison.GetPartyBuffs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetPartyMentorLevels

```lua
C_Garrison.GetPartyMentorLevels(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetPartyMissionInfo

```lua
C_Garrison.GetPartyMissionInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetPendingShipmentInfo

```lua
C_Garrison.GetPendingShipmentInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetPlots

```lua
C_Garrison.GetPlots(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetPlotsForBuilding

```lua
C_Garrison.GetPlotsForBuilding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetPossibleFollowersForBuilding

```lua
C_Garrison.GetPossibleFollowersForBuilding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetRecruitAbilities

```lua
C_Garrison.GetRecruitAbilities(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetRecruiterAbilityCategories

```lua
ret1 = C_Garrison.GetRecruiterAbilityCategories()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### C_Garrison.GetRecruiterAbilityList

```lua
C_Garrison.GetRecruiterAbilityList(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetRecruitmentPreferences

```lua
ability, name, desc, icon, id = C_Garrison.GetRecruitmentPreferences()
```

| Returns | Type | Notes |
|---|---|---|
| `ability` | `number` |  |
| `name` | `string` |  |
| `desc` | `string` |  |
| `icon` | `number` |  |
| `id` | `number` |  |

**Not in Blizzard's docs**

### C_Garrison.GetShipDeathAnimInfo

```lua
C_Garrison.GetShipDeathAnimInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetShipmentContainerInfo

```lua
C_Garrison.GetShipmentContainerInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetShipmentItemInfo

```lua
C_Garrison.GetShipmentItemInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetShipmentReagentCurrencyInfo

```lua
C_Garrison.GetShipmentReagentCurrencyInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetShipmentReagentInfo

```lua
C_Garrison.GetShipmentReagentInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetShipmentReagentItemLink

```lua
C_Garrison.GetShipmentReagentItemLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetSpecChangeCost

```lua
C_Garrison.GetSpecChangeCost(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetTabForPlot

```lua
C_Garrison.GetTabForPlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.GetTalentInfo

```lua
info = C_Garrison.GetTalentInfo(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`GarrisonTalentInfo`](types-2.md#garrisontalentinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentPointsSpentInTalentTree

```lua
talentPoints = C_Garrison.GetTalentPointsSpentInTalentTree(garrTalentTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `talentPoints` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentTreeIDsByClassID

```lua
treeIDs = C_Garrison.GetTalentTreeIDsByClassID(garrType, classID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrType` | `number` |  |
| `classID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `treeIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentTreeInfo

```lua
info = C_Garrison.GetTalentTreeInfo(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`GarrisonTalentTreeInfo`](types-2.md#garrisontalenttreeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentTreeResetInfo

```lua
goldCost, currencyCosts = C_Garrison.GetTalentTreeResetInfo(garrTalentTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `goldCost` | `number` |  |
| `currencyCosts` | `table`&lt;[`GarrisonTalentCurrencyCostInfo`](types-2.md#garrisontalentcurrencycostinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentTreeTalentPointResearchInfo

```lua
goldCost, currencyCosts, durationSecs = C_Garrison.GetTalentTreeTalentPointResearchInfo(garrTalentID, researchRank, garrTalentTreeID, talentPointIndex, isRespec)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentID` | `number` |  |
| `researchRank` | `number` |  |
| `garrTalentTreeID` | `number` |  |
| `talentPointIndex` | `number` |  |
| `isRespec` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `goldCost` | `number` |  |
| `currencyCosts` | `table`&lt;[`GarrisonTalentCurrencyCostInfo`](types-2.md#garrisontalentcurrencycostinfo)&gt; |  |
| `durationSecs` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentUnlockWorldQuest

```lua
worldQuestID = C_Garrison.GetTalentUnlockWorldQuest(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `worldQuestID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Garrison.HasAdventures

```lua
hasAdventures = C_Garrison.HasAdventures()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAdventures` | `bool` |  |

### C_Garrison.HasGarrison

```lua
C_Garrison.HasGarrison(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.HasShipyard

```lua
C_Garrison.HasShipyard(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsAboveFollowerSoftCap

```lua
C_Garrison.IsAboveFollowerSoftCap(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsAtGarrisonMissionNPC

```lua
atGarrisonMissionNPC = C_Garrison.IsAtGarrisonMissionNPC()
```

| Returns | Type | Notes |
|---|---|---|
| `atGarrisonMissionNPC` | `bool` |  |

### C_Garrison.IsEnvironmentCountered

```lua
environmentCountered = C_Garrison.IsEnvironmentCountered(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `environmentCountered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.IsFollowerCollected

```lua
C_Garrison.IsFollowerCollected(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsFollowerOnCompletedMission

```lua
followerOnCompletedMission = C_Garrison.IsFollowerOnCompletedMission(followerID)
```

| Argument | Type | Notes |
|---|---|---|
| `followerID` | `GarrisonFollower` |  |

| Returns | Type | Notes |
|---|---|---|
| `followerOnCompletedMission` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.IsInvasionAvailable

```lua
C_Garrison.IsInvasionAvailable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsLandingPageMinimapButtonVisible

```lua
isLandingPageMinimapButtonVisible = C_Garrison.IsLandingPageMinimapButtonVisible(garrType)
```

| Argument | Type | Notes |
|---|---|---|
| `garrType` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isLandingPageMinimapButtonVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.IsMechanicFullyCountered

```lua
C_Garrison.IsMechanicFullyCountered(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsOnGarrisonMap

```lua
C_Garrison.IsOnGarrisonMap(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsOnShipmentQuestForNPC

```lua
C_Garrison.IsOnShipmentQuestForNPC(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsOnShipyardMap

```lua
C_Garrison.IsOnShipyardMap(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsPlayerInGarrison

```lua
C_Garrison.IsPlayerInGarrison(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsTalentConditionMet

```lua
isMet, failureString? = C_Garrison.IsTalentConditionMet(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isMet` | `bool` |  |
| `failureString` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.IsUsingPartyGarrison

```lua
C_Garrison.IsUsingPartyGarrison(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.IsVisitGarrisonAvailable

```lua
C_Garrison.IsVisitGarrisonAvailable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.MarkMissionComplete

```lua
C_Garrison.MarkMissionComplete(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.MissionBonusRoll

```lua
C_Garrison.MissionBonusRoll(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.PlaceBuilding

```lua
C_Garrison.PlaceBuilding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RecruitFollower

```lua
C_Garrison.RecruitFollower(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RegenerateCombatLog

```lua
success = C_Garrison.RegenerateCombatLog(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.RemoveFollower

```lua
C_Garrison.RemoveFollower(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RemoveFollowerFromBuilding

```lua
C_Garrison.RemoveFollowerFromBuilding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RemoveFollowerFromMission

```lua
C_Garrison.RemoveFollowerFromMission(missionID, followerID, boardIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `followerID` | `GarrisonFollower` |  |
| `boardIndex` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.RenameFollower

```lua
C_Garrison.RenameFollower(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RequestClassSpecCategoryInfo

```lua
C_Garrison.RequestClassSpecCategoryInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RequestGarrisonUpgradeable

```lua
C_Garrison.RequestGarrisonUpgradeable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RequestLandingPageShipmentInfo

```lua
C_Garrison.RequestLandingPageShipmentInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RequestShipmentCreation

```lua
C_Garrison.RequestShipmentCreation(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RequestShipmentInfo

```lua
C_Garrison.RequestShipmentInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.ResearchTalent

```lua
C_Garrison.ResearchTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.RushHealAllFollowers

```lua
C_Garrison.RushHealAllFollowers(followerType)
```

| Argument | Type | Notes |
|---|---|---|
| `followerType` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.RushHealFollower

```lua
C_Garrison.RushHealFollower(garrFollowerID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrFollowerID` | `GarrisonFollower` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.SearchForFollower

```lua
C_Garrison.SearchForFollower(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.SetAutoCombatSpellFastForward

```lua
C_Garrison.SetAutoCombatSpellFastForward(state)
```

| Argument | Type | Notes |
|---|---|---|
| `state` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.SetBuildingActive

```lua
C_Garrison.SetBuildingActive(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.SetBuildingSpecialization

```lua
C_Garrison.SetBuildingSpecialization(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.SetFollowerFavorite

```lua
C_Garrison.SetFollowerFavorite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.SetFollowerInactive

```lua
C_Garrison.SetFollowerInactive(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.SetRecruitmentPreferences

```lua
C_Garrison.SetRecruitmentPreferences(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.SetUsingPartyGarrison

```lua
C_Garrison.SetUsingPartyGarrison(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.ShouldShowMapTab

```lua
C_Garrison.ShouldShowMapTab(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.ShowFollowerNameInErrorMessage

```lua
C_Garrison.ShowFollowerNameInErrorMessage(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.StartMission

```lua
C_Garrison.StartMission(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.SwapBuildings

```lua
C_Garrison.SwapBuildings(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.TargetSpellHasFollowerItemLevelUpgrade

```lua
C_Garrison.TargetSpellHasFollowerItemLevelUpgrade(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.TargetSpellHasFollowerReroll

```lua
C_Garrison.TargetSpellHasFollowerReroll(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.TargetSpellHasFollowerTemporaryAbility

```lua
C_Garrison.TargetSpellHasFollowerTemporaryAbility(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.UpgradeBuilding

```lua
C_Garrison.UpgradeBuilding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Garrison.UpgradeGarrison

```lua
C_Garrison.UpgradeGarrison(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

## Types

### AutoCombatDamageClassString

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `damageClassValue` | `number` |  |
| `locString` | `cstring` |  |

### AutoCombatResult

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `winner` | `bool` |  |
| `combatLog` | `table`&lt;[`AutoMissionRound`](#automissionround)&gt; |  |

### AutoCombatSpellInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `autoCombatSpellID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `cooldown` | `number` |  |
| `duration` | `number` |  |
| `schoolMask` | `number` |  |
| `previewMask` | `number` |  |
| `icon` | `fileID` |  |
| `spellTutorialFlag` | `number` |  |
| `hasThornsEffect` | `bool` |  |

### AutoCombatTroopInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `followerID` | `GarrisonFollower` |  |
| `garrFollowerID` | `GarrisonFollower` |  |
| `followerTypeID` | `number` |  |
| `displayIDs` | `table`&lt;[`FollowerDisplayID`](#followerdisplayid)&gt; |  |
| `level` | `number` |  |
| `quality` | `number` |  |
| `levelXP` | `number` |  |
| `maxXP` | `number` |  |
| `height` | `number` |  |
| `scale` | `number` |  |
| `displayScale` | `number` | nilable |
| `displayHeight` | `number` | nilable |
| `classSpec` | `number` | nilable |
| `className` | `string` | nilable |
| `flavorText` | `string` | nilable |
| `classAtlas` | `textureAtlas` |  |
| `portraitIconID` | `fileID` |  |
| `textureKit` | `textureKit` |  |
| `isTroop` | `bool` |  |
| `raceID` | `number` |  |
| `health` | `number` |  |
| `maxHealth` | `number` |  |
| `role` | `number` |  |
| `isAutoTroop` | `bool` |  |
| `isSoulbind` | `bool` |  |
| `isCollected` | `bool` |  |
| `autoCombatStats` | [`FollowerAutoCombatStatsInfo`](#followerautocombatstatsinfo) |  |

### AutoMissionCombatEventInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `boardIndex` | `number` |  |
| `oldHealth` | `number` |  |
| `newHealth` | `number` |  |
| `maxHealth` | `number` |  |
| `points` | `number` | nilable |

### AutoMissionEnvironmentEffect

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `autoCombatSpellInfo` | [`AutoCombatSpellInfo`](#autocombatspellinfo) |  |

### AutoMissionEvent

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | `number` |  |
| `spellID` | `number` |  |
| `schoolMask` | `number` |  |
| `effectIndex` | `number` |  |
| `casterBoardIndex` | `number` |  |
| `auraType` | `number` |  |
| `targetInfo` | `table`&lt;[`AutoMissionCombatEventInfo`](#automissioncombateventinfo)&gt; |  |

### AutoMissionRound

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `events` | `table`&lt;[`AutoMissionEvent`](#automissionevent)&gt; |  |

### AutoMissionTargetingInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `targetIndex` | `number` |  |
| `previewType` | `number` |  |
| `spellID` | `number` |  |
| `effectIndex` | `number` |  |

### FollowerAutoCombatStatsInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currentHealth` | `number` |  |
| `maxHealth` | `number` |  |
| `attack` | `number` |  |
| `healingTimestamp` | `time_t` |  |
| `healCost` | `number` |  |
| `minutesHealingRemaining` | `number` |  |

### FollowerDisplayID

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `followerPageScale` | `number` |  |
| `showWeapon` | `bool` |  |

### FollowerMissionCompleteInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayIDs` | `table`&lt;[`FollowerDisplayID`](#followerdisplayid)&gt; |  |
| `level` | `number` |  |
| `quality` | `number` |  |
| `currentXP` | `number` |  |
| `maxXP` | `number` |  |
| `height` | `number` |  |
| `scale` | `number` |  |
| `movementType` | `number` | nilable |
| `impactDelay` | `number` | nilable |
| `castID` | `number` | nilable |
| `castSoundID` | `number` | nilable |
| `impactID` | `number` | nilable |
| `impactSoundID` | `number` | nilable |
| `targetImpactID` | `number` | nilable |
| `targetImpactSoundID` | `number` | nilable |
| `className` | `string` | nilable |
| `classAtlas` | `textureAtlas` |  |
| `portraitIconID` | `fileID` |  |
| `textureKit` | `textureKit` |  |
| `isTroop` | `bool` |  |
| `boardIndex` | `number` |  |
| `health` | `number` |  |
| `maxHealth` | `number` |  |
| `role` | `number` |  |

### GarrisonAbilityCounterInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `cstring` |  |
| `factor` | `number` |  |
| `description` | `cstring` |  |

### GarrisonAbilityInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `icon` | `fileID` |  |
| `isTrait` | `bool` |  |
| `isSpecialization` | `bool` |  |
| `temporary` | `bool` |  |
| `category` | `string` | nilable |
| `counters` | `table`&lt;[`GarrisonAbilityCounterInfo`](#garrisonabilitycounterinfo)&gt; |  |
| `isEmptySlot` | `bool` |  |

### GarrisonEnemyEncounterInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayID` | `fileID` |  |
| `portraitFileDataID` | `fileID` |  |
| `textureKit` | `textureKit` |  |
| `scale` | `number` |  |
| `height` | `number` |  |
| `mechanics` | `table`&lt;[`GarrisonMechanicInfo`](#garrisonmechanicinfo)&gt; |  |
| `autoCombatSpells` | `table`&lt;[`AutoCombatSpellInfo`](#autocombatspellinfo)&gt; |  |
| `autoCombatAutoAttack` | [`AutoCombatSpellInfo`](#autocombatspellinfo) | nilable |
| `role` | `number` |  |
| `health` | `number` |  |
| `maxHealth` | `number` |  |
| `attack` | `number` |  |
| `boardIndex` | `number` |  |
| `isElite` | `bool` |  |

### GarrisonFollowerDeathInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `followerID` | `GarrisonFollower` |  |
| `state` | `luaIndex` |  |

### GarrisonMechanicInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `mechanicTypeID` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `cstring` |  |
| `factor` | `number` |  |
| `description` | `cstring` |  |
| `ability` | [`GarrisonAbilityInfo`](#garrisonabilityinfo) | nilable |

### GarrisonPlotInstanceMapInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `buildingPlotInstanceID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `atlasName` | `textureAtlas` |  |

### MissionDeploymentInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `location` | `cstring` |  |
| `xp` | `number` |  |
| `environment` | `string` | nilable |
| `environmentDesc` | `string` | nilable |
| `environmentTexture` | `fileID` |  |
| `locTextureKit` | `textureKit` |  |
| `isExhausting` | `bool` |  |
| `enemies` | `table`&lt;[`GarrisonEnemyEncounterInfo`](#garrisonenemyencounterinfo)&gt; |  |

### MissionEncounterIconInfo

Structure · from [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `portraitFileDataID` | `fileID` |  |
| `missionScalar` | `number` |  |
| `isElite` | `bool` |  |
| `isRare` | `bool` |  |
