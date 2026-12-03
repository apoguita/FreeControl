# Events: HOUSING_NUM_DECOR_PLACED_CHANGED to ZONE_CHANGED_NEW_AREA

[API index](README.md) · [All events](events.md)

### HOUSING_NUM_DECOR_PLACED_CHANGED

`HOUSING_NUM_DECOR_PLACED_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSING_REFUND_LIST_UPDATED

`HOUSING_REFUND_LIST_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua) ([C_HousingCatalog](C_HousingCatalog.md))

### HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGE_FAILED

`HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGE_FAILED`: `roomGUID, componentID, housingResult`

| Payload | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `housingResult` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua) ([C_HousingCustomizeMode](C_HousingCustomizeMode.md))

### HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGED

`HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGED`: `roomGUID, componentID`

| Payload | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |

Flags: `SynchronousEvent` · System: [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua) ([C_HousingCustomizeMode](C_HousingCustomizeMode.md))

### HOUSING_SERVICES_AVAILABILITY_UPDATED

`HOUSING_SERVICES_AVAILABILITY_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSING_SET_EXTERIOR_HOUSE_SIZE_RESPONSE

`HOUSING_SET_EXTERIOR_HOUSE_SIZE_RESPONSE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_SET_EXTERIOR_HOUSE_TYPE_RESPONSE

`HOUSING_SET_EXTERIOR_HOUSE_TYPE_RESPONSE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_SET_FIXTURE_RESPONSE

`HOUSING_SET_FIXTURE_RESPONSE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_STORAGE_ENTRY_UPDATED

`HOUSING_STORAGE_ENTRY_UPDATED`: `entryVariantID`

| Payload | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](types-2.md#housingcatalogentryvariantid) |  |

Flags: `UniqueEvent` · System: [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua) ([C_HousingCatalog](C_HousingCatalog.md))

### HOUSING_STORAGE_UPDATED

`HOUSING_STORAGE_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua) ([C_HousingCatalog](C_HousingCatalog.md))

### IGNORE_NEIGHBORHOOD_RESPONSE

`IGNORE_NEIGHBORHOOD_RESPONSE`: `success, neighborhoodGuid`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `neighborhoodGuid` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### IGNORELIST_UPDATE

`IGNORELIST_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### IGR_BILLING_NAG_DIALOG

`IGR_BILLING_NAG_DIALOG` (no payload)

**Not in Blizzard's docs**

### IMMERSIVE_INTERACTION_BEGIN

`IMMERSIVE_INTERACTION_BEGIN` (no payload)

Flags: `SynchronousEvent` · System: [ImmersiveInteraction](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ImmersiveInteractionManagerDocumentation.lua) ([C_ImmersiveInteraction](C_ImmersiveInteraction.md))

### IMMERSIVE_INTERACTION_END

`IMMERSIVE_INTERACTION_END` (no payload)

Flags: `SynchronousEvent` · System: [ImmersiveInteraction](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ImmersiveInteractionManagerDocumentation.lua) ([C_ImmersiveInteraction](C_ImmersiveInteraction.md))

### INCOMING_RESURRECT_CHANGED

`INCOMING_RESURRECT_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### INCOMING_SUMMON_CHANGED

`INCOMING_SUMMON_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### INITIAL_CLUBS_LOADED

`INITIAL_CLUBS_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### INITIAL_HOTFIXES_APPLIED

`INITIAL_HOTFIXES_APPLIED` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### INITIATIVE_ACTIVITY_LOG_UPDATED

`INITIATIVE_ACTIVITY_LOG_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua) ([C_NeighborhoodInitiative](C_NeighborhoodInitiative.md))

### INITIATIVE_COMPLETED

`INITIATIVE_COMPLETED`: `initiativeTitle`

| Payload | Type | Notes |
|---|---|---|
| `initiativeTitle` | `string` |  |

Flags: `SynchronousEvent` · System: [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua) ([C_NeighborhoodInitiative](C_NeighborhoodInitiative.md))

### INITIATIVE_TASK_COMPLETED

`INITIATIVE_TASK_COMPLETED`: `taskName`

| Payload | Type | Notes |
|---|---|---|
| `taskName` | `string` |  |

Flags: `SynchronousEvent` · System: [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua) ([C_NeighborhoodInitiative](C_NeighborhoodInitiative.md))

### INITIATIVE_TASKS_TRACKED_LIST_CHANGED

`INITIATIVE_TASKS_TRACKED_LIST_CHANGED`: `initiativeTaskID, added`

| Payload | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |
| `added` | `bool` |  |

Flags: `SynchronousEvent` · System: [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua) ([C_NeighborhoodInitiative](C_NeighborhoodInitiative.md))

### INITIATIVE_TASKS_TRACKED_UPDATED

`INITIATIVE_TASKS_TRACKED_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua) ([C_NeighborhoodInitiative](C_NeighborhoodInitiative.md))

### INPUT_DEVICE_INTERFACE_TRANSITION

`INPUT_DEVICE_INTERFACE_TRANSITION`: `newMode, oldMode`

| Payload | Type | Notes |
|---|---|---|
| `newMode` | [`InputDeviceInterfaceType`](types.md#enuminputdeviceinterfacetype) |  |
| `oldMode` | [`InputDeviceInterfaceType`](types.md#enuminputdeviceinterfacetype) |  |

Flags: `SynchronousEvent` · System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### INSPECT_ACHIEVEMENT_READY

`INSPECT_ACHIEVEMENT_READY`: `guid`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### INSPECT_HONOR_UPDATE

`INSPECT_HONOR_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### INSPECT_READY

`INSPECT_READY`: `inspecteeGUID`

| Payload | Type | Notes |
|---|---|---|
| `inspecteeGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### INSTANCE_ABANDON_VOTE_FINISHED

`INSTANCE_ABANDON_VOTE_FINISHED`: `votePassed`

| Payload | Type | Notes |
|---|---|---|
| `votePassed` | `bool` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### INSTANCE_ABANDON_VOTE_STARTED

`INSTANCE_ABANDON_VOTE_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### INSTANCE_ABANDON_VOTE_UPDATED

`INSTANCE_ABANDON_VOTE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### INSTANCE_BOOT_START

`INSTANCE_BOOT_START` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### INSTANCE_BOOT_STOP

`INSTANCE_BOOT_STOP` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### INSTANCE_ENCOUNTER_ADD_TIMER

`INSTANCE_ENCOUNTER_ADD_TIMER`: `timeRemaining`

| Payload | Type | Notes |
|---|---|---|
| `timeRemaining` | `number` |  |

Flags: `SynchronousEvent` · System: [InstanceEncounter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceEncounterDocumentation.lua) ([C_InstanceEncounter](C_InstanceEncounter.md))

### INSTANCE_ENCOUNTER_ENGAGE_UNIT

`INSTANCE_ENCOUNTER_ENGAGE_UNIT` (no payload)

Flags: `SynchronousEvent` · System: [InstanceEncounter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceEncounterDocumentation.lua) ([C_InstanceEncounter](C_InstanceEncounter.md))

### INSTANCE_ENCOUNTER_OBJECTIVE_COMPLETE

`INSTANCE_ENCOUNTER_OBJECTIVE_COMPLETE`: `objectiveID`

| Payload | Type | Notes |
|---|---|---|
| `objectiveID` | `number` |  |

Flags: `SynchronousEvent` · System: [InstanceEncounter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceEncounterDocumentation.lua) ([C_InstanceEncounter](C_InstanceEncounter.md))

### INSTANCE_ENCOUNTER_OBJECTIVE_START

`INSTANCE_ENCOUNTER_OBJECTIVE_START`: `objectiveID, objectiveProgress`

| Payload | Type | Notes |
|---|---|---|
| `objectiveID` | `number` |  |
| `objectiveProgress` | `number` |  |

Flags: `SynchronousEvent` · System: [InstanceEncounter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceEncounterDocumentation.lua) ([C_InstanceEncounter](C_InstanceEncounter.md))

### INSTANCE_ENCOUNTER_OBJECTIVE_UPDATE

`INSTANCE_ENCOUNTER_OBJECTIVE_UPDATE`: `objectiveID, objectiveProgress`

| Payload | Type | Notes |
|---|---|---|
| `objectiveID` | `number` |  |
| `objectiveProgress` | `number` |  |

Flags: `SynchronousEvent` · System: [InstanceEncounter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceEncounterDocumentation.lua) ([C_InstanceEncounter](C_InstanceEncounter.md))

### INSTANCE_GROUP_SIZE_CHANGED

`INSTANCE_GROUP_SIZE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### INSTANCE_LEAVER_STATUS_CHANGED

`INSTANCE_LEAVER_STATUS_CHANGED`: `isLeaver`

| Payload | Type | Notes |
|---|---|---|
| `isLeaver` | `bool` |  |

Flags: `SynchronousEvent` · System: [InstanceLeaverInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceLeaverInfoDocumentation.lua) ([C_InstanceLeaver](C_InstanceLeaver.md))

### INSTANCE_LOCK_START

`INSTANCE_LOCK_START` (no payload)

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### INSTANCE_LOCK_STOP

`INSTANCE_LOCK_STOP` (no payload)

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### INSTANCE_LOCK_WARNING

`INSTANCE_LOCK_WARNING` (no payload)

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### INSTANCE_RESET_WARNING

`INSTANCE_RESET_WARNING`: `warningMessage, timeLeft`

| Payload | Type | Notes |
|---|---|---|
| `warningMessage` | `cstring` |  |
| `timeLeft` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### INVENTORY_SEARCH_UPDATE

`INVENTORY_SEARCH_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### INVITE_TO_PARTY_CONFIRMATION

`INVITE_TO_PARTY_CONFIRMATION`: `targetName, willConvertToRaid, questSessionActive`

| Payload | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `willConvertToRaid` | `bool` |  |
| `questSessionActive` | `bool` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### INVITE_TRAVEL_PASS_CONFIRMATION

`INVITE_TRAVEL_PASS_CONFIRMATION`: `targetName, targetGUID, willConvertToRaid, questSessionActive`

| Payload | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `targetGUID` | `WOWGUID` |  |
| `willConvertToRaid` | `bool` |  |
| `questSessionActive` | `bool` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### ISLAND_AZERITE_GAIN

`ISLAND_AZERITE_GAIN`: `amount, gainedByPlayer, factionIndex, gainedBy, gainedFrom`

| Payload | Type | Notes |
|---|---|---|
| `amount` | `number` |  |
| `gainedByPlayer` | `bool` |  |
| `factionIndex` | `number` |  |
| `gainedBy` | `WOWGUID` |  |
| `gainedFrom` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [IslandsInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IslandsInfoDocumentation.lua)

### ISLAND_COMPLETED

`ISLAND_COMPLETED`: `mapID, winner`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `winner` | `number` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### ISLANDS_QUEUE_CLOSE

`ISLANDS_QUEUE_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [IslandsQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IslandsQueueUIDocumentation.lua) ([C_IslandsQueue](C_IslandsQueue.md))

### ISLANDS_QUEUE_OPEN

`ISLANDS_QUEUE_OPEN` (no payload)

Flags: `SynchronousEvent` · System: [IslandsQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IslandsQueueUIDocumentation.lua) ([C_IslandsQueue](C_IslandsQueue.md))

### ITEM_CHANGED

`ITEM_CHANGED`: `previousHyperlink, newHyperlink`

| Payload | Type | Notes |
|---|---|---|
| `previousHyperlink` | `string` |  |
| `newHyperlink` | `string` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### ITEM_CONVERSION_DATA_READY

`ITEM_CONVERSION_DATA_READY`: `itemGUID`

| Payload | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### ITEM_COUNT_CHANGED

`ITEM_COUNT_CHANGED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `UniqueEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### ITEM_DATA_LOAD_RESULT

`ITEM_DATA_LOAD_RESULT`: `itemID, success`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### ITEM_INTERACTION_CHARGE_INFO_UPDATED

`ITEM_INTERACTION_CHARGE_INFO_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [ItemInteractionUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemInteractionUIDocumentation.lua) ([C_ItemInteraction](C_ItemInteraction.md))

### ITEM_INTERACTION_ITEM_SELECTION_UPDATED

`ITEM_INTERACTION_ITEM_SELECTION_UPDATED`: `itemLocation?`

| Payload | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) | nilable |

Flags: `SynchronousEvent` · System: [ItemInteractionUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemInteractionUIDocumentation.lua) ([C_ItemInteraction](C_ItemInteraction.md))

### ITEM_KEY_ITEM_INFO_RECEIVED

`ITEM_KEY_ITEM_INFO_RECEIVED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### ITEM_LOCK_CHANGED

`ITEM_LOCK_CHANGED`: `bagOrSlotIndex, slotIndex?`

| Payload | Type | Notes |
|---|---|---|
| `bagOrSlotIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` | nilable |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### ITEM_LOCKED

`ITEM_LOCKED`: `bagOrSlotIndex, slotIndex?`

| Payload | Type | Notes |
|---|---|---|
| `bagOrSlotIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` | nilable |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### ITEM_PURCHASED

`ITEM_PURCHASED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### ITEM_PUSH

`ITEM_PUSH`: `bagSlot, iconFileID`

| Payload | Type | Notes |
|---|---|---|
| `bagSlot` | `luaIndex` |  |
| `iconFileID` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### ITEM_RESTORATION_BUTTON_STATUS

`ITEM_RESTORATION_BUTTON_STATUS` (no payload)

Flags: `SynchronousEvent` · System: [GMTicketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GMTicketInfoDocumentation.lua)

### ITEM_SEARCH_RESULTS_ADDED

`ITEM_SEARCH_RESULTS_ADDED`: `itemKey`

| Payload | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](C_AuctionHouse.md#itemkey) |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### ITEM_SEARCH_RESULTS_UPDATED

`ITEM_SEARCH_RESULTS_UPDATED`: `itemKey, newAuctionID?`

| Payload | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](C_AuctionHouse.md#itemkey) |  |
| `newAuctionID` | `number` | nilable |

Flags: `UniqueEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### ITEM_TEXT_BEGIN

`ITEM_TEXT_BEGIN` (no payload)

Flags: `SynchronousEvent` · System: [ItemText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemTextDocumentation.lua)

### ITEM_TEXT_CLOSED

`ITEM_TEXT_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [ItemText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemTextDocumentation.lua)

### ITEM_TEXT_READY

`ITEM_TEXT_READY` (no payload)

Flags: `SynchronousEvent` · System: [ItemText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemTextDocumentation.lua)

### ITEM_TEXT_TRANSLATION

`ITEM_TEXT_TRANSLATION`: `delay`

| Payload | Type | Notes |
|---|---|---|
| `delay` | `number` |  |

Flags: `SynchronousEvent` · System: [ItemText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemTextDocumentation.lua)

### ITEM_UNLOCKED

`ITEM_UNLOCKED`: `bagOrSlotIndex, slotIndex?`

| Payload | Type | Notes |
|---|---|---|
| `bagOrSlotIndex` | [`BagIndex`](types.md#enumbagindex) |  |
| `slotIndex` | `luaIndex` | nilable |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### ITEM_UPGRADE_FAILED

`ITEM_UPGRADE_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua) ([C_ItemUpgrade](C_ItemUpgrade.md))

### ITEM_UPGRADE_MASTER_SET_ITEM

`ITEM_UPGRADE_MASTER_SET_ITEM` (no payload)

Flags: `SynchronousEvent` · System: [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua) ([C_ItemUpgrade](C_ItemUpgrade.md))

### ITEM_UPGRADE_MASTER_UPDATE

`ITEM_UPGRADE_MASTER_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ItemUpgrade](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemUpgradeDocumentation.lua) ([C_ItemUpgrade](C_ItemUpgrade.md))

### JAILERS_TOWER_LEVEL_UPDATE

`JAILERS_TOWER_LEVEL_UPDATE`: `level, type`

| Payload | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `type` | [`JailersTowerType`](C_ScenarioInfo.md#enumjailerstowertype) |  |

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### KIOSK_SESSION_EXPIRATION_CHANGED

`KIOSK_SESSION_EXPIRATION_CHANGED`: `reactivated`

| Payload | Type | Notes |
|---|---|---|
| `reactivated` | `boolean` |  |

**Not in Blizzard's docs**

### KIOSK_SESSION_EXPIRATION_WARNING

`KIOSK_SESSION_EXPIRATION_WARNING`: `seconds`

| Payload | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |

**Not in Blizzard's docs**

### KIOSK_SESSION_EXPIRED

`KIOSK_SESSION_EXPIRED` (no payload)

**Not in Blizzard's docs**

### KNOWN_TITLES_UPDATE

`KNOWN_TITLES_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### LANGUAGE_LIST_CHANGED

`LANGUAGE_LIST_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### LEARNED_SPELL_IN_SKILL_LINE

`LEARNED_SPELL_IN_SKILL_LINE`: `spellID, skillLineIndex, isGuildPerkSpell`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `skillLineIndex` | `luaIndex` |  |
| `isGuildPerkSpell` | `bool` |  |

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### LEAVE_PARTY_CONFIRMATION

`LEAVE_PARTY_CONFIRMATION`: `reason`

| Payload | Type | Notes |
|---|---|---|
| `reason` | [`LeavePartyConfirmReason`](C_PartyInfo.md#enumleavepartyconfirmreason) |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### LEAVING_TUTORIAL_AREA

`LEAVING_TUTORIAL_AREA` (no payload)

Flags: `SynchronousEvent` · System: [Tutorial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TutorialDocumentation.lua) ([C_Tutorial](C_Tutorial.md))

### LEGACY_FRIEND_SYSTEM_STATUS_UPDATED

`LEGACY_FRIEND_SYSTEM_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### LEGACY_LOOT_RULES_CHANGED

`LEGACY_LOOT_RULES_CHANGED`: `isLegacyLootModeEnabled`

| Payload | Type | Notes |
|---|---|---|
| `isLegacyLootModeEnabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LET_RECENT_ALLIES_SEE_LOCATION_SETTING_UPDATED

`LET_RECENT_ALLIES_SEE_LOCATION_SETTING_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua) ([C_RecentAllies](C_RecentAllies.md))

### LFG_BOOT_PROPOSAL_UPDATE

`LFG_BOOT_PROPOSAL_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_COMPLETION_REWARD

`LFG_COMPLETION_REWARD` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_COOLDOWNS_UPDATED

`LFG_COOLDOWNS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_ENABLED_STATE_CHANGED

`LFG_ENABLED_STATE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_GROUP_DELISTED_LEADERSHIP_CHANGE

`LFG_GROUP_DELISTED_LEADERSHIP_CHANGE`: `listingName, automaticDelistTimeRemaining`

| Payload | Type | Notes |
|---|---|---|
| `listingName` | `string` |  |
| `automaticDelistTimeRemaining` | `number` |  |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_INVALID_ERROR_MESSAGE

`LFG_INVALID_ERROR_MESSAGE`: `reason, subReason1, subReason2`

| Payload | Type | Notes |
|---|---|---|
| `reason` | `number` |  |
| `subReason1` | `number` |  |
| `subReason2` | `number` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_LIST_ACTIVE_ENTRY_UPDATE

`LFG_LIST_ACTIVE_ENTRY_UPDATE`: `created?`

| Payload | Type | Notes |
|---|---|---|
| `created` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_APPLICANT_LIST_UPDATED

`LFG_LIST_APPLICANT_LIST_UPDATED`: `newPendingEntry?, newPendingEntryWithData?`

| Payload | Type | Notes |
|---|---|---|
| `newPendingEntry` | `bool` | nilable |
| `newPendingEntryWithData` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_APPLICANT_UPDATED

`LFG_LIST_APPLICANT_UPDATED`: `applicantID`

| Payload | Type | Notes |
|---|---|---|
| `applicantID` | `number` |  |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_APPLICATION_STATUS_UPDATED

`LFG_LIST_APPLICATION_STATUS_UPDATED`: `searchResultID, newStatus, oldStatus, groupName`

| Payload | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `newStatus` | `cstring` |  |
| `oldStatus` | `cstring` |  |
| `groupName` | `kstringLfgListChat` |  |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_AVAILABILITY_UPDATE

`LFG_LIST_AVAILABILITY_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_CENSORED_ACTIVE_ENTRY_UPDATE

`LFG_LIST_CENSORED_ACTIVE_ENTRY_UPDATE`: `isCensored`

| Payload | Type | Notes |
|---|---|---|
| `isCensored` | `bool` |  |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_ENTRY_CREATION_FAILED

`LFG_LIST_ENTRY_CREATION_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_ENTRY_EXPIRED_TIMEOUT

`LFG_LIST_ENTRY_EXPIRED_TIMEOUT` (no payload)

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_ENTRY_EXPIRED_TOO_MANY_PLAYERS

`LFG_LIST_ENTRY_EXPIRED_TOO_MANY_PLAYERS` (no payload)

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_JOINED_GROUP

`LFG_LIST_JOINED_GROUP`: `searchResultID, groupName`

| Payload | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `groupName` | `kstringLfgListChat` |  |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_REVEALED_CENSORED_ACTIVE_ENTRY

`LFG_LIST_REVEALED_CENSORED_ACTIVE_ENTRY` (no payload)

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_ROLE_UPDATE

`LFG_LIST_ROLE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGListRoles](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListRolesDocumentation.lua) ([C_LFGListRoles](C_LFGListRoles.md))

### LFG_LIST_SEARCH_FAILED

`LFG_LIST_SEARCH_FAILED`: `reason?`

| Payload | Type | Notes |
|---|---|---|
| `reason` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_SEARCH_RESULT_UPDATED

`LFG_LIST_SEARCH_RESULT_UPDATED`: `searchResultID`

| Payload | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_SEARCH_RESULTS_RECEIVED

`LFG_LIST_SEARCH_RESULTS_RECEIVED` (no payload)

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_SHOW_SEARCH

`LFG_LIST_SHOW_SEARCH`: `activityIDsFilter?, showAllLevelRanges`

| Payload | Type | Notes |
|---|---|---|
| `activityIDsFilter` | `table`&lt;`number`&gt; | nilable |
| `showAllLevelRanges` | `bool` |  |

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LIST_UPDATE_SEARCH_RESULTS

`LFG_LIST_UPDATE_SEARCH_RESULTS` (no payload)

Flags: `SynchronousEvent` · System: [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua) ([C_LFGList](C_LFGList.md))

### LFG_LOCK_INFO_RECEIVED

`LFG_LOCK_INFO_RECEIVED` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_OFFER_CONTINUE

`LFG_OFFER_CONTINUE`: `name, lfgDungeonsID, typeID`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `lfgDungeonsID` | `number` |  |
| `typeID` | `number` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_OPEN_FROM_GOSSIP

`LFG_OPEN_FROM_GOSSIP`: `dungeonID`

| Payload | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_PROPOSAL_DONE

`LFG_PROPOSAL_DONE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_PROPOSAL_FAILED

`LFG_PROPOSAL_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_PROPOSAL_SHOW

`LFG_PROPOSAL_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_PROPOSAL_SUCCEEDED

`LFG_PROPOSAL_SUCCEEDED` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_PROPOSAL_UPDATE

`LFG_PROPOSAL_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_QUEUE_STATUS_UPDATE

`LFG_QUEUE_STATUS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_READY_CHECK_DECLINED

`LFG_READY_CHECK_DECLINED`: `name`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_READY_CHECK_HIDE

`LFG_READY_CHECK_HIDE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_READY_CHECK_PLAYER_IS_READY

`LFG_READY_CHECK_PLAYER_IS_READY`: `name`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_READY_CHECK_SHOW

`LFG_READY_CHECK_SHOW`: `isRequeue`

| Payload | Type | Notes |
|---|---|---|
| `isRequeue` | `bool` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_READY_CHECK_UPDATE

`LFG_READY_CHECK_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_ROLE_CHECK_DECLINED

`LFG_ROLE_CHECK_DECLINED` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_ROLE_CHECK_HIDE

`LFG_ROLE_CHECK_HIDE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_ROLE_CHECK_ROLE_CHOSEN

