# C_Tutorial

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [Tutorial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TutorialDocumentation.lua)

**Functions:** [`AbandonTutorialArea`](#c_tutorialabandontutorialarea) · [`GetCombatEventInfo`](#c_tutorialgetcombateventinfo) · [`ReturnToTutorialArea`](#c_tutorialreturntotutorialarea) · [`SendTutorialStartButtonTelem`](#c_tutorialsendtutorialstartbuttontelem)

**Events:** [`LEAVING_TUTORIAL_AREA`](events-2.md#leaving_tutorial_area) · [`NPE_TUTORIAL_UPDATE`](events-2.md#npe_tutorial_update) · [`TUTORIAL_COMBAT_EVENT`](events-2.md#tutorial_combat_event) · [`TUTORIAL_HIGHLIGHT_SPELL`](events-2.md#tutorial_highlight_spell) · [`TUTORIAL_TRIGGER`](events-2.md#tutorial_trigger) · [`TUTORIAL_UNHIGHLIGHT_SPELL`](events-2.md#tutorial_unhighlight_spell)

**Types:** [`Enum.FrameTutorialAccount`](#enumframetutorialaccount)

## Functions

### C_Tutorial.AbandonTutorialArea

```lua
C_Tutorial.AbandonTutorialArea()
```

### C_Tutorial.GetCombatEventInfo

```lua
C_Tutorial.GetCombatEventInfo()
```

Flags: `RequireNPERestricted`

### C_Tutorial.ReturnToTutorialArea

```lua
C_Tutorial.ReturnToTutorialArea()
```

### C_Tutorial.SendTutorialStartButtonTelem

```lua
C_Tutorial.SendTutorialStartButtonTelem(skipTutorial)
```

| Argument | Type | Notes |
|---|---|---|
| `skipTutorial` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.FrameTutorialAccount

Enumeration · from [Tutorial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TutorialDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HudRevampBagChanges` | `1` |  |
| `PerksProgramActivitiesIntro` | `2` |  |
| `EditModeManager` | `3` |  |
| `TransmogSetsTab` | `4` |  |
| `MountCollectionDragonriding` | `5` |  |
| `LFGList` | `6` |  |
| `HeirloomJournalLevel` | `7` |  |
| `TimerunnersAdvantage` | `8` |  |
| `AccountWideReputation` | `9` |  |
| `TransferableCurrencies` | `10` |  |
| `BindToAccountUntilEquip` | `11` |  |
| `CompletedQuestsFilter` | `12` |  |
| `CompletedQuestsFilterSeen` | `13` |  |
| `ConcentrationCurrency` | `14` |  |
| `MapLegendOpened` | `15` |  |
| `NpcCraftingOrders` | `16` |  |
| `NpcCraftingOrderCreateButton` | `17` |  |
| `NpcCraftingOrderTabNew` | `18` |  |
| `LocalStoriesFilterSeen` | `19` |  |
| `EventSchedulerTabSeen` | `20` |  |
| `AssistedCombatRotationDragSpell` | `21` |  |
| `AssistedCombatRotationActionButton` | `22` |  |
| `HousingDecorCleanup` | `23` |  |
| `HousingDecorPlace` | `24` |  |
| `HousingDecorClippingGrid` | `25` |  |
| `HousingDecorCustomization` | `26` |  |
| `HousingDecorLayout` | `27` |  |
| `HousingHouseFinderMap` | `28` |  |
| `HousingHouseFinderVisitHouse` | `29` |  |
| `HousingItemAcquisition` | `30` |  |
| `HousingNewPip` | `31` |  |
| `PerksProgramActivitiesOpen` | `32` |  |
| `EnconterJournalTutorialsTabSeen` | `33` |  |
| `HousingMarketTab` | `34` |  |
| `HousingTeleportButton` | `35` |  |
| `RPETalentStarterBuild` | `36` |  |
| `HousingInvalidCollision` | `37` |  |
| `HousingModesUnlocked` | `38` |  |
| `HousingExpertMode` | `39` |  |
| `HousingCleanupMode` | `40` |  |
| `TransmogOutfits` | `41` |  |
| `TransmogSets` | `42` |  |
| `TransmogCustomSets` | `43` |  |
| `TransmogSituations` | `44` |  |
| `TransmogWeaponOptions` | `45` |  |
| `TransmogTrialOfStyle` | `46` |  |
| `TransmogCustomSetsMigration` | `47` |  |
| `HousingEndeavorsTabSeen` | `48` |  |
| `RunesOfPower` | `49` |  |
| `HousingPetBeds` | `50` |  |
| `Reserved1` | `51` |  |

NumValues 51, MinValue 1, MaxValue 51
