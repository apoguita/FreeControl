# Blizzard Lua API on WoW Forever

**Generated file, do not edit.** Rebuild it with `python tools/make_api_docs.py` (needs Python 3 and PyYAML; downloads go to `tools/.api_cache/`, which should stay out of git; `--offline` reuses the cache).

This is a reference of what the WoW Forever client lets addon code call, built from three pinned sources:

1. **Which functions, events and CVars exist on Forever:** wowless's product data for `wowf`, [data/products/wowf](https://github.com/wowless/wowless/blob/c16e98ff75e83871553765dea4ab7674f161696d/data/products/wowf) at `c16e98ff75e83871553765dea4ab7674f161696d` (`apis.yaml`, `events.yaml`, `cvars.yaml`).
2. **Descriptions, types and flags:** Blizzard's generated API docs, [Interface/AddOns/Blizzard_APIDocumentationGenerated](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated) in Gethe/wow-ui-source at `aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16` (642 files).
3. **Secure snippet environment:** [Interface/AddOns/Blizzard_RestrictedAddOnEnvironment](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment) at the same revision (RestrictedEnvironment.lua, RestrictedFrames.lua, RestrictedExecution.lua).

Blizzard's docs describe the retail client; only functions wowless lists for Forever appear on the namespace and global pages. When both sources describe a signature, Blizzard's is shown (it has types and notes) and any disagreement with wowless's argument names is called out.

## Summary

* Functions on Forever: **7145** (5123 documented by Blizzard, 2022 not, of which 1548 have no known signature)
* Functions in Blizzard's docs that Forever does not have: **19** ([list](#documented-by-blizzard-but-not-on-forever))
* Events on Forever: **1855** (1815 documented by Blizzard); Blizzard events missing on Forever: 1
* CVars on Forever: **1785**
* Widget and object methods in Blizzard's docs (not verified on Forever): 1477

## Pages

* [Events](events.md)
* [CVars](cvars.md)
* [Secure snippets](secure-snippets.md): what restricted snippets may call
* Shared types: [`ActionUsableState` to `Enum.ReportThrottleType`](types.md) · [`Enum.ReportType` to `WorldSafeLocInfo`](types-2.md)
* Widget and object methods: [`AbbreviateConfigAPI` to `UnitHealPredictionCalculatorAPI:GetMissingHealth`](widgets.md) · [`UnitHealPredictionCalculatorAPI:GetMissingHealthPercent` to `UnitHealPredictionCalculatorAPI:SetToDefaults`](widgets-2.md)

### Functions by namespace