`LFG_ROLE_CHECK_ROLE_CHOSEN`: `name, isTank, isHealer, isDamage`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isTank` | `bool` |  |
| `isHealer` | `bool` |  |
| `isDamage` | `bool` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_ROLE_CHECK_SHOW

`LFG_ROLE_CHECK_SHOW`: `isRequeue`

| Payload | Type | Notes |
|---|---|---|
| `isRequeue` | `bool` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_ROLE_CHECK_UPDATE

`LFG_ROLE_CHECK_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_ROLE_UPDATE

`LFG_ROLE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_UPDATE

`LFG_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LFG_UPDATE_RANDOM_INFO

`LFG_UPDATE_RANDOM_INFO` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### LIFESTEAL_UPDATE

`LIFESTEAL_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### LOADING_SCREEN_DISABLED

`LOADING_SCREEN_DISABLED` (no payload)

Flags: `SynchronousEvent` · System: [LoadingScreen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LoadingScreenDocumentation.lua)

### LOADING_SCREEN_ENABLED

`LOADING_SCREEN_ENABLED` (no payload)

Flags: `SynchronousEvent` · System: [LoadingScreen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LoadingScreenDocumentation.lua)

### LOBBY_MATCHMAKER_QUEUE_ABANDONED

`LOBBY_MATCHMAKER_QUEUE_ABANDONED` (no payload)

Flags: `SynchronousEvent` · System: [LobbyMatchmakerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LobbyMatchmakerInfoDocumentation.lua) ([C_LobbyMatchmakerInfo](C_LobbyMatchmakerInfo.md))

### LOBBY_MATCHMAKER_QUEUE_ERROR

`LOBBY_MATCHMAKER_QUEUE_ERROR` (no payload)

Flags: `SynchronousEvent` · System: [LobbyMatchmakerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LobbyMatchmakerInfoDocumentation.lua) ([C_LobbyMatchmakerInfo](C_LobbyMatchmakerInfo.md))

### LOBBY_MATCHMAKER_QUEUE_EXPIRED

`LOBBY_MATCHMAKER_QUEUE_EXPIRED` (no payload)

Flags: `SynchronousEvent` · System: [LobbyMatchmakerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LobbyMatchmakerInfoDocumentation.lua) ([C_LobbyMatchmakerInfo](C_LobbyMatchmakerInfo.md))

### LOBBY_MATCHMAKER_QUEUE_POPPED

`LOBBY_MATCHMAKER_QUEUE_POPPED` (no payload)

Flags: `SynchronousEvent` · System: [LobbyMatchmakerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LobbyMatchmakerInfoDocumentation.lua) ([C_LobbyMatchmakerInfo](C_LobbyMatchmakerInfo.md))

### LOBBY_MATCHMAKER_QUEUE_STATUS_UPDATE

`LOBBY_MATCHMAKER_QUEUE_STATUS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [LobbyMatchmakerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LobbyMatchmakerInfoDocumentation.lua) ([C_LobbyMatchmakerInfo](C_LobbyMatchmakerInfo.md))

### LOC_RESULT

`LOC_RESULT`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### LOCALPLAYER_PET_RENAMED

`LOCALPLAYER_PET_RENAMED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### LOGIN_STATE_CHANGED

`LOGIN_STATE_CHANGED` (no payload)

**Not in Blizzard's docs**

### LOGOUT_CANCEL

`LOGOUT_CANCEL` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### LOOT_BIND_CONFIRM

`LOOT_BIND_CONFIRM`: `lootSlot`

| Payload | Type | Notes |
|---|---|---|
| `lootSlot` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LOOT_CLOSED

`LOOT_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LOOT_HISTORY_CLEAR_HISTORY

`LOOT_HISTORY_CLEAR_HISTORY` (no payload)

Flags: `SynchronousEvent` · System: [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua) ([C_LootHistory](C_LootHistory.md))

### LOOT_HISTORY_GO_TO_ENCOUNTER

`LOOT_HISTORY_GO_TO_ENCOUNTER`: `encounterID`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

Flags: `UniqueEvent` · System: [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua) ([C_LootHistory](C_LootHistory.md))

### LOOT_HISTORY_ONE_HUNDRED_ROLL

`LOOT_HISTORY_ONE_HUNDRED_ROLL`: `encounterID, lootListKey`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListKey` | `number` |  |

Flags: `SynchronousEvent` · System: [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua) ([C_LootHistory](C_LootHistory.md))

### LOOT_HISTORY_UPDATE_DROP

`LOOT_HISTORY_UPDATE_DROP`: `encounterID, lootListKey`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListKey` | `number` |  |

Flags: `UniqueEvent` · System: [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua) ([C_LootHistory](C_LootHistory.md))

### LOOT_HISTORY_UPDATE_ENCOUNTER

`LOOT_HISTORY_UPDATE_ENCOUNTER`: `encounterID`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

Flags: `UniqueEvent` · System: [LootHistory](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootHistoryDocumentation.lua) ([C_LootHistory](C_LootHistory.md))

### LOOT_ITEM_AVAILABLE

`LOOT_ITEM_AVAILABLE`: `itemTooltip, lootHandle`

| Payload | Type | Notes |
|---|---|---|
| `itemTooltip` | `cstring` |  |
| `lootHandle` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LOOT_ITEM_ROLL_WON

`LOOT_ITEM_ROLL_WON`: `itemLink, rollQuantity, rollType, roll, upgraded`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |
| `rollQuantity` | `number` |  |
| `rollType` | `number` |  |
| `roll` | `number` |  |
| `upgraded` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LOOT_JOURNAL_ITEM_UPDATE

`LOOT_JOURNAL_ITEM_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [LootJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootJournalDocumentation.lua) ([C_LootJournal](C_LootJournal.md))

### LOOT_OPENED

`LOOT_OPENED`: `autoLoot, isFromItem`

| Payload | Type | Notes |
|---|---|---|
| `autoLoot` | `bool` |  |
| `isFromItem` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LOOT_READY

`LOOT_READY`: `autoloot`

| Payload | Type | Notes |
|---|---|---|
| `autoloot` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LOOT_ROLLS_COMPLETE

`LOOT_ROLLS_COMPLETE`: `lootHandle`

| Payload | Type | Notes |
|---|---|---|
| `lootHandle` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LOOT_SLOT_CHANGED

`LOOT_SLOT_CHANGED`: `lootSlot`

| Payload | Type | Notes |
|---|---|---|
| `lootSlot` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LOOT_SLOT_CLEARED

`LOOT_SLOT_CLEARED`: `lootSlot`

| Payload | Type | Notes |
|---|---|---|
| `lootSlot` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### LORE_TEXT_UPDATED_CAMPAIGN

`LORE_TEXT_UPDATED_CAMPAIGN`: `campaignID, textEntries`

| Payload | Type | Notes |
|---|---|---|
| `campaignID` | `number` |  |
| `textEntries` | `table`&lt;[`LoreTextEntry`](C_LoreText.md#loretextentry)&gt; |  |

Flags: `SynchronousEvent` · System: [LoreText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LoreTextDocumentation.lua) ([C_LoreText](C_LoreText.md))

### LOSS_OF_CONTROL_ADDED

`LOSS_OF_CONTROL_ADDED`: `unitTarget, effectIndex`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `effectIndex` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [LossOfControl](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlDocumentation.lua) ([C_LossOfControl](C_LossOfControl.md))

### LOSS_OF_CONTROL_COMMENTATOR_ADDED

`LOSS_OF_CONTROL_COMMENTATOR_ADDED`: `victim, effectIndex`

| Payload | Type | Notes |
|---|---|---|
| `victim` | `WOWGUID` |  |
| `effectIndex` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [LossOfControl](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlDocumentation.lua) ([C_LossOfControl](C_LossOfControl.md))

### LOSS_OF_CONTROL_COMMENTATOR_UPDATE

`LOSS_OF_CONTROL_COMMENTATOR_UPDATE`: `victim`

| Payload | Type | Notes |
|---|---|---|
| `victim` | `WOWGUID` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [LossOfControl](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlDocumentation.lua) ([C_LossOfControl](C_LossOfControl.md))

### LOSS_OF_CONTROL_UPDATE

`LOSS_OF_CONTROL_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [LossOfControl](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlDocumentation.lua) ([C_LossOfControl](C_LossOfControl.md))

### LUA_WARNING

`LUA_WARNING`: `warningText`

| Payload | Type | Notes |
|---|---|---|
| `warningText` | `cstring` |  |

Flags: `SynchronousEvent` · System: [ScriptWarnings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScriptWarningsDocumentation.lua)

### MACRO_ACTION_BLOCKED

`MACRO_ACTION_BLOCKED`: `function`

| Payload | Type | Notes |
|---|---|---|
| `function` | `cstring` |  |

Flags: `SynchronousEvent` · System: [RestrictedActions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsDocumentation.lua) ([C_RestrictedActions](C_RestrictedActions.md))

### MACRO_ACTION_FORBIDDEN

`MACRO_ACTION_FORBIDDEN`: `function`

| Payload | Type | Notes |
|---|---|---|
| `function` | `cstring` |  |

Flags: `SynchronousEvent` · System: [RestrictedActions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsDocumentation.lua) ([C_RestrictedActions](C_RestrictedActions.md))

### MAIL_CLOSED

`MAIL_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_FAILED

`MAIL_FAILED`: `itemID?`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_INBOX_UPDATE

`MAIL_INBOX_UPDATE` (no payload)

Flags: `SynchronousEvent` `UniqueEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_LOCK_SEND_ITEMS

`MAIL_LOCK_SEND_ITEMS`: `attachSlot, itemLink`

| Payload | Type | Notes |
|---|---|---|
| `attachSlot` | `luaIndex` |  |
| `itemLink` | `cstring` |  |

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_OPEN_ALL_CANCELED

`MAIL_OPEN_ALL_CANCELED` (no payload)

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_SEND_INFO_UPDATE

`MAIL_SEND_INFO_UPDATE` (no payload)

Flags: `SynchronousEvent` `UniqueEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_SEND_SUCCESS

`MAIL_SEND_SUCCESS` (no payload)

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_SHOW

`MAIL_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_SUCCESS

`MAIL_SUCCESS`: `itemID?`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIL_UNLOCK_SEND_ITEMS

`MAIL_UNLOCK_SEND_ITEMS` (no payload)

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### MAIN_SPEC_NEED_ROLL

`MAIN_SPEC_NEED_ROLL`: `rollID, roll, isWinning`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `roll` | `number` |  |
| `isWinning` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### MAJOR_FACTION_INTERACTION_ENDED

`MAJOR_FACTION_INTERACTION_ENDED` (no payload)

Flags: `SynchronousEvent` · System: [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua) ([C_MajorFactions](C_MajorFactions.md))

### MAJOR_FACTION_INTERACTION_STARTED

`MAJOR_FACTION_INTERACTION_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua) ([C_MajorFactions](C_MajorFactions.md))

### MAJOR_FACTION_RENOWN_LEVEL_CHANGED

`MAJOR_FACTION_RENOWN_LEVEL_CHANGED`: `majorFactionID, newRenownLevel, oldRenownLevel`

| Payload | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |
| `newRenownLevel` | `number` |  |
| `oldRenownLevel` | `number` |  |

Flags: `SynchronousEvent` · System: [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua) ([C_MajorFactions](C_MajorFactions.md))

### MAJOR_FACTION_UNLOCKED

`MAJOR_FACTION_UNLOCKED`: `majorFactionID`

| Payload | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

Flags: `SynchronousEvent` · System: [MajorFactionsUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsDocumentation.lua) ([C_MajorFactions](C_MajorFactions.md))

### MAP_EXPLORATION_UPDATED

`MAP_EXPLORATION_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [MapExplorationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapExplorationDocumentation.lua) ([C_MapExplorationInfo](C_MapExplorationInfo.md))

### MASTERY_UPDATE

`MASTERY_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### MAX_EXPANSION_LEVEL_UPDATED

`MAX_EXPANSION_LEVEL_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### MAX_SPELL_START_RECOVERY_OFFSET_CHANGED

`MAX_SPELL_START_RECOVERY_OFFSET_CHANGED`: `clampedNewQueueWindowMs`

| Payload | Type | Notes |
|---|---|---|
| `clampedNewQueueWindowMs` | `number` |  |

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### MENTORSHIP_STATUS_CHANGED

`MENTORSHIP_STATUS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [PlayerMentorship](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerMentorshipDocumentation.lua) ([C_PlayerMentorship](C_PlayerMentorship.md))

### MERCHANT_CLOSED

`MERCHANT_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [MerchantFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MerchantFrameDocumentation.lua) ([C_MerchantFrame](C_MerchantFrame.md))

### MERCHANT_CONFIRM_TRADE_TIMER_REMOVAL

`MERCHANT_CONFIRM_TRADE_TIMER_REMOVAL`: `itemLink`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### MERCHANT_FILTER_ITEM_UPDATE

`MERCHANT_FILTER_ITEM_UPDATE`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [MerchantFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MerchantFrameDocumentation.lua) ([C_MerchantFrame](C_MerchantFrame.md))

### MERCHANT_SHOW

`MERCHANT_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [MerchantFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MerchantFrameDocumentation.lua) ([C_MerchantFrame](C_MerchantFrame.md))

### MERCHANT_UPDATE

`MERCHANT_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [MerchantFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MerchantFrameDocumentation.lua) ([C_MerchantFrame](C_MerchantFrame.md))

### MIN_EXPANSION_LEVEL_UPDATED

`MIN_EXPANSION_LEVEL_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### MINIMAP_PING

`MINIMAP_PING`: `unitTarget, y, x`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `y` | `number` |  |
| `x` | `number` |  |

Flags: `SecretPayloads` `HasRestrictions` `CallbackEvent` · Forever (wowless): `callback` `noscript` `restricted` · System: [Minimap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapDocumentation.lua) ([C_Minimap](C_Minimap.md))

### MINIMAP_UPDATE_TRACKING

`MINIMAP_UPDATE_TRACKING` (no payload)

Flags: `UniqueEvent` · System: [Minimap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapDocumentation.lua) ([C_Minimap](C_Minimap.md))

### MINIMAP_UPDATE_ZOOM

`MINIMAP_UPDATE_ZOOM` (no payload)

Flags: `UniqueEvent` · System: [Minimap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapDocumentation.lua) ([C_Minimap](C_Minimap.md))

### MIRROR_TIMER_PAUSE

`MIRROR_TIMER_PAUSE`: `timerName, paused`

| Payload | Type | Notes |
|---|---|---|
| `timerName` | `cstring` |  |
| `paused` | `number` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### MIRROR_TIMER_START

`MIRROR_TIMER_START`: `timerName, value, maxValue, scale, paused, timerLabel`

| Payload | Type | Notes |
|---|---|---|
| `timerName` | `cstring` |  |
| `value` | `number` |  |
| `maxValue` | `number` |  |
| `scale` | `number` |  |
| `paused` | `number` |  |
| `timerLabel` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### MIRROR_TIMER_STOP

`MIRROR_TIMER_STOP`: `timerName`

| Payload | Type | Notes |
|---|---|---|
| `timerName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### MODIFIER_STATE_CHANGED

`MODIFIER_STATE_CHANGED`: `key, down`

| Payload | Type | Notes |
|---|---|---|
| `key` | `cstring` |  |
| `down` | `number` |  |

Flags: `SynchronousEvent` · System: [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua) ([C_KeyBindings](C_KeyBindings.md))

### MOUNT_CURSOR_CLEAR

`MOUNT_CURSOR_CLEAR` (no payload)

Flags: `SynchronousEvent` · System: [Cursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CursorDocumentation.lua) ([C_Cursor](C_Cursor.md))

### MOUNT_EQUIPMENT_APPLY_RESULT

`MOUNT_EQUIPMENT_APPLY_RESULT`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [MountJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountJournalDocumentation.lua) ([C_MountJournal](C_MountJournal.md))

### MOUNT_JOURNAL_SEARCH_UPDATED

`MOUNT_JOURNAL_SEARCH_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [MountJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountJournalDocumentation.lua) ([C_MountJournal](C_MountJournal.md))

### MOUNT_JOURNAL_USABILITY_CHANGED

`MOUNT_JOURNAL_USABILITY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [MountJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountJournalDocumentation.lua) ([C_MountJournal](C_MountJournal.md))

### MOVE_OUT_RESERVATION_UPDATED

`MOVE_OUT_RESERVATION_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### MUTELIST_UPDATE

`MUTELIST_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### MYTHIC_PLUS_CURRENT_AFFIX_UPDATE

`MYTHIC_PLUS_CURRENT_AFFIX_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua) ([C_MythicPlus](C_MythicPlus.md))

### MYTHIC_PLUS_NEW_WEEKLY_RECORD

`MYTHIC_PLUS_NEW_WEEKLY_RECORD`: `mapChallengeModeID, completionMilliseconds, level`

| Payload | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `completionMilliseconds` | `number` |  |
| `level` | `number` |  |

Flags: `SynchronousEvent` · System: [MythicPlusInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MythicPlusInfoDocumentation.lua) ([C_MythicPlus](C_MythicPlus.md))

### NAME_PLATE_CREATED

`NAME_PLATE_CREATED`: `namePlateFrame`

| Payload | Type | Notes |
|---|---|---|
| `namePlateFrame` | `NamePlateFrame` |  |

Flags: `SynchronousEvent` · System: [NamePlateManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateManagerDocumentation.lua) ([C_NamePlateManager](C_NamePlateManager.md))

### NAME_PLATE_UNIT_ADDED

`NAME_PLATE_UNIT_ADDED`: `unitToken`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | [`UnitTokenType`](types-2.md#enumunittokentype) |  |

Flags: `SynchronousEvent` · System: [NamePlateManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateManagerDocumentation.lua) ([C_NamePlateManager](C_NamePlateManager.md))

### NAME_PLATE_UNIT_BEHIND_CAMERA_CHANGED

`NAME_PLATE_UNIT_BEHIND_CAMERA_CHANGED`: `unitTarget, isBehindCamera`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isBehindCamera` | `bool` |  |

Flags: `SynchronousEvent` · System: [NamePlateManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateManagerDocumentation.lua) ([C_NamePlateManager](C_NamePlateManager.md))

### NAME_PLATE_UNIT_REMOVED

