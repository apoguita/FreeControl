# Events: ACCOUNT_CHARACTER_CURRENCY_DATA_RECEIVED to HOUSING_NEW_DECOR_PLACE_COMPLETE

[API index](README.md) · [All events](events.md)

### ACCOUNT_CHARACTER_CURRENCY_DATA_RECEIVED

`ACCOUNT_CHARACTER_CURRENCY_DATA_RECEIVED` (no payload)

Flags: `SynchronousEvent` · System: [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua) ([C_CurrencyInfo](C_CurrencyInfo.md))

### ACCOUNT_CVARS_LOADED

`ACCOUNT_CVARS_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [Glue](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GlueDocumentation.lua) ([C_Glue](C_Glue.md))

### ACCOUNT_MONEY

`ACCOUNT_MONEY` (no payload)

Flags: `SynchronousEvent` · System: [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua) ([C_CurrencyInfo](C_CurrencyInfo.md))

### ACCOUNT_STORE_CURRENCY_AVAILABLE_UPDATED

`ACCOUNT_STORE_CURRENCY_AVAILABLE_UPDATED`: `currencyID`

| Payload | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

Flags: `SynchronousEvent` · System: [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua) ([C_AccountStore](C_AccountStore.md))

### ACCOUNT_STORE_FRONT_UPDATED

`ACCOUNT_STORE_FRONT_UPDATED`: `storeFrontID`

| Payload | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

Flags: `SynchronousEvent` · System: [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua) ([C_AccountStore](C_AccountStore.md))

### ACCOUNT_STORE_ITEM_INFO_UPDATED

`ACCOUNT_STORE_ITEM_INFO_UPDATED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua) ([C_AccountStore](C_AccountStore.md))

### ACCOUNT_STORE_TRANSACTION_ERROR

`ACCOUNT_STORE_TRANSACTION_ERROR`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `AccountStoreTransactionResult` |  |

Flags: `SynchronousEvent` · System: [AccountStore](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountStoreDocumentation.lua) ([C_AccountStore](C_AccountStore.md))

### ACHIEVEMENT_EARNED

`ACHIEVEMENT_EARNED`: `achievementID, alreadyEarned?`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `alreadyEarned` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### ACHIEVEMENT_PLAYER_NAME

`ACHIEVEMENT_PLAYER_NAME`: `achievementID`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### ACHIEVEMENT_SEARCH_UPDATED

`ACHIEVEMENT_SEARCH_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### ACTION_RANGE_CHECK_UPDATE

`ACTION_RANGE_CHECK_UPDATE`: `slot, isInRange, checksRange`

Used in conjunction with EnableActionRangeCheck to inform the UI when an action goes in or out of range with its current target.

| Payload | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |
| `isInRange` | `bool` | Whether or not the current target is in range of the action. Should not be used if the 'checksRange' parameter is false. |
| `checksRange` | `bool` | Can be false if a range check was not made for any reason, for example there is not a current target. |

Flags: `SynchronousEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTION_USABLE_CHANGED

`ACTION_USABLE_CHANGED`: `changes`

| Payload | Type | Notes |
|---|---|---|
| `changes` | `table`&lt;[`ActionUsableState`](types.md#actionusablestate)&gt; |  |

Flags: `SynchronousEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTION_WILL_BIND_ITEM

`ACTION_WILL_BIND_ITEM` (no payload)

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### ACTIONBAR_HIDEGRID

`ACTIONBAR_HIDEGRID` (no payload)

Flags: `SynchronousEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTIONBAR_PAGE_CHANGED

`ACTIONBAR_PAGE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTIONBAR_SHOW_BOTTOMLEFT

`ACTIONBAR_SHOW_BOTTOMLEFT` (no payload)

Flags: `SynchronousEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTIONBAR_SHOWGRID

`ACTIONBAR_SHOWGRID` (no payload)

Flags: `SynchronousEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTIONBAR_SLOT_CHANGED

`ACTIONBAR_SLOT_CHANGED`: `slot`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTIONBAR_UPDATE_COOLDOWN

`ACTIONBAR_UPDATE_COOLDOWN` (no payload)

Flags: `UniqueEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTIONBAR_UPDATE_STATE

`ACTIONBAR_UPDATE_STATE` (no payload)

Flags: `UniqueEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTIONBAR_UPDATE_USABLE

`ACTIONBAR_UPDATE_USABLE` (no payload)

Flags: `UniqueEvent` · System: [ActionBar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarFrameDocumentation.lua) ([C_ActionBar](C_ActionBar.md))

### ACTIVATE_GLYPH

`ACTIVATE_GLYPH`: `spellID`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent` · System: [GlyphInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GlyphInfoDocumentation.lua)

### ACTIVE_COMBAT_CONFIG_CHANGED

`ACTIVE_COMBAT_CONFIG_CHANGED`: `configID`

| Payload | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SynchronousEvent` · System: [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua) ([C_ClassTalents](C_ClassTalents.md))

### ACTIVE_DELVE_DATA_UPDATE

`ACTIVE_DELVE_DATA_UPDATE` (no payload)

Signaled when SpellScript calls change the data for players/parties owning a delve or when the delve is shut down.

Flags: `SynchronousEvent` · System: [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua) ([C_DelvesUI](C_DelvesUI.md))

### ACTIVE_GAME_MODE_UPDATED

`ACTIVE_GAME_MODE_UPDATED`: `gameMode`

| Payload | Type | Notes |
|---|---|---|
| `gameMode` | `GameMode` |  |

Flags: `SynchronousEvent` · System: [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua) ([C_GameRules](C_GameRules.md))

### ACTIVE_PLAYER_SPECIALIZATION_CHANGED

`ACTIVE_PLAYER_SPECIALIZATION_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### ACTIVE_TALENT_GROUP_CHANGED

`ACTIVE_TALENT_GROUP_CHANGED`: `curr, prev`

| Payload | Type | Notes |
|---|---|---|
| `curr` | `number` |  |
| `prev` | `number` |  |

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### ADAPTER_LIST_CHANGED

`ADAPTER_LIST_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### ADD_NEIGHBORHOOD_CHARTER_SIGNATURE

`ADD_NEIGHBORHOOD_CHARTER_SIGNATURE`: `signature`

| Payload | Type | Notes |
|---|---|---|
| `signature` | `cstring` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### ADDON_ACTION_BLOCKED

`ADDON_ACTION_BLOCKED`: `isTainted, function`

| Payload | Type | Notes |
|---|---|---|
| `isTainted` | `cstring` |  |
| `function` | `cstring` |  |

Flags: `SynchronousEvent` · System: [RestrictedActions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsDocumentation.lua) ([C_RestrictedActions](C_RestrictedActions.md))

### ADDON_ACTION_FORBIDDEN

`ADDON_ACTION_FORBIDDEN`: `isTainted, function`

| Payload | Type | Notes |
|---|---|---|
| `isTainted` | `cstring` |  |
| `function` | `cstring` |  |

Flags: `SynchronousEvent` · System: [RestrictedActions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsDocumentation.lua) ([C_RestrictedActions](C_RestrictedActions.md))

### ADDON_LOADED

`ADDON_LOADED`: `addOnName, containsBindings`

| Payload | Type | Notes |
|---|---|---|
| `addOnName` | `cstring` |  |
| `containsBindings` | `bool` |  |

Flags: `SynchronousEvent` · System: [AddOns](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnsDocumentation.lua) ([C_AddOns](C_AddOns.md))

### ADDON_RESTRICTION_STATE_CHANGED

`ADDON_RESTRICTION_STATE_CHANGED`: `type, state`

Fired when the state of an addon restriction type is changing. This event is sequenced such that it will always be fired before a restriction becomes active, or after it is deactivated.

| Payload | Type | Notes |
|---|---|---|
| `type` | [`AddOnRestrictionType`](types.md#enumaddonrestrictiontype) |  |
| `state` | [`AddOnRestrictionState`](types.md#enumaddonrestrictionstate) |  |

Flags: `SynchronousEvent` · System: [RestrictedActions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsDocumentation.lua) ([C_RestrictedActions](C_RestrictedActions.md))

### ADDONS_UNLOADING

`ADDONS_UNLOADING`: `closingClient`

| Payload | Type | Notes |
|---|---|---|
| `closingClient` | `bool` |  |

Flags: `SynchronousEvent` · System: [AddOns](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnsDocumentation.lua) ([C_AddOns](C_AddOns.md))

### ADVENTURE_MAP_CLOSE

`ADVENTURE_MAP_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [AdventureMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureMapDocumentation.lua) ([C_AdventureMap](C_AdventureMap.md))

### ADVENTURE_MAP_OPEN

`ADVENTURE_MAP_OPEN`: `followerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [AdventureMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureMapDocumentation.lua) ([C_AdventureMap](C_AdventureMap.md))

### ADVENTURE_MAP_QUEST_UPDATE

`ADVENTURE_MAP_QUEST_UPDATE`: `questID`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SynchronousEvent` · System: [AdventureMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureMapDocumentation.lua) ([C_AdventureMap](C_AdventureMap.md))

### ADVENTURE_MAP_UPDATE_INSETS

`ADVENTURE_MAP_UPDATE_INSETS` (no payload)

Flags: `UniqueEvent` · System: [AdventureMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureMapDocumentation.lua) ([C_AdventureMap](C_AdventureMap.md))

### ADVENTURE_MAP_UPDATE_POIS

`ADVENTURE_MAP_UPDATE_POIS` (no payload)

Flags: `UniqueEvent` · System: [AdventureMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureMapDocumentation.lua) ([C_AdventureMap](C_AdventureMap.md))

### AJ_DUNGEON_ACTION

`AJ_DUNGEON_ACTION`: `lfgDungeonID`

| Payload | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_OPEN

`AJ_OPEN` (no payload)

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_OPEN_COLLECTIONS_ACTION

`AJ_OPEN_COLLECTIONS_ACTION` (no payload)

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_PVE_LFG_ACTION

`AJ_PVE_LFG_ACTION` (no payload)

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_PVP_ACTION

`AJ_PVP_ACTION`: `battleMasterListID`

| Payload | Type | Notes |
|---|---|---|
| `battleMasterListID` | `number` |  |

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_PVP_LFG_ACTION

`AJ_PVP_LFG_ACTION` (no payload)

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_PVP_RBG_ACTION

`AJ_PVP_RBG_ACTION` (no payload)

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_PVP_SKIRMISH_ACTION

`AJ_PVP_SKIRMISH_ACTION` (no payload)

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_PVP_SPECIAL_BG_ACTION

`AJ_PVP_SPECIAL_BG_ACTION` (no payload)

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_PVP_TRAINING_GROUNDS_ACTION

`AJ_PVP_TRAINING_GROUNDS_ACTION` (no payload)

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_QUEST_LOG_OPEN

`AJ_QUEST_LOG_OPEN`: `questID, uiMapID`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `uiMapID` | `number` |  |

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_RAID_ACTION

`AJ_RAID_ACTION`: `lfgDungeonID`

| Payload | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_REFRESH_DISPLAY

`AJ_REFRESH_DISPLAY`: `newAdventureNotice`

| Payload | Type | Notes |
|---|---|---|
| `newAdventureNotice` | `bool` |  |

Flags: `SynchronousEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### AJ_REWARD_DATA_RECEIVED

`AJ_REWARD_DATA_RECEIVED` (no payload)

Flags: `UniqueEvent` · System: [AdventureJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureJournalDocumentation.lua) ([C_AdventureJournal](C_AdventureJournal.md))

### ALERT_AGE_VERIFICATION_RESTRICTED

`ALERT_AGE_VERIFICATION_RESTRICTED` (no payload)

Flags: `SynchronousEvent` · System: [SocialRestrictions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialRestrictionsDocumentation.lua) ([C_SocialRestrictions](C_SocialRestrictions.md))

### ALERT_REGIONAL_CHAT_DISABLED

`ALERT_REGIONAL_CHAT_DISABLED` (no payload)

Flags: `SynchronousEvent` · System: [SocialRestrictions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialRestrictionsDocumentation.lua) ([C_SocialRestrictions](C_SocialRestrictions.md))

### ALLIED_RACE_CLOSE

`ALLIED_RACE_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [AlliedRaces](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AlliedRacesFrameDocumentation.lua) ([C_AlliedRaces](C_AlliedRaces.md))

### ALLIED_RACE_OPEN

`ALLIED_RACE_OPEN`: `raceID`

| Payload | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

Flags: `SynchronousEvent` · System: [AlliedRaces](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AlliedRacesFrameDocumentation.lua) ([C_AlliedRaces](C_AlliedRaces.md))

### ALTERNATIVE_DEFAULT_LANGUAGE_CHANGED

`ALTERNATIVE_DEFAULT_LANGUAGE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### ANIMA_DIVERSION_CLOSE

`ANIMA_DIVERSION_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [AnimaDiversionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AnimaDiversionUIDocumentation.lua) ([C_AnimaDiversion](C_AnimaDiversion.md))

### ANIMA_DIVERSION_OPEN

`ANIMA_DIVERSION_OPEN`: `info`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`AnimaDiversionFrameInfo`](C_AnimaDiversion.md#animadiversionframeinfo) |  |

Flags: `SynchronousEvent` · System: [AnimaDiversionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AnimaDiversionUIDocumentation.lua) ([C_AnimaDiversion](C_AnimaDiversion.md))

### ANIMA_DIVERSION_TALENT_UPDATED

`ANIMA_DIVERSION_TALENT_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [AnimaDiversionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AnimaDiversionUIDocumentation.lua) ([C_AnimaDiversion](C_AnimaDiversion.md))

### ARCHAEOLOGY_CLOSED

`ARCHAEOLOGY_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua) ([C_ResearchInfo](C_ResearchInfo.md))

### ARCHAEOLOGY_FIND_COMPLETE

`ARCHAEOLOGY_FIND_COMPLETE`: `numFindsCompleted, totalFinds, researchBranchID`

| Payload | Type | Notes |
|---|---|---|
| `numFindsCompleted` | `number` |  |
| `totalFinds` | `number` |  |
| `researchBranchID` | `number` |  |

Flags: `SynchronousEvent` · System: [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua) ([C_ResearchInfo](C_ResearchInfo.md))

### ARCHAEOLOGY_SURVEY_CAST

`ARCHAEOLOGY_SURVEY_CAST`: `numFindsCompleted, totalFinds, researchBranchID, successfulFind`

| Payload | Type | Notes |
|---|---|---|
| `numFindsCompleted` | `number` |  |
| `totalFinds` | `number` |  |
| `researchBranchID` | `number` |  |
| `successfulFind` | `number` |  |

Flags: `SynchronousEvent` · System: [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua) ([C_ResearchInfo](C_ResearchInfo.md))

### ARCHAEOLOGY_TOGGLE

`ARCHAEOLOGY_TOGGLE` (no payload)

Flags: `SynchronousEvent` · System: [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua) ([C_ResearchInfo](C_ResearchInfo.md))

### AREA_POIS_UPDATED

`AREA_POIS_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [AreaPoiInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AreaPoiInfoDocumentation.lua) ([C_AreaPoiInfo](C_AreaPoiInfo.md))

### AREA_SPIRIT_HEALER_IN_RANGE

`AREA_SPIRIT_HEALER_IN_RANGE` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### AREA_SPIRIT_HEALER_OUT_OF_RANGE

`AREA_SPIRIT_HEALER_OUT_OF_RANGE` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### ARENA_COOLDOWNS_UPDATE

`ARENA_COOLDOWNS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### ARENA_CROWD_CONTROL_SPELL_UPDATE

`ARENA_CROWD_CONTROL_SPELL_UPDATE`: `unitTarget, spellID`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `spellID` | `number` |  |

Flags: `SecretWhenLossOfControlInfoRestricted` `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### ARENA_OPPONENT_UPDATE

`ARENA_OPPONENT_UPDATE`: `unitToken, updateReason`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | `cstring` |  |
| `updateReason` | `cstring` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### ARENA_PREP_OPPONENT_SPECIALIZATIONS

`ARENA_PREP_OPPONENT_SPECIALIZATIONS` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### ARENA_SEASON_WORLD_STATE

`ARENA_SEASON_WORLD_STATE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### ARTIFACT_CLOSE

`ARTIFACT_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_DIGSITE_COMPLETE

`ARTIFACT_DIGSITE_COMPLETE`: `researchBranchID`

| Payload | Type | Notes |
|---|---|---|
| `researchBranchID` | `number` |  |

Flags: `SynchronousEvent` · System: [ResearchInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ResearchInfoDocumentation.lua) ([C_ResearchInfo](C_ResearchInfo.md))

### ARTIFACT_ENDGAME_REFUND

`ARTIFACT_ENDGAME_REFUND`: `numRefundedPowers, refundedTier, bagOrSlotIndex, slotIndex?`

| Payload | Type | Notes |
|---|---|---|
| `numRefundedPowers` | `number` |  |
| `refundedTier` | `ArtifactTiers` |  |
| `bagOrSlotIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex` | nilable |

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_RELIC_FORGE_CLOSE

`ARTIFACT_RELIC_FORGE_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED

`ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_RELIC_FORGE_UPDATE

`ARTIFACT_RELIC_FORGE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_RELIC_INFO_RECEIVED

`ARTIFACT_RELIC_INFO_RECEIVED` (no payload)

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_RESPEC_PROMPT

`ARTIFACT_RESPEC_PROMPT` (no payload)

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_TIER_CHANGED

`ARTIFACT_TIER_CHANGED`: `newTier, bagOrSlotIndex, slotIndex?`

| Payload | Type | Notes |
|---|---|---|
| `newTier` | `luaIndex` |  |
| `bagOrSlotIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex` | nilable |

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_UPDATE

`ARTIFACT_UPDATE`: `newItem`

| Payload | Type | Notes |
|---|---|---|
| `newItem` | `bool` |  |

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ARTIFACT_XP_UPDATE

`ARTIFACT_XP_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua) ([C_ArtifactUI](C_ArtifactUI.md))

### ASSISTED_COMBAT_ACTION_SPELL_CAST

`ASSISTED_COMBAT_ACTION_SPELL_CAST` (no payload)

Flags: `SynchronousEvent` · System: [AssistedCombat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AssistedCombatDocumentation.lua) ([C_AssistedCombat](C_AssistedCombat.md))

### AUCTION_CANCELED

`AUCTION_CANCELED`: `auctionID`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_AUCTION_CREATED

`AUCTION_HOUSE_AUCTION_CREATED`: `auctionID`

This signal is not used in the base UI but is included for AddOn ease-of-use.

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_AUCTIONS_EXPIRED

`AUCTION_HOUSE_AUCTIONS_EXPIRED`: `auctionID`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_BROWSE_FAILURE

`AUCTION_HOUSE_BROWSE_FAILURE` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_BROWSE_RESULTS_ADDED

`AUCTION_HOUSE_BROWSE_RESULTS_ADDED`: `addedBrowseResults`

| Payload | Type | Notes |
|---|---|---|
| `addedBrowseResults` | `table`&lt;[`BrowseResultInfo`](C_AuctionHouse.md#browseresultinfo)&gt; |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_BROWSE_RESULTS_UPDATED

`AUCTION_HOUSE_BROWSE_RESULTS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_CLOSED

`AUCTION_HOUSE_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_DISABLED

`AUCTION_HOUSE_DISABLED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_FAVORITES_UPDATED

`AUCTION_HOUSE_FAVORITES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_ITEM_DELIVERY_DELAY_UPDATE

`AUCTION_HOUSE_ITEM_DELIVERY_DELAY_UPDATE`: `purchasedItemDeliveryDelay, cancelledItemDeliveryDelay`

| Payload | Type | Notes |
|---|---|---|
| `purchasedItemDeliveryDelay` | `number` |  |
| `cancelledItemDeliveryDelay` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_NEW_BID_RECEIVED

`AUCTION_HOUSE_NEW_BID_RECEIVED`: `auctionID`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_NEW_RESULTS_RECEIVED

`AUCTION_HOUSE_NEW_RESULTS_RECEIVED`: `itemKey?`

This signal is not used in the base UI but is included for AddOn ease-of-use. Payload is nil for browse queries.

| Payload | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](C_AuctionHouse.md#itemkey) | nilable |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_POST_ERROR

`AUCTION_HOUSE_POST_ERROR` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_POST_WARNING

`AUCTION_HOUSE_POST_WARNING` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_PURCHASE_COMPLETED

`AUCTION_HOUSE_PURCHASE_COMPLETED`: `auctionID`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_SCRIPT_DEPRECATED

`AUCTION_HOUSE_SCRIPT_DEPRECATED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_SHOW

`AUCTION_HOUSE_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_SHOW_COMMODITY_WON_NOTIFICATION

`AUCTION_HOUSE_SHOW_COMMODITY_WON_NOTIFICATION`: `commodityName, commodityQuantity`

| Payload | Type | Notes |
|---|---|---|
| `commodityName` | `string` |  |
| `commodityQuantity` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_SHOW_ERROR

`AUCTION_HOUSE_SHOW_ERROR`: `error`

| Payload | Type | Notes |
|---|---|---|
| `error` | [`AuctionHouseError`](types.md#enumauctionhouseerror) |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_SHOW_FORMATTED_NOTIFICATION

`AUCTION_HOUSE_SHOW_FORMATTED_NOTIFICATION`: `notification, text, auctionID?`

| Payload | Type | Notes |
|---|---|---|
| `notification` | [`AuctionHouseNotification`](types.md#enumauctionhousenotification) |  |
| `text` | `string` |  |
| `auctionID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_SHOW_NOTIFICATION

`AUCTION_HOUSE_SHOW_NOTIFICATION`: `notification`