| Namespace | On Forever | Documented | Undocumented |
|---|---|---|---|
| [`bit`](bit.md) | 8 | 0 | 8 |
| [`C_AccountInfo`](C_AccountInfo.md) | 3 | 3 | 0 |
| [`C_AccountServices`](C_AccountServices.md) | 10 | 0 | 10 |
| [`C_AccountStore`](C_AccountStore.md) | 11 | 11 | 0 |
| [`C_AchievementInfo`](C_AchievementInfo.md) | 6 | 6 | 0 |
| [`C_AchievementTelemetry`](C_AchievementTelemetry.md) | 3 | 3 | 0 |
| [`C_ActionBar`](C_ActionBar.md) | 73 | 72 | 1 |
| [`C_AddOnProfiler`](C_AddOnProfiler.md) | 10 | 10 | 0 |
| [`C_AddOns`](C_AddOns.md) | 29 | 29 | 0 |
| [`C_AdventureJournal`](C_AdventureJournal.md) | 8 | 0 | 8 |
| [`C_AdventureMap`](C_AdventureMap.md) | 13 | 5 | 8 |
| [`C_AlliedRaces`](C_AlliedRaces.md) | 2 | 2 | 0 |
| [`C_AnimaDiversion`](C_AnimaDiversion.md) | 7 | 7 | 0 |
| [`C_ArdenwealdGardening`](C_ArdenwealdGardening.md) | 2 | 2 | 0 |
| [`C_AreaPoiInfo`](C_AreaPoiInfo.md) | 8 | 8 | 0 |
| [`C_ArtifactUI`](C_ArtifactUI.md) | 62 | 62 | 0 |
| [`C_AssistedCombat`](C_AssistedCombat.md) | 4 | 4 | 0 |
| [`C_AuctionHouse`](C_AuctionHouse.md) | 86 | 86 | 0 |
| [`C_AuraContainerUtil`](C_AuraContainerUtil.md) | 10 | 10 | 0 |
| [`C_AuthChallenge`](C_AuthChallenge.md) | 5 | 0 | 5 |
| [`C_AutoComplete`](C_AutoComplete.md) | 4 | 4 | 0 |
| [`C_AutoLoot`](C_AutoLoot.md) | 1 | 1 | 0 |
| [`C_AzeriteEmpoweredItem`](C_AzeriteEmpoweredItem.md) | 18 | 18 | 0 |
| [`C_AzeriteEssence`](C_AzeriteEssence.md) | 21 | 21 | 0 |
| [`C_AzeriteItem`](C_AzeriteItem.md) | 10 | 10 | 0 |
| [`C_Bank`](C_Bank.md) | 26 | 26 | 0 |
| [`C_BarberShop`](C_BarberShop.md) | 29 | 29 | 0 |
| [`C_BattleNet`](C_BattleNet.md) | 36 | 35 | 1 |
| [`C_BehavioralMessaging`](C_BehavioralMessaging.md) | 1 | 1 | 0 |
| [`C_BlackMarket`](C_BlackMarket.md) | 8 | 0 | 8 |
| [`C_BlizzCon2026`](C_BlizzCon2026.md) | 4 | 4 | 0 |
| [`C_Browser`](C_Browser.md) | 1 | 1 | 0 |
| [`C_Calendar`](C_Calendar.md) | 90 | 90 | 0 |
| [`C_CampaignInfo`](C_CampaignInfo.md) | 10 | 10 | 0 |
| [`C_CatalogShop`](C_CatalogShop.md) | 38 | 38 | 0 |
| [`C_ChallengeMode`](C_ChallengeMode.md) | 29 | 29 | 0 |
| [`C_CharacterServices`](C_CharacterServices.md) | 23 | 0 | 23 |
| [`C_CharacterServicesPublic`](C_CharacterServicesPublic.md) | 1 | 0 | 1 |
| [`C_ChatBubbles`](C_ChatBubbles.md) | 1 | 1 | 0 |
| [`C_ChatInfo`](C_ChatInfo.md) | 45 | 45 | 0 |
| [`C_ChromieTime`](C_ChromieTime.md) | 4 | 4 | 0 |
| [`C_ClassColor`](C_ClassColor.md) | 1 | 1 | 0 |
| [`C_ClassTalents`](C_ClassTalents.md) | 31 | 31 | 0 |
| [`C_ClassTrial`](C_ClassTrial.md) | 2 | 0 | 2 |
| [`C_ClickBindings`](C_ClickBindings.md) | 9 | 9 | 0 |
| [`C_ClientScene`](C_ClientScene.md) | 1 | 1 | 0 |
| [`C_Club`](C_Club.md) | 84 | 84 | 0 |
| [`C_ClubFinder`](C_ClubFinder.md) | 55 | 55 | 0 |
| [`C_ColorOverrides`](C_ColorOverrides.md) | 6 | 6 | 0 |
| [`C_ColorUtil`](C_ColorUtil.md) | 7 | 7 | 0 |
| [`C_CombatAudioAlert`](C_CombatAudioAlert.md) | 16 | 16 | 0 |
| [`C_CombatLog`](C_CombatLog.md) | 11 | 11 | 0 |
| [`C_CombatLogSecure`](C_CombatLogSecure.md) | 9 | 9 | 0 |
| [`C_CombatText`](C_CombatText.md) | 3 | 3 | 0 |
| [`C_Commentator`](C_Commentator.md) | 144 | 144 | 0 |
| [`C_ConsoleScriptCollection`](C_ConsoleScriptCollection.md) | 4 | 4 | 0 |
| [`C_Container`](C_Container.md) | 47 | 47 | 0 |
| [`C_ContentTracking`](C_ContentTracking.md) | 18 | 18 | 0 |
| [`C_ContributionCollector`](C_ContributionCollector.md) | 18 | 18 | 0 |
| [`C_CooldownViewer`](C_CooldownViewer.md) | 7 | 7 | 0 |
| [`C_CovenantCallings`](C_CovenantCallings.md) | 2 | 2 | 0 |
| [`C_CovenantPreview`](C_CovenantPreview.md) | 2 | 2 | 0 |
| [`C_Covenants`](C_Covenants.md) | 3 | 3 | 0 |
| [`C_CovenantSanctumUI`](C_CovenantSanctumUI.md) | 16 | 16 | 0 |
| [`C_CraftingOrders`](C_CraftingOrders.md) | 36 | 36 | 0 |
| [`C_CreatureInfo`](C_CreatureInfo.md) | 8 | 8 | 0 |
| [`C_CurrencyInfo`](C_CurrencyInfo.md) | 43 | 43 | 0 |
| [`C_Cursor`](C_Cursor.md) | 1 | 1 | 0 |
| [`C_CurveUtil`](C_CurveUtil.md) | 5 | 5 | 0 |
| [`C_CVar`](C_CVar.md) | 12 | 12 | 0 |
| [`C_DamageMeter`](C_DamageMeter.md) | 8 | 8 | 0 |
| [`C_DateAndTime`](C_DateAndTime.md) | 11 | 11 | 0 |
| [`C_DeathInfo`](C_DeathInfo.md) | 5 | 5 | 0 |
| [`C_DeathRecap`](C_DeathRecap.md) | 4 | 4 | 0 |
| [`C_Debug`](C_Debug.md) | 8 | 0 | 8 |
| [`C_DelvesUI`](C_DelvesUI.md) | 40 | 40 | 0 |
| [`C_Discord`](C_Discord.md) | 21 | 21 | 0 |
| [`C_DurationUtil`](C_DurationUtil.md) | 3 | 3 | 0 |
| [`C_DyeColor`](C_DyeColor.md) | 8 | 8 | 0 |
| [`C_EditMode`](C_EditMode.md) | 12 | 12 | 0 |
| [`C_EncodingUtil`](C_EncodingUtil.md) | 10 | 10 | 0 |
| [`C_EncounterEvents`](C_EncounterEvents.md) | 8 | 8 | 0 |
| [`C_EncounterJournal`](C_EncounterJournal.md) | 22 | 22 | 0 |
| [`C_EncounterTimeline`](C_EncounterTimeline.md) | 34 | 34 | 0 |
| [`C_EncounterWarnings`](C_EncounterWarnings.md) | 10 | 10 | 0 |
| [`C_EndOfMatchUI`](C_EndOfMatchUI.md) | 1 | 1 | 0 |
| [`C_EquipmentSet`](C_EquipmentSet.md) | 23 | 23 | 0 |
| [`C_EventScheduler`](C_EventScheduler.md) | 11 | 11 | 0 |
| [`C_EventToastManager`](C_EventToastManager.md) | 3 | 3 | 0 |
| [`C_EventUtils`](C_EventUtils.md) | 2 | 2 | 0 |
| [`C_ExpansionTrial`](C_ExpansionTrial.md) | 2 | 2 | 0 |
| [`C_ExternalEventURL`](C_ExternalEventURL.md) | 4 | 4 | 0 |
| [`C_Flyout`](C_Flyout.md) | 6 | 6 | 0 |
| [`C_FogOfWar`](C_FogOfWar.md) | 2 | 2 | 0 |
| [`C_FrameManager`](C_FrameManager.md) | 1 | 1 | 0 |
| [`C_FriendList`](C_FriendList.md) | 32 | 32 | 0 |
| [`C_FunctionContainers`](C_FunctionContainers.md) | 1 | 0 | 1 |
| [`C_GamePad`](C_GamePad.md) | 25 | 25 | 0 |
| [`C_GamepadTargeting`](C_GamepadTargeting.md) | 3 | 3 | 0 |
| [`C_GamepadUI`](C_GamepadUI.md) | 5 | 5 | 0 |
| [`C_GameRules`](C_GameRules.md) | 30 | 30 | 0 |
| [`C_Garrison`](C_Garrison.md) | 227 | 40 | 187 |
| [`C_GenericWidgetDisplay`](C_GenericWidgetDisplay.md) | 2 | 2 | 0 |
| [`C_Glue`](C_Glue.md) | 2 | 2 | 0 |
| [`C_GossipInfo`](C_GossipInfo.md) | 20 | 20 | 0 |
| [`C_GuildBank`](C_GuildBank.md) | 1 | 1 | 0 |
| [`C_GuildInfo`](C_GuildInfo.md) | 39 | 39 | 0 |
| [`C_Heirloom`](C_Heirloom.md) | 24 | 0 | 24 |
| [`C_HeirloomInfo`](C_HeirloomInfo.md) | 8 | 8 | 0 |
| [`C_HouseEditor`](C_HouseEditor.md) | 10 | 10 | 0 |
| [`C_HouseExterior`](C_HouseExterior.md) | 23 | 20 | 3 |
| [`C_Housing`](C_Housing.md) | 62 | 62 | 0 |
| [`C_HousingBasicMode`](C_HousingBasicMode.md) | 22 | 22 | 0 |
| [`C_HousingBlueprint`](C_HousingBlueprint.md) | 19 | 19 | 0 |
| [`C_HousingCatalog`](C_HousingCatalog.md) | 36 | 34 | 2 |
| [`C_HousingCleanupMode`](C_HousingCleanupMode.md) | 3 | 3 | 0 |
| [`C_HousingCustomizeMode`](C_HousingCustomizeMode.md) | 32 | 32 | 0 |
| [`C_HousingDecor`](C_HousingDecor.md) | 38 | 35 | 3 |
| [`C_HousingExpertMode`](C_HousingExpertMode.md) | 18 | 18 | 0 |
| [`C_HousingInspectMode`](C_HousingInspectMode.md) | 5 | 5 | 0 |
| [`C_HousingLayout`](C_HousingLayout.md) | 41 | 41 | 0 |
| [`C_HousingNeighborhood`](C_HousingNeighborhood.md) | 30 | 30 | 0 |
| [`C_ImmersiveInteraction`](C_ImmersiveInteraction.md) | 1 | 1 | 0 |
| [`C_IncomingSummon`](C_IncomingSummon.md) | 2 | 2 | 0 |
| [`C_InputInterfaceStyle`](C_InputInterfaceStyle.md) | 1 | 1 | 0 |
| [`C_InstanceEncounter`](C_InstanceEncounter.md) | 4 | 4 | 0 |
| [`C_InstanceLeaver`](C_InstanceLeaver.md) | 1 | 1 | 0 |
| [`C_InterfaceFileManifest`](C_InterfaceFileManifest.md) | 1 | 1 | 0 |
| [`C_Intl`](C_Intl.md) | 27 | 27 | 0 |
| [`C_InvasionInfo`](C_InvasionInfo.md) | 4 | 4 | 0 |
| [`C_IslandsQueue`](C_IslandsQueue.md) | 6 | 6 | 0 |
| [`C_Item`](C_Item.md) | 121 | 121 | 0 |
| [`C_ItemInteraction`](C_ItemInteraction.md) | 10 | 10 | 0 |
| [`C_ItemSocketInfo`](C_ItemSocketInfo.md) | 16 | 16 | 0 |
| [`C_ItemUpgrade`](C_ItemUpgrade.md) | 16 | 16 | 0 |
| [`C_KeyBindings`](C_KeyBindings.md) | 11 | 11 | 0 |
| [`C_LegendaryCrafting`](C_LegendaryCrafting.md) | 20 | 20 | 0 |
| [`C_LevelLink`](C_LevelLink.md) | 2 | 2 | 0 |
| [`C_LevelSquish`](C_LevelSquish.md) | 2 | 2 | 0 |
| [`C_LFGInfo`](C_LFGInfo.md) | 23 | 23 | 0 |
| [`C_LFGList`](C_LFGList.md) | 88 | 52 | 36 |
| [`C_LFGListRoles`](C_LFGListRoles.md) | 3 | 3 | 0 |
| [`C_LimitedInput`](C_LimitedInput.md) | 1 | 1 | 0 |
| [`C_LobbyMatchmakerInfo`](C_LobbyMatchmakerInfo.md) | 8 | 8 | 0 |
| [`C_Log`](C_Log.md) | 4 | 4 | 0 |
| [`C_Loot`](C_Loot.md) | 2 | 2 | 0 |
| [`C_LootFrame`](C_LootFrame.md) | 1 | 1 | 0 |
| [`C_LootHistory`](C_LootHistory.md) | 5 | 5 | 0 |
| [`C_LootJournal`](C_LootJournal.md) | 2 | 2 | 0 |
| [`C_LoreText`](C_LoreText.md) | 1 | 1 | 0 |
| [`C_LossOfControl`](C_LossOfControl.md) | 5 | 5 | 0 |
| [`C_MacOptions`](C_MacOptions.md) | 10 | 10 | 0 |
| [`C_Macro`](C_Macro.md) | 4 | 4 | 0 |
| [`C_Mail`](C_Mail.md) | 5 | 5 | 0 |
| [`C_MajorFactions`](C_MajorFactions.md) | 14 | 14 | 0 |
| [`C_Map`](C_Map.md) | 40 | 40 | 0 |
| [`C_MapExplorationInfo`](C_MapExplorationInfo.md) | 2 | 2 | 0 |
| [`C_MerchantFrame`](C_MerchantFrame.md) | 7 | 7 | 0 |
| [`C_Minimap`](C_Minimap.md) | 23 | 23 | 0 |
| [`C_ModelInfo`](C_ModelInfo.md) | 8 | 8 | 0 |
| [`C_ModifiedInstance`](C_ModifiedInstance.md) | 1 | 1 | 0 |
| [`C_MountJournal`](C_MountJournal.md) | 50 | 50 | 0 |
| [`C_MythicPlus`](C_MythicPlus.md) | 21 | 21 | 0 |
| [`C_NamePlate`](C_NamePlate.md) | 4 | 4 | 0 |
| [`C_NamePlateManager`](C_NamePlateManager.md) | 4 | 4 | 0 |
| [`C_NameUtil`](C_NameUtil.md) | 1 | 1 | 0 |
| [`C_Navigation`](C_Navigation.md) | 7 | 7 | 0 |
| [`C_NeighborhoodInitiative`](C_NeighborhoodInitiative.md) | 20 | 20 | 0 |
| [`C_NewItems`](C_NewItems.md) | 3 | 3 | 0 |
| [`C_PaperDollInfo`](C_PaperDollInfo.md) | 21 | 21 | 0 |
| [`C_PartyInfo`](C_PartyInfo.md) | 55 | 55 | 0 |
| [`C_PartyPose`](C_PartyPose.md) | 4 | 4 | 0 |
| [`C_PerksActivities`](C_PerksActivities.md) | 10 | 10 | 0 |
| [`C_PerksProgram`](C_PerksProgram.md) | 24 | 24 | 0 |
| [`C_PetBattles`](C_PetBattles.md) | 56 | 5 | 51 |
| [`C_PetInfo`](C_PetInfo.md) | 14 | 14 | 0 |
| [`C_PetJournal`](C_PetJournal.md) | 80 | 25 | 55 |
| [`C_PhotoSharing`](C_PhotoSharing.md) | 11 | 11 | 0 |
| [`C_Ping`](C_Ping.md) | 6 | 6 | 0 |
| [`C_PingSecure`](C_PingSecure.md) | 23 | 19 | 4 |
| [`C_PlayerChoice`](C_PlayerChoice.md) | 7 | 7 | 0 |
| [`C_PlayerInfo`](C_PlayerInfo.md) | 40 | 40 | 0 |
| [`C_PlayerInteractionManager`](C_PlayerInteractionManager.md) | 8 | 8 | 0 |
| [`C_PlayerMentorship`](C_PlayerMentorship.md) | 5 | 5 | 0 |
| [`C_ProfSpecs`](C_ProfSpecs.md) | 27 | 27 | 0 |
| [`C_PvP`](C_PvP.md) | 113 | 113 | 0 |
| [`C_QuestHub`](C_QuestHub.md) | 2 | 2 | 0 |
| [`C_QuestInfoSystem`](C_QuestInfoSystem.md) | 9 | 9 | 0 |
| [`C_QuestItemUse`](C_QuestItemUse.md) | 1 | 1 | 0 |
| [`C_QuestLine`](C_QuestLine.md) | 7 | 7 | 0 |
| [`C_QuestLog`](C_QuestLog.md) | 93 | 93 | 0 |
| [`C_QuestOffer`](C_QuestOffer.md) | 4 | 4 | 0 |
| [`C_QuestSession`](C_QuestSession.md) | 14 | 14 | 0 |
| [`C_RaidLocks`](C_RaidLocks.md) | 4 | 4 | 0 |
| [`C_RecentAllies`](C_RecentAllies.md) | 15 | 15 | 0 |
| [`C_RecruitAFriend`](C_RecruitAFriend.md) | 16 | 16 | 0 |
| [`C_RemixArtifactUI`](C_RemixArtifactUI.md) | 8 | 8 | 0 |
| [`C_ReportSystem`](C_ReportSystem.md) | 12 | 12 | 0 |
| [`C_Reputation`](C_Reputation.md) | 27 | 27 | 0 |
| [`C_ResearchInfo`](C_ResearchInfo.md) | 1 | 1 | 0 |
| [`C_RestrictedActions`](C_RestrictedActions.md) | 3 | 3 | 0 |
| [`C_Roleset`](C_Roleset.md) | 3 | 3 | 0 |
| [`C_Scenario`](C_Scenario.md) | 9 | 0 | 9 |
| [`C_ScenarioInfo`](C_ScenarioInfo.md) | 10 | 10 | 0 |
| [`C_ScrappingMachineUI`](C_ScrappingMachineUI.md) | 11 | 11 | 0 |
| [`C_ScriptedAnimations`](C_ScriptedAnimations.md) | 1 | 1 | 0 |
| [`C_SeasonInfo`](C_SeasonInfo.md) | 3 | 3 | 0 |
| [`C_Secrets`](C_Secrets.md) | 27 | 27 | 0 |
| [`C_SecureTransfer`](C_SecureTransfer.md) | 15 | 14 | 1 |
| [`C_SettingsUtil`](C_SettingsUtil.md) | 2 | 2 | 0 |
| [`C_SharedCharacterServices`](C_SharedCharacterServices.md) | 10 | 0 | 10 |
| [`C_SkillInfo`](C_SkillInfo.md) | 8 | 8 | 0 |
| [`C_SocialQueue`](C_SocialQueue.md) | 10 | 10 | 0 |
| [`C_SocialRestrictions`](C_SocialRestrictions.md) | 12 | 12 | 0 |
| [`C_SocialUI`](C_SocialUI.md) | 1 | 1 | 0 |
| [`C_Soulbinds`](C_Soulbinds.md) | 39 | 39 | 0 |
| [`C_Sound`](C_Sound.md) | 6 | 6 | 0 |
| [`C_SpecializationInfo`](C_SpecializationInfo.md) | 31 | 31 | 0 |
| [`C_Spell`](C_Spell.md) | 71 | 71 | 0 |
| [`C_SpellActivationOverlay`](C_SpellActivationOverlay.md) | 1 | 1 | 0 |
| [`C_SpellBook`](C_SpellBook.md) | 51 | 51 | 0 |
| [`C_SpellDiminish`](C_SpellDiminish.md) | 4 | 4 | 0 |
| [`C_SplashScreen`](C_SplashScreen.md) | 5 | 5 | 0 |
| [`C_StableInfo`](C_StableInfo.md) | 17 | 17 | 0 |
| [`C_StorePublic`](C_StorePublic.md) | 3 | 3 | 0 |
| [`C_StoreSecure`](C_StoreSecure.md) | 46 | 0 | 46 |
| [`C_StringUtil`](C_StringUtil.md) | 15 | 15 | 0 |
| [`C_SummonInfo`](C_SummonInfo.md) | 7 | 7 | 0 |
| [`C_SuperTrack`](C_SuperTrack.md) | 20 | 20 | 0 |
| [`C_SwingTimer`](C_SwingTimer.md) | 2 | 2 | 0 |
| [`C_System`](C_System.md) | 1 | 1 | 0 |
| [`C_SystemVisibilityManager`](C_SystemVisibilityManager.md) | 1 | 1 | 0 |
| [`C_TalkingHead`](C_TalkingHead.md) | 6 | 0 | 6 |
| [`C_TaskQuest`](C_TaskQuest.md) | 12 | 12 | 0 |
| [`C_TaxiMap`](C_TaxiMap.md) | 3 | 3 | 0 |
| [`C_Texture`](C_Texture.md) | 11 | 11 | 0 |
| [`C_Timer`](C_Timer.md) | 4 | 4 | 0 |
| [`C_TimerunningUI`](C_TimerunningUI.md) | 1 | 1 | 0 |
| [`C_TooltipComparison`](C_TooltipComparison.md) | 3 | 3 | 0 |
| [`C_TooltipInfo`](C_TooltipInfo.md) | 82 | 82 | 0 |
| [`C_ToyBox`](C_ToyBox.md) | 26 | 0 | 26 |
| [`C_ToyBoxInfo`](C_ToyBoxInfo.md) | 6 | 6 | 0 |
| [`C_TradeInfo`](C_TradeInfo.md) | 4 | 4 | 0 |
| [`C_TradeSkillUI`](C_TradeSkillUI.md) | 146 | 89 | 57 |
| [`C_Trainer`](C_Trainer.md) | 3 | 3 | 0 |
| [`C_Traits`](C_Traits.md) | 53 | 53 | 0 |
| [`C_Transmog`](C_Transmog.md) | 7 | 7 | 0 |
| [`C_TransmogCollection`](C_TransmogCollection.md) | 84 | 84 | 0 |
| [`C_TransmogOutfitInfo`](C_TransmogOutfitInfo.md) | 67 | 67 | 0 |
| [`C_TransmogSets`](C_TransmogSets.md) | 42 | 42 | 0 |
| [`C_Trophy`](C_Trophy.md) | 9 | 0 | 9 |
| [`C_TTSSettings`](C_TTSSettings.md) | 19 | 19 | 0 |
| [`C_Tutorial`](C_Tutorial.md) | 4 | 4 | 0 |
| [`C_UI`](C_UI.md) | 7 | 7 | 0 |
| [`C_UIColor`](C_UIColor.md) | 1 | 1 | 0 |
| [`C_UIFileAsset`](C_UIFileAsset.md) | 3 | 3 | 0 |
| [`C_UIWidgetManager`](C_UIWidgetManager.md) | 42 | 42 | 0 |
| [`C_UnitAuras`](C_UnitAuras.md) | 38 | 38 | 0 |
| [`C_UnitAurasPrivate`](C_UnitAurasPrivate.md) | 11 | 0 | 11 |
| [`C_UserFeedback`](C_UserFeedback.md) | 2 | 2 | 0 |
| [`C_VideoOptions`](C_VideoOptions.md) | 11 | 11 | 0 |
| [`C_VignetteInfo`](C_VignetteInfo.md) | 6 | 6 | 0 |
| [`C_VoiceChat`](C_VoiceChat.md) | 82 | 82 | 0 |
| [`C_WarbandScene`](C_WarbandScene.md) | 7 | 7 | 0 |
| [`C_Weather`](C_Weather.md) | 1 | 1 | 0 |
| [`C_WeeklyRewards`](C_WeeklyRewards.md) | 21 | 21 | 0 |
| [`C_Widget`](C_Widget.md) | 3 | 0 | 3 |
| [`C_WorldLootObject`](C_WorldLootObject.md) | 8 | 8 | 0 |
| [`C_WowSurvey`](C_WowSurvey.md) | 2 | 2 | 0 |
| [`C_WowTokenPublic`](C_WowTokenPublic.md) | 11 | 0 | 11 |
| [`C_WowTokenSecure`](C_WowTokenSecure.md) | 16 | 0 | 16 |
| [`C_WowTokenUI`](C_WowTokenUI.md) | 2 | 2 | 0 |
| [`C_XMLUtil`](C_XMLUtil.md) | 2 | 2 | 0 |
| [`C_ZoneAbility`](C_ZoneAbility.md) | 2 | 2 | 0 |
| [`coroutine`](coroutine.md) | 6 | 0 | 6 |
| [`Kiosk`](Kiosk.md) | 16 | 0 | 16 |
| [`math`](math.md) | 38 | 11 | 27 |
| [`string`](string.md) | 23 | 6 | 17 |
| [`table`](table.md) | 23 | 12 | 11 |
| (global functions): [AbbreviateLargeNumbers to SetErrorCallstackHeight](globals.md) · [seterrorhandler to xpcall](globals-2.md) | 2017 | 726 | 1291 |