`NAME_PLATE_UNIT_REMOVED`: `unitToken`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | [`UnitTokenType`](types-2.md#enumunittokentype) |  |

Flags: `SynchronousEvent` · System: [NamePlateManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateManagerDocumentation.lua) ([C_NamePlateManager](C_NamePlateManager.md))

### NAVIGATION_DESTINATION_REACHED

`NAVIGATION_DESTINATION_REACHED`: `isWaypoint`

| Payload | Type | Notes |
|---|---|---|
| `isWaypoint` | `bool` |  |

Flags: `SynchronousEvent` · System: [InGameNavigation](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InGameNavigationDocumentation.lua) ([C_Navigation](C_Navigation.md))

### NAVIGATION_FRAME_CREATED

`NAVIGATION_FRAME_CREATED`: `region`

| Payload | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |

Flags: `SynchronousEvent` · System: [InGameNavigation](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InGameNavigationDocumentation.lua) ([C_Navigation](C_Navigation.md))

### NAVIGATION_FRAME_DESTROYED

`NAVIGATION_FRAME_DESTROYED` (no payload)

Flags: `SynchronousEvent` · System: [InGameNavigation](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InGameNavigationDocumentation.lua) ([C_Navigation](C_Navigation.md))

### NEIGHBORHOOD_GUILD_SIZE_VALIDATED

`NEIGHBORHOOD_GUILD_SIZE_VALIDATED`: `approved`

| Payload | Type | Notes |
|---|---|---|
| `approved` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### NEIGHBORHOOD_INFO_UPDATED

`NEIGHBORHOOD_INFO_UPDATED`: `neighborhoodInfo`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](types-2.md#neighborhoodinfo) |  |

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### NEIGHBORHOOD_INITIATIVE_UPDATED

`NEIGHBORHOOD_INITIATIVE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [NeighborhoodInitiative](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativeDocumentation.lua) ([C_NeighborhoodInitiative](C_NeighborhoodInitiative.md))

### NEIGHBORHOOD_INVITE_RESPONSE

`NEIGHBORHOOD_INVITE_RESPONSE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`NeighborhoodInviteResult`](types.md#enumneighborhoodinviteresult) |  |

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### NEIGHBORHOOD_LIST_UPDATED

`NEIGHBORHOOD_LIST_UPDATED`: `result, neighborhoodInfos?`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |
| `neighborhoodInfos` | `table`&lt;[`NeighborhoodInfo`](types-2.md#neighborhoodinfo)&gt; | nilable |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### NEIGHBORHOOD_MAP_DATA_UPDATED

`NEIGHBORHOOD_MAP_DATA_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### NEIGHBORHOOD_NAME_UPDATED

`NEIGHBORHOOD_NAME_UPDATED`: `neighborhoodGuid, neighborhoodName`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |
| `neighborhoodName` | `cstring` |  |

Flags: `UniqueEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### NEIGHBORHOOD_NAME_VALIDATED

`NEIGHBORHOOD_NAME_VALIDATED`: `approved`

| Payload | Type | Notes |
|---|---|---|
| `approved` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### NEUTRAL_FACTION_SELECT_RESULT

`NEUTRAL_FACTION_SELECT_RESULT`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### NEW_HOUSING_ITEM_ACQUIRED

`NEW_HOUSING_ITEM_ACQUIRED`: `itemType, itemName, icon?`

| Payload | Type | Notes |
|---|---|---|
| `itemType` | [`HousingItemToastType`](C_Housing.md#enumhousingitemtoasttype) |  |
| `itemName` | `cstring` |  |
| `icon` | `fileID` | nilable |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### NEW_MATCHMAKING_PARTY_INVITE

`NEW_MATCHMAKING_PARTY_INVITE` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### NEW_MOUNT_ADDED

`NEW_MOUNT_ADDED`: `mountID`

| Payload | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

Flags: `SynchronousEvent` · System: [MountJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountJournalDocumentation.lua) ([C_MountJournal](C_MountJournal.md))

### NEW_PET_ADDED

`NEW_PET_ADDED`: `battlePetGUID`

| Payload | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### NEW_RECIPE_LEARNED

`NEW_RECIPE_LEARNED`: `recipeID, recipeLevel?, baseRecipeID?`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `recipeLevel` | `luaIndex` | nilable |
| `baseRecipeID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### NEW_RUNEFORGE_POWER_ADDED

`NEW_RUNEFORGE_POWER_ADDED`: `powerID`

| Payload | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

Flags: `SynchronousEvent` · System: [LegendaryCrafting](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LegendaryCraftingDocumentation.lua) ([C_LegendaryCrafting](C_LegendaryCrafting.md))

### NEW_TOY_ADDED

`NEW_TOY_ADDED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [ToyBoxInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ToyBoxInfoDocumentation.lua) ([C_ToyBoxInfo](C_ToyBoxInfo.md))

### NEW_WARBAND_SCENE_ADDED

`NEW_WARBAND_SCENE_ADDED`: `warbandScenID`

| Payload | Type | Notes |
|---|---|---|
| `warbandScenID` | `number` |  |

Flags: `SynchronousEvent` · System: [WarbandSceneInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarbandSceneInfoDocumentation.lua) ([C_WarbandScene](C_WarbandScene.md))

### NEW_WMO_CHUNK

`NEW_WMO_CHUNK` (no payload)

Flags: `SynchronousEvent` · System: [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua) ([C_Map](C_Map.md))

### NEWCOMER_GRADUATION

`NEWCOMER_GRADUATION` (no payload)

Flags: `SynchronousEvent` · System: [PlayerMentorship](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerMentorshipDocumentation.lua) ([C_PlayerMentorship](C_PlayerMentorship.md))

### NOTCHED_DISPLAY_MODE_CHANGED

`NOTCHED_DISPLAY_MODE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [UI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIManagerDocumentation.lua) ([C_UI](C_UI.md))

### NOTIFY_CHAT_SUPPRESSED

`NOTIFY_CHAT_SUPPRESSED` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### NOTIFY_PVP_AFK_RESULT

`NOTIFY_PVP_AFK_RESULT`: `offender, numBlackMarksOnOffender, numPlayersIHaveReported`

| Payload | Type | Notes |
|---|---|---|
| `offender` | `cstring` |  |
| `numBlackMarksOnOffender` | `number` |  |
| `numPlayersIHaveReported` | `number` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### NOTIFY_TURN_STRAFE_CHANGE

`NOTIFY_TURN_STRAFE_CHANGE` (no payload)

Flags: `SynchronousEvent` · System: [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua) ([C_KeyBindings](C_KeyBindings.md))

### NPE_TUTORIAL_UPDATE

`NPE_TUTORIAL_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Tutorial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TutorialDocumentation.lua) ([C_Tutorial](C_Tutorial.md))

### OBJECT_ENTERED_AOI

`OBJECT_ENTERED_AOI`: `guid`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### OBJECT_LEFT_AOI

`OBJECT_LEFT_AOI`: `guid`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### OBLITERUM_FORGE_PENDING_ITEM_CHANGED

`OBLITERUM_FORGE_PENDING_ITEM_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### OPEN_CHARTER_CONFIRMATION_UI

`OPEN_CHARTER_CONFIRMATION_UI`: `neighborhoodName, locationName`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodName` | `string` |  |
| `locationName` | `string` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### OPEN_CREATE_CHARTER_NEIGHBORHOOD_UI

`OPEN_CREATE_CHARTER_NEIGHBORHOOD_UI`: `locationName`

| Payload | Type | Notes |
|---|---|---|
| `locationName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### OPEN_CREATE_GUILD_NEIGHBORHOOD_UI

`OPEN_CREATE_GUILD_NEIGHBORHOOD_UI`: `locationName`

| Payload | Type | Notes |
|---|---|---|
| `locationName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### OPEN_MASTER_LOOT_LIST

`OPEN_MASTER_LOOT_LIST` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### OPEN_NEIGHBORHOOD_CHARTER

`OPEN_NEIGHBORHOOD_CHARTER`: `neighborhoodInfo, signatures, requiredSignatures`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](types-2.md#neighborhoodinfo) |  |
| `signatures` | `table`&lt;`string`&gt; |  |
| `requiredSignatures` | `number` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### OPEN_NEIGHBORHOOD_CHARTER_SIGNATURE_REQUEST

`OPEN_NEIGHBORHOOD_CHARTER_SIGNATURE_REQUEST`: `neighborhoodInfo`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](types-2.md#neighborhoodinfo) |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### OPEN_PLOT_CORNERSTONE

`OPEN_PLOT_CORNERSTONE` (no payload)

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### OPEN_RECIPE_RESPONSE

`OPEN_RECIPE_RESPONSE`: `recipeID, skillLineID, expansionSkillLineID`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `skillLineID` | `number` |  |
| `expansionSkillLineID` | `number` |  |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### OPEN_SPLASH_SCREEN

`OPEN_SPLASH_SCREEN`: `info?`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`SplashScreenInfo`](C_SplashScreen.md#splashscreeninfo) | nilable |

Flags: `SynchronousEvent` · System: [SplashScreen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SplashScreenDocumentation.lua) ([C_SplashScreen](C_SplashScreen.md))

### OPEN_TABARD_FRAME

`OPEN_TABARD_FRAME` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### OWNED_AUCTION_BIDDER_INFO_RECEIVED

`OWNED_AUCTION_BIDDER_INFO_RECEIVED`: `auctionID, bidderName`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |
| `bidderName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### OWNED_AUCTIONS_UPDATED

`OWNED_AUCTIONS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED

`PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED`: `playerName, maxEligibleLevel`

Signaled when responses come in from RequestPartyEligibilityForDelveTiers.

| Payload | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `maxEligibleLevel` | `number` |  |

Flags: `SynchronousEvent` · System: [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua) ([C_DelvesUI](C_DelvesUI.md))

### PARTY_INVITE_CANCEL

`PARTY_INVITE_CANCEL` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PARTY_INVITE_REQUEST

`PARTY_INVITE_REQUEST`: `name, isTank, isHealer, isDamage, isNativeRealm, allowMultipleRoles, inviterGUID, questSessionActive`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isTank` | `bool` |  |
| `isHealer` | `bool` |  |
| `isDamage` | `bool` |  |
| `isNativeRealm` | `bool` |  |
| `allowMultipleRoles` | `bool` |  |
| `inviterGUID` | `WOWGUID` |  |
| `questSessionActive` | `bool` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PARTY_KILL

`PARTY_KILL`: `attackerGUID, targetGUID`

| Payload | Type | Notes |
|---|---|---|
| `attackerGUID` | `WOWGUID` |  |
| `targetGUID` | `WOWGUID` |  |

Flags: `SecretWhenUnitIdentityRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PARTY_LEADER_CHANGED

`PARTY_LEADER_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PARTY_LFG_RESTRICTED

`PARTY_LFG_RESTRICTED` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PARTY_LOOT_METHOD_CHANGED

`PARTY_LOOT_METHOD_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PARTY_MEMBER_DISABLE

`PARTY_MEMBER_DISABLE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PARTY_MEMBER_ENABLE

`PARTY_MEMBER_ENABLE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PENDING_AZERITE_ESSENCE_CHANGED

`PENDING_AZERITE_ESSENCE_CHANGED`: `essenceID?`

| Payload | Type | Notes |
|---|---|---|
| `essenceID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua) ([C_AzeriteEssence](C_AzeriteEssence.md))

### PENDING_NEIGHBORHOOD_INVITES_RECIEVED

`PENDING_NEIGHBORHOOD_INVITES_RECIEVED`: `result, pendingInviteList?`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`NeighborhoodInviteResult`](types.md#enumneighborhoodinviteresult) |  |
| `pendingInviteList` | `table`&lt;`string`&gt; | nilable |

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### PERKS_ACTIVITIES_TRACKED_LIST_CHANGED

`PERKS_ACTIVITIES_TRACKED_LIST_CHANGED`: `perksActivityID, added`

| Payload | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |
| `added` | `bool` |  |

Flags: `SynchronousEvent` · System: [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua) ([C_PerksActivities](C_PerksActivities.md))

### PERKS_ACTIVITIES_TRACKED_UPDATED

`PERKS_ACTIVITIES_TRACKED_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua) ([C_PerksActivities](C_PerksActivities.md))

### PERKS_ACTIVITIES_UPDATED

`PERKS_ACTIVITIES_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua) ([C_PerksActivities](C_PerksActivities.md))

### PERKS_ACTIVITY_COMPLETED

`PERKS_ACTIVITY_COMPLETED`: `perksActivityID`

| Payload | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksActivities](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksActivitiesDocumentation.lua) ([C_PerksActivities](C_PerksActivities.md))

### PERKS_PROGRAM_ADD_PENDING_SHOP_ITEM

`PERKS_PROGRAM_ADD_PENDING_SHOP_ITEM`: `vendorItemID`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_CLOSE

`PERKS_PROGRAM_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_CURRENCY_AWARDED

`PERKS_PROGRAM_CURRENCY_AWARDED`: `value`

| Payload | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_CURRENCY_REFRESH

`PERKS_PROGRAM_CURRENCY_REFRESH`: `oldValue, newValue`

| Payload | Type | Notes |
|---|---|---|
| `oldValue` | `number` |  |
| `newValue` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_DATA_REFRESH

`PERKS_PROGRAM_DATA_REFRESH` (no payload)

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_DATA_SPECIFIC_ITEM_REFRESH

`PERKS_PROGRAM_DATA_SPECIFIC_ITEM_REFRESH`: `vendorItemID`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_DISABLED

`PERKS_PROGRAM_DISABLED` (no payload)

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_OPEN

`PERKS_PROGRAM_OPEN` (no payload)

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_PURCHASE_CART_SUCCESS

`PERKS_PROGRAM_PURCHASE_CART_SUCCESS`: `vendorItemIDs`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemIDs` | `table`&lt;`number`&gt; |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_PURCHASE_SUCCESS

`PERKS_PROGRAM_PURCHASE_SUCCESS`: `vendorItemID`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_REFUND_SUCCESS

`PERKS_PROGRAM_REFUND_SUCCESS`: `vendorItemID`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_REMOVE_PENDING_SHOP_ITEM

`PERKS_PROGRAM_REMOVE_PENDING_SHOP_ITEM`: `vendorItemID`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_RESULT_ERROR

`PERKS_PROGRAM_RESULT_ERROR` (no payload)

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PERKS_PROGRAM_SET_FROZEN_ITEM

`PERKS_PROGRAM_SET_FROZEN_ITEM`: `vendorItemID`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### PET_ATTACK_START

`PET_ATTACK_START` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_ATTACK_STOP

`PET_ATTACK_STOP` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_BAR_HIDEGRID

`PET_BAR_HIDEGRID` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_BAR_SHOWGRID

`PET_BAR_SHOWGRID` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_BAR_UPDATE

`PET_BAR_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### PET_BAR_UPDATE_COOLDOWN

`PET_BAR_UPDATE_COOLDOWN` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_BAR_UPDATE_USABLE

`PET_BAR_UPDATE_USABLE` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PET_BATTLE_ABILITY_CHANGED

`PET_BATTLE_ABILITY_CHANGED`: `owner, petIndex, abilityID`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `abilityID` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_ACTION_SELECTED

`PET_BATTLE_ACTION_SELECTED` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_AURA_APPLIED

`PET_BATTLE_AURA_APPLIED`: `owner, petIndex, auraInstanceID`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `auraInstanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_AURA_CANCELED

`PET_BATTLE_AURA_CANCELED`: `owner, petIndex, auraInstanceID`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `auraInstanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_AURA_CHANGED

`PET_BATTLE_AURA_CHANGED`: `owner, petIndex, auraInstanceID`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `auraInstanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_CAPTURED

`PET_BATTLE_CAPTURED`: `owner, petIndex`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_CLOSE

`PET_BATTLE_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_FINAL_ROUND

`PET_BATTLE_FINAL_ROUND`: `owner`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_HEALTH_CHANGED

`PET_BATTLE_HEALTH_CHANGED`: `owner, petIndex, healthChange`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `healthChange` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_LEVEL_CHANGED

`PET_BATTLE_LEVEL_CHANGED`: `owner, petIndex, newLevel`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `newLevel` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_LOOT_RECEIVED

`PET_BATTLE_LOOT_RECEIVED`: `typeIdentifier, itemLink, quantity`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### PET_BATTLE_MAX_HEALTH_CHANGED

`PET_BATTLE_MAX_HEALTH_CHANGED`: `owner, petIndex, healthChange`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `healthChange` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_OPENING_DONE

`PET_BATTLE_OPENING_DONE` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_OPENING_START

`PET_BATTLE_OPENING_START` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_OVER

`PET_BATTLE_OVER` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_OVERRIDE_ABILITY

`PET_BATTLE_OVERRIDE_ABILITY`: `abilityIndex`

| Payload | Type | Notes |
|---|---|---|
| `abilityIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_PET_CHANGED

`PET_BATTLE_PET_CHANGED`: `owner`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_PET_ROUND_PLAYBACK_COMPLETE

`PET_BATTLE_PET_ROUND_PLAYBACK_COMPLETE`: `roundNumber`

| Payload | Type | Notes |
|---|---|---|
| `roundNumber` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_PET_ROUND_RESULTS

`PET_BATTLE_PET_ROUND_RESULTS`: `roundNumber`

| Payload | Type | Notes |
|---|---|---|
| `roundNumber` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_PET_TYPE_CHANGED

`PET_BATTLE_PET_TYPE_CHANGED`: `owner, petIndex, stateValue`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `stateValue` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_PVP_DUEL_REQUEST_CANCEL

`PET_BATTLE_PVP_DUEL_REQUEST_CANCEL` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_PVP_DUEL_REQUESTED

`PET_BATTLE_PVP_DUEL_REQUESTED`: `fullName`

| Payload | Type | Notes |
|---|---|---|
| `fullName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_QUEUE_PROPOSAL_ACCEPTED

`PET_BATTLE_QUEUE_PROPOSAL_ACCEPTED` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_QUEUE_PROPOSAL_DECLINED

`PET_BATTLE_QUEUE_PROPOSAL_DECLINED` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_QUEUE_PROPOSE_MATCH

`PET_BATTLE_QUEUE_PROPOSE_MATCH` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_QUEUE_STATUS

`PET_BATTLE_QUEUE_STATUS` (no payload)

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_BATTLE_XP_CHANGED

`PET_BATTLE_XP_CHANGED`: `owner, petIndex, xpChange`

| Payload | Type | Notes |
|---|---|---|
| `owner` | `number` |  |
| `petIndex` | `number` |  |
| `xpChange` | `number` |  |

Flags: `SynchronousEvent` · System: [BattlePet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetDocumentation.lua)

### PET_DISMISS_START

`PET_DISMISS_START`: `delay`

| Payload | Type | Notes |
|---|---|---|
| `delay` | `number` |  |

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_FORCE_NAME_DECLENSION

`PET_FORCE_NAME_DECLENSION`: `name, petNumber?, declinedName1?, declinedName2?, declinedName3?, declinedName4?, declinedName5?`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `petNumber` | `number` | nilable |
| `declinedName1` | `cstring` | nilable |
| `declinedName2` | `cstring` | nilable |
| `declinedName3` | `cstring` | nilable |
| `declinedName4` | `cstring` | nilable |
| `declinedName5` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_INFO_UPDATE

`PET_INFO_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [StableInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StableInfoDocumentation.lua) ([C_StableInfo](C_StableInfo.md))

### PET_JOURNAL_AUTO_SLOTTED_PET

`PET_JOURNAL_AUTO_SLOTTED_PET`: `slotIndex, battlePetGUID`

| Payload | Type | Notes |
|---|---|---|
| `slotIndex` | `number` |  |
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_JOURNAL_CAGE_FAILED

`PET_JOURNAL_CAGE_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_JOURNAL_LIST_UPDATE

`PET_JOURNAL_LIST_UPDATE` (no payload)

Flags: `SynchronousEvent` `UniqueEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_JOURNAL_NEW_BATTLE_SLOT

`PET_JOURNAL_NEW_BATTLE_SLOT` (no payload)

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_JOURNAL_PET_DELETED

`PET_JOURNAL_PET_DELETED`: `battlePetGUID`

| Payload | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_JOURNAL_PET_RESTORED

`PET_JOURNAL_PET_RESTORED`: `battlePetGUID`

| Payload | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_JOURNAL_PET_REVOKED

`PET_JOURNAL_PET_REVOKED`: `battlePetGUID`

| Payload | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_JOURNAL_PETS_HEALED

`PET_JOURNAL_PETS_HEALED` (no payload)

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_JOURNAL_TRAP_LEVEL_SET

`PET_JOURNAL_TRAP_LEVEL_SET`: `trapLevel`

| Payload | Type | Notes |
|---|---|---|
| `trapLevel` | `number` |  |

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### PET_ORDER_MOVE_TO_PENDING_CHANGED

`PET_ORDER_MOVE_TO_PENDING_CHANGED`: `isPetOrderMoveToPending`

| Payload | Type | Notes |
|---|---|---|
| `isPetOrderMoveToPending` | `bool` |  |

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_SPECIALIZATION_CHANGED

`PET_SPECIALIZATION_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### PET_STABLE_CLOSED

`PET_STABLE_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [StableInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StableInfoDocumentation.lua) ([C_StableInfo](C_StableInfo.md))

### PET_STABLE_FAVORITES_UPDATED

`PET_STABLE_FAVORITES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [StableInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StableInfoDocumentation.lua) ([C_StableInfo](C_StableInfo.md))

### PET_STABLE_SHOW

`PET_STABLE_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [StableInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StableInfoDocumentation.lua) ([C_StableInfo](C_StableInfo.md))

### PET_STABLE_UPDATE

`PET_STABLE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [StableInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StableInfoDocumentation.lua) ([C_StableInfo](C_StableInfo.md))

### PET_STATS_UPDATE

`PET_STATS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### PET_UI_CLOSE

`PET_UI_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### PET_UI_UPDATE

`PET_UI_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PETITION_CLOSED

`PETITION_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GMTicketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GMTicketInfoDocumentation.lua)

### PETITION_SHOW

`PETITION_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [GMTicketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GMTicketInfoDocumentation.lua)

### PHOTO_SHARING_AUTHORIZATION_NEEDED

`PHOTO_SHARING_AUTHORIZATION_NEEDED` (no payload)

Flags: `SynchronousEvent` · System: [PhotoSharingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PhotoSharingUIDocumentation.lua) ([C_PhotoSharing](C_PhotoSharing.md))

### PHOTO_SHARING_AUTHORIZATION_UPDATED

`PHOTO_SHARING_AUTHORIZATION_UPDATED`: `showNotification`

| Payload | Type | Notes |
|---|---|---|
| `showNotification` | `bool` |  |

Flags: `SynchronousEvent` · System: [PhotoSharingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PhotoSharingUIDocumentation.lua) ([C_PhotoSharing](C_PhotoSharing.md))

### PHOTO_SHARING_PHOTO_UPLOAD_STATUS

`PHOTO_SHARING_PHOTO_UPLOAD_STATUS`: `uploadStatus`

| Payload | Type | Notes |
|---|---|---|
| `uploadStatus` | [`PhotoSharingUploadStatus`](types.md#enumphotosharinguploadstatus) |  |

Flags: `SynchronousEvent` · System: [PhotoSharingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PhotoSharingUIDocumentation.lua) ([C_PhotoSharing](C_PhotoSharing.md))

### PHOTO_SHARING_SCREENSHOT_READY

`PHOTO_SHARING_SCREENSHOT_READY` (no payload)

Flags: `SynchronousEvent` · System: [PhotoSharingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PhotoSharingUIDocumentation.lua) ([C_PhotoSharing](C_PhotoSharing.md))

### PHOTO_SHARING_THIRD_PARTY_AUTHORIZATION_NEEDED

`PHOTO_SHARING_THIRD_PARTY_AUTHORIZATION_NEEDED`: `authUrl`

| Payload | Type | Notes |
|---|---|---|
| `authUrl` | `string` |  |

Flags: `SynchronousEvent` · System: [PhotoSharingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PhotoSharingUIDocumentation.lua) ([C_PhotoSharing](C_PhotoSharing.md))

### PING_SYSTEM_ERROR

`PING_SYSTEM_ERROR`: `error`

| Payload | Type | Notes |
|---|---|---|
| `error` | `cstring` |  |

Flags: `SynchronousEvent` · System: [PingManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerDocumentation.lua) ([C_Ping](C_Ping.md))

### PLAY_MOVIE

`PLAY_MOVIE`: `movieID`

| Payload | Type | Notes |
|---|---|---|
| `movieID` | `number` |  |

Flags: `SynchronousEvent` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### PLAYER_ACCOUNT_BANK_TAB_SLOTS_CHANGED

`PLAYER_ACCOUNT_BANK_TAB_SLOTS_CHANGED`: `slot`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent` · System: [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua) ([C_Bank](C_Bank.md))

### PLAYER_ALIVE

`PLAYER_ALIVE` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### PLAYER_AVG_ITEM_LEVEL_UPDATE

`PLAYER_AVG_ITEM_LEVEL_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### PLAYER_CAMPING

`PLAYER_CAMPING` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### PLAYER_CAN_GLIDE_CHANGED

`PLAYER_CAN_GLIDE_CHANGED`: `canGlide`

| Payload | Type | Notes |
|---|---|---|
| `canGlide` | `bool` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_CHARACTER_LIST_UPDATED

`PLAYER_CHARACTER_LIST_UPDATED`: `characterInfos, ownerListIndex`

| Payload | Type | Notes |
|---|---|---|
| `characterInfos` | `table`&lt;[`HouseOwnerCharacterInfo`](types-2.md#houseownercharacterinfo)&gt; |  |
| `ownerListIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### PLAYER_CHOICE_CLOSE

`PLAYER_CHOICE_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua) ([C_PlayerChoice](C_PlayerChoice.md))

### PLAYER_CHOICE_UPDATE

`PLAYER_CHOICE_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [PlayerChoice](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceDocumentation.lua) ([C_PlayerChoice](C_PlayerChoice.md))

### PLAYER_CONTROL_GAINED

`PLAYER_CONTROL_GAINED` (no payload)

Flags: `SynchronousEvent` · System: [LossOfControl](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlDocumentation.lua) ([C_LossOfControl](C_LossOfControl.md))

### PLAYER_CONTROL_LOST

`PLAYER_CONTROL_LOST` (no payload)

Flags: `SynchronousEvent` · System: [LossOfControl](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlDocumentation.lua) ([C_LossOfControl](C_LossOfControl.md))

### PLAYER_DAMAGE_DONE_MODS

`PLAYER_DAMAGE_DONE_MODS`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_DEAD

`PLAYER_DEAD` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### PLAYER_DIFFICULTY_CHANGED

`PLAYER_DIFFICULTY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PLAYER_ENTER_COMBAT

`PLAYER_ENTER_COMBAT` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_ENTERING_BATTLEGROUND

`PLAYER_ENTERING_BATTLEGROUND` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PLAYER_ENTERING_WORLD

`PLAYER_ENTERING_WORLD`: `isInitialLogin, isReloadingUi`

| Payload | Type | Notes |
|---|---|---|
| `isInitialLogin` | `bool` |  |
| `isReloadingUi` | `bool` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### PLAYER_EQUIPMENT_CHANGED

`PLAYER_EQUIPMENT_CHANGED`: `equipmentSlot, hasCurrent`

| Payload | Type | Notes |
|---|---|---|
| `equipmentSlot` | `number` |  |
| `hasCurrent` | `bool` |  |

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### PLAYER_FARSIGHT_FOCUS_CHANGED

`PLAYER_FARSIGHT_FOCUS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_FLAGS_CHANGED

`PLAYER_FLAGS_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_FOCUS_CHANGED

`PLAYER_FOCUS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_GAINS_VEHICLE_DATA

`PLAYER_GAINS_VEHICLE_DATA`: `unitTarget, vehicleUIIndicatorID`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `vehicleUIIndicatorID` | `number` |  |

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### PLAYER_GUILD_UPDATE

`PLAYER_GUILD_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### PLAYER_HOUSE_LIST_UPDATED

`PLAYER_HOUSE_LIST_UPDATED`: `houseInfos`

| Payload | Type | Notes |
|---|---|---|
| `houseInfos` | `table`&lt;[`HouseInfo`](types-2.md#houseinfo)&gt; |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### PLAYER_IMPULSE_APPLIED

`PLAYER_IMPULSE_APPLIED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_IN_COMBAT_CHANGED

`PLAYER_IN_COMBAT_CHANGED`: `inCombat`

| Payload | Type | Notes |
|---|---|---|
| `inCombat` | `bool` |  |

Flags: `SynchronousEvent` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PLAYER_INSIDE_QUEST_BLOB_STATE_CHANGED

`PLAYER_INSIDE_QUEST_BLOB_STATE_CHANGED`: `questID, isInside`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `isInside` | `bool` |  |

Flags: `SynchronousEvent` · System: [Minimap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapDocumentation.lua) ([C_Minimap](C_Minimap.md))

### PLAYER_INTERACTION_MANAGER_FRAME_HIDE