| Payload | Type | Notes |
|---|---|---|
| `notification` | [`AuctionHouseNotification`](types.md#enumauctionhousenotification) |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_THROTTLED_MESSAGE_DROPPED

`AUCTION_HOUSE_THROTTLED_MESSAGE_DROPPED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_THROTTLED_MESSAGE_QUEUED

`AUCTION_HOUSE_THROTTLED_MESSAGE_QUEUED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED

`AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_THROTTLED_MESSAGE_SENT

`AUCTION_HOUSE_THROTTLED_MESSAGE_SENT` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_HOUSE_THROTTLED_SYSTEM_READY

`AUCTION_HOUSE_THROTTLED_SYSTEM_READY` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_MULTISELL_FAILURE

`AUCTION_MULTISELL_FAILURE` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_MULTISELL_START

`AUCTION_MULTISELL_START`: `numRepetitions`

| Payload | Type | Notes |
|---|---|---|
| `numRepetitions` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AUCTION_MULTISELL_UPDATE

`AUCTION_MULTISELL_UPDATE`: `createdCount, totalToCreate`

| Payload | Type | Notes |
|---|---|---|
| `createdCount` | `number` |  |
| `totalToCreate` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### AURA_DATA_PROVIDER_SWITCH

`AURA_DATA_PROVIDER_SWITCH`: `useRealDataProvider`

| Payload | Type | Notes |
|---|---|---|
| `useRealDataProvider` | `bool` |  |

Flags: `SynchronousEvent` · System: [UnitAuras](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitAuraDocumentation.lua) ([C_UnitAuras](C_UnitAuras.md))

### AUTH_CHALLENGE_FINISHED

`AUTH_CHALLENGE_FINISHED` (no payload)

**Not in Blizzard's docs**

### AUTOFOLLOW_BEGIN

`AUTOFOLLOW_BEGIN`: `name`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### AUTOFOLLOW_END

`AUTOFOLLOW_END` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### AVAILABLE_GAME_MODES_UPDATED

`AVAILABLE_GAME_MODES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua) ([C_GameRules](C_GameRules.md))

### AVATAR_LIST_UPDATED

`AVATAR_LIST_UPDATED`: `clubType`

| Payload | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](C_Club.md#enumclubtype) |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### AVOIDANCE_UPDATE

`AVOIDANCE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### AZERITE_EMPOWERED_ITEM_EQUIPPED_STATUS_CHANGED

`AZERITE_EMPOWERED_ITEM_EQUIPPED_STATUS_CHANGED`: `isHeartEquipped`

| Payload | Type | Notes |
|---|---|---|
| `isHeartEquipped` | `bool` |  |

Flags: `SynchronousEvent` · System: [AzeriteEmpoweredItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEmpoweredItemDocumentation.lua) ([C_AzeriteEmpoweredItem](C_AzeriteEmpoweredItem.md))

### AZERITE_EMPOWERED_ITEM_LOOTED

`AZERITE_EMPOWERED_ITEM_LOOTED`: `itemLink`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### AZERITE_EMPOWERED_ITEM_SELECTION_UPDATED

`AZERITE_EMPOWERED_ITEM_SELECTION_UPDATED`: `azeriteEmpoweredItemLocation`

| Payload | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation` (`ItemLocationMixin`) |  |

Flags: `SynchronousEvent` · System: [AzeriteEmpoweredItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEmpoweredItemDocumentation.lua) ([C_AzeriteEmpoweredItem](C_AzeriteEmpoweredItem.md))

### AZERITE_ESSENCE_ACTIVATED

`AZERITE_ESSENCE_ACTIVATED`: `slot, essenceID`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`AzeriteEssenceSlot`](types.md#enumazeriteessenceslot) |  |
| `essenceID` | `number` |  |

Flags: `SynchronousEvent` · System: [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua) ([C_AzeriteEssence](C_AzeriteEssence.md))

### AZERITE_ESSENCE_ACTIVATION_FAILED

`AZERITE_ESSENCE_ACTIVATION_FAILED`: `slot, essenceID`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`AzeriteEssenceSlot`](types.md#enumazeriteessenceslot) |  |
| `essenceID` | `number` |  |

Flags: `SynchronousEvent` · System: [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua) ([C_AzeriteEssence](C_AzeriteEssence.md))

### AZERITE_ESSENCE_CHANGED

`AZERITE_ESSENCE_CHANGED`: `essenceID, newRank`

| Payload | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `newRank` | `number` |  |

Flags: `SynchronousEvent` · System: [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua) ([C_AzeriteEssence](C_AzeriteEssence.md))

### AZERITE_ESSENCE_FORGE_CLOSE

`AZERITE_ESSENCE_FORGE_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua) ([C_AzeriteEssence](C_AzeriteEssence.md))

### AZERITE_ESSENCE_FORGE_OPEN

`AZERITE_ESSENCE_FORGE_OPEN` (no payload)

Flags: `SynchronousEvent` · System: [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua) ([C_AzeriteEssence](C_AzeriteEssence.md))

### AZERITE_ESSENCE_MILESTONE_UNLOCKED

`AZERITE_ESSENCE_MILESTONE_UNLOCKED`: `milestoneID`

| Payload | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

Flags: `SynchronousEvent` · System: [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua) ([C_AzeriteEssence](C_AzeriteEssence.md))

### AZERITE_ESSENCE_UPDATE

`AZERITE_ESSENCE_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua) ([C_AzeriteEssence](C_AzeriteEssence.md))

### AZERITE_ITEM_ENABLED_STATE_CHANGED

`AZERITE_ITEM_ENABLED_STATE_CHANGED`: `enabled`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [AzeriteItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteItemDocumentation.lua) ([C_AzeriteItem](C_AzeriteItem.md))

### AZERITE_ITEM_EXPERIENCE_CHANGED

`AZERITE_ITEM_EXPERIENCE_CHANGED`: `azeriteItemLocation, oldExperienceAmount, newExperienceAmount`