## Reading an entry

* Signature: `ret1, ret2 = C_Foo.Bar(arg1, arg2?)`. `?` marks an argument that may be nil (optional) or a return that may be nil; `...` means the last values repeat.
* **Not in Blizzard's docs**: the function exists on Forever but Blizzard's generated docs do not describe it; the signature, if any, comes from wowless.
* `Flags:` come from Blizzard's docs; `Forever (wowless):` flags come from wowless.

## Flag legend

Every flag that appears on a Forever function, event, argument or field, with how often. **Blizzard definition** is the predicate table Blizzard ships in the docs (its kind, what happens when the condition fails, and its text). **Note** is a short reading of the flag name added by this generator; where the note column is empty, the name is all there is to go on.

| Flag | Source | Count | Blizzard definition | Note |
|---|---|---|---|---|
| `NeverSecret` | argument/return | 38 |  | This value is never secret. |
| `StrideIndex` | argument/return | 34 |  | This value and the ones after it repeat as a group. |
| `NilableContents` | argument/return | 5 |  |  |
| `ConditionalSecret` | argument/return | 4 |  | This value is secret only under some conditions. |
| `NeverSecretContents` | argument/return | 2 |  |  |
| `SecretValue` | argument/return | 2 |  | This value is a secret value. |
| `ConditionalSecretContents` | argument/return | 1 |  |  |
| `SynchronousEvent` | event | 1691 |  |  |
| `UniqueEvent` | event | 147 |  |  |
| `SecretInChatMessagingLockdown` | event | 62 | Secret. Guarded APIs and events produce secret values when encounter, challenge mode, or PvP match addon restrictions are in effect, and when the player is on a communication-restricted map such as a dungeon or raid. |  |
| `SecretWhenUnitSpellCastRestricted` | event | 16 | Secret. Guarded APIs and events produce secret values if the unit being queried for cast information is not the player or their pet. Individual spells may be flagged as never or always secret, which takes priority. |  |
| `CallbackEvent` | event | 11 |  |  |
| `HasRestrictions` | event | 7 | Precondition, on failure: ReturnNothing | The function is restricted for addon code in some situations. |
| `SecretPayloads` | event | 7 |  |  |
| `SecretWhenUnitIdentityRestricted` | event | 3 | Secret. Guarded APIs and events produce secret values when the unit isn't player-controlled or in the party/raid. For compound tokens (eg. 'boss1target'), results are secret if any unit in the chain fails this. |  |
| `RequireNPERestricted` | event | 1 | Precondition, on failure: ReturnNothing |  |
| `SecretWhenAurasRestricted` | event | 1 | Secret. Guarded APIs and events produce secret values when combat, encounter, challenge mode, or PvP match addon restrictions are in effect. |  |
| `SecretWhenEncounterEvent` | event | 1 | Secret |  |
| `SecretWhenLossOfControlInfoRestricted` | event | 1 | Secret. Guarded APIs and events always produce secret values, unless the active player is an active spectator or commentator of a PvP match. |  |
| `SecretWhenUnitPowerRestricted` | event | 1 | Secret. Guarded APIs and events produce secret values for power types not explicitly flagged as being never secret, unless the subject unit does not have a power of this type. |  |
| `SecretArguments` | function | 3185 |  | Whether secret values may be passed as arguments: `AllowedWhenUntainted` (only from secure, untainted code), `AllowedWhenTainted` (from any code), `NotAllowed` (never). |
| `MayReturnNothing` | function | 627 |  | Can return no values at all, not even nil. |
| `HasRestrictions` | function | 265 | Precondition, on failure: ReturnNothing | The function is restricted for addon code in some situations. |
| `RequiresClubsInitialized` | function | 84 | Precondition, on failure: ReturnNothing |  |
| `SecretWhenUnitStatsRestricted` | function | 63 | Secret. Guarded APIs and events produce secret values when access to unit stats would generally produce secret values. |  |
| `RequiresActiveCommentator` | function | 53 | Precondition, on failure: ReturnNothing |  |
| `SecretInChatMessagingLockdown` | function | 38 | Secret. Guarded APIs and events produce secret values when encounter, challenge mode, or PvP match addon restrictions are in effect, and when the player is on a communication-restricted map such as a dungeon or raid. |  |
| `RequiresFriendList` | function | 32 | Precondition, on failure: ReturnNothing |  |
| `SecretWhenUnitIdentityRestricted` | function | 32 | Secret. Guarded APIs and events produce secret values when the unit isn't player-controlled or in the party/raid. For compound tokens (eg. 'boss1target'), results are secret if any unit in the chain fails this. |  |
| `SecureHooksAllowed` | function | 26 |  | `false`: `hooksecurefunc` cannot hook this function. |
| `RequiresValidActionSlot` | function | 25 | Precondition, on failure: ReturnNothing |  |
| `RequiresUnitAuraAccess` | function | 24 | Precondition, on failure: Error. Guarded APIs and events require that callers have access to unit aura data. |  |
| `SecretWhenUnitAuraRestricted` | function | 23 | Secret. Guarded APIs and events produce secret values when combat, encounter, challenge mode, or PvP match addon restrictions are in effect. Individual spells may be flagged as never or always secret, which takes priority over restrictions. |  |
| `SecretReturns` | function | 19 |  | Return values are secret values (opaque to tainted code). |
| `SecretWhenCooldownsRestricted` | function | 15 | Secret. Guarded APIs and events produce secret values when combat, encounter, challenge mode, or PvP match addon restrictions are in effect. Individual spells may be flagged as never or always secret, which takes priority over restrictions. |  |
| `RequiresRecentAllies` | function | 12 | Precondition, on failure: ReturnNothing |  |
| `RequiresValidTimelineEvent` | function | 12 | Precondition, on failure: ReturnNothing |  |
| `RequiresCommentator` | function | 10 | Precondition, on failure: ReturnNothing |  |
| `RequiresValidUnitAuraInstance` | function | 8 | Precondition, on failure: ReturnNothing |  |
| `SecretWhenUnitPowerRestricted` | function | 6 | Secret. Guarded APIs and events produce secret values for power types not explicitly flagged as being never secret, unless the subject unit does not have a power of this type. |  |
| `RequiresLimitedInput` | function | 5 | Precondition, on failure: Error |  |
| `RequiresValidAndPublicCVar` | function | 5 | Precondition, on failure: ReturnNothing |  |
| `SecretWhenUnitSpellCastRestricted` | function | 5 | Secret. Guarded APIs and events produce secret values if the unit being queried for cast information is not the player or their pet. Individual spells may be flagged as never or always secret, which takes priority. |  |
| `MouseFocusValidForLimitedInput` | function | 4 | Precondition, on failure: ReturnNothing. Requires that all mouse foci are not forbidden, hidden from the global environment, fully locked down, script inaccessible, or protected frames (while in combat) |  |
| `RequiresNonReadOnlyCVar` | function | 4 | Precondition, on failure: ReturnNothing |  |
| `RequiresNonSecureCVar` | function | 4 | Precondition, on failure: ReturnNothing |  |
| `RequiresValidInviteTarget` | function | 4 | Precondition, on failure: ReturnNothing |  |
| `SecretWhenInCombat` | function | 4 | Secret. Guarded APIs and events produce secret values when combat addon restrictions are in effect. |  |
| `RequiresNonSecretAura` | function | 3 | Precondition. Guarded APIs require that that the requested aura be non-secret at the time of the API call. This does not raise a blocked action error - instead, protected APIs will return no values. |  |
| `RequiresSpellDiminishUI` | function | 3 | Precondition, on failure: ReturnNothing |  |
| `SecretWhenCurveSecret` | function | 3 |  |  |
| `SecretWhenLuaTableHasSecretKeys` | function | 3 | Secret. Guarded APIs produce secret values if the subject Lua table contains any secret keys. |  |
| `RestrictedForMacroChatMessages` | function | 2 | Precondition. Restricts sending chat messages on chat types that can be observed by external players. Only applies during instance encounters for messages initiated from macros. |  |
| `SecretInActivePvPMatch` | function | 2 | Secret. Guarded APIs and events produce secret values when PvP match addon restrictions are in effect. |  |
| `SecretWhenEncounterEvent` | function | 2 | Secret |  |
| `SecretWhenLossOfControlRestricted` | function | 2 | Secret. Guarded APIs always produce secret values, unless the active player is an active spectator or commentator of a PvP match. |  |
| `SecretWhenTotemSlotSecret` | function | 2 | Secret. Guarded APIs and events produce secret values when combat, encounter, challenge mode, or PvP match addon restrictions are in effect. Individual totem spell auras may be flagged as never or always secret, which takes priority over restrictions. |  |
| `SecretWhenUnitPossessionRestricted` | function | 2 | Secret. Guarded APIs and events produce secret values based on aura secrecy, except for unit tokens under the player's direct control. |  |
| `SecretWhenUnitThreatStateRestricted` | function | 2 | Secret. Guarded APIs and events produce secret values based upon supplied unit tokens. Queries where only one unit token is specified, or where one unit token is the player, their pet, or an ally while the other is a nameplate, boss, target, etc., are generally not secret. |  |
| `SecretWhenUnitThreatValuesRestricted` | function | 2 | Secret. Guarded APIs and events produce secret values based upon supplied unit tokens. Queries where only one unit token is specified, or where one unit token is the player, their pet, or an ally while the other is a non-boss or nameplate target, are generally not secret. |  |
| `Environment` | function | 1 |  | `SecureOnly`: exists only in the secure environment. |
| `IsProtectedFunction` | function | 1 | Precondition, on failure: ReturnNothing | Protected: calls from tainted (addon) code are blocked. |
| `RequireNPERestricted` | function | 1 | Precondition, on failure: ReturnNothing |  |
| `RequiresComparableUnitTokens` | function | 1 | Precondition, on failure: ReturnNothing. Guarded APIs only accept unit token pairs that can be compared with one another. For example, comparisons where either unit is 'player' or 'target' are permitted, but comparisons between 'nameplate3' and 'boss1' are not. |  |
| `RequiresDeclassifiedUnitIdentity` | function | 1 | Precondition, on failure: ReturnWithError. Guarded APIs and events require that callers have access to the identity of a supplied unit token. |  |
| `RequiresIndexInRange` | function | 1 | Precondition, on failure: Error |  |
| `RequiresRestrictedAbbreviationBreakpoints` | function | 1 | Precondition, on failure: Error |  |
| `RequiresUnitIdentityAccess` | function | 1 | Precondition, on failure: ReturnWithError. Guarded APIs and events require that callers have access to unit identity values. This does not raise a blocked action error - instead, protected APIs will return no values. |  |
| `SecretWhenLossOfControlInfoRestricted` | function | 1 | Secret. Guarded APIs and events always produce secret values, unless the active player is an active spectator or commentator of a PvP match. |  |
| `SecretWhenUnitComparisonRestricted` | function | 1 | Secret. Guarded APIs and events produce secret values based upon supplied unit tokens. Comparisons involving compound unit tokens (eg. 'boss1target') are always secret. This restriction only applies when the player is on an addon-restricted map. |  |
| `SecretWhenUnitHealthMaxRestricted` | function | 1 | Secret. Guarded APIs and events produce secret values when the unit isn't player-controlled. |  |
| `SecretWhenUnitNameIdentityRestricted` | function | 1 | Secret. Guarded APIs and events produce secret values under regular unit identity secrecy rules, except in PvP when the queried unit is a player. |  |
| `SecretWhenUnitPowerMaxRestricted` | function | 1 | Secret. Guarded APIs and events produce secret values when the unit isn't player-controlled. Individual power types may be flagged as never or always secret, which takes priority. |  |
| `TransliteratorAllowed` | function | 1 | Precondition, on failure: ReturnNothing. Prevents Remove and Null transliterators when used with secret text arguments. |  |
| `NeverSecret` | structure field | 70 |  | This value is never secret. |
| `SecretValue` | structure field | 11 |  | This value is a secret value. |
| `ConditionalSecret` | structure field | 2 |  | This value is secret only under some conditions. |
| `callback` | wowless event | 11 |  |  |
| `noscript` | wowless event | 8 |  |  |
| `restricted` | wowless event | 8 |  |  |
| `stride` | wowless event | 1 |  | The last N payload values may repeat. |
| `mayreturnnothing` | wowless function | 634 |  | Can return no values at all (wowless's copy of `MayReturnNothing`). |
| `secureonly` | wowless function | 44 |  | wowless lists it only for the secure environment; addon code cannot see it. |
| `protected` | wowless function | 33 |  | wowless marks the function protected (secure code only). |
| `outstride` | wowless function | 26 |  | The last N returns may repeat. |
| `instride` | wowless function | 11 |  | The last N arguments may repeat. |
| `platform` | wowless function | 10 |  | Only exists on that platform. |

## Documented by Blizzard but not on Forever

19 functions in Blizzard's docs are missing from wowless's Forever list:

`C_BarberShopInternal.SetQAMode`, `C_CinematicList.GetUICinematicList`, `C_CombatLogInternal.GetCurrentEventInfo`, `C_ConfigurationWarnings.GetConfigurationWarnings`, `C_ConfigurationWarnings.GetConfigurationWarningSeen`, `C_ConfigurationWarnings.GetConfigurationWarningString`, `C_ConfigurationWarnings.SetConfigurationWarningSeen`, `C_LiveEvent.OnLiveEventBannerClicked`, `C_LiveEvent.OnLiveEventPopupClicked`, `C_WorldSafeLocsUIInternal.GetWorldSafeLocs`, `IsCollisionEnabled`, `ToggleAnimKitDisplay`, `ToggleCollision`, `ToggleCollisionDisplay`, `ToggleDebugAIDisplay`, `ToggleGravity`, `TogglePlayerBounds`, `TogglePortals`, `ToggleTris`

1 events in Blizzard's docs are missing from Forever: `COMBAT_LOG_EVENT_INTERNAL_UNFILTERED`

## Coverage and gaps

* Blizzard doc files parsed: 642 of 642
* Forever functions with no signature anywhere: 1548 (wowless lists only the name, and Blizzard's docs do not cover them; test them in game before relying on them)
* Forever functions whose wowless argument names differ from Blizzard's: 3
* Widget and object methods are not cross-checked against Forever, since wowless's product function list does not cover them.
* Secure snippets: 46 Lua functions and libraries, 18 restricted-table helpers, 30 direct game-state functions, 40 wrapped functions, 67 frame handle methods