`PLAYER_INTERACTION_MANAGER_FRAME_HIDE`: `type`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](types.md#enumplayerinteractiontype) |  |

Flags: `SynchronousEvent` · System: [PlayerInteractionManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerInteractionManagerDocumentation.lua) ([C_PlayerInteractionManager](C_PlayerInteractionManager.md))

### PLAYER_INTERACTION_MANAGER_FRAME_SHOW

`PLAYER_INTERACTION_MANAGER_FRAME_SHOW`: `type`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](types.md#enumplayerinteractiontype) |  |

Flags: `SynchronousEvent` · System: [PlayerInteractionManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerInteractionManagerDocumentation.lua) ([C_PlayerInteractionManager](C_PlayerInteractionManager.md))

### PLAYER_IS_GLIDING_CHANGED

`PLAYER_IS_GLIDING_CHANGED`: `isGliding`

| Payload | Type | Notes |
|---|---|---|
| `isGliding` | `bool` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_JOINED_PVP_MATCH

`PLAYER_JOINED_PVP_MATCH` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PLAYER_LEARN_PVP_TALENT_FAILED

`PLAYER_LEARN_PVP_TALENT_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### PLAYER_LEARN_TALENT_FAILED

`PLAYER_LEARN_TALENT_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### PLAYER_LEAVE_COMBAT

`PLAYER_LEAVE_COMBAT` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_LEAVING_WORLD

`PLAYER_LEAVING_WORLD` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### PLAYER_LEVEL_CHANGED

`PLAYER_LEVEL_CHANGED`: `oldLevel, newLevel, real`

| Payload | Type | Notes |
|---|---|---|
| `oldLevel` | `number` |  |
| `newLevel` | `number` |  |
| `real` | `bool` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_LEVEL_UP

`PLAYER_LEVEL_UP`: `level, healthDelta, powerDelta, numNewTalents, numNewPvpTalentSlots, strengthDelta, agilityDelta, staminaDelta, intellectDelta, spiritDelta`

| Payload | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `healthDelta` | `number` |  |
| `powerDelta` | `number` |  |
| `numNewTalents` | `number` |  |
| `numNewPvpTalentSlots` | `number` |  |
| `strengthDelta` | `number` |  |
| `agilityDelta` | `number` |  |
| `staminaDelta` | `number` |  |
| `intellectDelta` | `number` |  |
| `spiritDelta` | `number` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_LOGIN

`PLAYER_LOGIN` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### PLAYER_LOGOUT

`PLAYER_LOGOUT` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### PLAYER_LOOT_SPEC_UPDATED

`PLAYER_LOOT_SPEC_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### PLAYER_LOSES_VEHICLE_DATA

`PLAYER_LOSES_VEHICLE_DATA`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### PLAYER_MAP_CHANGED

`PLAYER_MAP_CHANGED`: `oldMapID, newMapID`

| Payload | Type | Notes |
|---|---|---|
| `oldMapID` | `number` |  |
| `newMapID` | `number` |  |

Flags: `SynchronousEvent` · System: [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua) ([C_Map](C_Map.md))

### PLAYER_MAX_LEVEL_UPDATE

`PLAYER_MAX_LEVEL_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_MONEY

`PLAYER_MONEY` (no payload)

Flags: `SynchronousEvent` · System: [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua) ([C_CurrencyInfo](C_CurrencyInfo.md))

### PLAYER_MOUNT_DISPLAY_CHANGED

`PLAYER_MOUNT_DISPLAY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_PVP_FLAG_CHANGED

`PLAYER_PVP_FLAG_CHANGED`: `isPvpFlagged`

| Payload | Type | Notes |
|---|---|---|
| `isPvpFlagged` | `bool` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PLAYER_PVP_KILLS_CHANGED

`PLAYER_PVP_KILLS_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_PVP_RANK_CHANGED

`PLAYER_PVP_RANK_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_PVP_TALENT_UPDATE

`PLAYER_PVP_TALENT_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### PLAYER_QUITING

`PLAYER_QUITING` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### PLAYER_REGEN_DISABLED

`PLAYER_REGEN_DISABLED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_REGEN_ENABLED

`PLAYER_REGEN_ENABLED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_REPORT_SUBMITTED

`PLAYER_REPORT_SUBMITTED`: `invitedByGUID`

| Payload | Type | Notes |
|---|---|---|
| `invitedByGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [GMTicketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GMTicketInfoDocumentation.lua)

### PLAYER_ROLES_ASSIGNED

`PLAYER_ROLES_ASSIGNED` (no payload)

Flags: `UniqueEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### PLAYER_SKINNED

`PLAYER_SKINNED`: `hasFreeRepop`

| Payload | Type | Notes |
|---|---|---|
| `hasFreeRepop` | `number` |  |

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### PLAYER_SOFT_ENEMY_CHANGED

`PLAYER_SOFT_ENEMY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_SOFT_FRIEND_CHANGED

`PLAYER_SOFT_FRIEND_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_SOFT_INTERACT_CHANGED

`PLAYER_SOFT_INTERACT_CHANGED`: `oldTarget, newTarget`

| Payload | Type | Notes |
|---|---|---|
| `oldTarget` | `WOWGUID` |  |
| `newTarget` | `WOWGUID` |  |

Flags: `SecretWhenUnitIdentityRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_SOFT_TARGET_INTERACTION

`PLAYER_SOFT_TARGET_INTERACTION` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_SPECIALIZATION_CHANGED

`PLAYER_SPECIALIZATION_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_STARTED_LOOKING

`PLAYER_STARTED_LOOKING` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_STARTED_MOVING

`PLAYER_STARTED_MOVING` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_STARTED_TURNING

`PLAYER_STARTED_TURNING` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_STOPPED_LOOKING

`PLAYER_STOPPED_LOOKING` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_STOPPED_MOVING

`PLAYER_STOPPED_MOVING` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_STOPPED_TURNING

`PLAYER_STOPPED_TURNING` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_SWING

`PLAYER_SWING`: `swingDuration, swingType`

| Payload | Type | Notes |
|---|---|---|
| `swingDuration` | `number` |  |
| `swingType` | [`PlayerSwingType`](C_SwingTimer.md#enumplayerswingtype) |  |

Flags: `SynchronousEvent` · System: [SwingTimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SwingTimerDocumentation.lua) ([C_SwingTimer](C_SwingTimer.md))

### PLAYER_SWING_RANGE_UPDATE

`PLAYER_SWING_RANGE_UPDATE`: `swingType, isInRange, checksRange`

Only signaled for swing types that have an active range check. See C_SwingTimer.EnableRangeCheck.

| Payload | Type | Notes |
|---|---|---|
| `swingType` | [`PlayerSwingType`](C_SwingTimer.md#enumplayerswingtype) |  |
| `isInRange` | `bool` | Whether the current target is within auto attack range. Should not be used if the 'checksRange' parameter is false. |
| `checksRange` | `bool` | Can be false if a range check was not made for any reason, for example there is not a current target. |

Flags: `SynchronousEvent` · System: [SwingTimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SwingTimerDocumentation.lua) ([C_SwingTimer](C_SwingTimer.md))

### PLAYER_TALENT_UPDATE

`PLAYER_TALENT_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### PLAYER_TARGET_CHANGED

`PLAYER_TARGET_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_TARGET_DIED

`PLAYER_TARGET_DIED` (no payload)

Flags: `SynchronousEvent` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PLAYER_TOTEM_UPDATE

`PLAYER_TOTEM_UPDATE`: `totemSlot`

| Payload | Type | Notes |
|---|---|---|
| `totemSlot` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### PLAYER_TRADE_CURRENCY

`PLAYER_TRADE_CURRENCY` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### PLAYER_TRADE_MONEY

`PLAYER_TRADE_MONEY` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### PLAYER_TRIAL_XP_UPDATE

`PLAYER_TRIAL_XP_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_UNGHOST

`PLAYER_UNGHOST` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### PLAYER_UPDATE_RESTING

`PLAYER_UPDATE_RESTING` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYER_XP_UPDATE

`PLAYER_XP_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PLAYERBANKSLOTS_CHANGED

`PLAYERBANKSLOTS_CHANGED`: `slot`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent` · System: [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua) ([C_Bank](C_Bank.md))

### PLAYTIME_CHANGED

`PLAYTIME_CHANGED` (no payload)

**Not in Blizzard's docs**

### PORTRAITS_UPDATED

`PORTRAITS_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### POST_MATCH_CURRENCY_REWARD_UPDATE

`POST_MATCH_CURRENCY_REWARD_UPDATE`: `reward`

| Payload | Type | Notes |
|---|---|---|
| `reward` | [`PVPPostMatchCurrencyReward`](C_PvP.md#pvppostmatchcurrencyreward) |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### POST_MATCH_ITEM_REWARD_UPDATE

`POST_MATCH_ITEM_REWARD_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PRODUCT_ASSIGN_TO_TARGET_FAILED

`PRODUCT_ASSIGN_TO_TARGET_FAILED` (no payload)

**Not in Blizzard's docs**

### PRODUCT_DISTRIBUTIONS_UPDATED

`PRODUCT_DISTRIBUTIONS_UPDATED` (no payload)

**Not in Blizzard's docs**

### PROFESSION_EQUIPMENT_CHANGED

`PROFESSION_EQUIPMENT_CHANGED`: `skillLineID, isTool`

| Payload | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |
| `isTool` | `bool` |  |

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### PROFESSION_RESPEC_CONFIRMATION

`PROFESSION_RESPEC_CONFIRMATION`: `skillName`

| Payload | Type | Notes |
|---|---|---|
| `skillName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### PROVING_GROUNDS_SCORE_UPDATE

`PROVING_GROUNDS_SCORE_UPDATE`: `points`

| Payload | Type | Notes |
|---|---|---|
| `points` | `number` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PURCHASE_PLOT_RESULT

`PURCHASE_PLOT_RESULT`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### PVP_BRAWL_INFO_UPDATED

`PVP_BRAWL_INFO_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_MATCH_ACTIVE

`PVP_MATCH_ACTIVE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_MATCH_COMPLETE

`PVP_MATCH_COMPLETE`: `winner, duration`

| Payload | Type | Notes |
|---|---|---|
| `winner` | `number` |  |
| `duration` | `time_t` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_MATCH_INACTIVE

`PVP_MATCH_INACTIVE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_MATCH_STATE_CHANGED

`PVP_MATCH_STATE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_POWER_UPDATE

`PVP_POWER_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### PVP_RATED_STATS_UPDATE

`PVP_RATED_STATS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_REWARDS_UPDATE

`PVP_REWARDS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_ROLE_POPUP_HIDE

`PVP_ROLE_POPUP_HIDE`: `readyCheckInfo?`

| Payload | Type | Notes |
|---|---|---|
| `readyCheckInfo` | [`PvpReadyCheckInfo`](C_PvP.md#pvpreadycheckinfo) | nilable |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_ROLE_POPUP_SHOW

`PVP_ROLE_POPUP_SHOW`: `readyCheckInfo`

| Payload | Type | Notes |
|---|---|---|
| `readyCheckInfo` | [`PvpReadyCheckInfo`](C_PvP.md#pvpreadycheckinfo) |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_ROLE_UPDATE

`PVP_ROLE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_SPECIAL_EVENT_INFO_UPDATED

`PVP_SPECIAL_EVENT_INFO_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_TIMER_UPDATE

`PVP_TIMER_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PVP_TYPES_ENABLED

`PVP_TYPES_ENABLED`: `wargameBattlegrounds, ratedBattlegrounds, ratedArenas, ratedSoloShuffle, ratedBGBlitz`

| Payload | Type | Notes |
|---|---|---|
| `wargameBattlegrounds` | `bool` |  |
| `ratedBattlegrounds` | `bool` |  |
| `ratedArenas` | `bool` |  |
| `ratedSoloShuffle` | `bool` |  |
| `ratedBGBlitz` | `bool` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_VEHICLE_INFO_UPDATED

`PVP_VEHICLE_INFO_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVP_WORLDSTATE_UPDATE

`PVP_WORLDSTATE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVPQUEUE_ANYWHERE_SHOW

`PVPQUEUE_ANYWHERE_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### PVPQUEUE_ANYWHERE_UPDATE_AVAILABLE

`PVPQUEUE_ANYWHERE_UPDATE_AVAILABLE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### QUEST_ACCEPT_CONFIRM

`QUEST_ACCEPT_CONFIRM`: `name, questTitle, questID`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `questTitle` | `cstring` |  |
| `questID` | `number` |  |

Flags: `SynchronousEvent` · System: [QuestOffer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestOfferDocumentation.lua) ([C_QuestOffer](C_QuestOffer.md))

### QUEST_ACCEPTED

`QUEST_ACCEPTED`: `questId`

| Payload | Type | Notes |
|---|---|---|
| `questId` | `number` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_AUTOCOMPLETE

`QUEST_AUTOCOMPLETE`: `questId`

| Payload | Type | Notes |
|---|---|---|
| `questId` | `number` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_BOSS_EMOTE

`QUEST_BOSS_EMOTE`: `text, playerName, displayTime, enableBossEmoteWarningSound`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `displayTime` | `number` |  |
| `enableBossEmoteWarningSound` | `bool` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### QUEST_COMPLETE

`QUEST_COMPLETE` (no payload)

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_CURRENCY_LOOT_RECEIVED

`QUEST_CURRENCY_LOOT_RECEIVED`: `questID, currencyId, quantity`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `currencyId` | `number` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### QUEST_DATA_LOAD_RESULT

`QUEST_DATA_LOAD_RESULT`: `questID, success`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_DETAIL

`QUEST_DETAIL`: `questStartItemID?`

| Payload | Type | Notes |
|---|---|---|
| `questStartItemID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_FINISHED

`QUEST_FINISHED` (no payload)

Flags: `SynchronousEvent` · System: [QuestOffer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestOfferDocumentation.lua) ([C_QuestOffer](C_QuestOffer.md))

### QUEST_GREETING

`QUEST_GREETING` (no payload)

Flags: `SynchronousEvent` · System: [QuestOffer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestOfferDocumentation.lua) ([C_QuestOffer](C_QuestOffer.md))

### QUEST_ITEM_UPDATE

`QUEST_ITEM_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [QuestOffer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestOfferDocumentation.lua) ([C_QuestOffer](C_QuestOffer.md))

### QUEST_LOG_CRITERIA_UPDATE

`QUEST_LOG_CRITERIA_UPDATE`: `questID, specificTreeID, description, numFulfilled, numRequired`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `specificTreeID` | `number` |  |
| `description` | `cstring` |  |
| `numFulfilled` | `number` |  |
| `numRequired` | `number` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_LOG_UPDATE

`QUEST_LOG_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_LOOT_RECEIVED

`QUEST_LOOT_RECEIVED`: `questID, itemLink, quantity`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### QUEST_POI_UPDATE

`QUEST_POI_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_PROGRESS

`QUEST_PROGRESS` (no payload)

Flags: `SynchronousEvent` · System: [QuestOffer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestOfferDocumentation.lua) ([C_QuestOffer](C_QuestOffer.md))

### QUEST_REMOVED

`QUEST_REMOVED`: `questID, wasReplayQuest`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `wasReplayQuest` | `bool` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_SESSION_CREATED

`QUEST_SESSION_CREATED` (no payload)

Flags: `UniqueEvent` · System: [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua) ([C_QuestSession](C_QuestSession.md))

### QUEST_SESSION_DESTROYED

`QUEST_SESSION_DESTROYED` (no payload)

Flags: `UniqueEvent` · System: [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua) ([C_QuestSession](C_QuestSession.md))

### QUEST_SESSION_ENABLED_STATE_CHANGED

`QUEST_SESSION_ENABLED_STATE_CHANGED`: `enabled`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua) ([C_QuestSession](C_QuestSession.md))

### QUEST_SESSION_JOINED

`QUEST_SESSION_JOINED` (no payload)

Flags: `UniqueEvent` · System: [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua) ([C_QuestSession](C_QuestSession.md))

### QUEST_SESSION_LEFT

`QUEST_SESSION_LEFT` (no payload)

Flags: `UniqueEvent` · System: [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua) ([C_QuestSession](C_QuestSession.md))

### QUEST_SESSION_MEMBER_CONFIRM

`QUEST_SESSION_MEMBER_CONFIRM` (no payload)

Flags: `SynchronousEvent` · System: [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua) ([C_QuestSession](C_QuestSession.md))

### QUEST_SESSION_MEMBER_START_RESPONSE

`QUEST_SESSION_MEMBER_START_RESPONSE`: `guid, response`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `response` | `bool` |  |

Flags: `SynchronousEvent` · System: [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua) ([C_QuestSession](C_QuestSession.md))

### QUEST_SESSION_NOTIFICATION

`QUEST_SESSION_NOTIFICATION`: `result, guid`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`QuestSessionResult`](types.md#enumquestsessionresult) |  |
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua) ([C_QuestSession](C_QuestSession.md))

### QUEST_TURNED_IN

`QUEST_TURNED_IN`: `questID, xpReward, moneyReward`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `xpReward` | `number` |  |
| `moneyReward` | `number` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_WATCH_LIST_CHANGED

`QUEST_WATCH_LIST_CHANGED`: `questID?, added?`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |
| `added` | `bool` | nilable |

Flags: `SynchronousEvent` `UniqueEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUEST_WATCH_UPDATE

`QUEST_WATCH_UPDATE`: `questID`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUESTLINE_UPDATE

`QUESTLINE_UPDATE`: `requestRequired`

| Payload | Type | Notes |
|---|---|---|
| `requestRequired` | `bool` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### QUICK_TICKET_SYSTEM_STATUS

`QUICK_TICKET_SYSTEM_STATUS` (no payload)

Flags: `SynchronousEvent` · System: [GMTicketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GMTicketInfoDocumentation.lua)

### QUICK_TICKET_THROTTLE_CHANGED

`QUICK_TICKET_THROTTLE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [GMTicketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GMTicketInfoDocumentation.lua)

### RAF_ENTITLEMENT_DELIVERED

`RAF_ENTITLEMENT_DELIVERED`: `entitlementType, textureID, name, payloadID?, showFancyToast, rafVersion`

| Payload | Type | Notes |
|---|---|---|
| `entitlementType` | [`WoWEntitlementType`](types-2.md#enumwowentitlementtype) |  |
| `textureID` | `number` |  |
| `name` | `string` |  |
| `payloadID` | `number` | nilable |
| `showFancyToast` | `bool` |  |
| `rafVersion` | [`RecruitAFriendRewardsVersion`](types.md#enumrecruitafriendrewardsversion) |  |

Flags: `SynchronousEvent` · System: [WowEntitlementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowEntitlementInfoDocumentation.lua)

### RAF_INFO_UPDATED

`RAF_INFO_UPDATED`: `info`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`RafInfo`](C_RecruitAFriend.md#rafinfo) |  |

Flags: `SynchronousEvent` · System: [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua) ([C_RecruitAFriend](C_RecruitAFriend.md))

### RAF_RECRUITING_ENABLED_STATUS

`RAF_RECRUITING_ENABLED_STATUS`: `enabled`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua) ([C_RecruitAFriend](C_RecruitAFriend.md))

### RAF_REWARD_CLAIM_FAILED

`RAF_REWARD_CLAIM_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua) ([C_RecruitAFriend](C_RecruitAFriend.md))

### RAF_SYSTEM_ENABLED_STATUS

`RAF_SYSTEM_ENABLED_STATUS`: `enabled`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua) ([C_RecruitAFriend](C_RecruitAFriend.md))

### RAF_SYSTEM_INFO_UPDATED

`RAF_SYSTEM_INFO_UPDATED`: `systemInfo`

| Payload | Type | Notes |
|---|---|---|
| `systemInfo` | [`RafSystemInfo`](C_RecruitAFriend.md#rafsysteminfo) |  |

Flags: `SynchronousEvent` · System: [RecruitAFriend](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendDocumentation.lua) ([C_RecruitAFriend](C_RecruitAFriend.md))

### RAID_BOSS_EMOTE

`RAID_BOSS_EMOTE`: `text, playerName, displayTime, enableBossEmoteWarningSound`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `displayTime` | `number` |  |
| `enableBossEmoteWarningSound` | `bool` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### RAID_BOSS_WHISPER

`RAID_BOSS_WHISPER`: `text, playerName, displayTime, enableBossEmoteWarningSound`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `displayTime` | `number` |  |
| `enableBossEmoteWarningSound` | `bool` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### RAID_INSTANCE_WELCOME

`RAID_INSTANCE_WELCOME`: `mapname, timeLeft, locked, extended`

| Payload | Type | Notes |
|---|---|---|
| `mapname` | `cstring` |  |
| `timeLeft` | `number` |  |
| `locked` | `number` |  |
| `extended` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### RAID_ROSTER_UPDATE

`RAID_ROSTER_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### RAID_TARGET_UPDATE

`RAID_TARGET_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### RAISED_AS_GHOUL

`RAISED_AS_GHOUL` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### READY_CHECK

`READY_CHECK`: `initiatorName, readyCheckTimeLeft`

| Payload | Type | Notes |
|---|---|---|
| `initiatorName` | `cstring` |  |
| `readyCheckTimeLeft` | `time_t` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### READY_CHECK_CONFIRM

`READY_CHECK_CONFIRM`: `unitTarget, isReady`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isReady` | `bool` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### READY_CHECK_FINISHED

`READY_CHECK_FINISHED`: `preempted`

| Payload | Type | Notes |
|---|---|---|
| `preempted` | `bool` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### RECEIVED_ACHIEVEMENT_LIST

`RECEIVED_ACHIEVEMENT_LIST` (no payload)

Flags: `UniqueEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### RECEIVED_ACHIEVEMENT_MEMBER_LIST

`RECEIVED_ACHIEVEMENT_MEMBER_LIST`: `achievementID`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### RECEIVED_HOUSE_LEVEL_REWARDS

`RECEIVED_HOUSE_LEVEL_REWARDS`: `level, rewards`

| Payload | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `rewards` | `table`&lt;[`HouseLevelReward`](types-2.md#houselevelreward)&gt; |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### RECENT_ALLIES_CACHE_UPDATE

`RECENT_ALLIES_CACHE_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua) ([C_RecentAllies](C_RecentAllies.md))

### RECENT_ALLIES_DATA_READY

`RECENT_ALLIES_DATA_READY` (no payload)

Flags: `SynchronousEvent` · System: [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua) ([C_RecentAllies](C_RecentAllies.md))

### RECENT_ALLIES_SYSTEM_STATUS_UPDATED

`RECENT_ALLIES_SYSTEM_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua) ([C_RecentAllies](C_RecentAllies.md))

### RECENT_ALLY_DATA_UPDATED

`RECENT_ALLY_DATA_UPDATED`: `characterGUID`

| Payload | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua) ([C_RecentAllies](C_RecentAllies.md))

### REJECTED_MATCHMAKING_PARTY_INVITE

`REJECTED_MATCHMAKING_PARTY_INVITE`: `name`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### REMIX_ARTIFACT_ITEM_SPECS_LOADED

`REMIX_ARTIFACT_ITEM_SPECS_LOADED`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [RemixArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RemixArtifactUIDocumentation.lua) ([C_RemixArtifactUI](C_RemixArtifactUI.md))

### REMIX_ARTIFACT_UPDATE

`REMIX_ARTIFACT_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [RemixArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RemixArtifactUIDocumentation.lua) ([C_RemixArtifactUI](C_RemixArtifactUI.md))

### REMIX_END_OF_EVENT

`REMIX_END_OF_EVENT` (no payload)

Flags: `SynchronousEvent` · System: [TimerunningUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TimerunningUIDocumentation.lua) ([C_TimerunningUI](C_TimerunningUI.md))

### REMOVE_NEIGHBORHOOD_CHARTER_SIGNATURE

`REMOVE_NEIGHBORHOOD_CHARTER_SIGNATURE`: `signature`

| Payload | Type | Notes |
|---|---|---|
| `signature` | `cstring` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### REPLACE_ENCHANT

`REPLACE_ENCHANT`: `existingStr, replacementStr`

| Payload | Type | Notes |
|---|---|---|
| `existingStr` | `cstring` |  |
| `replacementStr` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### REPLACE_TRADESKILL_ENCHANT

`REPLACE_TRADESKILL_ENCHANT`: `existing, replacement`

| Payload | Type | Notes |
|---|---|---|
| `existing` | `cstring` |  |
| `replacement` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### REPLICATE_ITEM_LIST_UPDATE

`REPLICATE_ITEM_LIST_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### REPORT_PLAYER_RESULT

`REPORT_PLAYER_RESULT`: `result, reportType`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`SendReportResult`](types-2.md#enumsendreportresult) |  |
| `reportType` | [`ReportType`](types-2.md#enumreporttype) |  |

Flags: `SynchronousEvent` · System: [ReportSystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReportSystemDocumentation.lua) ([C_ReportSystem](C_ReportSystem.md))

### REPORT_SCREENSHOT_READY

`REPORT_SCREENSHOT_READY` (no payload)

Flags: `SynchronousEvent` · System: [ReportSystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReportSystemDocumentation.lua) ([C_ReportSystem](C_ReportSystem.md))

### REQUEST_CEMETERY_LIST_RESPONSE

`REQUEST_CEMETERY_LIST_RESPONSE`: `isGossipTriggered`

| Payload | Type | Notes |
|---|---|---|
| `isGossipTriggered` | `bool` |  |

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### REQUEST_INVITE_CONFIRMATION

`REQUEST_INVITE_CONFIRMATION`: `targetName, partyLevelLink, questSessionActive, tank?, healer?, dps?`

| Payload | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `partyLevelLink` | `number` |  |
| `questSessionActive` | `bool` |  |
| `tank` | `bool` | nilable |
| `healer` | `bool` | nilable |
| `dps` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### REQUESTED_GUILD_RENAME_RESULT

`REQUESTED_GUILD_RENAME_RESULT`: `newName, status`

| Payload | Type | Notes |
|---|---|---|
| `newName` | `cstring` |  |
| `status` | [`GuildErrorType`](types.md#enumguilderrortype) |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### REQUIRED_GUILD_RENAME_RESULT

`REQUIRED_GUILD_RENAME_RESULT`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### RESEARCH_ARTIFACT_COMPLETE

`RESEARCH_ARTIFACT_COMPLETE`: `name`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent` · System: [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua) ([C_ResearchInfo](C_ResearchInfo.md))

### RESEARCH_ARTIFACT_DIG_SITE_UPDATED

`RESEARCH_ARTIFACT_DIG_SITE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua) ([C_ResearchInfo](C_ResearchInfo.md))

### RESEARCH_ARTIFACT_UPDATE

`RESEARCH_ARTIFACT_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua) ([C_ResearchInfo](C_ResearchInfo.md))

### RESURRECT_REQUEST

`RESURRECT_REQUEST`: `inviter`

| Payload | Type | Notes |
|---|---|---|
| `inviter` | `cstring` |  |

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### ROLE_CHANGED_INFORM

`ROLE_CHANGED_INFORM`: `changedName, fromName, oldRole, newRole`

| Payload | Type | Notes |
|---|---|---|
| `changedName` | `cstring` |  |
| `fromName` | `cstring` |  |
| `oldRole` | `cstring` |  |
| `newRole` | `cstring` |  |

Flags: `SynchronousEvent` · System: [UnitRole](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitRoleDocumentation.lua)

### ROLE_POLL_BEGIN

`ROLE_POLL_BEGIN`: `fromName`

| Payload | Type | Notes |
|---|---|---|
| `fromName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [UnitRole](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitRoleDocumentation.lua)

### RUNE_POWER_UPDATE

`RUNE_POWER_UPDATE`: `runeIndex, added?`

| Payload | Type | Notes |
|---|---|---|
| `runeIndex` | `number` |  |
| `added` | `bool` | nilable |

Flags: `SecretPayloads` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### RUNE_TYPE_UPDATE

`RUNE_TYPE_UPDATE`: `runeIndex`

| Payload | Type | Notes |
|---|---|---|
| `runeIndex` | `number` |  |

Flags: `SecretPayloads` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### RUNEFORGE_LEGENDARY_CRAFTING_CLOSED

`RUNEFORGE_LEGENDARY_CRAFTING_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [LegendaryCrafting](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LegendaryCraftingDocumentation.lua) ([C_LegendaryCrafting](C_LegendaryCrafting.md))

### RUNEFORGE_LEGENDARY_CRAFTING_OPENED

`RUNEFORGE_LEGENDARY_CRAFTING_OPENED`: `isUpgrade`

| Payload | Type | Notes |
|---|---|---|
| `isUpgrade` | `bool` |  |

Flags: `SynchronousEvent` · System: [LegendaryCrafting](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LegendaryCraftingDocumentation.lua) ([C_LegendaryCrafting](C_LegendaryCrafting.md))

### RUNEFORGE_POWER_INFO_UPDATED

`RUNEFORGE_POWER_INFO_UPDATED`: `powerID`

| Payload | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

Flags: `SynchronousEvent` · System: [LegendaryCrafting](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LegendaryCraftingDocumentation.lua) ([C_LegendaryCrafting](C_LegendaryCrafting.md))

### SAVED_VARIABLES_TOO_LARGE

`SAVED_VARIABLES_TOO_LARGE`: `addOnName`

| Payload | Type | Notes |
|---|---|---|
| `addOnName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [AddOns](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnsDocumentation.lua) ([C_AddOns](C_AddOns.md))

### SCENARIO_BONUS_OBJECTIVE_COMPLETE

`SCENARIO_BONUS_OBJECTIVE_COMPLETE`: `bonusObjectiveID`

| Payload | Type | Notes |
|---|---|---|
| `bonusObjectiveID` | `number` |  |

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### SCENARIO_BONUS_VISIBILITY_UPDATE

`SCENARIO_BONUS_VISIBILITY_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### SCENARIO_COMPLETED

`SCENARIO_COMPLETED`: `questID?, xp?, money?`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |
| `xp` | `number` | nilable |
| `money` | `number` | nilable |

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### SCENARIO_CRITERIA_SHOW_STATE_UPDATE

`SCENARIO_CRITERIA_SHOW_STATE_UPDATE`: `show`

| Payload | Type | Notes |
|---|---|---|
| `show` | `bool` |  |

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### SCENARIO_CRITERIA_UPDATE

`SCENARIO_CRITERIA_UPDATE`: `criteriaID`

| Payload | Type | Notes |
|---|---|---|
| `criteriaID` | `number` |  |

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### SCENARIO_POI_UPDATE

`SCENARIO_POI_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### SCENARIO_SPELL_UPDATE

`SCENARIO_SPELL_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### SCENARIO_UPDATE

`SCENARIO_UPDATE`: `newStep?`

| Payload | Type | Notes |
|---|---|---|
| `newStep` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [ScenarioInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScenarioInfoDocumentation.lua) ([C_ScenarioInfo](C_ScenarioInfo.md))

### SCRAPPING_MACHINE_ITEM_ADDED

`SCRAPPING_MACHINE_ITEM_ADDED`: `index`

| Payload | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SynchronousEvent` · System: [ScrappingMachineUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScrappingMachineUIDocumentation.lua) ([C_ScrappingMachineUI](C_ScrappingMachineUI.md))

### SCRAPPING_MACHINE_ITEM_REMOVED

`SCRAPPING_MACHINE_ITEM_REMOVED`: `index`

| Payload | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SynchronousEvent` · System: [ScrappingMachineUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScrappingMachineUIDocumentation.lua) ([C_ScrappingMachineUI](C_ScrappingMachineUI.md))

### SCRAPPING_MACHINE_PENDING_ITEM_CHANGED

`SCRAPPING_MACHINE_PENDING_ITEM_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ScrappingMachineUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScrappingMachineUIDocumentation.lua) ([C_ScrappingMachineUI](C_ScrappingMachineUI.md))

### SCRAPPING_MACHINE_SCRAPPING_FINISHED

`SCRAPPING_MACHINE_SCRAPPING_FINISHED` (no payload)

Flags: `SynchronousEvent` · System: [ScrappingMachineUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScrappingMachineUIDocumentation.lua) ([C_ScrappingMachineUI](C_ScrappingMachineUI.md))

### SCREENSHOT_FAILED

`SCREENSHOT_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### SCREENSHOT_STARTED

`SCREENSHOT_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### SCREENSHOT_SUCCEEDED

`SCREENSHOT_SUCCEEDED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### SCRIPTED_ANIMATIONS_UPDATE

`SCRIPTED_ANIMATIONS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ScriptedAnimations](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScriptedAnimationsDocumentation.lua) ([C_ScriptedAnimations](C_ScriptedAnimations.md))

### SEARCH_DB_LOADED

`SEARCH_DB_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### SECURE_TRANSFER_CANCEL

`SECURE_TRANSFER_CANCEL` (no payload)

Flags: `SynchronousEvent` · System: [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua) ([C_SecureTransfer](C_SecureTransfer.md))

### SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE

`SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE` (no payload)

Flags: `SynchronousEvent` · System: [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua) ([C_SecureTransfer](C_SecureTransfer.md))

### SECURE_TRANSFER_CONFIRM_SEND_MAIL

`SECURE_TRANSFER_CONFIRM_SEND_MAIL` (no payload)

Flags: `SynchronousEvent` · System: [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua) ([C_SecureTransfer](C_SecureTransfer.md))

### SECURE_TRANSFER_CONFIRM_TAKE_MAIL_MONEY

`SECURE_TRANSFER_CONFIRM_TAKE_MAIL_MONEY` (no payload)

Flags: `SynchronousEvent` · System: [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua) ([C_SecureTransfer](C_SecureTransfer.md))

### SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT

`SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT` (no payload)

Flags: `SynchronousEvent` · System: [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua) ([C_SecureTransfer](C_SecureTransfer.md))

### SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION

`SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION` (no payload)

Flags: `SynchronousEvent` · System: [SecureTransfer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecureTransferDocumentation.lua) ([C_SecureTransfer](C_SecureTransfer.md))

### SELECTED_LOADOUT_CHANGED

`SELECTED_LOADOUT_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua) ([C_ClassTalents](C_ClassTalents.md))

### SELF_RES_SPELL_CHANGED

`SELF_RES_SPELL_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### SEND_MAIL_COD_CHANGED

`SEND_MAIL_COD_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### SEND_MAIL_MONEY_CHANGED

`SEND_MAIL_MONEY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### SESSION_TIME_ALERT

`SESSION_TIME_ALERT`: `time`

| Payload | Type | Notes |
|---|---|---|
| `time` | `number` |  |

**Not in Blizzard's docs**

### SET_DEBUG_TOOL_VISIBLE

`SET_DEBUG_TOOL_VISIBLE` (no payload)

**Not in Blizzard's docs**

### SET_SEEN_PRODUCTS

`SET_SEEN_PRODUCTS`: `productIds`

| Payload | Type | Notes |
|---|---|---|
| `productIds` | `table`&lt;`number`&gt; |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### SETTINGS_HEADER_TEXT_UPDATE

`SETTINGS_HEADER_TEXT_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua) ([C_GameRules](C_GameRules.md))

### SETTINGS_LOADED

`SETTINGS_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [SettingsUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SettingsUtilDocumentation.lua) ([C_SettingsUtil](C_SettingsUtil.md))

### SETTINGS_PANEL_OPEN

`SETTINGS_PANEL_OPEN`: `openToCategoryID?, scrollToElementName?`

| Payload | Type | Notes |
|---|---|---|
| `openToCategoryID` | `number` | nilable |
| `scrollToElementName` | `stringView` | nilable |

Flags: `SynchronousEvent` · System: [SettingsUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SettingsUtilDocumentation.lua) ([C_SettingsUtil](C_SettingsUtil.md))

### SHARD_TRANSFER

`SHARD_TRANSFER` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### SHARD_TRANSFER_CANCELLED

`SHARD_TRANSFER_CANCELLED` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### SHARD_TRANSFER_IMMINENT

`SHARD_TRANSFER_IMMINENT` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### SHIPMENT_CRAFTER_CLOSED

`SHIPMENT_CRAFTER_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### SHIPMENT_CRAFTER_INFO

`SHIPMENT_CRAFTER_INFO`: `success, shipmentCount, maxShipments, ownedShipments, plotInstanceID`

| Payload | Type | Notes |
|---|---|---|
| `success` | `number` |  |
| `shipmentCount` | `number` |  |
| `maxShipments` | `number` |  |
| `ownedShipments` | `number` |  |
| `plotInstanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### SHIPMENT_CRAFTER_OPENED

`SHIPMENT_CRAFTER_OPENED`: `charShipmentContainerID`

| Payload | Type | Notes |
|---|---|---|
| `charShipmentContainerID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### SHIPMENT_CRAFTER_REAGENT_UPDATE

`SHIPMENT_CRAFTER_REAGENT_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### SHIPMENT_UPDATE

`SHIPMENT_UPDATE`: `shipmentStarted?, hasAttachedFollower?`

| Payload | Type | Notes |
|---|---|---|
| `shipmentStarted` | `bool` | nilable |
| `hasAttachedFollower` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### SHOW_DELVES_COMPANION_CONFIGURATION_UI

`SHOW_DELVES_COMPANION_CONFIGURATION_UI` (no payload)

Signaled when SpellScript indicates that a curio has been learned or upgraded. Will show the companion config UI.

Flags: `SynchronousEvent` · System: [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua) ([C_DelvesUI](C_DelvesUI.md))

### SHOW_END_OF_MATCH_UI

`SHOW_END_OF_MATCH_UI` (no payload)

Flags: `SynchronousEvent` · System: [EndOfMatchUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EndOfMatchUIDocumentation.lua) ([C_EndOfMatchUI](C_EndOfMatchUI.md))

### SHOW_FACTION_SELECT_UI

`SHOW_FACTION_SELECT_UI` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### SHOW_HYPERLINK_TOOLTIP

`SHOW_HYPERLINK_TOOLTIP`: `hyperlink`

| Payload | Type | Notes |
|---|---|---|
| `hyperlink` | `string` |  |

Flags: `SynchronousEvent` · System: [TooltipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TooltipInfoDocumentation.lua) ([C_TooltipInfo](C_TooltipInfo.md))

### SHOW_JOURNEYS_UI

`SHOW_JOURNEYS_UI`: `factionID`

Signaled when the UI needs to display the journeys dashboard at a specific faction.

| Payload | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

Flags: `SynchronousEvent` · System: [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua) ([C_EncounterJournal](C_EncounterJournal.md))

### SHOW_LFG_EXPAND_SEARCH_PROMPT

`SHOW_LFG_EXPAND_SEARCH_PROMPT` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### SHOW_LOOT_TOAST

`SHOW_LOOT_TOAST`: `typeIdentifier, itemLink, quantity, specID, sex, personalLootToast, toastMethod, lessAwesome, upgraded, corrupted`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `personalLootToast` | `bool` |  |
| `toastMethod` | `number` |  |
| `lessAwesome` | `bool` |  |
| `upgraded` | `bool` |  |
| `corrupted` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### SHOW_LOOT_TOAST_LEGENDARY_LOOTED

`SHOW_LOOT_TOAST_LEGENDARY_LOOTED`: `itemLink`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### SHOW_LOOT_TOAST_UPGRADE

`SHOW_LOOT_TOAST_UPGRADE`: `itemLink, quantity, specID, sex, baseQuality, personalLootToast, lessAwesome`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `baseQuality` | `number` |  |
| `personalLootToast` | `bool` |  |
| `lessAwesome` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### SHOW_NEIGHBORHOOD_OWNERSHIP_TRANSFER_DIALOG

`SHOW_NEIGHBORHOOD_OWNERSHIP_TRANSFER_DIALOG`: `neighborhoodName, cosmeticOwnerName`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |
| `cosmeticOwnerName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### SHOW_NEW_PRODUCT_NOTIFICATION

`SHOW_NEW_PRODUCT_NOTIFICATION` (no payload)

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### SHOW_PARTY_POSE_UI

`SHOW_PARTY_POSE_UI`: `mapID, won`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `won` | `bool` |  |

Flags: `SynchronousEvent` · System: [PartyPose](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyPoseUIDocumentation.lua) ([C_PartyPose](C_PartyPose.md))

### SHOW_PLAYER_EVICTED_DIALOG

`SHOW_PLAYER_EVICTED_DIALOG` (no payload)

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### SHOW_PVP_FACTION_LOOT_TOAST

`SHOW_PVP_FACTION_LOOT_TOAST`: `typeIdentifier, itemLink, quantity, specID, sex, personalLootToast, lessAwesome`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `personalLootToast` | `bool` |  |
| `lessAwesome` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### SHOW_RATED_PVP_REWARD_TOAST

`SHOW_RATED_PVP_REWARD_TOAST`: `typeIdentifier, itemLink, quantity, specID, sex, personalLootToast, lessAwesome`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `personalLootToast` | `bool` |  |
| `lessAwesome` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### SHOW_STAIR_DIRECTION_CONFIRMATION

`SHOW_STAIR_DIRECTION_CONFIRMATION` (no payload)

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### SHOW_SUBSCRIPTION_INTERSTITIAL

`SHOW_SUBSCRIPTION_INTERSTITIAL`: `type`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`SubscriptionInterstitialType`](types-2.md#enumsubscriptioninterstitialtype) |  |

Flags: `SynchronousEvent` · System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### SHOW_SUBTITLE

`SHOW_SUBTITLE`: `subtitle, sender?`

| Payload | Type | Notes |
|---|---|---|
| `subtitle` | `cstring` |  |
| `sender` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### SIMPLE_BROWSER_POPUP

`SIMPLE_BROWSER_POPUP`: `url`

| Payload | Type | Notes |
|---|---|---|
| `url` | `string` |  |

Flags: `SynchronousEvent` · System: [Browser](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BrowserDocumentation.lua) ([C_Browser](C_Browser.md))

### SIMPLE_BROWSER_SOCIAL_CALLBACK_INVOKED

`SIMPLE_BROWSER_SOCIAL_CALLBACK_INVOKED`: `url`

| Payload | Type | Notes |
|---|---|---|
| `url` | `string` |  |

Flags: `UniqueEvent` · System: [Browser](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BrowserDocumentation.lua) ([C_Browser](C_Browser.md))

### SIMPLE_BROWSER_WEB_ERROR

`SIMPLE_BROWSER_WEB_ERROR`: `errorCode`

| Payload | Type | Notes |
|---|---|---|
| `errorCode` | `number` |  |

Flags: `SynchronousEvent` · System: [Browser](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BrowserDocumentation.lua) ([C_Browser](C_Browser.md))

### SIMPLE_BROWSER_WEB_PROXY_FAILED

`SIMPLE_BROWSER_WEB_PROXY_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [Browser](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BrowserDocumentation.lua) ([C_Browser](C_Browser.md))

### SIMPLE_CHECKOUT_CLOSED

`SIMPLE_CHECKOUT_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [Browser](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BrowserDocumentation.lua) ([C_Browser](C_Browser.md))

### SKILL_LINE_SPECS_RANKS_CHANGED

`SKILL_LINE_SPECS_RANKS_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [ProfessionSpecUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionSpecUIDocumentation.lua) ([C_ProfSpecs](C_ProfSpecs.md))

### SKILL_LINE_SPECS_UNLOCKED

`SKILL_LINE_SPECS_UNLOCKED`: `skillLineID, tradeSkillID`

| Payload | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |
| `tradeSkillID` | `number` |  |

Flags: `UniqueEvent` · System: [ProfessionSpecUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionSpecUIDocumentation.lua) ([C_ProfSpecs](C_ProfSpecs.md))

### SKILL_LINES_CHANGED

`SKILL_LINES_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [SkillInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SkillInfoDocumentation.lua) ([C_SkillInfo](C_SkillInfo.md))

### SOCIAL_QUEUE_CONFIG_UPDATED

`SOCIAL_QUEUE_CONFIG_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [SocialQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueDocumentation.lua) ([C_SocialQueue](C_SocialQueue.md))

### SOCIAL_QUEUE_UPDATE

`SOCIAL_QUEUE_UPDATE`: `groupGUID, numAddedItems?`

| Payload | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |
| `numAddedItems` | `number` | nilable |

Flags: `SynchronousEvent` · System: [SocialQueue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueDocumentation.lua) ([C_SocialQueue](C_SocialQueue.md))

### SOCIAL_UI_FRIENDS_LIST_SYSTEM_STATUS_UPDATED

`SOCIAL_UI_FRIENDS_LIST_SYSTEM_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### SOCIAL_UI_RAID_LIST_SYSTEM_STATUS_UPDATED

`SOCIAL_UI_RAID_LIST_SYSTEM_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfoSystemStatus](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoSystemStatusDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### SOCIAL_UI_SOCIAL_QUEUE_SYSTEM_STATUS_UPDATED

`SOCIAL_UI_SOCIAL_QUEUE_SYSTEM_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [SocialQueueSystemStatus](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialQueueSystemStatusDocumentation.lua) ([C_SocialQueue](C_SocialQueue.md))

### SOCIAL_UI_SYSTEM_STATUS_UPDATED

`SOCIAL_UI_SYSTEM_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [SocialUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialUIDocumentation.lua) ([C_SocialUI](C_SocialUI.md))

### SOCKET_INFO_ACCEPT

`SOCKET_INFO_ACCEPT` (no payload)

Flags: `SynchronousEvent` · System: [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua) ([C_ItemSocketInfo](C_ItemSocketInfo.md))

### SOCKET_INFO_BIND_CONFIRM

`SOCKET_INFO_BIND_CONFIRM` (no payload)

Flags: `SynchronousEvent` · System: [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua) ([C_ItemSocketInfo](C_ItemSocketInfo.md))

### SOCKET_INFO_CLOSE

`SOCKET_INFO_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua) ([C_ItemSocketInfo](C_ItemSocketInfo.md))

### SOCKET_INFO_FAILURE

`SOCKET_INFO_FAILURE` (no payload)

Flags: `SynchronousEvent` · System: [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua) ([C_ItemSocketInfo](C_ItemSocketInfo.md))

### SOCKET_INFO_REFUNDABLE_CONFIRM

`SOCKET_INFO_REFUNDABLE_CONFIRM` (no payload)

Flags: `SynchronousEvent` · System: [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua) ([C_ItemSocketInfo](C_ItemSocketInfo.md))

### SOCKET_INFO_SUCCESS

`SOCKET_INFO_SUCCESS` (no payload)

Flags: `SynchronousEvent` · System: [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua) ([C_ItemSocketInfo](C_ItemSocketInfo.md))

### SOCKET_INFO_UI_EVENT_REGISTRATION_UPDATE

`SOCKET_INFO_UI_EVENT_REGISTRATION_UPDATE`: `uiType`

| Payload | Type | Notes |
|---|---|---|
| `uiType` | [`ItemSocketInfoUIType`](C_ItemSocketInfo.md#enumitemsocketinfouitype) |  |

Flags: `SynchronousEvent` · System: [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua) ([C_ItemSocketInfo](C_ItemSocketInfo.md))

### SOCKET_INFO_UPDATE

`SOCKET_INFO_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua) ([C_ItemSocketInfo](C_ItemSocketInfo.md))