| Payload | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation` (`ItemLocationMixin`) |  |
| `oldExperienceAmount` | `number` |  |
| `newExperienceAmount` | `number` |  |

Flags: `SynchronousEvent` · System: [AzeriteItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteItemDocumentation.lua) ([C_AzeriteItem](C_AzeriteItem.md))

### AZERITE_ITEM_POWER_LEVEL_CHANGED

`AZERITE_ITEM_POWER_LEVEL_CHANGED`: `azeriteItemLocation, oldPowerLevel, newPowerLevel, unlockedEmpoweredItemsInfo, azeriteItemID`

| Payload | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation` (`ItemLocationMixin`) |  |
| `oldPowerLevel` | `number` |  |
| `newPowerLevel` | `number` |  |
| `unlockedEmpoweredItemsInfo` | `table`&lt;[`UnlockedAzeriteEmpoweredItems`](C_AzeriteItem.md#unlockedazeriteempowereditems)&gt; |  |
| `azeriteItemID` | `number` |  |

Flags: `SynchronousEvent` · System: [AzeriteItem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteItemDocumentation.lua) ([C_AzeriteItem](C_AzeriteItem.md))

### B_NET_NEIGHBORHOOD_LIST_UPDATED

`B_NET_NEIGHBORHOOD_LIST_UPDATED`: `result, neighborhoodInfos?`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |
| `neighborhoodInfos` | `table`&lt;[`NeighborhoodInfo`](types-2.md#neighborhoodinfo)&gt; | nilable |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### BAG_CLOSED

`BAG_CLOSED`: `bagID`

| Payload | Type | Notes |
|---|---|---|
| `bagID` | [`BagIndex`](types.md#enumbagindex) |  |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BAG_CONTAINER_UPDATE

`BAG_CONTAINER_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BAG_NEW_ITEMS_UPDATED

`BAG_NEW_ITEMS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BAG_OPEN

`BAG_OPEN`: `bagID`

| Payload | Type | Notes |
|---|---|---|
| `bagID` | `number` |  |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BAG_OVERFLOW_WITH_FULL_INVENTORY

`BAG_OVERFLOW_WITH_FULL_INVENTORY` (no payload)

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BAG_SLOT_FLAGS_UPDATED

`BAG_SLOT_FLAGS_UPDATED`: `slot`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BAG_UPDATE

`BAG_UPDATE`: `bagID`

| Payload | Type | Notes |
|---|---|---|
| `bagID` | [`BagIndex`](types.md#enumbagindex) |  |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BAG_UPDATE_COOLDOWN

`BAG_UPDATE_COOLDOWN` (no payload)

Flags: `UniqueEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BAG_UPDATE_DELAYED

`BAG_UPDATE_DELAYED` (no payload)

Flags: `UniqueEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### BANK_BAG_SLOT_FLAGS_UPDATED

`BANK_BAG_SLOT_FLAGS_UPDATED`: `slot`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent` · System: [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua) ([C_Bank](C_Bank.md))

### BANK_TAB_SETTINGS_UPDATED

`BANK_TAB_SETTINGS_UPDATED`: `bankType`

| Payload | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

Flags: `SynchronousEvent` · System: [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua) ([C_Bank](C_Bank.md))

### BANK_TABS_CHANGED

`BANK_TABS_CHANGED`: `bankType`

| Payload | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](types.md#enumbanktype) |  |

Flags: `SynchronousEvent` · System: [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua) ([C_Bank](C_Bank.md))

### BANKFRAME_CLOSED

`BANKFRAME_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua) ([C_Bank](C_Bank.md))

### BANKFRAME_OPENED

`BANKFRAME_OPENED` (no payload)

Flags: `SynchronousEvent` · System: [Bank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BankDocumentation.lua) ([C_Bank](C_Bank.md))

### BARBER_SHOP_APPEARANCE_APPLIED

`BARBER_SHOP_APPEARANCE_APPLIED` (no payload)

Flags: `UniqueEvent` · System: [BarberShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BarberShopDocumentation.lua) ([C_BarberShop](C_BarberShop.md))

### BARBER_SHOP_CAMERA_VALUES_UPDATED

`BARBER_SHOP_CAMERA_VALUES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [BarberShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BarberShopDocumentation.lua) ([C_BarberShop](C_BarberShop.md))

### BARBER_SHOP_CLOSE

`BARBER_SHOP_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [BarberShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BarberShopDocumentation.lua) ([C_BarberShop](C_BarberShop.md))

### BARBER_SHOP_COST_UPDATE

`BARBER_SHOP_COST_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [BarberShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BarberShopDocumentation.lua) ([C_BarberShop](C_BarberShop.md))

### BARBER_SHOP_FORCE_CUSTOMIZATIONS_UPDATE

`BARBER_SHOP_FORCE_CUSTOMIZATIONS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [BarberShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BarberShopDocumentation.lua) ([C_BarberShop](C_BarberShop.md))

### BARBER_SHOP_OPEN

`BARBER_SHOP_OPEN` (no payload)

Flags: `SynchronousEvent` · System: [BarberShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BarberShopDocumentation.lua) ([C_BarberShop](C_BarberShop.md))

### BARBER_SHOP_RESULT

`BARBER_SHOP_RESULT`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [BarberShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BarberShopDocumentation.lua) ([C_BarberShop](C_BarberShop.md))

### BATTLE_NET_FRIEND_TAG_ENABLED_STATUS_UPDATED

`BATTLE_NET_FRIEND_TAG_ENABLED_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BATTLE_NET_TITLE_FRIEND_CUSTOM_NAME_ENABLED_STATUS_UPDATED

`BATTLE_NET_TITLE_FRIEND_CUSTOM_NAME_ENABLED_STATUS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BATTLE_PET_CURSOR_CLEAR

`BATTLE_PET_CURSOR_CLEAR` (no payload)

Flags: `SynchronousEvent` · System: [Cursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CursorDocumentation.lua) ([C_Cursor](C_Cursor.md))

### BATTLEFIELD_AUTO_QUEUE

`BATTLEFIELD_AUTO_QUEUE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### BATTLEFIELD_AUTO_QUEUE_EJECT

`BATTLEFIELD_AUTO_QUEUE_EJECT` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### BATTLEFIELD_QUEUE_TIMEOUT

`BATTLEFIELD_QUEUE_TIMEOUT` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### BATTLEFIELDS_CLOSED

`BATTLEFIELDS_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### BATTLEFIELDS_SHOW

`BATTLEFIELDS_SHOW`: `isArena?, battleMasterListID?`

| Payload | Type | Notes |
|---|---|---|
| `isArena` | `bool` | nilable |
| `battleMasterListID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### BATTLEGROUND_OBJECTIVES_UPDATE

`BATTLEGROUND_OBJECTIVES_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### BATTLEGROUND_POINTS_UPDATE

`BATTLEGROUND_POINTS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### BATTLEPET_FORCE_NAME_DECLENSION

`BATTLEPET_FORCE_NAME_DECLENSION`: `name, battlePetGUID`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### BC_26_COLD_SWAP_FEATURE_ENABLED_CHANGED

`BC_26_COLD_SWAP_FEATURE_ENABLED_CHANGED`: `newEnabled, oldEnabled`

| Payload | Type | Notes |
|---|---|---|
| `newEnabled` | `bool` |  |
| `oldEnabled` | `bool` |  |

Flags: `UniqueEvent` · System: [BlizzCon2026Scripts](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlizzCon2026Documentation.lua) ([C_BlizzCon2026](C_BlizzCon2026.md))

### BC_26_EXPERIENCE_CHANGED

`BC_26_EXPERIENCE_CHANGED`: `newExperience, oldExperience`

| Payload | Type | Notes |
|---|---|---|
| `newExperience` | [`Bc26Experience`](C_BlizzCon2026.md#enumbc26experience) |  |
| `oldExperience` | [`Bc26Experience`](C_BlizzCon2026.md#enumbc26experience) |  |

Flags: `UniqueEvent` · System: [BlizzCon2026Scripts](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlizzCon2026Documentation.lua) ([C_BlizzCon2026](C_BlizzCon2026.md))

### BEHAVIORAL_NOTIFICATION

`BEHAVIORAL_NOTIFICATION`: `notificationType, dbId`

| Payload | Type | Notes |
|---|---|---|
| `notificationType` | `string` |  |
| `dbId` | `NotificationDbId` |  |

Flags: `SynchronousEvent` · System: [BehavioralMessaging](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BehavioralMessagingDocumentation.lua) ([C_BehavioralMessaging](C_BehavioralMessaging.md))

### BID_ADDED

`BID_ADDED`: `bidID`

| Payload | Type | Notes |
|---|---|---|
| `bidID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### BIDS_UPDATED

`BIDS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### BILLING_NAG_DIALOG

`BILLING_NAG_DIALOG` (no payload)

**Not in Blizzard's docs**

### BIND_ENCHANT

`BIND_ENCHANT` (no payload)

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### BINDINGS_LOADED

`BINDINGS_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [KeyBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/KeyBindingsDocumentation.lua) ([C_KeyBindings](C_KeyBindings.md))

### BLACK_MARKET_BID_RESULT

`BLACK_MARKET_BID_RESULT`: `marketID, resultCode`

| Payload | Type | Notes |
|---|---|---|
| `marketID` | `number` |  |
| `resultCode` | `number` |  |

Flags: `SynchronousEvent` · System: [BlackMarketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlackMarketInfoDocumentation.lua)

### BLACK_MARKET_CLOSE

`BLACK_MARKET_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [BlackMarketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlackMarketInfoDocumentation.lua)

### BLACK_MARKET_ITEM_UPDATE

`BLACK_MARKET_ITEM_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [BlackMarketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlackMarketInfoDocumentation.lua)

### BLACK_MARKET_OPEN

`BLACK_MARKET_OPEN` (no payload)

Flags: `SynchronousEvent` · System: [BlackMarketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlackMarketInfoDocumentation.lua)

### BLACK_MARKET_OUTBID

`BLACK_MARKET_OUTBID`: `marketID, itemID`

| Payload | Type | Notes |
|---|---|---|
| `marketID` | `number` |  |
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [BlackMarketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlackMarketInfoDocumentation.lua)

### BLACK_MARKET_UNAVAILABLE

`BLACK_MARKET_UNAVAILABLE` (no payload)

Flags: `SynchronousEvent` · System: [BlackMarketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlackMarketInfoDocumentation.lua)

### BLACK_MARKET_WON

`BLACK_MARKET_WON`: `marketID, itemID`

| Payload | Type | Notes |
|---|---|---|
| `marketID` | `number` |  |
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [BlackMarketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BlackMarketInfoDocumentation.lua)

### BN_BLOCK_FAILED_TOO_MANY

`BN_BLOCK_FAILED_TOO_MANY`: `blockType`

| Payload | Type | Notes |
|---|---|---|
| `blockType` | `cstring` |  |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_BLOCK_LIST_UPDATED

`BN_BLOCK_LIST_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_CHAT_MSG_ADDON

`BN_CHAT_MSG_ADDON`: `prefix, text, channel, senderID`

| Payload | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `text` | `cstring` |  |
| `channel` | `cstring` |  |
| `senderID` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### BN_CHAT_WHISPER_UNDELIVERABLE

`BN_CHAT_WHISPER_UNDELIVERABLE`: `senderID`

| Payload | Type | Notes |
|---|---|---|
| `senderID` | `number` |  |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_CONNECTED

`BN_CONNECTED`: `suppressNotification`

| Payload | Type | Notes |
|---|---|---|
| `suppressNotification` | `bool` | default `false` |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_CUSTOM_MESSAGE_CHANGED

`BN_CUSTOM_MESSAGE_CHANGED`: `id?`

| Payload | Type | Notes |
|---|---|---|
| `id` | `number` | nilable |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_CUSTOM_MESSAGE_LOADED

`BN_CUSTOM_MESSAGE_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_DISCONNECTED

`BN_DISCONNECTED`: `result, suppressNotification`

| Payload | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
| `suppressNotification` | `bool` | default `false` |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_FRIEND_ACCOUNT_OFFLINE

`BN_FRIEND_ACCOUNT_OFFLINE`: `friendId, isCompanionApp`

| Payload | Type | Notes |
|---|---|---|
| `friendId` | `number` |  |
| `isCompanionApp` | `bool` | default `false` |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_FRIEND_ACCOUNT_ONLINE

`BN_FRIEND_ACCOUNT_ONLINE`: `friendId, isCompanionApp`

| Payload | Type | Notes |
|---|---|---|
| `friendId` | `number` |  |
| `isCompanionApp` | `bool` | default `false` |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_FRIEND_INFO_CHANGED

`BN_FRIEND_INFO_CHANGED`: `friendIndex?`

| Payload | Type | Notes |
|---|---|---|
| `friendIndex` | `luaIndex` | nilable |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_FRIEND_INVITE_ADDED

`BN_FRIEND_INVITE_ADDED`: `accountID`

| Payload | Type | Notes |
|---|---|---|
| `accountID` | `number` |  |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_FRIEND_INVITE_LIST_INITIALIZED

`BN_FRIEND_INVITE_LIST_INITIALIZED`: `listSize`

| Payload | Type | Notes |
|---|---|---|
| `listSize` | `number` |  |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_FRIEND_INVITE_REMOVED

`BN_FRIEND_INVITE_REMOVED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_FRIEND_LIST_SIZE_CHANGED

`BN_FRIEND_LIST_SIZE_CHANGED`: `accountID?`

| Payload | Type | Notes |
|---|---|---|
| `accountID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_INFO_CHANGED

`BN_INFO_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BN_REQUEST_FOF_SUCCEEDED

`BN_REQUEST_FOF_SUCCEEDED` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### BNET_REQUEST_INVITE_CONFIRMATION

`BNET_REQUEST_INVITE_CONFIRMATION`: `gameAccountID, questSessionActive, tank, healer, dps`

| Payload | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |
| `questSessionActive` | `bool` |  |
| `tank` | `bool` |  |
| `healer` | `bool` |  |
| `dps` | `bool` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### BONUS_ROLL_ACTIVATE

`BONUS_ROLL_ACTIVATE` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### BONUS_ROLL_DEACTIVATE

`BONUS_ROLL_DEACTIVATE` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### BONUS_ROLL_FAILED

`BONUS_ROLL_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### BONUS_ROLL_RESULT

`BONUS_ROLL_RESULT`: `typeIdentifier, itemLink, quantity, specID, sex, personalLootToast, currencyID?, isSecondaryResult, corrupted`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `personalLootToast` | `bool` |  |
| `currencyID` | `number` | nilable |
| `isSecondaryResult` | `bool` |  |
| `corrupted` | `bool` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### BONUS_ROLL_STARTED

`BONUS_ROLL_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### BOSS_KILL

`BOSS_KILL`: `encounterID, encounterName`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `encounterName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### BULK_PURCHASE_RESULT_RECEIVED

`BULK_PURCHASE_RESULT_RECEIVED`: `result, productResults, bestTopUpProductID?, totalCost?`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`BulkPurchaseResult`](types.md#enumbulkpurchaseresult) |  |
| `productResults` | `table`&lt;[`BulkPurchaseIndividualProductResult`](C_CatalogShop.md#bulkpurchaseindividualproductresult)&gt; |  |
| `bestTopUpProductID` | `number` | nilable |
| `totalCost` | `number` | nilable |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### BULK_REFUND_RESULT_RECEIVED

`BULK_REFUND_RESULT_RECEIVED`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`BulkRefundResult`](types.md#enumbulkrefundresult) |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CALENDAR_ACTION_PENDING

`CALENDAR_ACTION_PENDING`: `pending`

| Payload | Type | Notes |
|---|---|---|
| `pending` | `bool` |  |

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_CLOSE_EVENT

`CALENDAR_CLOSE_EVENT` (no payload)

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_EVENT_ALARM

`CALENDAR_EVENT_ALARM`: `title, hour, minute`

| Payload | Type | Notes |
|---|---|---|
| `title` | `cstring` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_NEW_EVENT

`CALENDAR_NEW_EVENT`: `isCopy`

| Payload | Type | Notes |
|---|---|---|
| `isCopy` | `bool` |  |

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_OPEN_EVENT

`CALENDAR_OPEN_EVENT`: `calendarType`

| Payload | Type | Notes |
|---|---|---|
| `calendarType` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_UPDATE_ERROR

`CALENDAR_UPDATE_ERROR`: `errorReason`

| Payload | Type | Notes |
|---|---|---|
| `errorReason` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_UPDATE_ERROR_WITH_COUNT

`CALENDAR_UPDATE_ERROR_WITH_COUNT`: `errorReason, count`

| Payload | Type | Notes |
|---|---|---|
| `errorReason` | `cstring` |  |
| `count` | `number` |  |

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_UPDATE_ERROR_WITH_PLAYER_NAME

`CALENDAR_UPDATE_ERROR_WITH_PLAYER_NAME`: `errorReason, playerName`

| Payload | Type | Notes |
|---|---|---|
| `errorReason` | `cstring` |  |
| `playerName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_UPDATE_EVENT

`CALENDAR_UPDATE_EVENT` (no payload)

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_UPDATE_EVENT_LIST

`CALENDAR_UPDATE_EVENT_LIST` (no payload)

Flags: `SynchronousEvent` `UniqueEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_UPDATE_GUILD_EVENTS

`CALENDAR_UPDATE_GUILD_EVENTS` (no payload)

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_UPDATE_INVITE_LIST

`CALENDAR_UPDATE_INVITE_LIST`: `hasCompleteList?`

| Payload | Type | Notes |
|---|---|---|
| `hasCompleteList` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CALENDAR_UPDATE_PENDING_INVITES

`CALENDAR_UPDATE_PENDING_INVITES` (no payload)

Flags: `SynchronousEvent` · System: [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua) ([C_Calendar](C_Calendar.md))

### CAN_LOCAL_WHISPER_TARGET_RESPONSE

`CAN_LOCAL_WHISPER_TARGET_RESPONSE`: `whisperTarget, status`

| Payload | Type | Notes |
|---|---|---|
| `whisperTarget` | `WOWGUID` |  |
| `status` | [`ChatWhisperTargetStatus`](types.md#enumchatwhispertargetstatus) |  |

Flags: `UniqueEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CAN_PLAYER_SPEAK_LANGUAGE_CHANGED

`CAN_PLAYER_SPEAK_LANGUAGE_CHANGED`: `languageId, canSpeakLanguage`

| Payload | Type | Notes |
|---|---|---|
| `languageId` | `number` |  |
| `canSpeakLanguage` | `bool` |  |

Flags: `UniqueEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CANCEL_ALL_LOOT_ROLLS

`CANCEL_ALL_LOOT_ROLLS` (no payload)

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### CANCEL_GLYPH_CAST

`CANCEL_GLYPH_CAST` (no payload)

Flags: `SynchronousEvent` · System: [GlyphInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GlyphInfoDocumentation.lua)

### CANCEL_LOOT_ROLL

`CANCEL_LOOT_ROLL`: `rollID`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### CANCEL_NEIGHBORHOOD_INVITE_RESPONSE

`CANCEL_NEIGHBORHOOD_INVITE_RESPONSE`: `result, playerName?`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`NeighborhoodInviteResult`](types.md#enumneighborhoodinviteresult) |  |
| `playerName` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### CANCEL_PLAYER_COUNTDOWN

`CANCEL_PLAYER_COUNTDOWN`: `initiatedBy, informChat, initiatedByName?`

| Payload | Type | Notes |
|---|---|---|
| `initiatedBy` | `WOWGUID` |  |
| `informChat` | `bool` |  |
| `initiatedByName` | `string` | nilable |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [WorldStateInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldStateInfoDocumentation.lua)

### CANCEL_SUMMON

`CANCEL_SUMMON` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### CAPTUREFRAMES_FAILED

`CAPTUREFRAMES_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### CAPTUREFRAMES_SUCCEEDED

`CAPTUREFRAMES_SUCCEEDED` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### CATALOG_SHOP_ADD_PENDING_PRODUCT

`CATALOG_SHOP_ADD_PENDING_PRODUCT`: `productID`

| Payload | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_DATA_REFRESH

`CATALOG_SHOP_DATA_REFRESH`: `shoppingSessionUUIDStr?`

| Payload | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string` | nilable |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_DISABLED

`CATALOG_SHOP_DISABLED` (no payload)

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_FETCH_FAILURE

`CATALOG_SHOP_FETCH_FAILURE`: `shoppingSessionUUIDStr?`

| Payload | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string` | nilable |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_FETCH_SUCCESS

`CATALOG_SHOP_FETCH_SUCCESS`: `shoppingSessionUUIDStr?`

| Payload | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string` | nilable |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_OPEN_SIMPLE_CHECKOUT

`CATALOG_SHOP_OPEN_SIMPLE_CHECKOUT`: `checkoutID`

| Payload | Type | Notes |
|---|---|---|
| `checkoutID` | `number` |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_PURCHASE_SUCCESS

`CATALOG_SHOP_PURCHASE_SUCCESS`: `productID`

| Payload | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_REBUILD_SCROLL_BOX

`CATALOG_SHOP_REBUILD_SCROLL_BOX` (no payload)

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_REFUNDABLE_DECORS_UPDATED

`CATALOG_SHOP_REFUNDABLE_DECORS_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_REMOVE_PENDING_PRODUCT

`CATALOG_SHOP_REMOVE_PENDING_PRODUCT`: `productID`

| Payload | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_RESULT_ERROR

`CATALOG_SHOP_RESULT_ERROR` (no payload)

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_SPECIFIC_PRODUCT_REFRESH

`CATALOG_SHOP_SPECIFIC_PRODUCT_REFRESH`: `productID`

| Payload | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE

`CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE`: `currencyCode, balance`

| Payload | Type | Notes |
|---|---|---|
| `currencyCode` | `string` |  |
| `balance` | `string` |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE_FAILURE

`CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE_FAILURE`: `currencyCode`

| Payload | Type | Notes |
|---|---|---|
| `currencyCode` | `string` |  |

Flags: `SynchronousEvent` · System: [CatalogShop](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopDocumentation.lua) ([C_CatalogShop](C_CatalogShop.md))

### CAUTIONARY_CHANNEL_MESSAGE

`CAUTIONARY_CHANNEL_MESSAGE`: `confirmNumber`

| Payload | Type | Notes |
|---|---|---|
| `confirmNumber` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CAUTIONARY_CHAT_MESSAGE

`CAUTIONARY_CHAT_MESSAGE`: `chatLineID, confirmNumber`

| Payload | Type | Notes |
|---|---|---|
| `chatLineID` | `number` |  |
| `confirmNumber` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CEMETERY_PREFERENCE_UPDATED

`CEMETERY_PREFERENCE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### CHALLENGE_MODE_COMPLETED

`CHALLENGE_MODE_COMPLETED` (no payload)

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_COMPLETED_REWARDS

`CHALLENGE_MODE_COMPLETED_REWARDS`: `mapID, medal, timeMS, money, rewards`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `medal` | `number` |  |
| `timeMS` | `number` |  |
| `money` | `number` |  |
| `rewards` | `table`&lt;[`ChallengeModeReward`](C_ChallengeMode.md#challengemodereward)&gt; |  |

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_DEATH_COUNT_UPDATED

`CHALLENGE_MODE_DEATH_COUNT_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_KEYSTONE_RECEPTABLE_OPEN

`CHALLENGE_MODE_KEYSTONE_RECEPTABLE_OPEN` (no payload)

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_KEYSTONE_SLOTTED

`CHALLENGE_MODE_KEYSTONE_SLOTTED`: `keystoneID`

| Payload | Type | Notes |
|---|---|---|
| `keystoneID` | `number` |  |

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_LEADERBOARD_RESULT

`CHALLENGE_MODE_LEADERBOARD_RESULT`: `mapID, challengeModeID, page, results`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `challengeModeID` | `number` |  |
| `page` | `number` |  |
| `results` | `table`&lt;[`MythicPlusLeaderboardResult`](types-2.md#mythicplusleaderboardresult)&gt; |  |

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_LEADERS_UPDATE

`CHALLENGE_MODE_LEADERS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_LEAVER_TIMER_ENDED

`CHALLENGE_MODE_LEAVER_TIMER_ENDED` (no payload)

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_LEAVER_TIMER_STARTED

`CHALLENGE_MODE_LEAVER_TIMER_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_MAPS_UPDATE

`CHALLENGE_MODE_MAPS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_MEMBER_INFO_UPDATED

`CHALLENGE_MODE_MEMBER_INFO_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_NEW_RECORD

`CHALLENGE_MODE_NEW_RECORD`: `mapID, timeMS, medal`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `timeMS` | `number` |  |
| `medal` | `number` |  |

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_RESET

`CHALLENGE_MODE_RESET`: `mapID`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHALLENGE_MODE_START

`CHALLENGE_MODE_START`: `mapID`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SynchronousEvent` · System: [ChallengeModeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChallengeModeInfoDocumentation.lua) ([C_ChallengeMode](C_ChallengeMode.md))

### CHANNEL_COUNT_UPDATE

`CHANNEL_COUNT_UPDATE`: `displayIndex, count`

| Payload | Type | Notes |
|---|---|---|
| `displayIndex` | `number` |  |
| `count` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHANNEL_FLAGS_UPDATED

`CHANNEL_FLAGS_UPDATED`: `displayIndex`

| Payload | Type | Notes |
|---|---|---|
| `displayIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHANNEL_INVITE_REQUEST

`CHANNEL_INVITE_REQUEST`: `channelID, name`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `cstring` |  |
| `name` | `cstring` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHANNEL_LEFT

`CHANNEL_LEFT`: `chatChannelID, name`

| Payload | Type | Notes |
|---|---|---|
| `chatChannelID` | `number` |  |
| `name` | `cstring` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHANNEL_PASSWORD_REQUEST

`CHANNEL_PASSWORD_REQUEST`: `channelID`

| Payload | Type | Notes |
|---|---|---|
| `channelID` | `cstring` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHANNEL_ROSTER_UPDATE

`CHANNEL_ROSTER_UPDATE`: `displayIndex, count`

| Payload | Type | Notes |
|---|---|---|
| `displayIndex` | `number` |  |
| `count` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHANNEL_UI_UPDATE

`CHANNEL_UI_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHARACTER_ITEM_FIXUP_NOTIFICATION

`CHARACTER_ITEM_FIXUP_NOTIFICATION`: `fixupVersion`

| Payload | Type | Notes |
|---|---|---|
| `fixupVersion` | `number` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### CHARACTER_POINTS_CHANGED

`CHARACTER_POINTS_CHANGED`: `change`

| Payload | Type | Notes |
|---|---|---|
| `change` | `number` |  |

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### CHARACTER_UPGRADE_SPELL_TIER_SET

`CHARACTER_UPGRADE_SPELL_TIER_SET`: `tierIndex`

| Payload | Type | Notes |
|---|---|---|
| `tierIndex` | `number` |  |

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### CHAT_COMBAT_MSG_ARENA_POINTS_GAIN

`CHAT_COMBAT_MSG_ARENA_POINTS_GAIN`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_DISABLED_CHANGE_FAILED

`CHAT_DISABLED_CHANGE_FAILED`: `disabled`

| Payload | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [SocialRestrictions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialRestrictionsDocumentation.lua) ([C_SocialRestrictions](C_SocialRestrictions.md))

### CHAT_DISABLED_CHANGED

`CHAT_DISABLED_CHANGED`: `disabled`

| Payload | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [SocialRestrictions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialRestrictionsDocumentation.lua) ([C_SocialRestrictions](C_SocialRestrictions.md))

### CHAT_LOGGING_CHANGED

`CHAT_LOGGING_CHANGED`: `whichLog, isEnabled`

| Payload | Type | Notes |
|---|---|---|
| `whichLog` | `number` |  |
| `isEnabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_ACHIEVEMENT

`CHAT_MSG_ACHIEVEMENT`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_ADDON

`CHAT_MSG_ADDON`: `prefix, text, channel, sender, target, zoneChannelID, localID, name, instanceID`

| Payload | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `text` | `cstring` |  |
| `channel` | `cstring` |  |
| `sender` | `cstring` |  |
| `target` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `localID` | `number` |  |
| `name` | `cstring` |  |
| `instanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_ADDON_LOGGED

`CHAT_MSG_ADDON_LOGGED`: `prefix, text, channel, sender, target, zoneChannelID, localID, name, instanceID`

| Payload | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `text` | `cstring` |  |
| `channel` | `cstring` |  |
| `sender` | `cstring` |  |
| `target` | `cstring` |  |
| `zoneChannelID` | `number` |  |
| `localID` | `number` |  |
| `name` | `cstring` |  |
| `instanceID` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_AFK

`CHAT_MSG_AFK`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BG_SYSTEM_ALLIANCE

`CHAT_MSG_BG_SYSTEM_ALLIANCE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BG_SYSTEM_HORDE

`CHAT_MSG_BG_SYSTEM_HORDE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BG_SYSTEM_NEUTRAL

`CHAT_MSG_BG_SYSTEM_NEUTRAL`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BN

`CHAT_MSG_BN`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BN_INLINE_TOAST_ALERT

`CHAT_MSG_BN_INLINE_TOAST_ALERT`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BN_INLINE_TOAST_BROADCAST

`CHAT_MSG_BN_INLINE_TOAST_BROADCAST`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BN_INLINE_TOAST_BROADCAST_INFORM

`CHAT_MSG_BN_INLINE_TOAST_BROADCAST_INFORM`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BN_INLINE_TOAST_CONVERSATION

`CHAT_MSG_BN_INLINE_TOAST_CONVERSATION`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BN_WHISPER

`CHAT_MSG_BN_WHISPER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BN_WHISPER_INFORM

`CHAT_MSG_BN_WHISPER_INFORM`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_BN_WHISPER_PLAYER_OFFLINE

`CHAT_MSG_BN_WHISPER_PLAYER_OFFLINE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_CHANNEL

`CHAT_MSG_CHANNEL`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_CHANNEL_JOIN

`CHAT_MSG_CHANNEL_JOIN`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_CHANNEL_LEAVE

`CHAT_MSG_CHANNEL_LEAVE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_CHANNEL_LEAVE_PREVENTED

`CHAT_MSG_CHANNEL_LEAVE_PREVENTED`: `channelName`

| Payload | Type | Notes |
|---|---|---|
| `channelName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_CHANNEL_LIST

`CHAT_MSG_CHANNEL_LIST`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_CHANNEL_NOTICE

`CHAT_MSG_CHANNEL_NOTICE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_CHANNEL_NOTICE_USER

`CHAT_MSG_CHANNEL_NOTICE_USER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_COLLECTED_APPEARANCE

`CHAT_MSG_COLLECTED_APPEARANCE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_COMBAT_FACTION_CHANGE

`CHAT_MSG_COMBAT_FACTION_CHANGE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_COMBAT_HONOR_GAIN

`CHAT_MSG_COMBAT_HONOR_GAIN`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_COMBAT_MISC_INFO

`CHAT_MSG_COMBAT_MISC_INFO`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_COMBAT_XP_GAIN

`CHAT_MSG_COMBAT_XP_GAIN`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_COMMUNITIES_CHANNEL

`CHAT_MSG_COMMUNITIES_CHANNEL`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_CURRENCY

`CHAT_MSG_CURRENCY`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_DND

`CHAT_MSG_DND`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_EMOTE

`CHAT_MSG_EMOTE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_FILTERED

`CHAT_MSG_FILTERED`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_GUILD

`CHAT_MSG_GUILD`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_GUILD_ACHIEVEMENT

`CHAT_MSG_GUILD_ACHIEVEMENT`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_GUILD_DISCORD

`CHAT_MSG_GUILD_DISCORD`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_GUILD_ITEM_LOOTED

`CHAT_MSG_GUILD_ITEM_LOOTED`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_IGNORED

`CHAT_MSG_IGNORED`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_INSTANCE_CHAT

`CHAT_MSG_INSTANCE_CHAT`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_INSTANCE_CHAT_LEADER

`CHAT_MSG_INSTANCE_CHAT_LEADER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_LOOT

`CHAT_MSG_LOOT`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_MONEY

`CHAT_MSG_MONEY`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_MONSTER_EMOTE

`CHAT_MSG_MONSTER_EMOTE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_MONSTER_PARTY

`CHAT_MSG_MONSTER_PARTY`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_MONSTER_SAY

`CHAT_MSG_MONSTER_SAY`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_MONSTER_WHISPER

`CHAT_MSG_MONSTER_WHISPER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_MONSTER_YELL

`CHAT_MSG_MONSTER_YELL`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_OFFICER

`CHAT_MSG_OFFICER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_OPENING

`CHAT_MSG_OPENING`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_PARTY

`CHAT_MSG_PARTY`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_PARTY_LEADER

`CHAT_MSG_PARTY_LEADER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_PET_BATTLE_COMBAT_LOG

`CHAT_MSG_PET_BATTLE_COMBAT_LOG`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_PET_BATTLE_INFO

`CHAT_MSG_PET_BATTLE_INFO`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_PET_INFO

`CHAT_MSG_PET_INFO`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_PING

`CHAT_MSG_PING`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_RAID

`CHAT_MSG_RAID`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_RAID_BOSS_EMOTE

`CHAT_MSG_RAID_BOSS_EMOTE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_RAID_BOSS_WHISPER

`CHAT_MSG_RAID_BOSS_WHISPER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_RAID_LEADER

`CHAT_MSG_RAID_LEADER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_RAID_WARNING

`CHAT_MSG_RAID_WARNING`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_RESTRICTED

`CHAT_MSG_RESTRICTED`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_SAY

`CHAT_MSG_SAY`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_SKILL

`CHAT_MSG_SKILL`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_SYSTEM

`CHAT_MSG_SYSTEM`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_TARGETICONS

`CHAT_MSG_TARGETICONS`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_TEXT_EMOTE

`CHAT_MSG_TEXT_EMOTE`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_TRADESKILLS

`CHAT_MSG_TRADESKILLS`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_VOICE_TEXT

`CHAT_MSG_VOICE_TEXT`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_WHISPER

`CHAT_MSG_WHISPER`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_WHISPER_INFORM

`CHAT_MSG_WHISPER_INFORM`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_MSG_YELL

`CHAT_MSG_YELL`: `text, playerName, languageName, channelName, playerName2, specialFlags, zoneChannelID, channelIndex, channelBaseName, languageID, lineID, guid, bnSenderID, isMobile, isSubtitle, hideSenderInLetterbox, suppressRaidIcons, discordInfo`

| Payload | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `playerName` | `cstring` |  |
| `languageName` | `cstring` | `NeverSecret` |
| `channelName` | `cstring` | `NeverSecret` |
| `playerName2` | `cstring` |  |
| `specialFlags` | `cstring` | `NeverSecret` |
| `zoneChannelID` | `number` | `NeverSecret` |
| `channelIndex` | `number` | `NeverSecret` |
| `channelBaseName` | `cstring` | `NeverSecret` |
| `languageID` | `number` | `NeverSecret` |
| `lineID` | `number` | `NeverSecret` |
| `guid` | `WOWGUID` |  |
| `bnSenderID` | `number` |  |
| `isMobile` | `bool` | `NeverSecret` |
| `isSubtitle` | `bool` | `NeverSecret` |
| `hideSenderInLetterbox` | `bool` | `NeverSecret` |
| `suppressRaidIcons` | `bool` | `NeverSecret` |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_REGIONAL_SEND_FAILED

`CHAT_REGIONAL_SEND_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_REGIONAL_STATUS_CHANGED

`CHAT_REGIONAL_STATUS_CHANGED`: `isServiceAvailable`

| Payload | Type | Notes |
|---|---|---|
| `isServiceAvailable` | `bool` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_SERVER_DISCONNECTED

`CHAT_SERVER_DISCONNECTED`: `isInitialMessage?`

| Payload | Type | Notes |
|---|---|---|
| `isInitialMessage` | `bool` | nilable |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHAT_SERVER_RECONNECTED

`CHAT_SERVER_RECONNECTED` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CHEST_REWARDS_UPDATED_FROM_SERVER

`CHEST_REWARDS_UPDATED_FROM_SERVER` (no payload)

Flags: `SynchronousEvent` · System: [PerksProgram](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksProgramDocumentation.lua) ([C_PerksProgram](C_PerksProgram.md))

### CINEMATIC_START

`CINEMATIC_START`: `canBeCancelled, forcedAspectRatio`

| Payload | Type | Notes |
|---|---|---|
| `canBeCancelled` | `bool` |  |
| `forcedAspectRatio` | [`CameraModeAspectRatio`](types.md#enumcameramodeaspectratio) |  |

Flags: `SynchronousEvent` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### CINEMATIC_STOP

`CINEMATIC_STOP` (no payload)

Flags: `SynchronousEvent` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_INDEX

`CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_INDEX`: `loadoutIndex`

| Payload | Type | Notes |
|---|---|---|
| `loadoutIndex` | `number` |  |

Flags: `CallbackEvent` · Forever (wowless): `callback` `noscript` · System: [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua) ([C_ClassTalents](C_ClassTalents.md))

### CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_NAME

`CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_NAME`: `loadoutName`

| Payload | Type | Notes |
|---|---|---|
| `loadoutName` | `cstring` |  |

Flags: `CallbackEvent` · Forever (wowless): `callback` `noscript` · System: [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua) ([C_ClassTalents](C_ClassTalents.md))

### CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_INDEX

`CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_INDEX`: `specIndex`

| Payload | Type | Notes |
|---|---|---|
| `specIndex` | `number` |  |

Flags: `CallbackEvent` · Forever (wowless): `callback` `noscript` · System: [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua) ([C_ClassTalents](C_ClassTalents.md))

### CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_NAME

`CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_NAME`: `specName`

| Payload | Type | Notes |
|---|---|---|
| `specName` | `cstring` |  |

Flags: `CallbackEvent` · Forever (wowless): `callback` `noscript` · System: [ClassTalents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTalentsDocumentation.lua) ([C_ClassTalents](C_ClassTalents.md))

### CLASS_TRIAL_TIMER_START

`CLASS_TRIAL_TIMER_START` (no payload)

Flags: `SynchronousEvent` · System: [ClassTrial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTrialDocumentation.lua) ([C_ClassTrial](C_ClassTrial.md))

### CLASS_TRIAL_UPGRADE_COMPLETE

`CLASS_TRIAL_UPGRADE_COMPLETE` (no payload)

Flags: `SynchronousEvent` · System: [ClassTrial](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClassTrialDocumentation.lua) ([C_ClassTrial](C_ClassTrial.md))

### CLEAR_BOSS_EMOTES

`CLEAR_BOSS_EMOTES` (no payload)

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### CLICKBINDINGS_SET_HIGHLIGHTS_SHOWN

`CLICKBINDINGS_SET_HIGHLIGHTS_SHOWN`: `showHighlights`

| Payload | Type | Notes |
|---|---|---|
| `showHighlights` | `bool` |  |

Flags: `SynchronousEvent` · System: [ClickBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClickBindingsDocumentation.lua) ([C_ClickBindings](C_ClickBindings.md))

### CLIENT_SCENE_CLOSED

`CLIENT_SCENE_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [ClientScene](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientSceneDocumentation.lua) ([C_ClientScene](C_ClientScene.md))

### CLIENT_SCENE_OPENED

`CLIENT_SCENE_OPENED`: `sceneType`

| Payload | Type | Notes |
|---|---|---|
| `sceneType` | [`ClientSceneType`](C_ClientScene.md#enumclientscenetype) |  |

Flags: `SynchronousEvent` · System: [ClientScene](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientSceneDocumentation.lua) ([C_ClientScene](C_ClientScene.md))

### CLOSE_CHARTER_CONFIRMATION_UI

`CLOSE_CHARTER_CONFIRMATION_UI` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### CLOSE_CREATE_CHARTER_NEIGHBORHOOD_UI

`CLOSE_CREATE_CHARTER_NEIGHBORHOOD_UI` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### CLOSE_CREATE_GUILD_NEIGHBORHOOD_UI

`CLOSE_CREATE_GUILD_NEIGHBORHOOD_UI` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### CLOSE_INBOX_ITEM

`CLOSE_INBOX_ITEM`: `mailIndex`

| Payload | Type | Notes |
|---|---|---|
| `mailIndex` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [MailInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MailInfoDocumentation.lua) ([C_Mail](C_Mail.md))

### CLOSE_PLOT_CORNERSTONE

`CLOSE_PLOT_CORNERSTONE` (no payload)

Flags: `SynchronousEvent` · System: [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua) ([C_HousingNeighborhood](C_HousingNeighborhood.md))

### CLOSE_TABARD_FRAME

`CLOSE_TABARD_FRAME` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### CLUB_ADDED

`CLUB_ADDED`: `clubId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_ERROR

`CLUB_ERROR`: `action, error, clubType`

| Payload | Type | Notes |
|---|---|---|
| `action` | [`ClubActionType`](C_Club.md#enumclubactiontype) |  |
| `error` | [`ClubErrorType`](C_Club.md#enumcluberrortype) |  |
| `clubType` | [`ClubType`](C_Club.md#enumclubtype) |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_FINDER_APPLICANT_INVITE_RECIEVED

`CLUB_FINDER_APPLICANT_INVITE_RECIEVED`: `clubFinderGUIDs`

| Payload | Type | Notes |
|---|---|---|
| `clubFinderGUIDs` | `table`&lt;`WOWGUID`&gt; |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_APPLICATIONS_UPDATED

`CLUB_FINDER_APPLICATIONS_UPDATED`: `type, clubFinderGUIDs`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](C_ClubFinder.md#enumclubfinderrequesttype) |  |
| `clubFinderGUIDs` | `table`&lt;`WOWGUID`&gt; |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_CAN_WHISPER_APPLICANT

`CLUB_FINDER_CAN_WHISPER_APPLICANT`: `applicant`

| Payload | Type | Notes |
|---|---|---|
| `applicant` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_CLUB_LIST_RETURNED

`CLUB_FINDER_CLUB_LIST_RETURNED`: `type`

Signals when we recieve club data that can be used

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](C_ClubFinder.md#enumclubfinderrequesttype) |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_CLUB_REPORTED

`CLUB_FINDER_CLUB_REPORTED`: `type, clubFinderGUID`

Sends an update to the UI about a reported guild or community.

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](C_ClubFinder.md#enumclubfinderrequesttype) |  |
| `clubFinderGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_COMMUNITY_OFFLINE_JOIN

`CLUB_FINDER_COMMUNITY_OFFLINE_JOIN`: `clubId`

Signals to the UI that you (the player) have joined a community offline.

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_ENABLED_OR_DISABLED

`CLUB_FINDER_ENABLED_OR_DISABLED` (no payload)

Sends an update to the UI that the club finder feature has been enabled or disabled.

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_GUILD_REALM_NAME_UPDATED

`CLUB_FINDER_GUILD_REALM_NAME_UPDATED`: `clubFinderGUID, realmName`

Sends an update to the UI if the realm name of a guild was found asynchronously.

| Payload | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `realmName` | `string` |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_LINKED_CLUB_RETURNED

`CLUB_FINDER_LINKED_CLUB_RETURNED`: `clubInfo`

When a player clicks a club link, this returns that information back about the club they clicked on

| Payload | Type | Notes |
|---|---|---|
| `clubInfo` | [`RecruitingClubInfo`](C_ClubFinder.md#recruitingclubinfo) |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_MEMBERSHIP_LIST_CHANGED

`CLUB_FINDER_MEMBERSHIP_LIST_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_PLAYER_PENDING_LIST_RECIEVED

`CLUB_FINDER_PLAYER_PENDING_LIST_RECIEVED`: `type`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](C_ClubFinder.md#enumclubfinderrequesttype) |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_POST_UPDATED

`CLUB_FINDER_POST_UPDATED`: `clubFinderGUIDs`

| Payload | Type | Notes |
|---|---|---|
| `clubFinderGUIDs` | `table`&lt;`WOWGUID`&gt; |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_RECRUIT_LIST_CHANGED

`CLUB_FINDER_RECRUIT_LIST_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_RECRUITMENT_POST_RETURNED

`CLUB_FINDER_RECRUITMENT_POST_RETURNED`: `type`

Signals when our recruitment post we just requested is returned back to us

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](C_ClubFinder.md#enumclubfinderrequesttype) |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_FINDER_RECRUITS_UPDATED

`CLUB_FINDER_RECRUITS_UPDATED`: `type`

Signals when we recieve the recruits list

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](C_ClubFinder.md#enumclubfinderrequesttype) |  |

Flags: `SynchronousEvent` · System: [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua) ([C_ClubFinder](C_ClubFinder.md))

### CLUB_INVITATION_ADDED_FOR_SELF

`CLUB_INVITATION_ADDED_FOR_SELF`: `invitation`

| Payload | Type | Notes |
|---|---|---|
| `invitation` | [`ClubSelfInvitationInfo`](C_Club.md#clubselfinvitationinfo) |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_INVITATION_REMOVED_FOR_SELF

`CLUB_INVITATION_REMOVED_FOR_SELF`: `invitationId`

| Payload | Type | Notes |
|---|---|---|
| `invitationId` | `ClubInvitationId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_INVITATIONS_RECEIVED_FOR_CLUB

`CLUB_INVITATIONS_RECEIVED_FOR_CLUB`: `clubId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MEMBER_ADDED

`CLUB_MEMBER_ADDED`: `clubId, memberId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MEMBER_PRESENCE_UPDATED

`CLUB_MEMBER_PRESENCE_UPDATED`: `clubId, memberId, presence`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `presence` | [`ClubMemberPresence`](C_Club.md#enumclubmemberpresence) |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MEMBER_REMOVED

`CLUB_MEMBER_REMOVED`: `clubId, memberId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MEMBER_ROLE_UPDATED

`CLUB_MEMBER_ROLE_UPDATED`: `clubId, memberId, roleId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `roleId` | `number` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MEMBER_UPDATED

`CLUB_MEMBER_UPDATED`: `clubId, memberId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MEMBERS_UPDATED

`CLUB_MEMBERS_UPDATED`: `clubId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `UniqueEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MESSAGE_ADDED

`CLUB_MESSAGE_ADDED`: `clubId, streamId, messageId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](C_Club.md#clubmessageidentifier) |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MESSAGE_HISTORY_RECEIVED

`CLUB_MESSAGE_HISTORY_RECEIVED`: `clubId, streamId, downloadedRange, contiguousRange`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `downloadedRange` | [`ClubMessageRange`](C_Club.md#clubmessagerange) | Range of history messages received. |
| `contiguousRange` | [`ClubMessageRange`](C_Club.md#clubmessagerange) | Range of contiguous messages that the received messages are in. |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_MESSAGE_UPDATED

`CLUB_MESSAGE_UPDATED`: `clubId, streamId, messageId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](C_Club.md#clubmessageidentifier) |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_REMOVED

`CLUB_REMOVED`: `clubId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_REMOVED_MESSAGE

`CLUB_REMOVED_MESSAGE`: `clubName, clubRemovedReason`

| Payload | Type | Notes |
|---|---|---|
| `clubName` | `string` |  |
| `clubRemovedReason` | [`ClubRemovedReason`](C_Club.md#enumclubremovedreason) |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_SELF_MEMBER_ROLE_UPDATED

`CLUB_SELF_MEMBER_ROLE_UPDATED`: `clubId, roleId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `roleId` | `number` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_STREAM_ADDED

`CLUB_STREAM_ADDED`: `clubId, streamId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_STREAM_REMOVED

`CLUB_STREAM_REMOVED`: `clubId, streamId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_STREAM_SUBSCRIBED

`CLUB_STREAM_SUBSCRIBED`: `clubId, streamId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_STREAM_UNSUBSCRIBED

`CLUB_STREAM_UNSUBSCRIBED`: `clubId, streamId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_STREAM_UPDATED

`CLUB_STREAM_UPDATED`: `clubId, streamId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SynchronousEvent` `UniqueEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_STREAMS_LOADED

`CLUB_STREAMS_LOADED`: `clubId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_TICKET_CREATED

`CLUB_TICKET_CREATED`: `clubId, ticketInfo`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `ticketInfo` | [`ClubTicketInfo`](C_Club.md#clubticketinfo) |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_TICKET_RECEIVED

`CLUB_TICKET_RECEIVED`: `ticket`

| Payload | Type | Notes |
|---|---|---|
| `ticket` | `string` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_TICKETS_RECEIVED

`CLUB_TICKETS_RECEIVED`: `clubId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### CLUB_UPDATED

`CLUB_UPDATED`: `clubId`

| Payload | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `SynchronousEvent` · System: [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua) ([C_Club](C_Club.md))

### COLOR_OVERRIDE_UPDATED

`COLOR_OVERRIDE_UPDATED`: `overrideType`

| Payload | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](types.md#enumcoloroverride) |  |

Flags: `SynchronousEvent` · System: [ColorOverrides](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ColorOverridesDocumentation.lua) ([C_ColorOverrides](C_ColorOverrides.md))

### COLOR_OVERRIDES_RESET

`COLOR_OVERRIDES_RESET` (no payload)

Flags: `SynchronousEvent` · System: [ColorOverrides](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ColorOverridesDocumentation.lua) ([C_ColorOverrides](C_ColorOverrides.md))

### COMBAT_LOG_APPLY_FILTER_SETTINGS

`COMBAT_LOG_APPLY_FILTER_SETTINGS`: `filterSettings`

| Payload | Type | Notes |
|---|---|---|
| `filterSettings` | `LuaValueVariant` |  |

Flags: `HasRestrictions` `CallbackEvent` · Forever (wowless): `callback` `noscript` `restricted` · System: [CombatLogSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogSecureDocumentation.lua) ([C_CombatLogSecure](C_CombatLogSecure.md))

### COMBAT_LOG_ENTRIES_CLEARED

`COMBAT_LOG_ENTRIES_CLEARED` (no payload)

Flags: `SynchronousEvent` · System: [CombatLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogDocumentation.lua) ([C_CombatLog](C_CombatLog.md))

### COMBAT_LOG_EVENT

`COMBAT_LOG_EVENT` (no payload)

Flags: `HasRestrictions` `SynchronousEvent` `CallbackEvent` · Forever (wowless): `callback` `restricted` · System: [CombatLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogDocumentation.lua) ([C_CombatLog](C_CombatLog.md))

### COMBAT_LOG_EVENT_UNFILTERED

`COMBAT_LOG_EVENT_UNFILTERED` (no payload)

Flags: `HasRestrictions` `SynchronousEvent` `CallbackEvent` · Forever (wowless): `callback` `restricted` · System: [CombatLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogDocumentation.lua) ([C_CombatLog](C_CombatLog.md))

### COMBAT_LOG_MESSAGE

`COMBAT_LOG_MESSAGE`: `message, colorR, colorG, colorB, order`

| Payload | Type | Notes |
|---|---|---|
| `message` | `string` | A preformatted combat log message protected by a \|K string wrapper. |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `order` | [`CombatLogMessageOrder`](types.md#enumcombatlogmessageorder) |  |

Flags: `SynchronousEvent` · System: [CombatLogSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogSecureDocumentation.lua) ([C_CombatLogSecure](C_CombatLogSecure.md))

### COMBAT_LOG_MESSAGE_LIMIT_CHANGED

`COMBAT_LOG_MESSAGE_LIMIT_CHANGED`: `messageLimit`

| Payload | Type | Notes |
|---|---|---|
| `messageLimit` | `number` |  |

Flags: `SynchronousEvent` · System: [CombatLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogDocumentation.lua) ([C_CombatLog](C_CombatLog.md))

### COMBAT_LOG_REFILTER_ENTRIES

`COMBAT_LOG_REFILTER_ENTRIES` (no payload)

Flags: `HasRestrictions` `CallbackEvent` · Forever (wowless): `callback` `noscript` `restricted` · System: [CombatLogSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogSecureDocumentation.lua) ([C_CombatLogSecure](C_CombatLogSecure.md))

### COMBAT_RATING_UPDATE

`COMBAT_RATING_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### COMBAT_TEXT_UPDATE

`COMBAT_TEXT_UPDATE`: `combatTextType`

| Payload | Type | Notes |
|---|---|---|
| `combatTextType` | `cstring` |  |

Flags: `SynchronousEvent` · System: [CombatText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatTextDocumentation.lua) ([C_CombatText](C_CombatText.md))

### COMBO_TARGET_CHANGED

`COMBO_TARGET_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### COMMENTATOR_COMBAT_EVENT

`COMMENTATOR_COMBAT_EVENT` (no payload)

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_ENTER_WORLD

`COMMENTATOR_ENTER_WORLD` (no payload)

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_HISTORY_FLUSHED

`COMMENTATOR_HISTORY_FLUSHED` (no payload)

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_IMMEDIATE_FOV_UPDATE

`COMMENTATOR_IMMEDIATE_FOV_UPDATE`: `fov`

| Payload | Type | Notes |
|---|---|---|
| `fov` | `number` |  |

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_MAP_UPDATE

`COMMENTATOR_MAP_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_PLAYER_NAME_OVERRIDE_UPDATE

`COMMENTATOR_PLAYER_NAME_OVERRIDE_UPDATE`: `nameToOverride, overrideName?`

| Payload | Type | Notes |
|---|---|---|
| `nameToOverride` | `cstring` |  |
| `overrideName` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_PLAYER_UPDATE

`COMMENTATOR_PLAYER_UPDATE` (no payload)

Flags: `SynchronousEvent` `UniqueEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_RESET_SETTINGS

`COMMENTATOR_RESET_SETTINGS` (no payload)

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_TEAM_NAME_UPDATE

`COMMENTATOR_TEAM_NAME_UPDATE`: `teamName`

| Payload | Type | Notes |
|---|---|---|
| `teamName` | `string` |  |

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMENTATOR_TEAMS_SWAPPED

`COMMENTATOR_TEAMS_SWAPPED`: `swapped`

| Payload | Type | Notes |
|---|---|---|
| `swapped` | `bool` |  |

Flags: `SynchronousEvent` · System: [CommentatorFrame](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CommentatorFrameDocumentation.lua) ([C_Commentator](C_Commentator.md))

### COMMODITY_PRICE_UNAVAILABLE

`COMMODITY_PRICE_UNAVAILABLE` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### COMMODITY_PRICE_UPDATED

`COMMODITY_PRICE_UPDATED`: `updatedUnitPrice, updatedTotalPrice`

| Payload | Type | Notes |
|---|---|---|
| `updatedUnitPrice` | `BigUInteger` |  |
| `updatedTotalPrice` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### COMMODITY_PURCHASE_FAILED

`COMMODITY_PURCHASE_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### COMMODITY_PURCHASE_SUCCEEDED

`COMMODITY_PURCHASE_SUCCEEDED` (no payload)

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### COMMODITY_PURCHASED

`COMMODITY_PURCHASED`: `itemID, quantity`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### COMMODITY_SEARCH_RESULTS_ADDED

`COMMODITY_SEARCH_RESULTS_ADDED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### COMMODITY_SEARCH_RESULTS_RECEIVED

`COMMODITY_SEARCH_RESULTS_RECEIVED` (no payload)

Flags: `UniqueEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### COMMODITY_SEARCH_RESULTS_UPDATED

`COMMODITY_SEARCH_RESULTS_UPDATED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `UniqueEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### COMPACT_UNIT_FRAME_PROFILES_LOADED

`COMPACT_UNIT_FRAME_PROFILES_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [CompactUnitFrames](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CompactUnitFramesDocumentation.lua)

### COMPANION_LEARNED

`COMPANION_LEARNED` (no payload)

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### COMPANION_UNLEARNED

`COMPANION_UNLEARNED` (no payload)

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### COMPANION_UPDATE

`COMPANION_UPDATE`: `companionType?`

| Payload | Type | Notes |
|---|---|---|
| `companionType` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua) ([C_PetJournal](C_PetJournal.md))

### CONFIG_COMMIT_FAILED

`CONFIG_COMMIT_FAILED`: `configID`

| Payload | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SynchronousEvent` · System: [SharedTraits](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedTraitsDocumentation.lua) ([C_Traits](C_Traits.md))

### CONFIRM_BATTLE_NET_FRIEND_INVITE_SHOW

`CONFIRM_BATTLE_NET_FRIEND_INVITE_SHOW`: `name, friendLevel`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `friendLevel` | [`BattleNetFriendLevel`](types.md#enumbattlenetfriendlevel) |  |

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### CONFIRM_BEFORE_USE

`CONFIRM_BEFORE_USE` (no payload)

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### CONFIRM_BINDER

`CONFIRM_BINDER`: `areaName`

| Payload | Type | Notes |
|---|---|---|
| `areaName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### CONFIRM_DISENCHANT_ROLL

`CONFIRM_DISENCHANT_ROLL`: `rollID, rollType`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `rollType` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### CONFIRM_LOOT_ROLL

`CONFIRM_LOOT_ROLL`: `rollID, rollType, confirmReason`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `rollType` | `number` |  |
| `confirmReason` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### CONFIRM_PET_UNLEARN

`CONFIRM_PET_UNLEARN`: `cost`

| Payload | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### CONFIRM_SUMMON

`CONFIRM_SUMMON`: `summonReason, skippingStartExperience`

| Payload | Type | Notes |
|---|---|---|
| `summonReason` | `number` |  |
| `skippingStartExperience` | `bool` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### CONFIRM_TALENT_WIPE

`CONFIRM_TALENT_WIPE`: `cost, respecType`

| Payload | Type | Notes |
|---|---|---|
| `cost` | `number` |  |
| `respecType` | `number` |  |

Flags: `SynchronousEvent` · System: [SpecializationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationInfoDocumentation.lua) ([C_SpecializationInfo](C_SpecializationInfo.md))

### CONFIRM_XP_LOSS

`CONFIRM_XP_LOSS` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### CONSOLE_CLEAR

`CONSOLE_CLEAR` (no payload)

Flags: `UniqueEvent` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### CONSOLE_COLORS_CHANGED

`CONSOLE_COLORS_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### CONSOLE_FONT_SIZE_CHANGED

`CONSOLE_FONT_SIZE_CHANGED` (no payload)

Flags: `UniqueEvent` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### CONSOLE_LOG

`CONSOLE_LOG`: `message`

| Payload | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### CONSOLE_MESSAGE

`CONSOLE_MESSAGE`: `message, colorType`

| Payload | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |
| `colorType` | `number` |  |

Flags: `SynchronousEvent` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### CONTENT_TRACKING_IS_ENABLED_UPDATE

`CONTENT_TRACKING_IS_ENABLED_UPDATE`: `isEnabled`

| Payload | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [ContentTracking](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingDocumentation.lua) ([C_ContentTracking](C_ContentTracking.md))

### CONTENT_TRACKING_LIST_UPDATE

`CONTENT_TRACKING_LIST_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [ContentTracking](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingDocumentation.lua) ([C_ContentTracking](C_ContentTracking.md))

### CONTENT_TRACKING_UPDATE

`CONTENT_TRACKING_UPDATE`: `type, id, isTracked`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `id` | `number` |  |
| `isTracked` | `bool` |  |

Flags: `SynchronousEvent` · System: [ContentTracking](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingDocumentation.lua) ([C_ContentTracking](C_ContentTracking.md))

### CONTRIBUTION_CHANGED

`CONTRIBUTION_CHANGED`: `state, result, name, contributionID, ...`

| Payload | Type | Notes |
|---|---|---|
| `state` | [`ContributionState`](types.md#enumcontributionstate) |  |
| `result` | [`ContributionResult`](C_ContributionCollector.md#enumcontributionresult) |  |
| `name` | `string` |  |
| `contributionID` | `number` | repeats (stride index 1) |

Flags: `SynchronousEvent` · Forever (wowless): `stride=1` · System: [ContributionCollector](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContributionCollectorDocumentation.lua) ([C_ContributionCollector](C_ContributionCollector.md))

### CONTRIBUTION_COLLECTOR_PENDING

`CONTRIBUTION_COLLECTOR_PENDING`: `contributionID, isPending, result`

| Payload | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |
| `isPending` | `bool` |  |
| `result` | `number` |  |

Flags: `SynchronousEvent` · System: [ContributionCollector](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContributionCollectorDocumentation.lua) ([C_ContributionCollector](C_ContributionCollector.md))

### CONTRIBUTION_COLLECTOR_UPDATE

`CONTRIBUTION_COLLECTOR_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [ContributionCollector](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContributionCollectorDocumentation.lua) ([C_ContributionCollector](C_ContributionCollector.md))

### CONTRIBUTION_COLLECTOR_UPDATE_SINGLE

`CONTRIBUTION_COLLECTOR_UPDATE_SINGLE`: `contributionID`

| Payload | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

Flags: `SynchronousEvent` · System: [ContributionCollector](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContributionCollectorDocumentation.lua) ([C_ContributionCollector](C_ContributionCollector.md))

### CONVERT_TO_BIND_TO_ACCOUNT_CONFIRM

`CONVERT_TO_BIND_TO_ACCOUNT_CONFIRM` (no payload)

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### CONVERT_TO_RAID_CONFIRMATION

`CONVERT_TO_RAID_CONFIRMATION` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### COOLDOWN_VIEWER_DATA_LOADED

`COOLDOWN_VIEWER_DATA_LOADED` (no payload)

Flags: `SynchronousEvent` · System: [CooldownViewer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerDocumentation.lua) ([C_CooldownViewer](C_CooldownViewer.md))

### COOLDOWN_VIEWER_SPELL_OVERRIDE_UPDATED

`COOLDOWN_VIEWER_SPELL_OVERRIDE_UPDATED`: `baseSpellID, overrideSpellID?`

| Payload | Type | Notes |
|---|---|---|
| `baseSpellID` | `number` | The base spell that is either being overridden or losing its override spell. |
| `overrideSpellID` | `number` | nilable; The spell overriding the base spell. A nil value indicates that the override spell is being removed from the base spell. |

Flags: `SynchronousEvent` · System: [CooldownViewer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerDocumentation.lua) ([C_CooldownViewer](C_CooldownViewer.md))

### COOLDOWN_VIEWER_TABLE_HOTFIXED

`COOLDOWN_VIEWER_TABLE_HOTFIXED` (no payload)

Flags: `SynchronousEvent` · System: [CooldownViewer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerDocumentation.lua) ([C_CooldownViewer](C_CooldownViewer.md))

### CORPSE_IN_INSTANCE

`CORPSE_IN_INSTANCE` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### CORPSE_IN_RANGE

`CORPSE_IN_RANGE` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### CORPSE_OUT_OF_RANGE

`CORPSE_OUT_OF_RANGE` (no payload)

Flags: `SynchronousEvent` · System: [DeathInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathInfoDocumentation.lua) ([C_DeathInfo](C_DeathInfo.md))

### COVENANT_CALLINGS_UPDATED

`COVENANT_CALLINGS_UPDATED`: `callings`

| Payload | Type | Notes |
|---|---|---|
| `callings` | `table`&lt;[`BountyInfo`](types.md#bountyinfo)&gt; |  |

Flags: `SynchronousEvent` · System: [CovenantCallings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantCallingsDocumentation.lua) ([C_CovenantCallings](C_CovenantCallings.md))

### COVENANT_CHOSEN

`COVENANT_CHOSEN`: `covenantID`

| Payload | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |

Flags: `SynchronousEvent` · System: [Covenant](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantsDocumentation.lua) ([C_Covenants](C_Covenants.md))

### COVENANT_PREVIEW_CLOSE

`COVENANT_PREVIEW_CLOSE` (no payload)

Flags: `SynchronousEvent` · System: [CovenantPreview](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantPreviewDocumentation.lua) ([C_CovenantPreview](C_CovenantPreview.md))

### COVENANT_PREVIEW_OPEN

`COVENANT_PREVIEW_OPEN`: `previewInfo`

| Payload | Type | Notes |
|---|---|---|
| `previewInfo` | [`CovenantPreviewInfo`](C_CovenantPreview.md#covenantpreviewinfo) |  |

Flags: `SynchronousEvent` · System: [CovenantPreview](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantPreviewDocumentation.lua) ([C_CovenantPreview](C_CovenantPreview.md))

### COVENANT_RENOWN_CATCH_UP_STATE_UPDATE

`COVENANT_RENOWN_CATCH_UP_STATE_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [CovenantSanctumUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantSanctumDocumentation.lua) ([C_CovenantSanctumUI](C_CovenantSanctumUI.md))

### COVENANT_SANCTUM_RENOWN_LEVEL_CHANGED

`COVENANT_SANCTUM_RENOWN_LEVEL_CHANGED`: `newRenownLevel, oldRenownLevel`

| Payload | Type | Notes |
|---|---|---|
| `newRenownLevel` | `number` |  |
| `oldRenownLevel` | `number` |  |

Flags: `SynchronousEvent` · System: [CovenantSanctumUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantSanctumDocumentation.lua) ([C_CovenantSanctumUI](C_CovenantSanctumUI.md))

### CRAFTING_DETAILS_UPDATE

`CRAFTING_DETAILS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [TradeSkillUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUIDocumentation.lua) ([C_TradeSkillUI](C_TradeSkillUI.md))

### CRAFTING_HOUSE_DISABLED

`CRAFTING_HOUSE_DISABLED` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_CAN_REQUEST

`CRAFTINGORDERS_CAN_REQUEST` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_CLAIM_ORDER_RESPONSE

`CRAFTINGORDERS_CLAIM_ORDER_RESPONSE`: `result, orderID`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](types.md#enumcraftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_CLAIMED_ORDER_ADDED

`CRAFTINGORDERS_CLAIMED_ORDER_ADDED` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_CLAIMED_ORDER_REMOVED

`CRAFTINGORDERS_CLAIMED_ORDER_REMOVED` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_CLAIMED_ORDER_UPDATED

`CRAFTINGORDERS_CLAIMED_ORDER_UPDATED`: `orderID`

| Payload | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_CRAFT_ORDER_RESPONSE

`CRAFTINGORDERS_CRAFT_ORDER_RESPONSE`: `result, orderID`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](types.md#enumcraftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_CUSTOMER_FAVORITES_CHANGED

`CRAFTINGORDERS_CUSTOMER_FAVORITES_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_CUSTOMER_OPTIONS_PARSED

`CRAFTINGORDERS_CUSTOMER_OPTIONS_PARSED` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_DISPLAY_CRAFTER_FULFILLED_MSG

`CRAFTINGORDERS_DISPLAY_CRAFTER_FULFILLED_MSG`: `orderTypeString, itemNameString, playerNameString, tipAmount, quantityCrafted`

| Payload | Type | Notes |
|---|---|---|
| `orderTypeString` | `cstring` |  |
| `itemNameString` | `cstring` |  |
| `playerNameString` | `cstring` |  |
| `tipAmount` | `WOWMONEY` |  |
| `quantityCrafted` | `number` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_FULFILL_ORDER_RESPONSE

`CRAFTINGORDERS_FULFILL_ORDER_RESPONSE`: `result, orderID`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](types.md#enumcraftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_HIDE_CRAFTER

`CRAFTINGORDERS_HIDE_CRAFTER` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_HIDE_CUSTOMER

`CRAFTINGORDERS_HIDE_CUSTOMER` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_ORDER_CANCEL_RESPONSE

`CRAFTINGORDERS_ORDER_CANCEL_RESPONSE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](types.md#enumcraftingorderresult) |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_ORDER_PLACEMENT_RESPONSE

`CRAFTINGORDERS_ORDER_PLACEMENT_RESPONSE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](types.md#enumcraftingorderresult) |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_REJECT_ORDER_RESPONSE

`CRAFTINGORDERS_REJECT_ORDER_RESPONSE`: `result, orderID`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](types.md#enumcraftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_RELEASE_ORDER_RESPONSE

`CRAFTINGORDERS_RELEASE_ORDER_RESPONSE`: `result, orderID`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](types.md#enumcraftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_SHOW_CRAFTER

`CRAFTINGORDERS_SHOW_CRAFTER` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_SHOW_CUSTOMER

`CRAFTINGORDERS_SHOW_CUSTOMER` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_UNEXPECTED_ERROR

`CRAFTINGORDERS_UNEXPECTED_ERROR` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_UPDATE_CUSTOMER_NAME

`CRAFTINGORDERS_UPDATE_CUSTOMER_NAME`: `customerName, orderID`

| Payload | Type | Notes |
|---|---|---|
| `customerName` | `cstring` |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_UPDATE_ORDER_COUNT

`CRAFTINGORDERS_UPDATE_ORDER_COUNT`: `orderType, numOrders`

| Payload | Type | Notes |
|---|---|---|
| `orderType` | [`CraftingOrderType`](types.md#enumcraftingordertype) |  |
| `numOrders` | `number` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_UPDATE_PERSONAL_ORDER_COUNTS

`CRAFTINGORDERS_UPDATE_PERSONAL_ORDER_COUNTS` (no payload)

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CRAFTINGORDERS_UPDATE_REWARDS

`CRAFTINGORDERS_UPDATE_REWARDS`: `npcOrderRewards, orderID`

| Payload | Type | Notes |
|---|---|---|
| `npcOrderRewards` | `table`&lt;[`CraftingOrderRewardInfo`](types.md#craftingorderrewardinfo)&gt; |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [CraftingOrderUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIDocumentation.lua) ([C_CraftingOrders](C_CraftingOrders.md))

### CREATE_NEIGHBORHOOD_RESULT

`CREATE_NEIGHBORHOOD_RESULT`: `result, neighborhoodName?`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |
| `neighborhoodName` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### CRITERIA_COMPLETE

`CRITERIA_COMPLETE`: `criteriaID`

| Payload | Type | Notes |
|---|---|---|
| `criteriaID` | `number` |  |

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### CRITERIA_EARNED

`CRITERIA_EARNED`: `achievementID, description, achievementAlreadyEarnedOnAccount`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `description` | `cstring` |  |
| `achievementAlreadyEarnedOnAccount` | `bool` |  |

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### CRITERIA_UPDATE

`CRITERIA_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [AchievementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AchievementInfoDocumentation.lua) ([C_AchievementInfo](C_AchievementInfo.md))

### CURRENCY_DISPLAY_UPDATE

`CURRENCY_DISPLAY_UPDATE`: `currencyType?, quantity?, quantityChange?, quantityGainSource?, destroyReason?`

| Payload | Type | Notes |
|---|---|---|
| `currencyType` | `number` | nilable |
| `quantity` | `number` | nilable |
| `quantityChange` | `number` | nilable |
| `quantityGainSource` | `number` | nilable |
| `destroyReason` | `number` | nilable |

Flags: `SynchronousEvent` · System: [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua) ([C_CurrencyInfo](C_CurrencyInfo.md))

### CURRENCY_TRANSFER_FAILED

`CURRENCY_TRANSFER_FAILED`: `failureReason`

| Payload | Type | Notes |
|---|---|---|
| `failureReason` | [`AccountCurrencyTransferResult`](types.md#enumaccountcurrencytransferresult) |  |

Flags: `SynchronousEvent` · System: [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua) ([C_CurrencyInfo](C_CurrencyInfo.md))

### CURRENCY_TRANSFER_INITIATED

`CURRENCY_TRANSFER_INITIATED` (no payload)

Flags: `SynchronousEvent` · System: [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua) ([C_CurrencyInfo](C_CurrencyInfo.md))

### CURRENCY_TRANSFER_LOG_UPDATE

`CURRENCY_TRANSFER_LOG_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua) ([C_CurrencyInfo](C_CurrencyInfo.md))

### CURRENCY_TRANSFER_SUCCESS

`CURRENCY_TRANSFER_SUCCESS` (no payload)

Flags: `SynchronousEvent` · System: [CurrencySystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyInfoDocumentation.lua) ([C_CurrencyInfo](C_CurrencyInfo.md))

### CURRENT_HOUSE_INFO_RECIEVED

`CURRENT_HOUSE_INFO_RECIEVED`: `houseInfo`

| Payload | Type | Notes |
|---|---|---|
| `houseInfo` | [`HouseInfo`](types-2.md#houseinfo) |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### CURRENT_HOUSE_INFO_UPDATED

`CURRENT_HOUSE_INFO_UPDATED`: `houseInfo`

| Payload | Type | Notes |
|---|---|---|
| `houseInfo` | [`HouseInfo`](types-2.md#houseinfo) |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### CURRENT_SPELL_CAST_CHANGED

`CURRENT_SPELL_CAST_CHANGED`: `cancelledCast`

| Payload | Type | Notes |
|---|---|---|
| `cancelledCast` | `bool` |  |

Flags: `SynchronousEvent` · System: [SpellBook](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellBookDocumentation.lua) ([C_SpellBook](C_SpellBook.md))

### CURSOR_CHANGED

`CURSOR_CHANGED`: `isDefault, newCursorType, oldCursorType, oldCursorVirtualID`

| Payload | Type | Notes |
|---|---|---|
| `isDefault` | `bool` |  |
| `newCursorType` | [`UICursorType`](types-2.md#enumuicursortype) |  |
| `oldCursorType` | [`UICursorType`](types-2.md#enumuicursortype) |  |
| `oldCursorVirtualID` | `number` |  |

Flags: `SynchronousEvent` · System: [Cursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CursorDocumentation.lua) ([C_Cursor](C_Cursor.md))

### CVAR_UPDATE

`CVAR_UPDATE`: `eventName, value`

| Payload | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `value` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### DAILY_RESET_INSTANCE_WELCOME

`DAILY_RESET_INSTANCE_WELCOME`: `mapname, timeLeft`

| Payload | Type | Notes |
|---|---|---|
| `mapname` | `cstring` |  |
| `timeLeft` | `number` |  |

Flags: `SynchronousEvent` · System: [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua) ([C_ChatInfo](C_ChatInfo.md))

### DAMAGE_METER_COMBAT_SESSION_UPDATED

`DAMAGE_METER_COMBAT_SESSION_UPDATED`: `type, sessionID`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`DamageMeterType`](types.md#enumdamagemetertype) |  |
| `sessionID` | `number` |  |

Flags: `UniqueEvent` · System: [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua) ([C_DamageMeter](C_DamageMeter.md))

### DAMAGE_METER_CURRENT_SESSION_UPDATED

`DAMAGE_METER_CURRENT_SESSION_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua) ([C_DamageMeter](C_DamageMeter.md))

### DAMAGE_METER_RESET

`DAMAGE_METER_RESET` (no payload)

Flags: `UniqueEvent` · System: [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua) ([C_DamageMeter](C_DamageMeter.md))

### DEBUG_MENU_TOGGLED

`DEBUG_MENU_TOGGLED` (no payload)

**Not in Blizzard's docs**

### DECLINE_NEIGHBORHOOD_INVITATION_RESPONSE

`DECLINE_NEIGHBORHOOD_INVITATION_RESPONSE`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### DELETE_ITEM_CONFIRM

`DELETE_ITEM_CONFIRM`: `itemName, qualityID, bonding, questWarn, itemGUID?`

| Payload | Type | Notes |
|---|---|---|
| `itemName` | `cstring` |  |
| `qualityID` | `number` |  |
| `bonding` | `number` |  |
| `questWarn` | `number` |  |
| `itemGUID` | `WOWGUID` | nilable |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### DELVE_ASSIST_ACTION

`DELVE_ASSIST_ACTION`: `data`

Signaled when an assist action occurs in a delve.

| Payload | Type | Notes |
|---|---|---|
| `data` | [`DelveAssistActionData`](types.md#delveassistactiondata) |  |

Flags: `SynchronousEvent` · System: [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua) ([C_DelvesUI](C_DelvesUI.md))

### DELVES_ACCOUNT_DATA_ELEMENT_CHANGED

`DELVES_ACCOUNT_DATA_ELEMENT_CHANGED` (no payload)

Signaled when player account data element(s) have changed. This drives curio ranks, and the UI should update when this is sent.

Flags: `SynchronousEvent` · System: [DelvesUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesUIDocumentation.lua) ([C_DelvesUI](C_DelvesUI.md))

### DIEL_CYCLE_CHANGED

`DIEL_CYCLE_CHANGED`: `isDayTime`

Signaled when the game time transitions between day and night.

| Payload | Type | Notes |
|---|---|---|
| `isDayTime` | `bool` |  |

Flags: `SynchronousEvent` · System: [DateAndTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DateAndTimeDocumentation.lua) ([C_DateAndTime](C_DateAndTime.md))

### DISABLE_DECLINE_GUILD_INVITE

`DISABLE_DECLINE_GUILD_INVITE` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### DISABLE_LOW_LEVEL_RAID

`DISABLE_LOW_LEVEL_RAID` (no payload)

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### DISABLE_TAXI_BENCHMARK

`DISABLE_TAXI_BENCHMARK` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### DISABLE_XP_GAIN

`DISABLE_XP_GAIN` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### DISCORD_GUILD_ACHIEVEMENT

`DISCORD_GUILD_ACHIEVEMENT`: `achievementID`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `SynchronousEvent` · System: [Discord](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordDocumentation.lua) ([C_Discord](C_Discord.md))

### DISCORD_GUILD_LOBBY_UPDATE

`DISCORD_GUILD_LOBBY_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Discord](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordDocumentation.lua) ([C_Discord](C_Discord.md))

### DISCORD_GUILD_SETTINGS_UPDATE

`DISCORD_GUILD_SETTINGS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Discord](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordDocumentation.lua) ([C_Discord](C_Discord.md))

### DISCORD_LINK_UPDATE

`DISCORD_LINK_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Discord](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordDocumentation.lua) ([C_Discord](C_Discord.md))

### DISCORD_SERVER_LIST_UPDATE

`DISCORD_SERVER_LIST_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Discord](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordDocumentation.lua) ([C_Discord](C_Discord.md))

### DISCORD_STATUS_UPDATE

`DISCORD_STATUS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [Discord](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordDocumentation.lua) ([C_Discord](C_Discord.md))

### DISPLAY_EVENT_TOAST_LINK

`DISPLAY_EVENT_TOAST_LINK`: `link`

| Payload | Type | Notes |
|---|---|---|
| `link` | `string` |  |

Flags: `SynchronousEvent` · System: [UIEventToastManagerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIEventToastManagerDocumentation.lua) ([C_EventToastManager](C_EventToastManager.md))

### DISPLAY_EVENT_TOASTS

`DISPLAY_EVENT_TOASTS` (no payload)

Flags: `SynchronousEvent` · System: [UIEventToastManagerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIEventToastManagerDocumentation.lua) ([C_EventToastManager](C_EventToastManager.md))

### DISPLAY_SIZE_CHANGED

`DISPLAY_SIZE_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### DUEL_FINISHED

`DUEL_FINISHED` (no payload)

Flags: `SynchronousEvent` · System: [DuelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DuelInfoDocumentation.lua)

### DUEL_INBOUNDS

`DUEL_INBOUNDS` (no payload)

Flags: `SynchronousEvent` · System: [DuelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DuelInfoDocumentation.lua)

### DUEL_OUTOFBOUNDS

`DUEL_OUTOFBOUNDS` (no payload)

Flags: `SynchronousEvent` · System: [DuelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DuelInfoDocumentation.lua)

### DUEL_REQUESTED

`DUEL_REQUESTED`: `playerName`

| Payload | Type | Notes |
|---|---|---|
| `playerName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [DuelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DuelInfoDocumentation.lua)

### DUEL_TO_THE_DEATH_REQUESTED

`DUEL_TO_THE_DEATH_REQUESTED`: `playerName`

| Payload | Type | Notes |
|---|---|---|
| `playerName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [DuelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DuelInfoDocumentation.lua)

### DYE_COLOR_CATEGORY_UPDATED

`DYE_COLOR_CATEGORY_UPDATED`: `dyeColorCategoryID`

| Payload | Type | Notes |
|---|---|---|
| `dyeColorCategoryID` | `number` |  |

Flags: `SynchronousEvent` · System: [DyeColorInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DyeColorInfoDocumentation.lua) ([C_DyeColor](C_DyeColor.md))

### DYE_COLOR_UPDATED

`DYE_COLOR_UPDATED`: `dyeColorID`

| Payload | Type | Notes |
|---|---|---|
| `dyeColorID` | `number` |  |

Flags: `SynchronousEvent` · System: [DyeColorInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DyeColorInfoDocumentation.lua) ([C_DyeColor](C_DyeColor.md))

### DYNAMIC_BUNDLE_PRICE_UPDATED

`DYNAMIC_BUNDLE_PRICE_UPDATED` (no payload)

**Not in Blizzard's docs**

### DYNAMIC_GOSSIP_POI_UPDATED

`DYNAMIC_GOSSIP_POI_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua) ([C_GossipInfo](C_GossipInfo.md))

### ECLIPSE_DIRECTION_CHANGE

`ECLIPSE_DIRECTION_CHANGE`: `direction`

| Payload | Type | Notes |
|---|---|---|
| `direction` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### EDIT_MODE_LAYOUTS_UPDATED

`EDIT_MODE_LAYOUTS_UPDATED`: `layoutInfo, reconcileLayouts`

| Payload | Type | Notes |
|---|---|---|
| `layoutInfo` | [`EditModeLayouts`](C_EditMode.md#editmodelayouts) |  |
| `reconcileLayouts` | `bool` |  |

Flags: `SynchronousEvent` · System: [EditModeManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerDocumentation.lua) ([C_EditMode](C_EditMode.md))

### EJ_DIFFICULTY_UPDATE

`EJ_DIFFICULTY_UPDATE`: `difficultyID`

| Payload | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

Flags: `SynchronousEvent` · System: [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua) ([C_EncounterJournal](C_EncounterJournal.md))

### EJ_LOOT_DATA_RECIEVED

`EJ_LOOT_DATA_RECIEVED`: `itemID?`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |

Flags: `SynchronousEvent` `UniqueEvent` · System: [EncounterJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalDocumentation.lua) ([C_EncounterJournal](C_EncounterJournal.md))

### ENABLE_DECLINE_GUILD_INVITE

`ENABLE_DECLINE_GUILD_INVITE` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### ENABLE_LOW_LEVEL_RAID

`ENABLE_LOW_LEVEL_RAID` (no payload)

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### ENABLE_TAXI_BENCHMARK

`ENABLE_TAXI_BENCHMARK` (no payload)

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### ENABLE_XP_GAIN

`ENABLE_XP_GAIN` (no payload)

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### ENCHANT_SPELL_COMPLETED

`ENCHANT_SPELL_COMPLETED`: `successful, enchantedItem?`

| Payload | Type | Notes |
|---|---|---|
| `successful` | `bool` |  |
| `enchantedItem` | `ItemLocation` (`ItemLocationMixin`) | nilable |

Flags: `SynchronousEvent` · System: [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua) ([C_Spell](C_Spell.md))

### ENCHANT_SPELL_SELECTED

`ENCHANT_SPELL_SELECTED` (no payload)

Flags: `SynchronousEvent` · System: [Spell](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDocumentation.lua) ([C_Spell](C_Spell.md))

### ENCOUNTER_END

`ENCOUNTER_END`: `encounterID, encounterName, difficultyID, groupSize, success, encounterUnitStatus`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `encounterName` | `cstring` |  |
| `difficultyID` | `number` |  |
| `groupSize` | `number` |  |
| `success` | `number` |  |
| `encounterUnitStatus` | `table`&lt;[`EncounterUnitStatus`](types.md#encounterunitstatus)&gt; | List of all boss units engaged during this encounter. |

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### ENCOUNTER_LOOT_RECEIVED

`ENCOUNTER_LOOT_RECEIVED`: `encounterID, itemID, itemLink, quantity, itemName, fileName`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `itemID` | `number` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `itemName` | `cstring` |  |
| `fileName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### ENCOUNTER_START

`ENCOUNTER_START`: `encounterID, encounterName, difficultyID, groupSize`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `encounterName` | `cstring` |  |
| `difficultyID` | `number` |  |
| `groupSize` | `number` |  |

Flags: `SynchronousEvent` · System: [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

### ENCOUNTER_STATE_CHANGED

`ENCOUNTER_STATE_CHANGED`: `isInProgress`

Signaled when the in-progress state of an encounter changes.

| Payload | Type | Notes |
|---|---|---|
| `isInProgress` | `bool` |  |

Flags: `SynchronousEvent` `CallbackEvent` · Forever (wowless): `callback` · System: [InstanceEncounter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceEncounterDocumentation.lua) ([C_InstanceEncounter](C_InstanceEncounter.md))

### ENCOUNTER_TIMELINE_EVENT_ADDED

`ENCOUNTER_TIMELINE_EVENT_ADDED`: `eventInfo`

Fired when an event has been added to the timeline.

| Payload | Type | Notes |
|---|---|---|
| `eventInfo` | [`EncounterTimelineEventInfo`](C_EncounterTimeline.md#encountertimelineeventinfo) |  |

Flags: `SecretWhenEncounterEvent` `SynchronousEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_EVENT_BLOCK_STATE_CHANGED

`ENCOUNTER_TIMELINE_EVENT_BLOCK_STATE_CHANGED`: `eventID`

Fired when an event has transitioned into or out of a 'blocked' status.

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `UniqueEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_EVENT_COLOR_CHANGED

`ENCOUNTER_TIMELINE_EVENT_COLOR_CHANGED`: `eventID`

Fired when an event has met a condition that should trigger a color change.

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `UniqueEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_EVENT_HIGHLIGHT

`ENCOUNTER_TIMELINE_EVENT_HIGHLIGHT`: `eventID`

Fired when an event has met a condition that should trigger its highlight glow animation.

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `UniqueEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_EVENT_REMOVED

`ENCOUNTER_TIMELINE_EVENT_REMOVED`: `eventID`

Fired when an event has been removed from the timeline. This is guaranteed to fire after an event has transitioned to a 'final' state such as Canceled or Finished, and will be delayed at least one game tick to allow for API queries to still access event data in OnUpdate scripts. This is fired post-removal of the event, and so queries using the supplied event ID will return nil.

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `UniqueEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_EVENT_STATE_CHANGED

`ENCOUNTER_TIMELINE_EVENT_STATE_CHANGED`: `eventID`

Fired when an event has changed state.

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `UniqueEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_EVENT_TRACK_CHANGED

`ENCOUNTER_TIMELINE_EVENT_TRACK_CHANGED`: `eventID`

Fired when an event has changed track, or has been re-ordered within its existing track.

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `UniqueEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_LAYOUT_UPDATED

`ENCOUNTER_TIMELINE_LAYOUT_UPDATED` (no payload)

Fired when the layout of tracks on the timeline has been updated. This can include changes to the minimum or maximum durations of tracks.

Flags: `SynchronousEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_STATE_UPDATED

`ENCOUNTER_TIMELINE_STATE_UPDATED` (no payload)

Signaled when conditions controlling the visibility of the encounter timeline are updated.

Flags: `UniqueEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_VIEW_ACTIVATED

`ENCOUNTER_TIMELINE_VIEW_ACTIVATED`: `viewType`

Fired when a new timeline view is being activated. This is fired after a full layout and timeline data update, allowing the UI to immediately query the API and get usable results.

| Payload | Type | Notes |
|---|---|---|
| `viewType` | [`EncounterTimelineViewType`](types.md#enumencountertimelineviewtype) |  |

Flags: `SynchronousEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_TIMELINE_VIEW_DEACTIVATED

`ENCOUNTER_TIMELINE_VIEW_DEACTIVATED`: `viewType`

Fired when the current timeline view is being deactivated. The UI should clear all stored timeline event data and release all frames back to pools during this event.

| Payload | Type | Notes |
|---|---|---|
| `viewType` | [`EncounterTimelineViewType`](types.md#enumencountertimelineviewtype) |  |

Flags: `SynchronousEvent` · System: [EncounterTimeline](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineDocumentation.lua) ([C_EncounterTimeline](C_EncounterTimeline.md))

### ENCOUNTER_WARNING

`ENCOUNTER_WARNING`: `encounterWarningInfo`

| Payload | Type | Notes |
|---|---|---|
| `encounterWarningInfo` | [`EncounterWarningInfo`](C_EncounterWarnings.md#encounterwarninginfo) |  |

Flags: `SynchronousEvent` · System: [EncounterWarnings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterWarningsDocumentation.lua) ([C_EncounterWarnings](C_EncounterWarnings.md))

### END_BOUND_TRADEABLE

`END_BOUND_TRADEABLE`: `reason`

| Payload | Type | Notes |
|---|---|---|
| `reason` | `cstring` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### ENTERED_DIFFERENT_INSTANCE_FROM_PARTY

`ENTERED_DIFFERENT_INSTANCE_FROM_PARTY` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### ENTITLEMENT_DELIVERED

`ENTITLEMENT_DELIVERED`: `entitlementType, textureID, name, payloadID?, showFancyToast`

| Payload | Type | Notes |
|---|---|---|
| `entitlementType` | [`WoWEntitlementType`](types-2.md#enumwowentitlementtype) |  |
| `textureID` | `number` |  |
| `name` | `string` |  |
| `payloadID` | `number` | nilable |
| `showFancyToast` | `bool` |  |

Flags: `SynchronousEvent` · System: [WowEntitlementInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowEntitlementInfoDocumentation.lua)

### EQUIP_BIND_CONFIRM

`EQUIP_BIND_CONFIRM`: `slot, itemLocation`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SynchronousEvent` · System: [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua) ([C_PaperDollInfo](C_PaperDollInfo.md))

### EQUIP_BIND_REFUNDABLE_CONFIRM

`EQUIP_BIND_REFUNDABLE_CONFIRM`: `slot, itemLocation`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### EQUIP_BIND_TRADEABLE_CONFIRM

`EQUIP_BIND_TRADEABLE_CONFIRM`: `slot, itemLocation`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### EQUIPMENT_SETS_CHANGED

`EQUIPMENT_SETS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [EquipmentSet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EquipmentManagerDocumentation.lua) ([C_EquipmentSet](C_EquipmentSet.md))

### EQUIPMENT_SWAP_FINISHED

`EQUIPMENT_SWAP_FINISHED`: `result, setID?`

| Payload | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
| `setID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [EquipmentSet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EquipmentManagerDocumentation.lua) ([C_EquipmentSet](C_EquipmentSet.md))

### EQUIPMENT_SWAP_PENDING

`EQUIPMENT_SWAP_PENDING` (no payload)

Flags: `SynchronousEvent` · System: [EquipmentSet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EquipmentManagerDocumentation.lua) ([C_EquipmentSet](C_EquipmentSet.md))

### EVENT_REALM_QUEUES_UPDATED

`EVENT_REALM_QUEUES_UPDATED`: `eventRealmQueues`

| Payload | Type | Notes |
|---|---|---|
| `eventRealmQueues` | [`EventRealmQueues`](types.md#enumeventrealmqueues) |  |

Flags: `SynchronousEvent` · System: [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua) ([C_GameRules](C_GameRules.md))

### EVENT_SCHEDULER_UPDATE

`EVENT_SCHEDULER_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [EventSchedulerUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EventSchedulerUIDocumentation.lua) ([C_EventScheduler](C_EventScheduler.md))

### EXPAND_BAG_BAR_CHANGED

`EXPAND_BAG_BAR_CHANGED`: `expandBagBar`

| Payload | Type | Notes |
|---|---|---|
| `expandBagBar` | `bool` |  |

Flags: `SynchronousEvent` · System: [Container](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContainerDocumentation.lua) ([C_Container](C_Container.md))

### EXPERIMENTAL_CVAR_CONFIRMATION_NEEDED

`EXPERIMENTAL_CVAR_CONFIRMATION_NEEDED` (no payload)

**Not in Blizzard's docs**

### EXTERNAL_EVENT_LAUNCH_URL_RESULT

`EXTERNAL_EVENT_LAUNCH_URL_RESULT`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SynchronousEvent` · System: [ExternalEventURL](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExternalEventURLDocumentation.lua) ([C_ExternalEventURL](C_ExternalEventURL.md))

### EXTERNAL_EVENT_URL_CHANGED

`EXTERNAL_EVENT_URL_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [ExternalEventURL](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExternalEventURLDocumentation.lua) ([C_ExternalEventURL](C_ExternalEventURL.md))

### EXTRA_BROWSE_INFO_RECEIVED

`EXTRA_BROWSE_INFO_RECEIVED`: `itemID`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent` · System: [AuctionHouse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseDocumentation.lua) ([C_AuctionHouse](C_AuctionHouse.md))

### FACTION_STANDING_CHANGED

`FACTION_STANDING_CHANGED`: `factionID, updatedStanding`

| Payload | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |
| `updatedStanding` | `number` |  |

Flags: `SynchronousEvent` · System: [ReputationInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReputationInfoDocumentation.lua) ([C_Reputation](C_Reputation.md))

### FIRST_FRAME_RENDERED

`FIRST_FRAME_RENDERED` (no payload)

Flags: `UniqueEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### FOG_OF_WAR_UPDATED

`FOG_OF_WAR_UPDATED` (no payload)

Flags: `UniqueEvent` · System: [FogOfWar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FogOfWarDocumentation.lua) ([C_FogOfWar](C_FogOfWar.md))

### FORBIDDEN_NAME_PLATE_CREATED

`FORBIDDEN_NAME_PLATE_CREATED`: `namePlateFrame`

| Payload | Type | Notes |
|---|---|---|
| `namePlateFrame` | `NamePlateFrame` |  |

Flags: `SynchronousEvent` · System: [NamePlateManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateManagerDocumentation.lua) ([C_NamePlateManager](C_NamePlateManager.md))

### FORBIDDEN_NAME_PLATE_UNIT_ADDED

`FORBIDDEN_NAME_PLATE_UNIT_ADDED`: `unitToken`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | [`UnitTokenType`](types-2.md#enumunittokentype) |  |

Flags: `SynchronousEvent` · System: [NamePlateManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateManagerDocumentation.lua) ([C_NamePlateManager](C_NamePlateManager.md))

### FORBIDDEN_NAME_PLATE_UNIT_REMOVED

`FORBIDDEN_NAME_PLATE_UNIT_REMOVED`: `unitToken`

| Payload | Type | Notes |
|---|---|---|
| `unitToken` | [`UnitTokenType`](types-2.md#enumunittokentype) |  |

Flags: `SynchronousEvent` · System: [NamePlateManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateManagerDocumentation.lua) ([C_NamePlateManager](C_NamePlateManager.md))

### FORCE_REFRESH_HOUSE_FINDER

`FORCE_REFRESH_HOUSE_FINDER` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### FRAME_MANAGER_UPDATE_ALL

`FRAME_MANAGER_UPDATE_ALL` (no payload)

Flags: `SynchronousEvent` · System: [UIFrameManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIFrameManagerDocumentation.lua) ([C_FrameManager](C_FrameManager.md))

### FRAME_MANAGER_UPDATE_FRAME

`FRAME_MANAGER_UPDATE_FRAME`: `type, show`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`UIFrameType`](C_FrameManager.md#enumuiframetype) |  |
| `show` | `bool` |  |

Flags: `SynchronousEvent` · System: [UIFrameManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIFrameManagerDocumentation.lua) ([C_FrameManager](C_FrameManager.md))

### FRAMESTACK_VISIBILITY_UPDATED

`FRAMESTACK_VISIBILITY_UPDATED` (no payload)

**Not in Blizzard's docs**

### FRIENDLIST_UPDATE

`FRIENDLIST_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua) ([C_FriendList](C_FriendList.md))

### FULLSCREEN_BROWSER_SPINNER_HIDE

`FULLSCREEN_BROWSER_SPINNER_HIDE` (no payload)

Flags: `SynchronousEvent` · System: [Browser](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BrowserDocumentation.lua) ([C_Browser](C_Browser.md))

### FULLSCREEN_BROWSER_SPINNER_SHOW

`FULLSCREEN_BROWSER_SPINNER_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [Browser](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BrowserDocumentation.lua) ([C_Browser](C_Browser.md))

### GAME_MODE_DISPLAY_INFO_UPDATED

`GAME_MODE_DISPLAY_INFO_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua) ([C_GameRules](C_GameRules.md))

### GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED

`GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED`: `gameModeRecordID, disabled`

| Payload | Type | Notes |
|---|---|---|
| `gameModeRecordID` | `number` |  |
| `disabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua) ([C_GameRules](C_GameRules.md))

### GAME_PAD_ACTIVE_CHANGED

`GAME_PAD_ACTIVE_CHANGED`: `isActive`

| Payload | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SynchronousEvent` · System: [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua) ([C_GamePad](C_GamePad.md))

### GAME_PAD_ALLOW_HOVER_EVENTS_WITH_FREE_LOOK_CHANGED

`GAME_PAD_ALLOW_HOVER_EVENTS_WITH_FREE_LOOK_CHANGED`: `enabled`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua) ([C_GamePad](C_GamePad.md))

### GAME_PAD_CONFIGS_CHANGED

`GAME_PAD_CONFIGS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua) ([C_GamePad](C_GamePad.md))

### GAME_PAD_CONNECTED

`GAME_PAD_CONNECTED` (no payload)

Flags: `SynchronousEvent` · System: [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua) ([C_GamePad](C_GamePad.md))

### GAME_PAD_DISCONNECTED

`GAME_PAD_DISCONNECTED` (no payload)

Flags: `SynchronousEvent` · System: [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua) ([C_GamePad](C_GamePad.md))

### GAME_PAD_POWER_CHANGED

`GAME_PAD_POWER_CHANGED`: `powerLevel`

| Payload | Type | Notes |
|---|---|---|
| `powerLevel` | [`GamePadPowerLevel`](types.md#enumgamepadpowerlevel) |  |

Flags: `SynchronousEvent` · System: [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua) ([C_GamePad](C_GamePad.md))

### GAME_RULES_CHANGED

`GAME_RULES_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [GameRules](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesDocumentation.lua) ([C_GameRules](C_GameRules.md))

### GAMEPAD_POSSESS_BAR_OVERRIDE_CHANGED

`GAMEPAD_POSSESS_BAR_OVERRIDE_CHANGED`: `oldOverride, newOverride`

| Payload | Type | Notes |
|---|---|---|
| `oldOverride` | [`GamepadPossessBarOverride`](C_GamepadUI.md#enumgamepadpossessbaroverride) |  |
| `newOverride` | [`GamepadPossessBarOverride`](C_GamepadUI.md#enumgamepadpossessbaroverride) |  |

Flags: `UniqueEvent` · System: [GamepadUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamepadUIDocumentation.lua) ([C_GamepadUI](C_GamepadUI.md))

### GAMEPAD_STANCE_BAR_OVERRIDE_CHANGED

`GAMEPAD_STANCE_BAR_OVERRIDE_CHANGED`: `oldOverride, newOverride`

| Payload | Type | Notes |
|---|---|---|
| `oldOverride` | [`GamepadStanceBarOverride`](C_GamepadUI.md#enumgamepadstancebaroverride) |  |
| `newOverride` | [`GamepadStanceBarOverride`](C_GamepadUI.md#enumgamepadstancebaroverride) |  |

Flags: `UniqueEvent` · System: [GamepadUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamepadUIDocumentation.lua) ([C_GamepadUI](C_GamepadUI.md))

### GARRISON_ARCHITECT_CLOSED

`GARRISON_ARCHITECT_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_ARCHITECT_OPENED

`GARRISON_ARCHITECT_OPENED`: `followerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_BUILDING_ACTIVATABLE

`GARRISON_BUILDING_ACTIVATABLE`: `buildingName, garrisonType`

| Payload | Type | Notes |
|---|---|---|
| `buildingName` | `cstring` |  |
| `garrisonType` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_BUILDING_ACTIVATED

`GARRISON_BUILDING_ACTIVATED`: `garrisonPlotInstanceID, garrisonBuildingID`

| Payload | Type | Notes |
|---|---|---|
| `garrisonPlotInstanceID` | `number` |  |
| `garrisonBuildingID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_BUILDING_ERROR

`GARRISON_BUILDING_ERROR` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_BUILDING_LIST_UPDATE

`GARRISON_BUILDING_LIST_UPDATE`: `categoryID`

| Payload | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_BUILDING_PLACED

`GARRISON_BUILDING_PLACED`: `garrisonPlotInstanceID, newPlacement`

| Payload | Type | Notes |
|---|---|---|
| `garrisonPlotInstanceID` | `number` |  |
| `newPlacement` | `bool` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_BUILDING_REMOVED

`GARRISON_BUILDING_REMOVED`: `garrPlotInstanceID, garrBuildingID`

| Payload | Type | Notes |
|---|---|---|
| `garrPlotInstanceID` | `number` |  |
| `garrBuildingID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_BUILDING_UPDATE

`GARRISON_BUILDING_UPDATE`: `garrisonBuildingID, garrPlotInstanceID?`

| Payload | Type | Notes |
|---|---|---|
| `garrisonBuildingID` | `number` |  |
| `garrPlotInstanceID` | `number` | nilable |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_FOLLOWER_ADDED

`GARRISON_FOLLOWER_ADDED`: `followerDbID, followerName, followerClassName, followerLevel, followerQuality, isUpgraded, textureKit, followerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `followerDbID` | `GarrisonFollower` |  |
| `followerName` | `cstring` |  |
| `followerClassName` | `cstring` |  |
| `followerLevel` | `number` |  |
| `followerQuality` | `number` |  |
| `isUpgraded` | `bool` |  |
| `textureKit` | `textureKit` |  |
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_FOLLOWER_CATEGORIES_UPDATED

`GARRISON_FOLLOWER_CATEGORIES_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_FOLLOWER_DURABILITY_CHANGED

`GARRISON_FOLLOWER_DURABILITY_CHANGED`: `garrFollowerTypeID, followerDbID, followerDurability`

| Payload | Type | Notes |
|---|---|---|
| `garrFollowerTypeID` | `number` |  |
| `followerDbID` | `GarrisonFollower` |  |
| `followerDurability` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_FOLLOWER_HEALED

`GARRISON_FOLLOWER_HEALED`: `followerID`

| Payload | Type | Notes |
|---|---|---|
| `followerID` | `GarrisonFollower` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_FOLLOWER_LIST_UPDATE

`GARRISON_FOLLOWER_LIST_UPDATE`: `followerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_FOLLOWER_REMOVED

`GARRISON_FOLLOWER_REMOVED`: `followerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_FOLLOWER_UPGRADED

`GARRISON_FOLLOWER_UPGRADED`: `followerDbID`

| Payload | Type | Notes |
|---|---|---|
| `followerDbID` | `GarrisonFollower` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_FOLLOWER_XP_CHANGED

`GARRISON_FOLLOWER_XP_CHANGED`: `garrFollowerTypeID, followerDbID, xpChange, oldFollowerXp, oldFollowerLevel, oldFollowerQuality`

| Payload | Type | Notes |
|---|---|---|
| `garrFollowerTypeID` | `number` |  |
| `followerDbID` | `GarrisonFollower` |  |
| `xpChange` | `number` |  |
| `oldFollowerXp` | `number` |  |
| `oldFollowerLevel` | `number` |  |
| `oldFollowerQuality` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_HIDE_LANDING_PAGE

`GARRISON_HIDE_LANDING_PAGE` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_INVASION_AVAILABLE

`GARRISON_INVASION_AVAILABLE` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_INVASION_UNAVAILABLE

`GARRISON_INVASION_UNAVAILABLE` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_LANDINGPAGE_SHIPMENTS

`GARRISON_LANDINGPAGE_SHIPMENTS` (no payload)

Flags: `SynchronousEvent` `UniqueEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_AREA_BONUS_ADDED

`GARRISON_MISSION_AREA_BONUS_ADDED`: `garrisonMissonBonusAbilityID`

| Payload | Type | Notes |
|---|---|---|
| `garrisonMissonBonusAbilityID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_BONUS_ROLL_COMPLETE

`GARRISON_MISSION_BONUS_ROLL_COMPLETE`: `missionID, success`

| Payload | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_BONUS_ROLL_LOOT

`GARRISON_MISSION_BONUS_ROLL_LOOT`: `itemID, quantity`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent` · System: [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua) ([C_Loot](C_Loot.md))

### GARRISON_MISSION_COMPLETE_RESPONSE

`GARRISON_MISSION_COMPLETE_RESPONSE`: `missionID, canComplete, success, bonusRollSuccess, followerDeaths, autoCombatResult?`

| Payload | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `canComplete` | `bool` |  |
| `success` | `bool` |  |
| `bonusRollSuccess` | `bool` |  |
| `followerDeaths` | `table`&lt;[`GarrisonFollowerDeathInfo`](C_Garrison.md#garrisonfollowerdeathinfo)&gt; |  |
| `autoCombatResult` | [`AutoCombatResult`](C_Garrison.md#autocombatresult) | nilable |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_FINISHED

`GARRISON_MISSION_FINISHED`: `followerTypeID, missionID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |
| `missionID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_LIST_UPDATE

`GARRISON_MISSION_LIST_UPDATE`: `garrFollowerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `garrFollowerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_NPC_CLOSED

`GARRISON_MISSION_NPC_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_NPC_OPENED

`GARRISON_MISSION_NPC_OPENED`: `followerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_REWARD_INFO

`GARRISON_MISSION_REWARD_INFO`: `missionID, followerDbID`

| Payload | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `followerDbID` | `GarrisonFollower` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MISSION_STARTED

`GARRISON_MISSION_STARTED`: `garrFollowerTypeID, missionID`

| Payload | Type | Notes |
|---|---|---|
| `garrFollowerTypeID` | `number` |  |
| `missionID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MONUMENT_CLOSE_UI

`GARRISON_MONUMENT_CLOSE_UI` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MONUMENT_LIST_LOADED

`GARRISON_MONUMENT_LIST_LOADED`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MONUMENT_REPLACED

`GARRISON_MONUMENT_REPLACED`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MONUMENT_SELECTED_TROPHY_ID_LOADED

`GARRISON_MONUMENT_SELECTED_TROPHY_ID_LOADED`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_MONUMENT_SHOW_UI

`GARRISON_MONUMENT_SHOW_UI` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_RANDOM_MISSION_ADDED

`GARRISON_RANDOM_MISSION_ADDED`: `followerTypeID, missionID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |
| `missionID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_RECALL_PORTAL_LAST_USED_TIME

`GARRISON_RECALL_PORTAL_LAST_USED_TIME`: `success, recallPortalLastUsedTime`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `recallPortalLastUsedTime` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_RECALL_PORTAL_USED

`GARRISON_RECALL_PORTAL_USED`: `success`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_RECRUIT_FOLLOWER_RESULT

`GARRISON_RECRUIT_FOLLOWER_RESULT` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_RECRUITMENT_FOLLOWERS_GENERATED

`GARRISON_RECRUITMENT_FOLLOWERS_GENERATED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_RECRUITMENT_NPC_CLOSED

`GARRISON_RECRUITMENT_NPC_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_RECRUITMENT_NPC_OPENED

`GARRISON_RECRUITMENT_NPC_OPENED`: `followerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_RECRUITMENT_READY

`GARRISON_RECRUITMENT_READY` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_SHIPMENT_RECEIVED

`GARRISON_SHIPMENT_RECEIVED` (no payload)

Flags: `UniqueEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_SHIPYARD_NPC_CLOSED

`GARRISON_SHIPYARD_NPC_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_SHIPYARD_NPC_OPENED

`GARRISON_SHIPYARD_NPC_OPENED`: `followerTypeID`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_SHOW_LANDING_PAGE

`GARRISON_SHOW_LANDING_PAGE` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_SPEC_GROUP_UPDATED

`GARRISON_SPEC_GROUP_UPDATED`: `garrTypeID, specID`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |
| `specID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_SPEC_GROUPS_CLEARED

`GARRISON_SPEC_GROUPS_CLEARED`: `garrTypeID`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_TALENT_COMPLETE

`GARRISON_TALENT_COMPLETE`: `garrTypeID, doAlert`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |
| `doAlert` | `bool` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_TALENT_EVENT_UPDATE

`GARRISON_TALENT_EVENT_UPDATE`: `eventType, eventID`

| Payload | Type | Notes |
|---|---|---|
| `eventType` | `number` |  |
| `eventID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_TALENT_NPC_CLOSED

`GARRISON_TALENT_NPC_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_TALENT_NPC_OPENED

`GARRISON_TALENT_NPC_OPENED`: `garrisonTypeID, garrisonTalentTreeID`

| Payload | Type | Notes |
|---|---|---|
| `garrisonTypeID` | `number` |  |
| `garrisonTalentTreeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_TALENT_RESEARCH_STARTED

`GARRISON_TALENT_RESEARCH_STARTED`: `garrTypeID, garrisonTalentTreeID, garrTalentID`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |
| `garrisonTalentTreeID` | `number` |  |
| `garrTalentID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_TALENT_UNLOCKS_RESULT

`GARRISON_TALENT_UNLOCKS_RESULT` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_TALENT_UPDATE

`GARRISON_TALENT_UPDATE`: `garrTypeID`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_TRADESKILL_NPC_CLOSED

`GARRISON_TRADESKILL_NPC_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_UPDATE

`GARRISON_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_UPGRADEABLE_RESULT

`GARRISON_UPGRADEABLE_RESULT`: `garrisonUpgradeable`

| Payload | Type | Notes |
|---|---|---|
| `garrisonUpgradeable` | `bool` |  |

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GARRISON_USE_PARTY_GARRISON_CHANGED

`GARRISON_USE_PARTY_GARRISON_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [GarrisonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonInfoDocumentation.lua) ([C_Garrison](C_Garrison.md))

### GDF_SIM_COMPLETE

`GDF_SIM_COMPLETE` (no payload)

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### GENERIC_ERROR

`GENERIC_ERROR`: `errorMessage`

| Payload | Type | Notes |
|---|---|---|
| `errorMessage` | `cstring` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### GENERIC_WIDGET_DISPLAY_SHOW

`GENERIC_WIDGET_DISPLAY_SHOW`: `info`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`GenericWidgetDisplayFrameInfo`](C_GenericWidgetDisplay.md#genericwidgetdisplayframeinfo) |  |

Flags: `SynchronousEvent` · System: [GenericWidgetDisplay](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIGenericWidgetDisplayDocumentation.lua) ([C_GenericWidgetDisplay](C_GenericWidgetDisplay.md))

### GET_ITEM_INFO_RECEIVED

`GET_ITEM_INFO_RECEIVED`: `itemID, success`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent` · System: [Item](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemDocumentation.lua) ([C_Item](C_Item.md))

### GLOBAL_MOUSE_DOWN

`GLOBAL_MOUSE_DOWN`: `button`

| Payload | Type | Notes |
|---|---|---|
| `button` | `cstring` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### GLOBAL_MOUSE_UP

`GLOBAL_MOUSE_UP`: `button`

| Payload | Type | Notes |
|---|---|---|
| `button` | `cstring` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### GLOBAL_REGION_MOUSE_DOWN

`GLOBAL_REGION_MOUSE_DOWN`: `region, button`

| Payload | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |
| `button` | `cstring` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### GLOBAL_REGION_MOUSE_UP

`GLOBAL_REGION_MOUSE_UP`: `region, button`

| Payload | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |
| `button` | `cstring` |  |

Flags: `SynchronousEvent` · System: [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua) ([C_System](C_System.md))

### GLUE_SCREENSHOT_FAILED

`GLUE_SCREENSHOT_FAILED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### GLUE_SCREENSHOT_STARTED

`GLUE_SCREENSHOT_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### GLUE_SCREENSHOT_SUCCEEDED

`GLUE_SCREENSHOT_SUCCEEDED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### GM_PLAYER_INFO

`GM_PLAYER_INFO`: `name, info`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `info` | `cstring` |  |

Flags: `SynchronousEvent` · System: [GMTicketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GMTicketInfoDocumentation.lua)

### GOSSIP_CLOSED

`GOSSIP_CLOSED`: `interactionIsContinuing`

| Payload | Type | Notes |
|---|---|---|
| `interactionIsContinuing` | `bool` |  |

Flags: `SynchronousEvent` · System: [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua) ([C_GossipInfo](C_GossipInfo.md))

### GOSSIP_CONFIRM

`GOSSIP_CONFIRM`: `gossipID, text, cost`

| Payload | Type | Notes |
|---|---|---|
| `gossipID` | `number` |  |
| `text` | `string` |  |
| `cost` | `WOWMONEY` |  |

Flags: `SynchronousEvent` · System: [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua) ([C_GossipInfo](C_GossipInfo.md))

### GOSSIP_CONFIRM_CANCEL

`GOSSIP_CONFIRM_CANCEL` (no payload)

Flags: `SynchronousEvent` · System: [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua) ([C_GossipInfo](C_GossipInfo.md))

### GOSSIP_ENTER_CODE

`GOSSIP_ENTER_CODE`: `gossipID`

| Payload | Type | Notes |
|---|---|---|
| `gossipID` | `number` |  |

Flags: `SynchronousEvent` · System: [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua) ([C_GossipInfo](C_GossipInfo.md))

### GOSSIP_OPTIONS_REFRESHED

`GOSSIP_OPTIONS_REFRESHED` (no payload)

Flags: `SynchronousEvent` · System: [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua) ([C_GossipInfo](C_GossipInfo.md))

### GOSSIP_SHOW

`GOSSIP_SHOW`: `uiTextureKit?`

| Payload | Type | Notes |
|---|---|---|
| `uiTextureKit` | `textureKit` | nilable |

Flags: `SynchronousEvent` · System: [GossipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipInfoDocumentation.lua) ([C_GossipInfo](C_GossipInfo.md))

### GROUP_BUFF_VISUAL_ALERTS_CHANGED

`GROUP_BUFF_VISUAL_ALERTS_CHANGED`: `visualAlerts`

The payload matches GetGroupBuffVisualAlerts, including linked rank spells.

| Payload | Type | Notes |
|---|---|---|
| `visualAlerts` | `table`&lt;[`GroupBuffVisualAlertInfo`](types-2.md#groupbuffvisualalertinfo)&gt; |  |

Flags: `SynchronousEvent` · System: [UnitAuras](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitAuraDocumentation.lua) ([C_UnitAuras](C_UnitAuras.md))

### GROUP_FORMED

`GROUP_FORMED`: `category, partyGUID`

| Payload | Type | Notes |
|---|---|---|
| `category` | `number` |  |
| `partyGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### GROUP_INVITE_CONFIRMATION

`GROUP_INVITE_CONFIRMATION` (no payload)

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### GROUP_JOINED

`GROUP_JOINED`: `category, partyGUID`

| Payload | Type | Notes |
|---|---|---|
| `category` | `number` |  |
| `partyGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### GROUP_LEFT

`GROUP_LEFT`: `category, partyGUID`

| Payload | Type | Notes |
|---|---|---|
| `category` | `number` |  |
| `partyGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### GROUP_ROSTER_UPDATE

`GROUP_ROSTER_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua) ([C_PartyInfo](C_PartyInfo.md))

### GUILD_CHALLENGE_COMPLETED

`GUILD_CHALLENGE_COMPLETED`: `challengeType, currentCount, maxCount, goldAwarded`

| Payload | Type | Notes |
|---|---|---|
| `challengeType` | `number` |  |
| `currentCount` | `number` |  |
| `maxCount` | `number` |  |
| `goldAwarded` | `number` |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_CHALLENGE_UPDATED

`GUILD_CHALLENGE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_EVENT_LOG_UPDATE

`GUILD_EVENT_LOG_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_INVITE_CANCEL

`GUILD_INVITE_CANCEL` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_INVITE_REQUEST

`GUILD_INVITE_REQUEST`: `inviter, guildName, guildAchievementPoints, oldGuildName, isNewGuild?, tabardInfo?`

| Payload | Type | Notes |
|---|---|---|
| `inviter` | `cstring` |  |
| `guildName` | `cstring` |  |
| `guildAchievementPoints` | `number` |  |
| `oldGuildName` | `cstring` |  |
| `isNewGuild` | `bool` | nilable |
| `tabardInfo` | [`GuildTabardInfo`](types-2.md#guildtabardinfo) | nilable |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_MOTD

`GUILD_MOTD`: `motdText`

| Payload | Type | Notes |
|---|---|---|
| `motdText` | `cstring` |  |

Flags: `SecretInChatMessagingLockdown` `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_NEWS_UPDATE

`GUILD_NEWS_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_PARTY_STATE_UPDATED

`GUILD_PARTY_STATE_UPDATED`: `inGuildParty`

| Payload | Type | Notes |
|---|---|---|
| `inGuildParty` | `bool` |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_PREFERRED_PLAY_SETTINGS_UPDATED

`GUILD_PREFERRED_PLAY_SETTINGS_UPDATED`: `status, preferredLocaleID, preferredDatacenterLocalityID, lastPreferredLocaleChangeDate, lastPreferredDatacenterLocalityChangeDate`

| Payload | Type | Notes |
|---|---|---|
| `status` | `PreferredPlaySettingsStatus` |  |
| `preferredLocaleID` | `number` |  |
| `preferredDatacenterLocalityID` | `number` |  |
| `lastPreferredLocaleChangeDate` | `time_t` |  |
| `lastPreferredDatacenterLocalityChangeDate` | `time_t` |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_RANKS_UPDATE

`GUILD_RANKS_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_RANKS_UPDATE_ACTIVE_PLAYER

`GUILD_RANKS_UPDATE_ACTIVE_PLAYER` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_RECIPE_KNOWN_BY_MEMBERS

`GUILD_RECIPE_KNOWN_BY_MEMBERS` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_REGISTRAR_CLOSED

`GUILD_REGISTRAR_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_REGISTRAR_SHOW

`GUILD_REGISTRAR_SHOW` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_RENAME_NAME_CHECK

`GUILD_RENAME_NAME_CHECK`: `desiredName, status, nameErrorToken?`

| Payload | Type | Notes |
|---|---|---|
| `desiredName` | `cstring` |  |
| `status` | [`GuildErrorType`](types.md#enumguilderrortype) |  |
| `nameErrorToken` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_RENAME_REFUND_RESULT

`GUILD_RENAME_REFUND_RESULT`: `guildName, status`

| Payload | Type | Notes |
|---|---|---|
| `guildName` | `cstring` |  |
| `status` | [`GuildErrorType`](types.md#enumguilderrortype) |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_RENAME_REQUIRED

`GUILD_RENAME_REQUIRED`: `flagSet`

| Payload | Type | Notes |
|---|---|---|
| `flagSet` | `bool` |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_RENAME_STATUS_UPDATE

`GUILD_RENAME_STATUS_UPDATE`: `status`

| Payload | Type | Notes |
|---|---|---|
| `status` | [`GuildRenameStatus`](C_GuildInfo.md#guildrenamestatus) |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_REWARDS_LIST

`GUILD_REWARDS_LIST` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_REWARDS_LIST_UPDATE

`GUILD_REWARDS_LIST_UPDATE` (no payload)

Flags: `UniqueEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_ROSTER_UPDATE

`GUILD_ROSTER_UPDATE`: `canRequestRosterUpdate`

| Payload | Type | Notes |
|---|---|---|
| `canRequestRosterUpdate` | `bool` |  |

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILD_TRADESKILL_UPDATE

`GUILD_TRADESKILL_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GUILDBANK_ITEM_LOCK_CHANGED

`GUILDBANK_ITEM_LOCK_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANK_TEXT_CHANGED

`GUILDBANK_TEXT_CHANGED`: `guildBankTab`

| Payload | Type | Notes |
|---|---|---|
| `guildBankTab` | `luaIndex` |  |

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANK_UPDATE_MONEY

`GUILDBANK_UPDATE_MONEY` (no payload)

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANK_UPDATE_TABS

`GUILDBANK_UPDATE_TABS` (no payload)

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANK_UPDATE_TEXT

`GUILDBANK_UPDATE_TEXT`: `guildBankTab`

| Payload | Type | Notes |
|---|---|---|
| `guildBankTab` | `number` |  |

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANK_UPDATE_WITHDRAWMONEY

`GUILDBANK_UPDATE_WITHDRAWMONEY` (no payload)

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANKBAGSLOTS_CHANGED

`GUILDBANKBAGSLOTS_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANKFRAME_CLOSED

`GUILDBANKFRAME_CLOSED` (no payload)

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANKFRAME_OPENED

`GUILDBANKFRAME_OPENED` (no payload)

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDBANKLOG_UPDATE

`GUILDBANKLOG_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [GuildBank](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildBankDocumentation.lua) ([C_GuildBank](C_GuildBank.md))

### GUILDTABARD_UPDATE

`GUILDTABARD_UPDATE` (no payload)

Flags: `SynchronousEvent` · System: [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua) ([C_GuildInfo](C_GuildInfo.md))

### GX_RESTARTED

`GX_RESTARTED` (no payload)

Flags: `SynchronousEvent` · System: [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua) ([C_VideoOptions](C_VideoOptions.md))

### HANDLE_UI_ACTION

`HANDLE_UI_ACTION`: `actionType`

| Payload | Type | Notes |
|---|---|---|
| `actionType` | [`UIActionType`](types-2.md#enumuiactiontype) |  |

Flags: `UniqueEvent` · System: [UIActionHandlerSystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIActionDocumentation.lua)

### HARDCORE_DEATHS

`HARDCORE_DEATHS`: `memberName`

| Payload | Type | Notes |
|---|---|---|
| `memberName` | `cstring` |  |

Flags: `SynchronousEvent` · System: [DeathAlert](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathAlertDocumentation.lua)

### HEARTHSTONE_BOUND

`HEARTHSTONE_BOUND` (no payload)

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### HEIRLOOM_UPGRADE_TARGETING_CHANGED

`HEIRLOOM_UPGRADE_TARGETING_CHANGED`: `pendingHeirloomUpgradeSpellcast`

| Payload | Type | Notes |
|---|---|---|
| `pendingHeirloomUpgradeSpellcast` | `bool` |  |

Flags: `SynchronousEvent` · System: [HeirloomInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HeirloomInfoDocumentation.lua) ([C_HeirloomInfo](C_HeirloomInfo.md))

### HEIRLOOMS_UPDATED

`HEIRLOOMS_UPDATED`: `itemID?, updateReason?, hideUntilLearned?`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |
| `updateReason` | `cstring` | nilable |
| `hideUntilLearned` | `bool` | nilable |

Flags: `SynchronousEvent` `UniqueEvent` · System: [HeirloomInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HeirloomInfoDocumentation.lua) ([C_HeirloomInfo](C_HeirloomInfo.md))

### HIDDEN_GROUP_BUFFS_CHANGED

`HIDDEN_GROUP_BUFFS_CHANGED`: `spellIDs`

The payload matches GetHiddenGroupBuffs, including linked rank spells.

| Payload | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

Flags: `SynchronousEvent` · System: [UnitAuras](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitAuraDocumentation.lua) ([C_UnitAuras](C_UnitAuras.md))

### HIDE_HYPERLINK_TOOLTIP

`HIDE_HYPERLINK_TOOLTIP` (no payload)

Flags: `SynchronousEvent` · System: [TooltipInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TooltipInfoDocumentation.lua) ([C_TooltipInfo](C_TooltipInfo.md))

### HIDE_SUBTITLE

`HIDE_SUBTITLE` (no payload)

Flags: `SynchronousEvent` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### HONOR_LEVEL_UPDATE

`HONOR_LEVEL_UPDATE`: `isHigherLevel`

| Payload | Type | Notes |
|---|---|---|
| `isHigherLevel` | `bool` |  |

Flags: `SynchronousEvent` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua) ([C_PvP](C_PvP.md))

### HONOR_XP_UPDATE

`HONOR_XP_UPDATE`: `unitTarget`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### HOUSE_DECOR_ADDED_TO_CHEST

`HOUSE_DECOR_ADDED_TO_CHEST`: `decorGUID, decorID`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `decorID` | `number` |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSE_EDITOR_AVAILABILITY_CHANGED

`HOUSE_EDITOR_AVAILABILITY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [HouseEditorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseEditorUIDocumentation.lua) ([C_HouseEditor](C_HouseEditor.md))

### HOUSE_EDITOR_MODE_CHANGE_FAILURE

`HOUSE_EDITOR_MODE_CHANGE_FAILURE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HouseEditorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseEditorUIDocumentation.lua) ([C_HouseEditor](C_HouseEditor.md))

### HOUSE_EDITOR_MODE_CHANGED

`HOUSE_EDITOR_MODE_CHANGED`: `currentEditMode`

| Payload | Type | Notes |
|---|---|---|
| `currentEditMode` | [`HouseEditorMode`](types.md#enumhouseeditormode) |  |

Flags: `SynchronousEvent` · System: [HouseEditorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseEditorUIDocumentation.lua) ([C_HouseEditor](C_HouseEditor.md))

### HOUSE_EXTERIOR_DECOR_HIDDEN_CHANGED

`HOUSE_EXTERIOR_DECOR_HIDDEN_CHANGED`: `isDecorHidden`

| Payload | Type | Notes |
|---|---|---|
| `isDecorHidden` | `bool` |  |

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSE_EXTERIOR_POSITION_FAILURE

`HOUSE_EXTERIOR_POSITION_FAILURE`: `housingResult`

| Payload | Type | Notes |
|---|---|---|
| `housingResult` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSE_EXTERIOR_POSITION_SUCCESS

`HOUSE_EXTERIOR_POSITION_SUCCESS` (no payload)

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSE_EXTERIOR_TYPE_UNLOCKED

`HOUSE_EXTERIOR_TYPE_UNLOCKED`: `fixtureID`

| Payload | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |

Flags: `UniqueEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSE_FINDER_NEIGHBORHOOD_DATA_RECIEVED

`HOUSE_FINDER_NEIGHBORHOOD_DATA_RECIEVED`: `neighborhoodPlots`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodPlots` | `table`&lt;[`NeighborhoodPlotMapInfo`](types-2.md#neighborhoodplotmapinfo)&gt; |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSE_INFO_UPDATED

`HOUSE_INFO_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSE_LEVEL_CHANGED

`HOUSE_LEVEL_CHANGED`: `newHouseLevelInfo?`

| Payload | Type | Notes |
|---|---|---|
| `newHouseLevelInfo` | [`HouseLevelInfo`](types-2.md#houselevelinfo) | nilable |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSE_LEVEL_FAVOR_UPDATED

`HOUSE_LEVEL_FAVOR_UPDATED`: `houseLevelFavor`

| Payload | Type | Notes |
|---|---|---|
| `houseLevelFavor` | [`HouseLevelFavor`](types-2.md#houselevelfavor) |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSE_PLOT_ENTERED

`HOUSE_PLOT_ENTERED` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSE_PLOT_EXITED

`HOUSE_PLOT_EXITED` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSE_RESERVATION_RESPONSE_RECIEVED

`HOUSE_RESERVATION_RESPONSE_RECIEVED`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSE_RESET_COMPLETED

`HOUSE_RESET_COMPLETED` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSE_RESET_FAILED

`HOUSE_RESET_FAILED`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSING_BASIC_MODE_HOVERED_TARGET_CHANGED

`HOUSING_BASIC_MODE_HOVERED_TARGET_CHANGED`: `hasHoveredTarget, targetType`

| Payload | Type | Notes |
|---|---|---|
| `hasHoveredTarget` | `bool` |  |
| `targetType` | [`HousingBasicModeTargetType`](C_HousingBasicMode.md#enumhousingbasicmodetargettype) |  |

Flags: `SynchronousEvent` · System: [HousingBasicModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBasicModeUIDocumentation.lua) ([C_HousingBasicMode](C_HousingBasicMode.md))

### HOUSING_BASIC_MODE_PLACEMENT_FLAGS_UPDATED

`HOUSING_BASIC_MODE_PLACEMENT_FLAGS_UPDATED`: `targetType, activeFlags`

| Payload | Type | Notes |
|---|---|---|
| `targetType` | [`HousingBasicModeTargetType`](C_HousingBasicMode.md#enumhousingbasicmodetargettype) |  |
| `activeFlags` | [`HousingDecorPlacementRestriction`](types.md#enumhousingdecorplacementrestriction) |  |

Flags: `SynchronousEvent` · System: [HousingBasicModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBasicModeUIDocumentation.lua) ([C_HousingBasicMode](C_HousingBasicMode.md))

### HOUSING_BASIC_MODE_SELECTED_TARGET_CHANGED

`HOUSING_BASIC_MODE_SELECTED_TARGET_CHANGED`: `hasSelectedTarget, targetType, isPreview`

| Payload | Type | Notes |
|---|---|---|
| `hasSelectedTarget` | `bool` |  |
| `targetType` | [`HousingBasicModeTargetType`](C_HousingBasicMode.md#enumhousingbasicmodetargettype) |  |
| `isPreview` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingBasicModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBasicModeUIDocumentation.lua) ([C_HousingBasicMode](C_HousingBasicMode.md))

### HOUSING_BLUEPRINT_COLLECTION_FAILURE

`HOUSING_BLUEPRINT_COLLECTION_FAILURE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_COLLECTION_RECEIVED

`HOUSING_BLUEPRINT_COLLECTION_RECEIVED`: `collection`

| Payload | Type | Notes |
|---|---|---|
| `collection` | [`HousingBlueprintCollection`](types-2.md#housingblueprintcollection) |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_CONTENTS_FAILURE

`HOUSING_BLUEPRINT_CONTENTS_FAILURE`: `blueprintShareCode, result`

| Payload | Type | Notes |
|---|---|---|
| `blueprintShareCode` | `string` |  |
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_CONTENTS_RECEIVED

`HOUSING_BLUEPRINT_CONTENTS_RECEIVED`: `contentInfo`

| Payload | Type | Notes |
|---|---|---|
| `contentInfo` | [`HousingBlueprintContentInfo`](types-2.md#housingblueprintcontentinfo) |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_DELETE_FAILURE

`HOUSING_BLUEPRINT_DELETE_FAILURE`: `blueprintID, result`

| Payload | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_DELETE_SUCCESS

`HOUSING_BLUEPRINT_DELETE_SUCCESS`: `blueprintID`

| Payload | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_EXPORT_FAILURE

`HOUSING_BLUEPRINT_EXPORT_FAILURE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_EXPORT_SUCCESS

`HOUSING_BLUEPRINT_EXPORT_SUCCESS`: `blueprintShareCode`

| Payload | Type | Notes |
|---|---|---|
| `blueprintShareCode` | `string` |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_IMPORT_FAILURE

`HOUSING_BLUEPRINT_IMPORT_FAILURE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_IMPORT_STARTED

`HOUSING_BLUEPRINT_IMPORT_STARTED` (no payload)

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_IMPORT_SUCCESS

`HOUSING_BLUEPRINT_IMPORT_SUCCESS` (no payload)

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_RENAME_FAILURE

`HOUSING_BLUEPRINT_RENAME_FAILURE`: `blueprintID, result`

| Payload | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINT_RENAME_SUCCESS

`HOUSING_BLUEPRINT_RENAME_SUCCESS`: `blueprintID, name`

| Payload | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `name` | `string` |  |

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_BLUEPRINTS_AVAILABILITY_CHANGED

`HOUSING_BLUEPRINTS_AVAILABILITY_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua) ([C_HousingBlueprint](C_HousingBlueprint.md))

### HOUSING_CATALOG_CATEGORY_UPDATED

`HOUSING_CATALOG_CATEGORY_UPDATED`: `categoryID`

| Payload | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

Flags: `UniqueEvent` · System: [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua) ([C_HousingCatalog](C_HousingCatalog.md))

### HOUSING_CATALOG_SUBCATEGORY_UPDATED

`HOUSING_CATALOG_SUBCATEGORY_UPDATED`: `subcategoryID`

| Payload | Type | Notes |
|---|---|---|
| `subcategoryID` | `number` |  |

Flags: `UniqueEvent` · System: [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua) ([C_HousingCatalog](C_HousingCatalog.md))

### HOUSING_CLEANUP_MODE_HOVERED_TARGET_CHANGED

`HOUSING_CLEANUP_MODE_HOVERED_TARGET_CHANGED`: `hasHoveredTarget, targetType`

| Payload | Type | Notes |
|---|---|---|
| `hasHoveredTarget` | `bool` |  |
| `targetType` | [`HousingCleanupModeTargetType`](C_HousingCleanupMode.md#enumhousingcleanupmodetargettype) |  |

Flags: `SynchronousEvent` · System: [HousingCleanupModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCleanupModeUIDocumentation.lua) ([C_HousingCleanupMode](C_HousingCleanupMode.md))

### HOUSING_CLEANUP_MODE_TARGET_SELECTED

`HOUSING_CLEANUP_MODE_TARGET_SELECTED` (no payload)

Flags: `SynchronousEvent` · System: [HousingCleanupModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCleanupModeUIDocumentation.lua) ([C_HousingCleanupMode](C_HousingCleanupMode.md))

### HOUSING_CORE_FIXTURE_CHANGED

`HOUSING_CORE_FIXTURE_CHANGED`: `coreFixtureType`

| Payload | Type | Notes |
|---|---|---|
| `coreFixtureType` | [`HousingFixtureType`](types.md#enumhousingfixturetype) |  |

Flags: `UniqueEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_CUSTOMIZE_MODE_HOVERED_TARGET_CHANGED

`HOUSING_CUSTOMIZE_MODE_HOVERED_TARGET_CHANGED`: `hasHoveredTarget, targetType`

| Payload | Type | Notes |
|---|---|---|
| `hasHoveredTarget` | `bool` |  |
| `targetType` | [`HousingCustomizeModeTargetType`](C_HousingCustomizeMode.md#enumhousingcustomizemodetargettype) |  |

Flags: `SynchronousEvent` · System: [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua) ([C_HousingCustomizeMode](C_HousingCustomizeMode.md))

### HOUSING_CUSTOMIZE_MODE_SELECTED_TARGET_CHANGED

`HOUSING_CUSTOMIZE_MODE_SELECTED_TARGET_CHANGED`: `hasSelectedTarget, targetType`

| Payload | Type | Notes |
|---|---|---|
| `hasSelectedTarget` | `bool` |  |
| `targetType` | [`HousingCustomizeModeTargetType`](C_HousingCustomizeMode.md#enumhousingcustomizemodetargettype) |  |

Flags: `SynchronousEvent` · System: [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua) ([C_HousingCustomizeMode](C_HousingCustomizeMode.md))

### HOUSING_DECOR_ADD_TO_PREVIEW_LIST

`HOUSING_DECOR_ADD_TO_PREVIEW_LIST`: `previewItemData`

| Payload | Type | Notes |
|---|---|---|
| `previewItemData` | [`HousingPreviewItemData`](C_HousingCatalog.md#housingpreviewitemdata) |  |

Flags: `SynchronousEvent` · System: [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua) ([C_HousingCatalog](C_HousingCatalog.md))

### HOUSING_DECOR_CUSTOMIZATION_CHANGED

`HOUSING_DECOR_CUSTOMIZATION_CHANGED`: `decorGUID`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua) ([C_HousingCustomizeMode](C_HousingCustomizeMode.md))

### HOUSING_DECOR_DYE_FAILURE

`HOUSING_DECOR_DYE_FAILURE`: `decorGUID, housingResult`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `housingResult` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua) ([C_HousingCustomizeMode](C_HousingCustomizeMode.md))

### HOUSING_DECOR_FREE_PLACE_STATUS_CHANGED

`HOUSING_DECOR_FREE_PLACE_STATUS_CHANGED`: `isFreePlaceEnabled`

| Payload | Type | Notes |
|---|---|---|
| `isFreePlaceEnabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingBasicModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBasicModeUIDocumentation.lua) ([C_HousingBasicMode](C_HousingBasicMode.md))

### HOUSING_DECOR_GRID_SNAP_OCCURRED

`HOUSING_DECOR_GRID_SNAP_OCCURRED` (no payload)

Flags: `SynchronousEvent` · System: [HousingBasicModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBasicModeUIDocumentation.lua) ([C_HousingBasicMode](C_HousingBasicMode.md))

### HOUSING_DECOR_GRID_SNAP_STATUS_CHANGED

`HOUSING_DECOR_GRID_SNAP_STATUS_CHANGED`: `isGridSnapEnabled`

| Payload | Type | Notes |
|---|---|---|
| `isGridSnapEnabled` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingBasicModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBasicModeUIDocumentation.lua) ([C_HousingBasicMode](C_HousingBasicMode.md))

### HOUSING_DECOR_GRID_VISIBILITY_STATUS_CHANGED

`HOUSING_DECOR_GRID_VISIBILITY_STATUS_CHANGED`: `isGridVisible`

| Payload | Type | Notes |
|---|---|---|
| `isGridVisible` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSING_DECOR_PLACE_FAILURE

`HOUSING_DECOR_PLACE_FAILURE`: `housingResult`

| Payload | Type | Notes |
|---|---|---|
| `housingResult` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSING_DECOR_PLACE_SUCCESS

`HOUSING_DECOR_PLACE_SUCCESS`: `decorGUID, size, isNew, isPreview`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `size` | [`HousingCatalogEntrySize`](types.md#enumhousingcatalogentrysize) |  |
| `isNew` | `bool` | Will be true if the decor is newly placed from storage, false if it was already placed and just moved |
| `isPreview` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSING_DECOR_PRECISION_MANIPULATION_EVENT

`HOUSING_DECOR_PRECISION_MANIPULATION_EVENT`: `event`

| Payload | Type | Notes |
|---|---|---|
| `event` | [`TransformManipulatorEvent`](types-2.md#enumtransformmanipulatorevent) |  |

Flags: `SynchronousEvent` · System: [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua) ([C_HousingExpertMode](C_HousingExpertMode.md))

### HOUSING_DECOR_PRECISION_MANIPULATION_STATUS_CHANGED

`HOUSING_DECOR_PRECISION_MANIPULATION_STATUS_CHANGED`: `isManipulatingSelection`

| Payload | Type | Notes |
|---|---|---|
| `isManipulatingSelection` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua) ([C_HousingExpertMode](C_HousingExpertMode.md))

### HOUSING_DECOR_PRECISION_SUBMODE_CHANGED

`HOUSING_DECOR_PRECISION_SUBMODE_CHANGED`: `activeSubmode?`

| Payload | Type | Notes |
|---|---|---|
| `activeSubmode` | [`HousingPrecisionSubmode`](C_HousingExpertMode.md#enumhousingprecisionsubmode) | nilable |

Flags: `SynchronousEvent` · System: [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua) ([C_HousingExpertMode](C_HousingExpertMode.md))

### HOUSING_DECOR_PREVIEW_LIST_REMOVE_FROM_WORLD

`HOUSING_DECOR_PREVIEW_LIST_REMOVE_FROM_WORLD`: `decorGUID`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua) ([C_HousingCatalog](C_HousingCatalog.md))

### HOUSING_DECOR_PREVIEW_LIST_UPDATED

`HOUSING_DECOR_PREVIEW_LIST_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [HousingCatalogUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogUIDocumentation.lua) ([C_HousingCatalog](C_HousingCatalog.md))

### HOUSING_DECOR_PREVIEW_STATE_CHANGED

`HOUSING_DECOR_PREVIEW_STATE_CHANGED`: `isPreviewState`

| Payload | Type | Notes |
|---|---|---|
| `isPreviewState` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSING_DECOR_REMOVED

`HOUSING_DECOR_REMOVED`: `decorGUID`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSING_DECOR_SELECT_RESPONSE

`HOUSING_DECOR_SELECT_RESPONSE`: `result`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))

### HOUSING_EXPERT_MODE_HOVERED_TARGET_CHANGED

`HOUSING_EXPERT_MODE_HOVERED_TARGET_CHANGED`: `hasHoveredTarget, targetType`

| Payload | Type | Notes |
|---|---|---|
| `hasHoveredTarget` | `bool` |  |
| `targetType` | [`HousingExpertModeTargetType`](C_HousingExpertMode.md#enumhousingexpertmodetargettype) |  |

Flags: `SynchronousEvent` · System: [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua) ([C_HousingExpertMode](C_HousingExpertMode.md))

### HOUSING_EXPERT_MODE_PLACEMENT_FLAGS_UPDATED

`HOUSING_EXPERT_MODE_PLACEMENT_FLAGS_UPDATED`: `targetType, activeFlags`

| Payload | Type | Notes |
|---|---|---|
| `targetType` | [`HousingExpertModeTargetType`](C_HousingExpertMode.md#enumhousingexpertmodetargettype) |  |
| `activeFlags` | [`HousingDecorPlacementRestriction`](types.md#enumhousingdecorplacementrestriction) |  |

Flags: `SynchronousEvent` · System: [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua) ([C_HousingExpertMode](C_HousingExpertMode.md))

### HOUSING_EXPERT_MODE_SELECTED_TARGET_CHANGED

`HOUSING_EXPERT_MODE_SELECTED_TARGET_CHANGED`: `hasSelectedTarget, targetType`

| Payload | Type | Notes |
|---|---|---|
| `hasSelectedTarget` | `bool` |  |
| `targetType` | [`HousingExpertModeTargetType`](C_HousingExpertMode.md#enumhousingexpertmodetargettype) |  |

Flags: `SynchronousEvent` · System: [HousingExpertModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingExpertModeUIDocumentation.lua) ([C_HousingExpertMode](C_HousingExpertMode.md))

### HOUSING_FIXTURE_HOVER_CHANGED

`HOUSING_FIXTURE_HOVER_CHANGED`: `anyHovered`

| Payload | Type | Notes |
|---|---|---|
| `anyHovered` | `bool` |  |

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_FIXTURE_POINT_FRAME_ADDED

`HOUSING_FIXTURE_POINT_FRAME_ADDED`: `pointFrame`

| Payload | Type | Notes |
|---|---|---|
| `pointFrame` | `HousingFixturePointFrame` |  |

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_FIXTURE_POINT_FRAME_RELEASED

`HOUSING_FIXTURE_POINT_FRAME_RELEASED`: `pointFrame`

| Payload | Type | Notes |
|---|---|---|
| `pointFrame` | `HousingFixturePointFrame` |  |

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_FIXTURE_POINT_FRAMES_RELEASED

`HOUSING_FIXTURE_POINT_FRAMES_RELEASED` (no payload)

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_FIXTURE_POINT_SELECTION_CHANGED

`HOUSING_FIXTURE_POINT_SELECTION_CHANGED`: `hasSelection`

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |

Flags: `SynchronousEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_FIXTURE_UNLOCKED

`HOUSING_FIXTURE_UNLOCKED`: `fixtureID`

| Payload | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |

Flags: `UniqueEvent` · System: [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua) ([C_HouseExterior](C_HouseExterior.md))

### HOUSING_INSPECT_MODE_DECOR_HOVERED_CHANGED

`HOUSING_INSPECT_MODE_DECOR_HOVERED_CHANGED` (no payload)

Flags: `SynchronousEvent` · System: [HousingInspectModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingInspectModeUIDocumentation.lua) ([C_HousingInspectMode](C_HousingInspectMode.md))

### HOUSING_INSPECT_MODE_STATE_UPDATED

`HOUSING_INSPECT_MODE_STATE_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [HousingInspectModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingInspectModeUIDocumentation.lua) ([C_HousingInspectMode](C_HousingInspectMode.md))

### HOUSING_LAYOUT_DOOR_SELECTED

`HOUSING_LAYOUT_DOOR_SELECTED`: `roomGUID, componentID`

Fired when one of the door nodes of an already placed room has been selected

| Payload | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_DOOR_SELECTION_CHANGED

`HOUSING_LAYOUT_DOOR_SELECTION_CHANGED`: `hasSelection`

Fired when one of the door nodes of an already placed room has been selected or deselected

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_DRAG_TARGET_CHANGED

`HOUSING_LAYOUT_DRAG_TARGET_CHANGED`: `isDraggingRoom`

Fired when an already placed room has either started or stopped being dragged

| Payload | Type | Notes |
|---|---|---|
| `isDraggingRoom` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_FLOORPLAN_SELECTION_CHANGED

`HOUSING_LAYOUT_FLOORPLAN_SELECTION_CHANGED`: `hasSelection, roomID, blueprintShareCode?`

Fired when a room option in the House Chest has been selected or deselected

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |
| `roomID` | `number` |  |
| `blueprintShareCode` | `cstring` | nilable |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_OCCUPIED_FLOOR_RANGE_CHANGED

`HOUSING_LAYOUT_OCCUPIED_FLOOR_RANGE_CHANGED`: `lowestFloor, highestFloor`

| Payload | Type | Notes |
|---|---|---|
| `lowestFloor` | `number` |  |
| `highestFloor` | `number` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_PIN_FRAME_ADDED

`HOUSING_LAYOUT_PIN_FRAME_ADDED`: `pinFrame`

| Payload | Type | Notes |
|---|---|---|
| `pinFrame` | `HousingLayoutPinFrame` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_PIN_FRAME_RELEASED

`HOUSING_LAYOUT_PIN_FRAME_RELEASED`: `pinFrame`

| Payload | Type | Notes |
|---|---|---|
| `pinFrame` | `HousingLayoutPinFrame` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_PIN_FRAMES_RELEASED

`HOUSING_LAYOUT_PIN_FRAMES_RELEASED` (no payload)

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_ROOM_COMPONENT_THEME_SET_CHANGED

`HOUSING_LAYOUT_ROOM_COMPONENT_THEME_SET_CHANGED`: `roomGUID, componentID, newThemeSet, result`

| Payload | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `newThemeSet` | `number` |  |
| `result` | [`HousingResult`](types.md#enumhousingresult) |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_ROOM_MOVE_INVALID

`HOUSING_LAYOUT_ROOM_MOVE_INVALID` (no payload)

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_ROOM_MOVED

`HOUSING_LAYOUT_ROOM_MOVED` (no payload)

Fired when a previously placed room has been moved to a different position or rotation

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_ROOM_RECEIVED

`HOUSING_LAYOUT_ROOM_RECEIVED`: `playAddedSound`

Fired when info for a newly placed room has been recieved while in Layout Mode

| Payload | Type | Notes |
|---|---|---|
| `playAddedSound` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_ROOM_REMOVED

`HOUSING_LAYOUT_ROOM_REMOVED` (no payload)

Fired when a previously placed room has been removed while in Layout Mode

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_ROOM_RETURNED

`HOUSING_LAYOUT_ROOM_RETURNED` (no payload)

Fired when a room that was being dragged is let go of without being placed, and is returned to the House Chest

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_ROOM_SELECTION_CHANGED

`HOUSING_LAYOUT_ROOM_SELECTION_CHANGED`: `hasSelection`

Fired when an already placed room has been selected or deselected

| Payload | Type | Notes |
|---|---|---|
| `hasSelection` | `bool` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_ROOM_SNAPPED

`HOUSING_LAYOUT_ROOM_SNAPPED` (no payload)

Fired when a room being dragged has been snapped to a particular door connection

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_LAYOUT_VIEWED_FLOOR_CHANGED

`HOUSING_LAYOUT_VIEWED_FLOOR_CHANGED`: `floor`

| Payload | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

Flags: `SynchronousEvent` · System: [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua) ([C_HousingLayout](C_HousingLayout.md))

### HOUSING_MARKET_AVAILABILITY_UPDATED

`HOUSING_MARKET_AVAILABILITY_UPDATED` (no payload)

Flags: `SynchronousEvent` · System: [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua) ([C_Housing](C_Housing.md))

### HOUSING_NEW_DECOR_PLACE_COMPLETE

`HOUSING_NEW_DECOR_PLACE_COMPLETE`: `decorGUID`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent` · System: [HousingDecorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorUIDocumentation.lua) ([C_HousingDecor](C_HousingDecor.md))