### SOULBIND_ACTIVATED

`SOULBIND_ACTIVATED`: `soulbindID`

| Payload | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_CONDUIT_COLLECTION_CLEARED

`SOULBIND_CONDUIT_COLLECTION_CLEARED` (no payload)

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_CONDUIT_COLLECTION_REMOVED

`SOULBIND_CONDUIT_COLLECTION_REMOVED`: `conduitID`

| Payload | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_CONDUIT_COLLECTION_UPDATED

`SOULBIND_CONDUIT_COLLECTION_UPDATED`: `collectionData`

| Payload | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData`](C_Soulbinds.md#conduitcollectiondata) |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_CONDUIT_INSTALLED

`SOULBIND_CONDUIT_INSTALLED`: `nodeID, data`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `data` | [`SoulbindConduitData`](C_Soulbinds.md#soulbindconduitdata) |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_CONDUIT_UNINSTALLED

`SOULBIND_CONDUIT_UNINSTALLED`: `nodeID, data`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `data` | [`SoulbindConduitData`](C_Soulbinds.md#soulbindconduitdata) |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_FORGE_INTERACTION_ENDED

`SOULBIND_FORGE_INTERACTION_ENDED` (no payload)

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_FORGE_INTERACTION_STARTED

`SOULBIND_FORGE_INTERACTION_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_NODE_LEARNED

`SOULBIND_NODE_LEARNED`: `nodeID`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_NODE_UNLEARNED

`SOULBIND_NODE_UNLEARNED`: `nodeID`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_NODE_UPDATED

`SOULBIND_NODE_UPDATED`: `nodeID`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_PATH_CHANGED

`SOULBIND_PATH_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOULBIND_PENDING_CONDUIT_CHANGED

`SOULBIND_PENDING_CONDUIT_CHANGED`: `nodeID, conduitID`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `conduitID` | `number` |  |

Flags: `SynchronousEvent` · System: [Soulbinds](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsDocumentation.lua) ([C_Soulbinds](C_Soulbinds.md))

### SOUND_DEVICE_UPDATE

`SOUND_DEVICE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Sound](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoundDocumentation.lua) ([C_Sound](C_Sound.md))

### SOUNDKIT_FINISHED

`SOUNDKIT_FINISHED`: `soundHandle`

| Payload | Type | Notes |
|---|---|---|
| `soundHandle` | `number` |  |

Flags: `SynchronousEvent` · System: [Sound](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoundDocumentation.lua) ([C_Sound](C_Sound.md))

### SPEC_INVOLUNTARILY_CHANGED

`SPEC_INVOLUNTARILY_CHANGED`: `isPet`

| Payload | Type | Notes |
|---|---|---|
| `isPet` | `bool` |  |

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### SPECIALIZATION_CHANGE_CAST_FAILED

`SPECIALIZATION_CHANGE_CAST_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua) ([C_ClassTalents](C_ClassTalents.md))

### SPEED_UPDATE

`SPEED_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### SPELL_ACTIVATION_OVERLAY_GLOW_HIDE

`SPELL_ACTIVATION_OVERLAY_GLOW_HIDE`: `spellID`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent` · System: [SpellActivationOverlay](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellActivationOverlayDocumentation.lua) ([C_SpellActivationOverlay](C_SpellActivationOverlay.md))

### SPELL_ACTIVATION_OVERLAY_GLOW_SHOW

`SPELL_ACTIVATION_OVERLAY_GLOW_SHOW`: `spellID`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent` · System: [SpellActivationOverlay](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellActivationOverlayDocumentation.lua) ([C_SpellActivationOverlay](C_SpellActivationOverlay.md))

### SPELL_ACTIVATION_OVERLAY_HIDE

`SPELL_ACTIVATION_OVERLAY_HIDE`: `spellID?`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [SpellActivationOverlay](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellActivationOverlayDocumentation.lua) ([C_SpellActivationOverlay](C_SpellActivationOverlay.md))

### SPELL_ACTIVATION_OVERLAY_SHOW

`SPELL_ACTIVATION_OVERLAY_SHOW`: `spellID, overlayFileDataID, locationType, scale, r, g, b`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `overlayFileDataID` | `number` |  |
| `locationType` | [`ScreenLocationType`](types-2.md#enumscreenlocationtype) |  |
| `scale` | `number` |  |
| `r` | `number` |  |
| `g` | `number` |  |
| `b` | `number` |  |

Flags: `SynchronousEvent` · System: [SpellActivationOverlay](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellActivationOverlayDocumentation.lua) ([C_SpellActivationOverlay](C_SpellActivationOverlay.md))

### SPELL_CONFIRMATION_PROMPT

`SPELL_CONFIRMATION_PROMPT`: `spellID, effectValue, message, duration, currencyTypesID, currencyCost, currentDifficulty, displayItemID, itemContext, treasureContextLevel`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `effectValue` | `number` |  |
| `message` | `cstring` |  |
| `duration` | `number` |  |
| `currencyTypesID` | `number` |  |
| `currencyCost` | `number` |  |
| `currentDifficulty` | `number` |  |
| `displayItemID` | `number` |  |
| `itemContext` | `number` |  |
| `treasureContextLevel` | `number` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### SPELL_CONFIRMATION_TIMEOUT

`SPELL_CONFIRMATION_TIMEOUT`: `spellID, effectValue`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `effectValue` | `number` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### SPELL_DATA_LOAD_RESULT

`SPELL_DATA_LOAD_RESULT`: `spellID, success`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua) ([C_Spell](C_Spell.md))

### SPELL_FLYOUT_UPDATE

`SPELL_FLYOUT_UPDATE`: `flyoutID?, spellID?, isLearned?`

| Payload | Type | Notes |
|---|---|---|
| `flyoutID` | `number` | nilable |
| `spellID` | `number` | nilable |
| `isLearned` | `bool` | nilable |

Flags: `SynchronousEvent` `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### SPELL_POWER_CHANGED

`SPELL_POWER_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### SPELL_PUSHED_TO_ACTIONBAR

`SPELL_PUSHED_TO_ACTIONBAR`: `spellID, slot, page`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `slot` | `luaIndex` |  |
| `page` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### SPELL_PUSHED_TO_FLYOUT_ON_ACTIONBAR

`SPELL_PUSHED_TO_FLYOUT_ON_ACTIONBAR`: `spellID, flyoutSlot, flyoutPage`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `flyoutSlot` | `luaIndex` |  |
| `flyoutPage` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### SPELL_RANGE_CHECK_UPDATE

`SPELL_RANGE_CHECK_UPDATE`: `spellIdentifier, isInRange, checksRange`

Used in conjunction with EnableSpellRangeCheck to inform the UI when a spell goes in or out of range with the current target.

| Payload | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |
| `isInRange` | `bool` | Whether or not the current target is in range of the spell. Should not be used if the 'checksRange' parameter is false. |
| `checksRange` | `bool` | Can be false if a range check was not made for any reason, for example there is not a current target. |

Flags: `SynchronousEvent` · System: [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua) ([C_Spell](C_Spell.md))

### SPELL_SCRIPT_ERROR

`SPELL_SCRIPT_ERROR`: `spellID, scriptID, lastEditUser, errorMessage, callStack`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `scriptID` | `number` |  |
| `lastEditUser` | `string` |  |
| `errorMessage` | `string` |  |
| `callStack` | `string` |  |

**Not in Blizzard's docs**

### SPELL_TEXT_UPDATE

`SPELL_TEXT_UPDATE`: `spellID`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent` · System: [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua) ([C_Spell](C_Spell.md))

### SPELL_UPDATE_CHARGES

`SPELL_UPDATE_CHARGES` (no payload)

Flags: `SynchronousEvent` `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### SPELL_UPDATE_COOLDOWN

`SPELL_UPDATE_COOLDOWN`: `spellID?, baseSpellID?, category?, startRecoveryCategory?, itemID?`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable; Can be a base spell or an override spell. A nil value indicates that all cooldowns should be updated, rather than just a specific one. |
| `baseSpellID` | `number` | nilable; Will be set to the base spell if the spellID parameter is an override spell. |
| `category` | `number` | nilable; If the spellID parameter is set, the cooldown category of the spell. A nil value indicates the spell does not have a cooldown category. |
| `startRecoveryCategory` | `number` | nilable; If the spellID parameter is set, the cooldown start recovery category of the spell. A nil value indicates the spell does not have a cooldown start recovery category. |
| `itemID` | `number` | nilable; If the itemID parameter is set, it's the itemID associated with the cast of the spell. |

Flags: `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### SPELL_UPDATE_ICON

`SPELL_UPDATE_ICON`: `spellID?`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable; Always refers to the base spell. A nil value indicates that all icons should be updated, rather than just a specific one. |

Flags: `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### SPELL_UPDATE_USABLE

`SPELL_UPDATE_USABLE` (no payload)

Flags: `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### SPELL_UPDATE_USES

`SPELL_UPDATE_USES`: `spellID, baseSpellID?`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` | Can be a base spell or override spell. |
| `baseSpellID` | `number` | nilable; Will be set to the base spell if the spellID parameter is an override spell. |

Flags: `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### SPELLS_CHANGED

`SPELLS_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### START_AUTOREPEAT_SPELL

`START_AUTOREPEAT_SPELL` (no payload)

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### START_LOOT_ROLL

`START_LOOT_ROLL`: `rollID, rollTime, lootHandle?`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `rollTime` | `number` |  |
| `lootHandle` | `number` | nilable |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### START_PLAYER_COUNTDOWN

`START_PLAYER_COUNTDOWN`: `initiatedBy, timeRemaining, totalTime, informChat, initiatedByName?`

| Payload | Type | Notes |
|---|---|---|
| `initiatedBy` | `WOWGUID` |  |
| `timeRemaining` | `time_t` |  |
| `totalTime` | `time_t` |  |
| `informChat` | `bool` |  |
| `initiatedByName` | `string` | nilable |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [WorldStateInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldStateInfoDocumentation.lua)

### START_TIMER

`START_TIMER`: `timerType, timeRemaining, totalTime`

| Payload | Type | Notes |
|---|---|---|
| `timerType` | [`StartTimerType`](types-2.md#enumstarttimertype) |  |
| `timeRemaining` | `time_t` |  |
| `totalTime` | `time_t` |  |

Flags: `SynchronousEvent` · System: [WorldStateInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldStateInfoDocumentation.lua)

### STARTER_BUILD_ACTIVATION_FAILED

`STARTER_BUILD_ACTIVATION_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua) ([C_ClassTalents](C_ClassTalents.md))

### STOP_AUTOREPEAT_SPELL

`STOP_AUTOREPEAT_SPELL` (no payload)

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### STOP_MOVIE

`STOP_MOVIE` (no payload)

Flags: `SynchronousEvent` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### STOP_TIMER_OF_TYPE

`STOP_TIMER_OF_TYPE`: `timerType`

| Payload | Type | Notes |
|---|---|---|
| `timerType` | [`StartTimerType`](types-2.md#enumstarttimertype) |  |

Flags: `SynchronousEvent` · System: [WorldStateInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldStateInfoDocumentation.lua)

### STORE_BOOST_AUTO_CONSUMED

`STORE_BOOST_AUTO_CONSUMED` (no payload)

**Not in Blizzard's docs**

### STORE_CHARACTER_LIST_RECEIVED

`STORE_CHARACTER_LIST_RECEIVED` (no payload)

**Not in Blizzard's docs**

### STORE_CONFIRM_PURCHASE

`STORE_CONFIRM_PURCHASE` (no payload)

**Not in Blizzard's docs**

### STORE_FRONT_STATE_UPDATED

`STORE_FRONT_STATE_UPDATED`: `storeFrontID`

| Payload | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

Flags: `SynchronousEvent` · System: [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua) ([C_AccountStore](C_AccountStore.md))

### STORE_GUILD_FOLLOW_INFO_RECEIVED

`STORE_GUILD_FOLLOW_INFO_RECEIVED`: `characterGuid, guildFollowInfo`

| Payload | Type | Notes |
|---|---|---|
| `characterGuid` | `number` |  |
| `guildFollowInfo` | `table` |  |

**Not in Blizzard's docs**

### STORE_GUILD_MASTER_INFO_RECEIVED

`STORE_GUILD_MASTER_INFO_RECEIVED` (no payload)

**Not in Blizzard's docs**

### STORE_OPEN_SIMPLE_CHECKOUT

`STORE_OPEN_SIMPLE_CHECKOUT` (no payload)

**Not in Blizzard's docs**

### STORE_ORDER_INITIATION_FAILED

`STORE_ORDER_INITIATION_FAILED` (no payload)

**Not in Blizzard's docs**

### STORE_PRODUCTS_UPDATED

`STORE_PRODUCTS_UPDATED` (no payload)

**Not in Blizzard's docs**

### STORE_PURCHASE_ERROR

`STORE_PURCHASE_ERROR` (no payload)

**Not in Blizzard's docs**

### STORE_PURCHASE_LIST_UPDATED

`STORE_PURCHASE_LIST_UPDATED` (no payload)

**Not in Blizzard's docs**

### STORE_REFRESH

`STORE_REFRESH` (no payload)

**Not in Blizzard's docs**

### STORE_STATUS_CHANGED

`STORE_STATUS_CHANGED` (no payload)

**Not in Blizzard's docs**

### STORE_VAS_PURCHASE_COMPLETE

`STORE_VAS_PURCHASE_COMPLETE` (no payload)

**Not in Blizzard's docs**

### STORE_VAS_PURCHASE_ERROR

`STORE_VAS_PURCHASE_ERROR` (no payload)

**Not in Blizzard's docs**

### STREAM_VIEW_MARKER_UPDATED

`STREAM_VIEW_MARKER_UPDATED`: `clubId, streamId, lastReadTime?`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `lastReadTime` | `BigUInteger` | nilable; nil if stream view is at current |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### STREAMING_ICON

`STREAMING_ICON`: `streamingStatus`

| Payload | Type | Notes |
|---|---|---|
| `streamingStatus` | `number` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### STURDINESS_UPDATE

`STURDINESS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### SUBSCRIPTION_CHANGED_KICK_IMMINENT

`SUBSCRIPTION_CHANGED_KICK_IMMINENT` (no payload)

**Not in Blizzard's docs**

### SUPER_TRACKING_CHANGED

`SUPER_TRACKING_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [SuperTrackManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SuperTrackManagerDocumentation.lua) ([C_SuperTrack](C_SuperTrack.md))

### SUPER_TRACKING_PATH_UPDATED

`SUPER_TRACKING_PATH_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [SuperTrackManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SuperTrackManagerDocumentation.lua) ([C_SuperTrack](C_SuperTrack.md))

### SURVEY_DELIVERED

`SURVEY_DELIVERED` (no payload)

Flags: `SynchronousEvent` · System: [WowSurvey](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowSurveyDocumentation.lua) ([C_WowSurvey](C_WowSurvey.md))

### SYSMSG

`SYSMSG`: `string, r, g, b`

| Payload | Type | Notes |
|---|---|---|
| `string` | `cstring` |  |
| `r` | `number` |  |
| `g` | `number` |  |
| `b` | `number` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### SYSTEM_VISIBILITY_CHANGED

`SYSTEM_VISIBILITY_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [UISystemVisibilityManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UISystemVisibilityManagerDocumentation.lua) ([C_SystemVisibilityManager](C_SystemVisibilityManager.md))

### TABARD_CANSAVE_CHANGED

`TABARD_CANSAVE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### TABARD_SAVE_PENDING

`TABARD_SAVE_PENDING` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### TALENTS_INVOLUNTARILY_RESET

`TALENTS_INVOLUNTARILY_RESET`: `isPetTalents`

| Payload | Type | Notes |
|---|---|---|
| `isPetTalents` | `bool` |  |

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### TALKINGHEAD_CLOSE

`TALKINGHEAD_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [TalkingHead](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TalkingHeadDocumentation.lua) ([C_TalkingHead](C_TalkingHead.md))

### TALKINGHEAD_REQUESTED

`TALKINGHEAD_REQUESTED` (no payload)

Flags: `SynchronousEvent` · System: [TalkingHead](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TalkingHeadDocumentation.lua) ([C_TalkingHead](C_TalkingHead.md))

### TASK_PROGRESS_UPDATE

`TASK_PROGRESS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### TAXI_NODE_STATUS_CHANGED

`TAXI_NODE_STATUS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [TaxiMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TaxiMapDocumentation.lua) ([C_TaxiMap](C_TaxiMap.md))

### TAXIMAP_CLOSED

`TAXIMAP_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [TaxiMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TaxiMapDocumentation.lua) ([C_TaxiMap](C_TaxiMap.md))

### TAXIMAP_OPENED

`TAXIMAP_OPENED`: `system`

| Payload | Type | Notes |
|---|---|---|
| `system` | `number` |  |

Flags: `SynchronousEvent` · System: [TaxiMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TaxiMapDocumentation.lua) ([C_TaxiMap](C_TaxiMap.md))

### TIME_PLAYED_MSG

`TIME_PLAYED_MSG`: `totalTimePlayed, timePlayedThisLevel`

| Payload | Type | Notes |
|---|---|---|
| `totalTimePlayed` | `number` |  |
| `timePlayedThisLevel` | `number` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### TOGGLE_CONSOLE

`TOGGLE_CONSOLE`: `showConsole?`

| Payload | Type | Notes |
|---|---|---|
| `showConsole` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### TOGGLE_FRAMESTACK

`TOGGLE_FRAMESTACK` (no payload)

**Not in Blizzard's docs**

### TOKEN_AUCTION_SOLD

`TOKEN_AUCTION_SOLD` (no payload)

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_BUY_CONFIRM_REQUIRED

`TOKEN_BUY_CONFIRM_REQUIRED` (no payload)

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_BUY_RESULT

`TOKEN_BUY_RESULT`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_CAN_VETERAN_BUY_UPDATE

`TOKEN_CAN_VETERAN_BUY_UPDATE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_DISTRIBUTIONS_UPDATED

`TOKEN_DISTRIBUTIONS_UPDATED`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_MARKET_PRICE_UPDATED

`TOKEN_MARKET_PRICE_UPDATED`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_REDEEM_BALANCE_UPDATED

`TOKEN_REDEEM_BALANCE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_REDEEM_CONFIRM_REQUIRED

`TOKEN_REDEEM_CONFIRM_REQUIRED`: `choiceType`

| Payload | Type | Notes |
|---|---|---|
| `choiceType` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_REDEEM_FRAME_SHOW

`TOKEN_REDEEM_FRAME_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_REDEEM_GAME_TIME_UPDATED

`TOKEN_REDEEM_GAME_TIME_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_REDEEM_RESULT

`TOKEN_REDEEM_RESULT`: `result, choiceType`

| Payload | Type | Notes |
|---|---|---|
| `result` | `luaIndex` |  |
| `choiceType` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_SELL_CONFIRM_REQUIRED

`TOKEN_SELL_CONFIRM_REQUIRED` (no payload)

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_SELL_CONFIRMED

`TOKEN_SELL_CONFIRMED` (no payload)

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_SELL_RESULT

`TOKEN_SELL_RESULT`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOKEN_STATUS_CHANGED

`TOKEN_STATUS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [WowTokenUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowTokenUIDocumentation.lua) ([C_WowTokenUI](C_WowTokenUI.md))

### TOOLTIP_DATA_UPDATE

`TOOLTIP_DATA_UPDATE`: `dataInstanceID?`

Sends an update to the UI that a sparse or cache lookup has resolved

| Payload | Type | Notes |
|---|---|---|
| `dataInstanceID` | `number` | nilable |

Flags: `UniqueEvent` · System: [TooltipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TooltipInfoDocumentation.lua) ([C_TooltipInfo](C_TooltipInfo.md))

### TOOLTIP_SHOW_ITEM_COMPARISON

`TOOLTIP_SHOW_ITEM_COMPARISON`: `comparisonItem, tooltip, anchorFrame?`

| Payload | Type | Notes |
|---|---|---|
| `comparisonItem` | `TooltipComparisonItem` |  |
| `tooltip` | `Tooltip` |  |
| `anchorFrame` | `SimpleFrame` | nilable |

Flags: `CallbackEvent` · Forever (wowless): `callback` `noscript` · System: [TooltipComparison](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TooltipComparisonDocumentation.lua) ([C_TooltipComparison](C_TooltipComparison.md))

### TOYS_UPDATED

`TOYS_UPDATED`: `itemID?, isNew?, hasFanfare?`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |
| `isNew` | `bool` | nilable |
| `hasFanfare` | `bool` | nilable |

Flags: `SynchronousEvent` `UniqueEvent` · System: [ToyBoxInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ToyBoxInfoDocumentation.lua) ([C_ToyBoxInfo](C_ToyBoxInfo.md))

### TRACKABLE_INFO_UPDATE

`TRACKABLE_INFO_UPDATE`: `type, id`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `id` | `number` |  |

Flags: `SynchronousEvent` · System: [ContentTracking](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingDocumentation.lua) ([C_ContentTracking](C_ContentTracking.md))

### TRACKED_ACHIEVEMENT_LIST_CHANGED

`TRACKED_ACHIEVEMENT_LIST_CHANGED`: `achievementID?, added?`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` | nilable |
| `added` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### TRACKED_ACHIEVEMENT_UPDATE

`TRACKED_ACHIEVEMENT_UPDATE`: `achievementID, criteriaID?, elapsed?, duration?`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `criteriaID` | `number` | nilable |
| `elapsed` | `time_t` | nilable |
| `duration` | `number` | nilable |

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### TRACKED_HOUSE_CHANGED

`TRACKED_HOUSE_CHANGED`: `trackedHouse?`

| Payload | Type | Notes |
|---|---|---|
| `trackedHouse` | `WOWGUID` | nilable |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### TRACKED_RECIPE_UPDATE

`TRACKED_RECIPE_UPDATE`: `recipeID, tracked`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `tracked` | `bool` |  |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRACKING_TARGET_INFO_UPDATE

`TRACKING_TARGET_INFO_UPDATE`: `targetType, targetID`

| Payload | Type | Notes |
|---|---|---|
| `targetType` | [`ContentTrackingTargetType`](types.md#enumcontenttrackingtargettype) |  |
| `targetID` | `number` |  |

Flags: `SynchronousEvent` · System: [ContentTracking](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingDocumentation.lua) ([C_ContentTracking](C_ContentTracking.md))

### TRADE_ACCEPT_UPDATE

`TRADE_ACCEPT_UPDATE`: `playerAccepted, targetAccepted`

| Payload | Type | Notes |
|---|---|---|
| `playerAccepted` | `number` |  |
| `targetAccepted` | `number` |  |

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_CLOSED

`TRADE_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_CURRENCY_CHANGED

`TRADE_CURRENCY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_MONEY_CHANGED

`TRADE_MONEY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_PLAYER_ITEM_CHANGED

`TRADE_PLAYER_ITEM_CHANGED`: `tradeSlotIndex`

| Payload | Type | Notes |
|---|---|---|
| `tradeSlotIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_POTENTIAL_BIND_ENCHANT

`TRADE_POTENTIAL_BIND_ENCHANT`: `canBecomeBoundForTrade`

| Payload | Type | Notes |
|---|---|---|
| `canBecomeBoundForTrade` | `bool` |  |

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_POTENTIAL_REMOVE_TRANSMOG

`TRADE_POTENTIAL_REMOVE_TRANSMOG`: `itemLink, tradeSlotIndex`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |
| `tradeSlotIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_REPLACE_ENCHANT

`TRADE_REPLACE_ENCHANT`: `existing, replacement`

| Payload | Type | Notes |
|---|---|---|
| `existing` | `cstring` |  |
| `replacement` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### TRADE_REQUEST

`TRADE_REQUEST`: `name`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_REQUEST_CANCEL

`TRADE_REQUEST_CANCEL` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_SHOW

`TRADE_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_SKILL_CLOSE

`TRADE_SKILL_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_CRAFT_BEGIN

`TRADE_SKILL_CRAFT_BEGIN`: `recipeSpellID`

| Payload | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED

`TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_CURRENCY_REWARD_RESULT

`TRADE_SKILL_CURRENCY_REWARD_RESULT`: `data`

| Payload | Type | Notes |
|---|---|---|
| `data` | [`CraftingCurrencyResultData`](types.md#craftingcurrencyresultdata) |  |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_DATA_SOURCE_CHANGED

`TRADE_SKILL_DATA_SOURCE_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_DATA_SOURCE_CHANGING

`TRADE_SKILL_DATA_SOURCE_CHANGING` (no payload)

Flags: `UniqueEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_DETAILS_UPDATE

`TRADE_SKILL_DETAILS_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_FAVORITES_CHANGED

`TRADE_SKILL_FAVORITES_CHANGED`: `isFavorite, recipeSpellID`

| Payload | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |
| `recipeSpellID` | `number` |  |

Flags: `UniqueEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_ITEM_CRAFTED_RESULT

`TRADE_SKILL_ITEM_CRAFTED_RESULT`: `data`

| Payload | Type | Notes |
|---|---|---|
| `data` | [`CraftingItemResultData`](types.md#craftingitemresultdata) |  |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_ITEM_UPDATE

`TRADE_SKILL_ITEM_UPDATE`: `itemGUID`

| Payload | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_LIST_UPDATE

`TRADE_SKILL_LIST_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_NAME_UPDATE

`TRADE_SKILL_NAME_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_SKILL_SHOW

`TRADE_SKILL_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### TRADE_TARGET_ITEM_CHANGED

`TRADE_TARGET_ITEM_CHANGED`: `tradeSlotIndex`

| Payload | Type | Notes |
|---|---|---|
| `tradeSlotIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_UPDATE

`TRADE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRADE_UPDATE_WARNINGS

`TRADE_UPDATE_WARNINGS` (no payload)

Flags: `SynchronousEvent` · System: [TradeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeInfoDocumentation.lua) ([C_TradeInfo](C_TradeInfo.md))

### TRAINER_CLOSED

`TRAINER_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [Trainer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TrainerDocumentation.lua) ([C_Trainer](C_Trainer.md))

### TRAINER_DESCRIPTION_UPDATE

`TRAINER_DESCRIPTION_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Trainer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TrainerDocumentation.lua) ([C_Trainer](C_Trainer.md))

### TRAINER_SERVICE_INFO_NAME_UPDATE

`TRAINER_SERVICE_INFO_NAME_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [Trainer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TrainerDocumentation.lua) ([C_Trainer](C_Trainer.md))

### TRAINER_SHOW

`TRAINER_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [Trainer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TrainerDocumentation.lua) ([C_Trainer](C_Trainer.md))

### TRAINER_UPDATE

`TRAINER_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Trainer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TrainerDocumentation.lua) ([C_Trainer](C_Trainer.md))

### TRAINING_GROUNDS_ENABLED_STATUS_UPDATED

`TRAINING_GROUNDS_ENABLED_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### TRAIT_COND_INFO_CHANGED

`TRAIT_COND_INFO_CHANGED`: `condID`

| Payload | Type | Notes |
|---|---|---|
| `condID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_CONFIG_CREATED

`TRAIT_CONFIG_CREATED`: `configInfo`

| Payload | Type | Notes |
|---|---|---|
| `configInfo` | [`TraitConfigInfo`](C_Traits.md#traitconfiginfo) |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_CONFIG_DELETED

`TRAIT_CONFIG_DELETED`: `configID`

| Payload | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_CONFIG_LIST_UPDATED

`TRAIT_CONFIG_LIST_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_CONFIG_UPDATED

`TRAIT_CONFIG_UPDATED`: `configID`

| Payload | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_NODE_CHANGED

`TRAIT_NODE_CHANGED`: `nodeID`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_NODE_CHANGED_PARTIAL

`TRAIT_NODE_CHANGED_PARTIAL`: `ID, info`

| Payload | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `info` | [`TraitNodeInfoPartial`](C_Traits.md#traitnodeinfopartial) |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_NODE_ENTRY_UPDATED

`TRAIT_NODE_ENTRY_UPDATED`: `nodeEntryID`

| Payload | Type | Notes |
|---|---|---|
| `nodeEntryID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_SUB_TREE_CHANGED

`TRAIT_SUB_TREE_CHANGED`: `subTreeID`

| Payload | Type | Notes |
|---|---|---|
| `subTreeID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_SYSTEM_INTERACTION_STARTED

`TRAIT_SYSTEM_INTERACTION_STARTED`: `treeID`

| Payload | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_SYSTEM_NPC_CLOSED

`TRAIT_SYSTEM_NPC_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_TREE_CHANGED

`TRAIT_TREE_CHANGED`: `treeID`

| Payload | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRAIT_TREE_CURRENCY_INFO_UPDATED

`TRAIT_TREE_CURRENCY_INFO_UPDATED`: `treeID`

| Payload | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TRANSMOG_COLLECTION_CAMERA_UPDATE

`TRANSMOG_COLLECTION_CAMERA_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_COLLECTION_ITEM_FAVORITE_UPDATE

`TRANSMOG_COLLECTION_ITEM_FAVORITE_UPDATE`: `itemAppearanceID, isFavorite`

| Payload | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `isFavorite` | `bool` |  |

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_COLLECTION_ITEM_UPDATE

`TRANSMOG_COLLECTION_ITEM_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_COLLECTION_SOURCE_ADDED

`TRANSMOG_COLLECTION_SOURCE_ADDED`: `itemModifiedAppearanceID`

| Payload | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_COLLECTION_SOURCE_REMOVED

`TRANSMOG_COLLECTION_SOURCE_REMOVED`: `itemModifiedAppearanceID`

| Payload | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_COLLECTION_UPDATED

`TRANSMOG_COLLECTION_UPDATED`: `collectionIndex?, modID?, itemAppearanceID?, reason?`

| Payload | Type | Notes |
|---|---|---|
| `collectionIndex` | `luaIndex` | nilable |
| `modID` | `number` | nilable |
| `itemAppearanceID` | `number` | nilable |
| `reason` | `cstring` | nilable |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_COSMETIC_COLLECTION_SOURCE_ADDED

`TRANSMOG_COSMETIC_COLLECTION_SOURCE_ADDED`: `itemModifiedAppearanceID`

| Payload | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_CUSTOM_SETS_CHANGED

`TRANSMOG_CUSTOM_SETS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [EquipmentSet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EquipmentManagerDocumentation.lua) ([C_EquipmentSet](C_EquipmentSet.md))

### TRANSMOG_DISPLAYED_OUTFIT_CHANGED

`TRANSMOG_DISPLAYED_OUTFIT_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua) ([C_TransmogOutfitInfo](C_TransmogOutfitInfo.md))

### TRANSMOG_OUTFITS_CHANGED

`TRANSMOG_OUTFITS_CHANGED`: `newOutfitID?`

| Payload | Type | Notes |
|---|---|---|
| `newOutfitID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua) ([C_TransmogOutfitInfo](C_TransmogOutfitInfo.md))

### TRANSMOG_SEARCH_UPDATED

`TRANSMOG_SEARCH_UPDATED`: `searchType, collectionType?`

| Payload | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](types-2.md#enumtransmogsearchtype) |  |
| `collectionType` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) | nilable |

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_SETS_UPDATE_FAVORITE

`TRANSMOG_SETS_UPDATE_FAVORITE` (no payload)

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOG_SOURCE_COLLECTABILITY_UPDATE

`TRANSMOG_SOURCE_COLLECTABILITY_UPDATE`: `itemModifiedAppearanceID, collectable`

| Payload | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |
| `collectable` | `bool` |  |

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOGRIFY_CLOSE

`TRANSMOGRIFY_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOGRIFY_ITEM_UPDATE

`TRANSMOGRIFY_ITEM_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOGRIFY_OPEN

`TRANSMOGRIFY_OPEN` (no payload)

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOGRIFY_SUCCESS

`TRANSMOGRIFY_SUCCESS`: `transmogLocation`

| Payload | Type | Notes |
|---|---|---|
| `transmogLocation` | `TransmogLocation` (`TransmogLocationMixin`) |  |

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TRANSMOGRIFY_UPDATE

`TRANSMOGRIFY_UPDATE`: `transmogLocation?, action?`

| Payload | Type | Notes |
|---|---|---|
| `transmogLocation` | `TransmogLocation` (`TransmogLocationMixin`) | nilable |
| `action` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [Transmogrify](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogDocumentation.lua) ([C_Transmog](C_Transmog.md))

### TREASURE_PICKER_CACHE_FLUSH

`TREASURE_PICKER_CACHE_FLUSH` (no payload)

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### TRIAL_CAP_REACHED_LEVEL

`TRIAL_CAP_REACHED_LEVEL` (no payload)

**Not in Blizzard's docs**

### TRIAL_CAP_REACHED_MONEY

`TRIAL_CAP_REACHED_MONEY` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### TRIAL_STATUS_UPDATE

`TRIAL_STATUS_UPDATE` (no payload)

**Not in Blizzard's docs**

### TRY_PURCHASE_TO_NODE_PARTIAL_SUCCESS

`TRY_PURCHASE_TO_NODE_PARTIAL_SUCCESS`: `nodeFinishedOn`

| Payload | Type | Notes |
|---|---|---|
| `nodeFinishedOn` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### TUTORIAL_COMBAT_EVENT

`TUTORIAL_COMBAT_EVENT` (no payload)

Flags: `RequireNPERestricted` `SynchronousEvent` · Forever (wowless): `restricted` · System: [Tutorial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TutorialDocumentation.lua) ([C_Tutorial](C_Tutorial.md))

### TUTORIAL_HIGHLIGHT_SPELL

`TUTORIAL_HIGHLIGHT_SPELL`: `spellID, tutorialGlobalStringTag`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `tutorialGlobalStringTag` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Tutorial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TutorialDocumentation.lua) ([C_Tutorial](C_Tutorial.md))

### TUTORIAL_TRIGGER

`TUTORIAL_TRIGGER`: `tutorialIndex, forceShow`

| Payload | Type | Notes |
|---|---|---|
| `tutorialIndex` | `number` |  |
| `forceShow` | `bool` |  |

Flags: `SynchronousEvent` · System: [Tutorial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TutorialDocumentation.lua) ([C_Tutorial](C_Tutorial.md))

### TUTORIAL_UNHIGHLIGHT_SPELL

`TUTORIAL_UNHIGHLIGHT_SPELL` (no payload)

Flags: `SynchronousEvent` · System: [Tutorial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TutorialDocumentation.lua) ([C_Tutorial](C_Tutorial.md))

### UI_ERROR_MESSAGE

`UI_ERROR_MESSAGE`: `errorType, message`

| Payload | Type | Notes |
|---|---|---|
| `errorType` | `luaIndex` |  |
| `message` | `string` |  |

Flags: `UniqueEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### UI_ERROR_POPUP

`UI_ERROR_POPUP`: `errorType, message`

| Payload | Type | Notes |
|---|---|---|
| `errorType` | `luaIndex` |  |
| `message` | `string` |  |

Flags: `UniqueEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### UI_INFO_MESSAGE

`UI_INFO_MESSAGE`: `errorType, message`

| Payload | Type | Notes |
|---|---|---|
| `errorType` | `luaIndex` |  |
| `message` | `string` |  |

Flags: `UniqueEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### UI_MODEL_SCENE_INFO_UPDATED

`UI_MODEL_SCENE_INFO_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [ModelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModelInfoDocumentation.lua) ([C_ModelInfo](C_ModelInfo.md))

### UI_SCALE_CHANGED

`UI_SCALE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [UI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIManagerDocumentation.lua) ([C_UI](C_UI.md))

### UNIT_ABSORB_AMOUNT_CHANGED

`UNIT_ABSORB_AMOUNT_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_AREA_CHANGED

`UNIT_AREA_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_ARENA_COOLDOWNS_UPDATE

`UNIT_ARENA_COOLDOWNS_UPDATE`: `unitTarget`

Only signaled when the active player is a commentator or spectator.

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_ATTACK

`UNIT_ATTACK`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_ATTACK_POWER

`UNIT_ATTACK_POWER`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_ATTACK_SPEED

`UNIT_ATTACK_SPEED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_AURA

`UNIT_AURA`: `unitTarget, updateInfo`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `updateInfo` | [`UnitAuraUpdateInfo`](types-2.md#unitauraupdateinfo) |  |

Flags: `SecretWhenAurasRestricted` `SynchronousEvent` · System: [UnitAuras](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitAuraDocumentation.lua) ([C_UnitAuras](C_UnitAuras.md))

### UNIT_AURA_BLOCK_LIST_CLEARED

`UNIT_AURA_BLOCK_LIST_CLEARED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [UnitAuras](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitAuraDocumentation.lua) ([C_UnitAuras](C_UnitAuras.md))

### UNIT_AURA_BLOCKED

`UNIT_AURA_BLOCKED`: `unitTarget, auraInstanceID`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `auraInstanceID` | `number` | `SecretValue` |

Flags: `SynchronousEvent` · System: [UnitAuras](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitAuraDocumentation.lua) ([C_UnitAuras](C_UnitAuras.md))

### UNIT_CHEAT_TOGGLE_EVENT

`UNIT_CHEAT_TOGGLE_EVENT` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_CLASSIFICATION_CHANGED

`UNIT_CLASSIFICATION_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_COMBAT

`UNIT_COMBAT`: `unitTarget, event, flagText, amount, schoolMask`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `event` | `cstring` |  |
| `flagText` | `cstring` |  |
| `amount` | `number` |  |
| `schoolMask` | `number` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_CONNECTION

`UNIT_CONNECTION`: `unitTarget, isConnected`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isConnected` | `bool` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_CTR_OPTIONS

`UNIT_CTR_OPTIONS`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_DAMAGE

`UNIT_DAMAGE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_DEFENSE

`UNIT_DEFENSE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_DIED

`UNIT_DIED`: `unitGUID`

| Payload | Type | Notes |
|---|---|---|
| `unitGUID` | `WOWGUID` |  |

Flags: `SecretWhenUnitIdentityRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_DISPLAYPOWER

`UNIT_DISPLAYPOWER`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_DISTANCE_CHECK_UPDATE

`UNIT_DISTANCE_CHECK_UPDATE`: `unitTarget, isInDistance`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isInDistance` | `bool` |  |

Flags: `SecretPayloads` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_ENTERED_VEHICLE

`UNIT_ENTERED_VEHICLE`: `unitTarget, showVehicleFrame, isControlSeat, vehicleUIIndicatorID, vehicleGUID, mayChooseExit, hasPitch`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `showVehicleFrame` | `bool` |  |
| `isControlSeat` | `bool` |  |
| `vehicleUIIndicatorID` | `number` |  |
| `vehicleGUID` | `WOWGUID` |  |
| `mayChooseExit` | `bool` |  |
| `hasPitch` | `bool` |  |

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### UNIT_ENTERING_VEHICLE

`UNIT_ENTERING_VEHICLE`: `unitTarget, showVehicleFrame, isControlSeat, vehicleUIIndicatorID, vehicleGUID, mayChooseExit, hasPitch`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `showVehicleFrame` | `bool` |  |
| `isControlSeat` | `bool` |  |
| `vehicleUIIndicatorID` | `number` |  |
| `vehicleGUID` | `WOWGUID` |  |
| `mayChooseExit` | `bool` |  |
| `hasPitch` | `bool` |  |

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### UNIT_EXITED_VEHICLE

`UNIT_EXITED_VEHICLE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### UNIT_EXITING_VEHICLE

`UNIT_EXITING_VEHICLE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### UNIT_FACTION

`UNIT_FACTION`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_FLAGS

`UNIT_FLAGS`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_FORM_CHANGED

`UNIT_FORM_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_GUILD_LEVEL

`UNIT_GUILD_LEVEL`: `newLevel`

| Payload | Type | Notes |
|---|---|---|
| `newLevel` | `number` |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### UNIT_HAPPINESS

`UNIT_HAPPINESS`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_HEAL_ABSORB_AMOUNT_CHANGED

`UNIT_HEAL_ABSORB_AMOUNT_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_HEAL_PREDICTION

`UNIT_HEAL_PREDICTION`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_HEALTH

`UNIT_HEALTH`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_IN_RANGE_UPDATE

`UNIT_IN_RANGE_UPDATE`: `unitTarget, isInRange`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `isInRange` | `bool` |  |

Flags: `SecretPayloads` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_INVENTORY_CHANGED

`UNIT_INVENTORY_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_LEVEL

`UNIT_LEVEL`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_LOOT

`UNIT_LOOT`: `unitGUID, hasLoot`

| Payload | Type | Notes |
|---|---|---|
| `unitGUID` | `WOWGUID` |  |
| `hasLoot` | `bool` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_MANA

`UNIT_MANA`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_MAX_HEALTH_MODIFIERS_CHANGED

`UNIT_MAX_HEALTH_MODIFIERS_CHANGED`: `unitTarget, percentMaxHealthAdjusted`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `percentMaxHealthAdjusted` | `number` |  |

Flags: `SecretPayloads` `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_MAXHEALTH

`UNIT_MAXHEALTH`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_MAXPOWER

`UNIT_MAXPOWER`: `unitTarget, powerType`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `powerType` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_MODEL_CHANGED

`UNIT_MODEL_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_NAME_UPDATE

`UNIT_NAME_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_OTHER_PARTY_CHANGED

`UNIT_OTHER_PARTY_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_PET

`UNIT_PET`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_PET_EXPERIENCE

`UNIT_PET_EXPERIENCE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_PET_TRAINING_POINTS

`UNIT_PET_TRAINING_POINTS`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_PHASE

`UNIT_PHASE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_PING_PIN_ADDED

`UNIT_PING_PIN_ADDED`: `guid, uiTextureKit`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `uiTextureKit` | `textureKit` |  |

Flags: `HasRestrictions` `SynchronousEvent` · Forever (wowless): `restricted` · System: [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua) ([C_PingSecure](C_PingSecure.md))

### UNIT_PING_PIN_REMOVED

`UNIT_PING_PIN_REMOVED`: `guid`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `HasRestrictions` `SynchronousEvent` · Forever (wowless): `restricted` · System: [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua) ([C_PingSecure](C_PingSecure.md))

### UNIT_PORTRAIT_UPDATE

`UNIT_PORTRAIT_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_POWER_BAR_HIDE

`UNIT_POWER_BAR_HIDE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_POWER_BAR_SHOW

`UNIT_POWER_BAR_SHOW`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_POWER_BAR_TIMER_UPDATE

`UNIT_POWER_BAR_TIMER_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_POWER_FREQUENT

`UNIT_POWER_FREQUENT`: `unitTarget, powerType`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `powerType` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_POWER_POINT_CHARGE

`UNIT_POWER_POINT_CHARGE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SecretWhenUnitPowerRestricted` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_POWER_UPDATE

`UNIT_POWER_UPDATE`: `unitTarget, powerType`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `powerType` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_QUEST_LOG_CHANGED

`UNIT_QUEST_LOG_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_RANGED_ATTACK_POWER

`UNIT_RANGED_ATTACK_POWER`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_RANGEDDAMAGE

`UNIT_RANGEDDAMAGE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_RESISTANCES

`UNIT_RESISTANCES`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELL_DIMINISH_CATEGORY_STATE_UPDATED

`UNIT_SPELL_DIMINISH_CATEGORY_STATE_UPDATED`: `unitTarget, trackerInfo`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `trackerInfo` | [`SpellDiminishTrackerInfo`](C_SpellDiminish.md#spelldiminishtrackerinfo) |  |

Flags: `SecretPayloads` `SynchronousEvent` · System: [SpellDiminishUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDiminishUIDocumentation.lua) ([C_SpellDiminish](C_SpellDiminish.md))

### UNIT_SPELL_HASTE

`UNIT_SPELL_HASTE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_CHANNEL_START

`UNIT_SPELLCAST_CHANNEL_START`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_CHANNEL_STOP

`UNIT_SPELLCAST_CHANNEL_STOP`: `unitTarget, castGUID, spellID, interruptedBy, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_CHANNEL_UPDATE

`UNIT_SPELLCAST_CHANNEL_UPDATE`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_DELAYED

`UNIT_SPELLCAST_DELAYED`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_EMPOWER_START

`UNIT_SPELLCAST_EMPOWER_START`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_EMPOWER_STOP

`UNIT_SPELLCAST_EMPOWER_STOP`: `unitTarget, castGUID, spellID, complete, interruptedBy, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `complete` | `bool` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_EMPOWER_UPDATE

`UNIT_SPELLCAST_EMPOWER_UPDATE`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_FAILED

`UNIT_SPELLCAST_FAILED`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_FAILED_QUIET

`UNIT_SPELLCAST_FAILED_QUIET`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_INTERRUPTED

`UNIT_SPELLCAST_INTERRUPTED`: `unitTarget, castGUID, spellID, interruptedBy, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `interruptedBy` | `WOWGUID` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_INTERRUPTIBLE

`UNIT_SPELLCAST_INTERRUPTIBLE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_NOT_INTERRUPTIBLE

`UNIT_SPELLCAST_NOT_INTERRUPTIBLE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_RETICLE_CLEAR

`UNIT_SPELLCAST_RETICLE_CLEAR`: `unitTarget, castGUID, spellID`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_RETICLE_TARGET

`UNIT_SPELLCAST_RETICLE_TARGET`: `unitTarget, castGUID, spellID`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_SENT

`UNIT_SPELLCAST_SENT`: `unitTarget, target, castGUID, spellID`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `target` | `cstring` | `ConditionalSecret` |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_START

`UNIT_SPELLCAST_START`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_STOP

`UNIT_SPELLCAST_STOP`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_SPELLCAST_SUCCEEDED

`UNIT_SPELLCAST_SUCCEEDED`: `unitTarget, castGUID, spellID, castBarID?`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `castGUID` | `WOWGUID` |  |
| `spellID` | `number` |  |
| `castBarID` | `UnitCastBarID` | nilable; `NeverSecret` |

Flags: `SecretWhenUnitSpellCastRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_STATS

`UNIT_STATS`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_TARGET

`UNIT_TARGET`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_TARGETABLE_CHANGED

`UNIT_TARGETABLE_CHANGED`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_THREAT_LIST_UPDATE

`UNIT_THREAT_LIST_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UNIT_THREAT_SITUATION_UPDATE

`UNIT_THREAT_SITUATION_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UPDATE_ACTIVE_BATTLEFIELD

`UPDATE_ACTIVE_BATTLEFIELD` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### UPDATE_ALL_UI_WIDGETS

`UPDATE_ALL_UI_WIDGETS` (no payload)

Flags: `SynchronousEvent` · System: [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua) ([C_UIWidgetManager](C_UIWidgetManager.md))

### UPDATE_BATTLEFIELD_SCORE

`UPDATE_BATTLEFIELD_SCORE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### UPDATE_BATTLEFIELD_STATUS

`UPDATE_BATTLEFIELD_STATUS`: `battleFieldIndex`

| Payload | Type | Notes |
|---|---|---|
| `battleFieldIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### UPDATE_BINDINGS

`UPDATE_BINDINGS` (no payload)

Flags: `SynchronousEvent` · System: [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua) ([C_KeyBindings](C_KeyBindings.md))

### UPDATE_BONUS_ACTIONBAR

`UPDATE_BONUS_ACTIONBAR` (no payload)

Flags: `SynchronousEvent` `UniqueEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### UPDATE_BULLETIN_BOARD_MEMBER_TYPE

`UPDATE_BULLETIN_BOARD_MEMBER_TYPE`: `player, residentType`

| Payload | Type | Notes |
|---|---|---|
| `player` | `WOWGUID` |  |
| `residentType` | `ResidentType` |  |

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### UPDATE_BULLETIN_BOARD_ROSTER

`UPDATE_BULLETIN_BOARD_ROSTER`: `neighborhoodInfo, rosterMemberList`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](types-2.md#neighborhoodinfo) |  |
| `rosterMemberList` | `table`&lt;[`NeighborhoodRosterMemberInfo`](types-2.md#neighborhoodrostermemberinfo)&gt; |  |

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### UPDATE_BULLETIN_BOARD_ROSTER_STATUSES

`UPDATE_BULLETIN_BOARD_ROSTER_STATUSES`: `rosterMemberList`

| Payload | Type | Notes |
|---|---|---|
| `rosterMemberList` | `table`&lt;[`NeighborhoodRosterMemberUpdateInfo`](types-2.md#neighborhoodrostermemberupdateinfo)&gt; |  |

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### UPDATE_CHAT_COLOR

`UPDATE_CHAT_COLOR`: `name, r, g, b`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `r` | `number` |  |
| `g` | `number` |  |
| `b` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### UPDATE_CHAT_COLOR_NAME_BY_CLASS

`UPDATE_CHAT_COLOR_NAME_BY_CLASS`: `name, colorNameByClass`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `colorNameByClass` | `bool` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### UPDATE_CHAT_WINDOWS

`UPDATE_CHAT_WINDOWS` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### UPDATE_EXHAUSTION

`UPDATE_EXHAUSTION` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UPDATE_EXPANSION_LEVEL

`UPDATE_EXPANSION_LEVEL` (no payload)

**Not in Blizzard's docs**

### UPDATE_EXTRA_ACTIONBAR

`UPDATE_EXTRA_ACTIONBAR` (no payload)

Flags: `UniqueEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### UPDATE_FACTION

`UPDATE_FACTION` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### UPDATE_FLOATING_CHAT_WINDOWS

`UPDATE_FLOATING_CHAT_WINDOWS` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### UPDATE_GM_STATUS

`UPDATE_GM_STATUS` (no payload)

**Not in Blizzard's docs**

### UPDATE_INSTANCE_INFO

`UPDATE_INSTANCE_INFO` (no payload)

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### UPDATE_INVENTORY_ALERTS

`UPDATE_INVENTORY_ALERTS` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### UPDATE_INVENTORY_DURABILITY

`UPDATE_INVENTORY_DURABILITY` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### UPDATE_LFG_LIST

`UPDATE_LFG_LIST` (no payload)

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### UPDATE_MACROS

`UPDATE_MACROS` (no payload)

Flags: `SynchronousEvent` · System: [UIMacros](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIMacrosDocumentation.lua) ([C_Macro](C_Macro.md))

### UPDATE_MASTER_LOOT_LIST

`UPDATE_MASTER_LOOT_LIST` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### UPDATE_MOUSEOVER_UNIT

`UPDATE_MOUSEOVER_UNIT` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UPDATE_MULTI_CAST_ACTIONBAR

`UPDATE_MULTI_CAST_ACTIONBAR` (no payload)

Flags: `UniqueEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### UPDATE_OVERRIDE_ACTIONBAR

`UPDATE_OVERRIDE_ACTIONBAR` (no payload)

Flags: `UniqueEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### UPDATE_PENDING_MAIL

`UPDATE_PENDING_MAIL` (no payload)

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### UPDATE_POSSESS_BAR

`UPDATE_POSSESS_BAR` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### UPDATE_SHAPESHIFT_COOLDOWN

`UPDATE_SHAPESHIFT_COOLDOWN` (no payload)

Flags: `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### UPDATE_SHAPESHIFT_FORM

`UPDATE_SHAPESHIFT_FORM` (no payload)

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### UPDATE_SHAPESHIFT_FORMS

`UPDATE_SHAPESHIFT_FORMS` (no payload)

Flags: `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### UPDATE_SHAPESHIFT_USABLE

`UPDATE_SHAPESHIFT_USABLE` (no payload)

Flags: `UniqueEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### UPDATE_SPELL_TARGET_ITEM_CONTEXT

`UPDATE_SPELL_TARGET_ITEM_CONTEXT` (no payload)

Flags: `SynchronousEvent` · System: [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua) ([C_Spell](C_Spell.md))

### UPDATE_STEALTH

`UPDATE_STEALTH` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### UPDATE_SUMMONPETS_ACTION

`UPDATE_SUMMONPETS_ACTION` (no payload)

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### UPDATE_TRADESKILL_CAST_STOPPED

`UPDATE_TRADESKILL_CAST_STOPPED`: `isScrapping`

| Payload | Type | Notes |
|---|---|---|
| `isScrapping` | `bool` |  |

Flags: `UniqueEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### UPDATE_UI_WIDGET

`UPDATE_UI_WIDGET`: `widgetInfo`

| Payload | Type | Notes |
|---|---|---|
| `widgetInfo` | [`UIWidgetInfo`](C_UIWidgetManager.md#uiwidgetinfo) |  |

Flags: `SynchronousEvent` · System: [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua) ([C_UIWidgetManager](C_UIWidgetManager.md))

### UPDATE_VEHICLE_ACTIONBAR

`UPDATE_VEHICLE_ACTIONBAR` (no payload)

Flags: `SynchronousEvent` · System: [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua) ([C_PetInfo](C_PetInfo.md))

### UPDATE_WEB_TICKET

`UPDATE_WEB_TICKET`: `hasTicket, numTickets?, ticketStatus?, caseIndex?, waitTimeMinutes?, waitMessage?, caseTitle?, caseDescription?`

| Payload | Type | Notes |
|---|---|---|
| `hasTicket` | `bool` |  |
| `numTickets` | `number` | nilable |
| `ticketStatus` | `number` | nilable |
| `caseIndex` | `number` | nilable |
| `waitTimeMinutes` | `number` | nilable |
| `waitMessage` | `cstring` | nilable |
| `caseTitle` | `cstring` | nilable |
| `caseDescription` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [GMTicketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GMTicketInfoDocumentation.lua)

### URL_TEXTURE_REQUEST_RESULT

`URL_TEXTURE_REQUEST_RESULT`: `texture, result`

| Payload | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `result` | [`UrlTextureResult`](C_Texture.md#enumurltextureresult) |  |

Flags: `SynchronousEvent` · System: [TextureUtils](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TextureUtilsDocumentation.lua) ([C_Texture](C_Texture.md))

### USE_BIND_CONFIRM

`USE_BIND_CONFIRM` (no payload)

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### USE_COMBINED_BAGS_CHANGED

`USE_COMBINED_BAGS_CHANGED`: `useCombinedBags`

| Payload | Type | Notes |
|---|---|---|
| `useCombinedBags` | `bool` |  |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### USE_GLYPH

`USE_GLYPH`: `spellID`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent` · System: [GlyphInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GlyphInfoDocumentation.lua)

### USE_NO_REFUND_CONFIRM

`USE_NO_REFUND_CONFIRM` (no payload)

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### USER_WAYPOINT_UPDATED

`USER_WAYPOINT_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua) ([C_Map](C_Map.md))

### VARIABLES_LOADED

`VARIABLES_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### VAS_CHARACTER_QUEUE_STATUS_UPDATE

`VAS_CHARACTER_QUEUE_STATUS_UPDATE`: `guid, minutes`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `string` |  |
| `minutes` | `number` |  |

**Not in Blizzard's docs**

### VAS_QUEUE_STATUS_UPDATE

`VAS_QUEUE_STATUS_UPDATE` (no payload)

**Not in Blizzard's docs**

### VAS_TRANSFER_VALIDATION_UPDATE

`VAS_TRANSFER_VALIDATION_UPDATE` (no payload)

**Not in Blizzard's docs**

### VEHICLE_ANGLE_SHOW

`VEHICLE_ANGLE_SHOW`: `shouldShow?`

| Payload | Type | Notes |
|---|---|---|
| `shouldShow` | `number` | nilable |

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### VEHICLE_ANGLE_UPDATE

`VEHICLE_ANGLE_UPDATE`: `normalizedPitch, radians`

| Payload | Type | Notes |
|---|---|---|
| `normalizedPitch` | `number` |  |
| `radians` | `number` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### VEHICLE_PASSENGERS_CHANGED

`VEHICLE_PASSENGERS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### VEHICLE_POWER_SHOW

`VEHICLE_POWER_SHOW`: `shouldShow?`

| Payload | Type | Notes |
|---|---|---|
| `shouldShow` | `number` | nilable |

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### VEHICLE_UPDATE

`VEHICLE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Vehicle](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VehicleDocumentation.lua)

### VIEW_HOUSES_LIST_RECIEVED

`VIEW_HOUSES_LIST_RECIEVED`: `houseInfos`

| Payload | Type | Notes |
|---|---|---|
| `houseInfos` | `table`&lt;[`HouseInfo`](types-2.md#houseinfo)&gt; |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### VIEWED_TRANSMOG_OUTFIT_CHANGED

`VIEWED_TRANSMOG_OUTFIT_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua) ([C_TransmogOutfitInfo](C_TransmogOutfitInfo.md))

### VIEWED_TRANSMOG_OUTFIT_SECONDARY_SLOTS_CHANGED

`VIEWED_TRANSMOG_OUTFIT_SECONDARY_SLOTS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua) ([C_TransmogOutfitInfo](C_TransmogOutfitInfo.md))

### VIEWED_TRANSMOG_OUTFIT_SITUATIONS_CHANGED

`VIEWED_TRANSMOG_OUTFIT_SITUATIONS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua) ([C_TransmogOutfitInfo](C_TransmogOutfitInfo.md))

### VIEWED_TRANSMOG_OUTFIT_SLOT_OPTION_CHANGED

`VIEWED_TRANSMOG_OUTFIT_SLOT_OPTION_CHANGED`: `slot, option`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |

Flags: `SynchronousEvent` · System: [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua) ([C_TransmogOutfitInfo](C_TransmogOutfitInfo.md))

### VIEWED_TRANSMOG_OUTFIT_SLOT_REFRESH

`VIEWED_TRANSMOG_OUTFIT_SLOT_REFRESH` (no payload)

Flags: `UniqueEvent` · System: [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua) ([C_TransmogOutfitInfo](C_TransmogOutfitInfo.md))

### VIEWED_TRANSMOG_OUTFIT_SLOT_SAVE_SUCCESS

`VIEWED_TRANSMOG_OUTFIT_SLOT_SAVE_SUCCESS`: `slot, type, option`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) |  |
| `type` | [`TransmogType`](types-2.md#enumtransmogtype) |  |
| `option` | [`TransmogOutfitSlotOption`](types-2.md#enumtransmogoutfitslotoption) |  |

Flags: `SynchronousEvent` · System: [TransmogOutfitInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitInfoDocumentation.lua) ([C_TransmogOutfitInfo](C_TransmogOutfitInfo.md))

### VIGNETTE_MINIMAP_UPDATED

`VIGNETTE_MINIMAP_UPDATED`: `vignetteGUID, onMinimap`

| Payload | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |
| `onMinimap` | `bool` |  |

Flags: `UniqueEvent` · System: [Vignette](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VignetteInfoDocumentation.lua) ([C_VignetteInfo](C_VignetteInfo.md))

### VIGNETTES_UPDATED

`VIGNETTES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [Vignette](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VignetteInfoDocumentation.lua) ([C_VignetteInfo](C_VignetteInfo.md))

### VOICE_CHAT_ACTIVE_INPUT_DEVICE_UPDATED

`VOICE_CHAT_ACTIVE_INPUT_DEVICE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_ACTIVE_OUTPUT_DEVICE_UPDATED

`VOICE_CHAT_ACTIVE_OUTPUT_DEVICE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_ACTIVE_VOICE_PROVIDER_CHANGED

`VOICE_CHAT_ACTIVE_VOICE_PROVIDER_CHANGED`: `voiceProviderID`

| Payload | Type | Notes |
|---|---|---|
| `voiceProviderID` | [`VoiceProviderID`](C_VoiceChat.md#enumvoiceproviderid) |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_AUDIO_CAPTURE_ENERGY

`VOICE_CHAT_AUDIO_CAPTURE_ENERGY`: `isSpeaking, energy`

| Payload | Type | Notes |
|---|---|---|
| `isSpeaking` | `bool` |  |
| `energy` | `number` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_AUDIO_CAPTURE_STARTED

`VOICE_CHAT_AUDIO_CAPTURE_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_AUDIO_CAPTURE_STOPPED

`VOICE_CHAT_AUDIO_CAPTURE_STOPPED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_ACTIVATED

`VOICE_CHAT_CHANNEL_ACTIVATED`: `channelID`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_DEACTIVATED

`VOICE_CHAT_CHANNEL_DEACTIVATED`: `channelID`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_DISPLAY_NAME_CHANGED

`VOICE_CHAT_CHANNEL_DISPLAY_NAME_CHANGED`: `channelID, channelDisplayName`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `channelDisplayName` | `cstring` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_JOINED

`VOICE_CHAT_CHANNEL_JOINED`: `status, channelID, channelType, clubId?, streamId?`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](C_VoiceChat.md#enumvoicechatstatuscode) |  |
| `channelID` | `VoiceChatID` |  |
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) |  |
| `clubId` | `ClubId` | nilable |
| `streamId` | `ClubStreamId` | nilable |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_ACTIVE_STATE_CHANGED

`VOICE_CHAT_CHANNEL_MEMBER_ACTIVE_STATE_CHANGED`: `memberID, channelID, isActive`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isActive` | `bool` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_ADDED

`VOICE_CHAT_CHANNEL_MEMBER_ADDED`: `memberID, channelID`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_ENERGY_CHANGED

`VOICE_CHAT_CHANNEL_MEMBER_ENERGY_CHANGED`: `memberID, channelID, speakingEnergy`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `speakingEnergy` | `number` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_GUID_UPDATED

`VOICE_CHAT_CHANNEL_MEMBER_GUID_UPDATED`: `memberID, channelID`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ALL_CHANGED

`VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ALL_CHANGED`: `memberID, channelID, isMutedForAll`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isMutedForAll` | `bool` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ME_CHANGED

`VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ME_CHANGED`: `memberID, channelID, isMutedForMe`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isMutedForMe` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_REMOVED

`VOICE_CHAT_CHANNEL_MEMBER_REMOVED`: `memberID, channelID`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_SILENCED_CHANGED

`VOICE_CHAT_CHANNEL_MEMBER_SILENCED_CHANGED`: `memberID, channelID, isSilenced`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isSilenced` | `bool` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_SPEAKING_STATE_CHANGED

`VOICE_CHAT_CHANNEL_MEMBER_SPEAKING_STATE_CHANGED`: `memberID, channelID, isSpeaking`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `isSpeaking` | `bool` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_STT_MESSAGE

`VOICE_CHAT_CHANNEL_MEMBER_STT_MESSAGE`: `memberID, channelID, message, language`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `message` | `string` |  |
| `language` | `string` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MEMBER_VOLUME_CHANGED

`VOICE_CHAT_CHANNEL_MEMBER_VOLUME_CHANGED`: `memberID, channelID, volume`

| Payload | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |
| `volume` | `number` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_MUTE_STATE_CHANGED

`VOICE_CHAT_CHANNEL_MUTE_STATE_CHANGED`: `channelID, isMuted`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `isMuted` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_PTT_CHANGED

`VOICE_CHAT_CHANNEL_PTT_CHANGED`: `channelID, pushToTalkSetting`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `pushToTalkSetting` | `cstring` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_REMOVED

`VOICE_CHAT_CHANNEL_REMOVED`: `channelID`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_TRANSCRIBING_CHANGED

`VOICE_CHAT_CHANNEL_TRANSCRIBING_CHANGED`: `channelID, isTranscribing`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `isTranscribing` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_TRANSMIT_CHANGED

`VOICE_CHAT_CHANNEL_TRANSMIT_CHANGED`: `channelID, isTransmitting`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `isTransmitting` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CHANNEL_VOLUME_CHANGED

`VOICE_CHAT_CHANNEL_VOLUME_CHANGED`: `channelID, volume`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `volume` | `number` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_COMMUNICATION_MODE_CHANGED

`VOICE_CHAT_COMMUNICATION_MODE_CHANGED`: `communicationMode`

| Payload | Type | Notes |
|---|---|---|
| `communicationMode` | [`CommunicationMode`](C_VoiceChat.md#enumcommunicationmode) |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_CONNECTION_SUCCESS

`VOICE_CHAT_CONNECTION_SUCCESS` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_DEAFENED_CHANGED

`VOICE_CHAT_DEAFENED_CHANGED`: `isDeafened`

| Payload | Type | Notes |
|---|---|---|
| `isDeafened` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_DISCORD_SETTINGS_UPDATED

`VOICE_CHAT_DISCORD_SETTINGS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_ERROR

`VOICE_CHAT_ERROR`: `platformCode, statusCode`

| Payload | Type | Notes |
|---|---|---|
| `platformCode` | `number` |  |
| `statusCode` | [`VoiceChatStatusCode`](C_VoiceChat.md#enumvoicechatstatuscode) |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_INPUT_DEVICES_UPDATED

`VOICE_CHAT_INPUT_DEVICES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_LOGIN

`VOICE_CHAT_LOGIN`: `status`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](C_VoiceChat.md#enumvoicechatstatuscode) |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_LOGOUT

`VOICE_CHAT_LOGOUT`: `status`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](C_VoiceChat.md#enumvoicechatstatuscode) |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_MUTED_CHANGED

`VOICE_CHAT_MUTED_CHANGED`: `isMuted`

| Payload | Type | Notes |
|---|---|---|
| `isMuted` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_OUTPUT_DEVICES_UPDATED

`VOICE_CHAT_OUTPUT_DEVICES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_PENDING_CHANNEL_JOIN_STATE

`VOICE_CHAT_PENDING_CHANNEL_JOIN_STATE`: `channelType, clubId?, streamId?, pendingJoin`

| Payload | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) |  |
| `clubId` | `ClubId` | nilable |
| `streamId` | `ClubStreamId` | nilable |
| `pendingJoin` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_PTT_BUTTON_PRESSED_STATE_CHANGED

`VOICE_CHAT_PTT_BUTTON_PRESSED_STATE_CHANGED`: `isPressed`

| Payload | Type | Notes |
|---|---|---|
| `isPressed` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_SILENCED_CHANGED

`VOICE_CHAT_SILENCED_CHANGED`: `isSilenced`

| Payload | Type | Notes |
|---|---|---|
| `isSilenced` | `bool` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_SPEAK_FOR_ME_ACTIVE_STATUS_UPDATED

`VOICE_CHAT_SPEAK_FOR_ME_ACTIVE_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_SPEAK_FOR_ME_FEATURE_STATUS_UPDATED

`VOICE_CHAT_SPEAK_FOR_ME_FEATURE_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_TTS_PLAYBACK_BOOKMARK

`VOICE_CHAT_TTS_PLAYBACK_BOOKMARK`: `utteranceID, bookmarkName`

| Payload | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |
| `bookmarkName` | `cstring` | `ConditionalSecret` |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_TTS_PLAYBACK_FAILED

`VOICE_CHAT_TTS_PLAYBACK_FAILED`: `utteranceID, status`

| Payload | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |
| `status` | [`VoiceTtsStatusCode`](C_VoiceChat.md#enumvoicettsstatuscode) |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_TTS_PLAYBACK_FINISHED

`VOICE_CHAT_TTS_PLAYBACK_FINISHED`: `utteranceID`

| Payload | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_TTS_PLAYBACK_STARTED

`VOICE_CHAT_TTS_PLAYBACK_STARTED`: `utteranceID`

| Payload | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_TTS_SPEAK_TEXT_UPDATE

`VOICE_CHAT_TTS_SPEAK_TEXT_UPDATE`: `status, utteranceID`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`VoiceTtsStatusCode`](C_VoiceChat.md#enumvoicettsstatuscode) |  |
| `utteranceID` | `number` |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_TTS_VOICES_UPDATE

`VOICE_CHAT_TTS_VOICES_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_VAD_SETTINGS_UPDATED

`VOICE_CHAT_VAD_SETTINGS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_VOICE_PROVIDER_CHANGED

`VOICE_CHAT_VOICE_PROVIDER_CHANGED`: `voiceProviderID`

| Payload | Type | Notes |
|---|---|---|
| `voiceProviderID` | [`VoiceProviderID`](C_VoiceChat.md#enumvoiceproviderid) |  |

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOICE_CHAT_VOICE_PROVIDERS_AVAILABLE_CHANGED

`VOICE_CHAT_VOICE_PROVIDERS_AVAILABLE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua) ([C_VoiceChat](C_VoiceChat.md))

### VOTE_KICK_REASON_NEEDED

`VOTE_KICK_REASON_NEEDED`: `name, resultGUID`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `resultGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### WALK_IN_DATA_UPDATE

`WALK_IN_DATA_UPDATE` (no payload)

Signaled when the player or a private party member join a new walk-in instance or when the instance is shut down.

Flags: `SynchronousEvent` · System: [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua) ([C_DelvesUI](C_DelvesUI.md))

### WAR_MODE_STATUS_UPDATE

`WAR_MODE_STATUS_UPDATE`: `warModeEnabled`

| Payload | Type | Notes |
|---|---|---|
| `warModeEnabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### WARBAND_SCENE_FAVORITES_UPDATED

`WARBAND_SCENE_FAVORITES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [WarbandSceneInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarbandSceneInfoDocumentation.lua) ([C_WarbandScene](C_WarbandScene.md))

### WARFRONT_COMPLETED

`WARFRONT_COMPLETED`: `mapID, winner`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `winner` | `number` |  |

Flags: `SynchronousEvent` · System: [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua) ([C_LFGInfo](C_LFGInfo.md))

### WARGAME_INVITE_SENT

`WARGAME_INVITE_SENT` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### WARGAME_REQUEST_RESPONSE

`WARGAME_REQUEST_RESPONSE`: `responderGUID, responderName?, accepted`

| Payload | Type | Notes |
|---|---|---|
| `responderGUID` | `WOWGUID` |  |
| `responderName` | `cstring` | nilable |
| `accepted` | `bool` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### WARGAME_REQUESTED

`WARGAME_REQUESTED`: `opposingPartyMemberName, battlegroundName, timeoutSeconds, tournamentRules`

| Payload | Type | Notes |
|---|---|---|
| `opposingPartyMemberName` | `cstring` |  |
| `battlegroundName` | `cstring` |  |
| `timeoutSeconds` | `time_t` |  |
| `tournamentRules` | `bool` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### WAYPOINT_UPDATE

`WAYPOINT_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### WEAPON_ENCHANT_CHANGED

`WEAPON_ENCHANT_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### WEAPON_SLOT_CHANGED

`WEAPON_SLOT_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### WEATHER_CHANGED

`WEATHER_CHANGED` (no payload)

The weather has taken a turn.

Flags: `UniqueEvent` · System: [WeatherScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeatherScriptDocumentation.lua) ([C_Weather](C_Weather.md))

### WEEKLY_REWARDS_ITEM_CHANGED

`WEEKLY_REWARDS_ITEM_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua) ([C_WeeklyRewards](C_WeeklyRewards.md))

### WEEKLY_REWARDS_UPDATE

`WEEKLY_REWARDS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [WeeklyRewards](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeeklyRewardsDocumentation.lua) ([C_WeeklyRewards](C_WeeklyRewards.md))

### WHO_LIST_UPDATE

`WHO_LIST_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### WORLD_CURSOR_TOOLTIP_UPDATE

`WORLD_CURSOR_TOOLTIP_UPDATE`: `anchorType`

Sends an update when the mouse enters or leaves something in-world (object, unit, etc) that should display a tooltip

| Payload | Type | Notes |
|---|---|---|
| `anchorType` | [`WorldCursorAnchorType`](types-2.md#enumworldcursoranchortype) |  |

Flags: `SynchronousEvent` · System: [Cursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CursorDocumentation.lua) ([C_Cursor](C_Cursor.md))

### WORLD_LOOT_OBJECT_INFO_UPDATED

`WORLD_LOOT_OBJECT_INFO_UPDATED`: `guid`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [WorldLootObject](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldLootObjectDocumentation.lua) ([C_WorldLootObject](C_WorldLootObject.md))

### WORLD_MAP_OPEN

`WORLD_MAP_OPEN`: `uiMapID?`

| Payload | Type | Notes |
|---|---|---|
| `uiMapID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua) ([C_Map](C_Map.md))

### WORLD_PVP_QUEUE

`WORLD_PVP_QUEUE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### WORLD_QUEST_COMPLETED_BY_SPELL

`WORLD_QUEST_COMPLETED_BY_SPELL`: `questID`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SynchronousEvent` · System: [QuestLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestLogDocumentation.lua) ([C_QuestLog](C_QuestLog.md))

### WORLD_STATE_TIMER_START

`WORLD_STATE_TIMER_START`: `timerID`

| Payload | Type | Notes |
|---|---|---|
| `timerID` | `number` |  |

Flags: `SynchronousEvent` · System: [WorldStateInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldStateInfoDocumentation.lua)

### WORLD_STATE_TIMER_STOP

`WORLD_STATE_TIMER_STOP`: `timerID`

| Payload | Type | Notes |
|---|---|---|
| `timerID` | `number` |  |

Flags: `SynchronousEvent` · System: [WorldStateInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldStateInfoDocumentation.lua)

### WOW_MOUSE_NOT_FOUND

`WOW_MOUSE_NOT_FOUND` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### ZONE_CHANGED

`ZONE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua) ([C_Map](C_Map.md))

### ZONE_CHANGED_INDOORS

`ZONE_CHANGED_INDOORS` (no payload)

Flags: `SynchronousEvent` · System: [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua) ([C_Map](C_Map.md))

### ZONE_CHANGED_NEW_AREA

`ZONE_CHANGED_NEW_AREA` (no payload)

Flags: `SynchronousEvent` · System: [MapUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapDocumentation.lua) ([C_Map](C_Map.md))
