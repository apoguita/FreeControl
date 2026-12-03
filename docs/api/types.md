# Shared types (part 1 of 2)

[API index](README.md) · Parts: **1** · [2](types-2.md)

Enumerations, structures, constants and callback types from Blizzard's docs that do not belong to a namespace page (shared tables, and those of global-function systems). Types used only by functions Forever lacks are included too: these come from Blizzard's docs, not from Forever.

### ActionUsableState

Structure · from [ActionBarSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ActionBarSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |
| `usable` | `bool` |  |
| `noMana` | `bool` |  |

### AddonMessageParams

Structure · from [ChatSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring` | nilable; ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring` | nilable; Only applies for targeted channels |

### AddPrivateAuraAnchorArgs

Structure · from [UnitConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitConstantsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `unitToken` | `cstring` |  |
| `auraIndex` | `number` |  |
| `parent` | `SimpleFrame` |  |
| `showCooldownFrame` | `bool` | default `false` |
| `showCooldownEdge` | `bool` | default `false` |
| `showCountdownNumbers` | `bool` | default `false` |
| `showDispelIcon` | `bool` | default `false` |
| `isContainer` | `bool` | default `false` |
| `iconInfo` | [`PrivateAuraIconInfo`](types-2.md#privateauraiconinfo) | nilable |
| `durationAnchor` | [`AnchorBinding`](#anchorbinding) | nilable |

### AnchorBinding

Structure · from [UISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### AppearanceSourceInfo

Structure · from [AppearanceSourceDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AppearanceSourceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `sourceID` | `number` |  |
| `isCollected` | `bool` |  |
| `itemID` | `number` |  |
| `itemModID` | `number` |  |
| `invType` | `luaIndex` | default `0` |
| `categoryID` | [`TransmogCollectionType`](types-2.md#enumtransmogcollectiontype) | default `"None"` |
| `playerCanCollect` | `bool` |  |
| `isValidSourceForPlayer` | `bool` |  |
| `canDisplayOnPlayer` | `bool` |  |
| `inventorySlot` | `number` | nilable |
| `sourceType` | `luaIndex` | nilable |
| `name` | `string` | nilable |
| `quality` | `number` | nilable |
| `useError` | `string` | nilable |
| `useErrorType` | [`TransmogUseErrorType`](types-2.md#enumtransmoguseerrortype) | nilable |
| `meetsTransmogPlayerCondition` | `bool` | nilable |
| `isHideVisual` | `bool` | nilable |
| `isValidForEquippedItem` | `bool` | nilable |

### BountyInfo

Structure · from [BountySharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BountySharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `factionID` | `number` |  |
| `icon` | `fileID` |  |
| `numObjectives` | `number` |  |
| `turninRequirementText` | `cstring` | nilable |

### CalendarTime

Structure · from [TimeDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TimeDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `monthDay` | `luaIndex` |  |
| `month` | `luaIndex` |  |
| `weekday` | `luaIndex` |  |
| `year` | `number` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |

### CharacterAlternateFormData

Structure · from [PlayerInfoSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerInfoSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |
| `name` | `cstring` |  |
| `fileName` | `cstring` |  |
| `createScreenIconAtlas` | `textureAtlas` |  |

### CharacterProperties

Structure · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

Unicode property values for the first code point in a string.

| Field | Type | Notes |
|---|---|---|
| `codePoint` | `number` | The Unicode code point tested for character properties. |
| `isAlphabetic` | `bool` | True if the code point is a letter character with general category L. |
| `isDigit` | `bool` | True if the code point is a digit character with general category Nd. |
| `isWhitespace` | `bool` | True if the code point has the Unicode White_Space property. |
| `generalCategory` | `string` | The short Unicode property value name for the code point's general category. |
| `scriptCode` | `string` | The short ISO 15924 script code for the code point's script. |
| `blockCode` | `string` | The short Unicode property value name for the code point's block. |

### CharCustomizationCategory

Structure · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `orderIndex` | `number` |  |
| `name` | `cstring` |  |
| `icon` | `textureAtlas` |  |
| `selectedIcon` | `textureAtlas` |  |
| `undressModel` | `bool` |  |
| `subcategory` | `bool` |  |
| `cameraZoomLevel` | `number` |  |
| `cameraDistanceOffset` | `number` |  |
| `spellShapeshiftFormID` | `number` | nilable |
| `chrModelID` | `number` | nilable |
| `options` | `table`&lt;[`CharCustomizationOption`](#charcustomizationoption)&gt; |  |
| `hasNewChoices` | `bool` |  |
| `needsNativeFormCategory` | `bool` |  |

### CharCustomizationChoice

Structure · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `ineligibleChoice` | `bool` |  |
| `isNew` | `bool` |  |
| `swatchColor1` | `colorRGB` (`ColorMixin`) | nilable |
| `swatchColor2` | `colorRGB` (`ColorMixin`) | nilable |
| `soundKit` | `number` | nilable |
| `isLocked` | `bool` |  |
| `lockedText` | `string` | nilable |

### CharCustomizationOption

Structure · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `orderIndex` | `number` |  |
| `optionType` | [`ChrCustomizationOptionType`](#enumchrcustomizationoptiontype) |  |
| `choices` | `table`&lt;[`CharCustomizationChoice`](#charcustomizationchoice)&gt; |  |
| `currentChoiceIndex` | `luaIndex` | nilable |
| `hasNewChoices` | `bool` |  |
| `isSound` | `bool` |  |

### ChatChannelInfo

Structure · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `shortcut` | `cstring` |  |
| `localID` | `number` |  |
| `instanceID` | `number` |  |
| `zoneChannelID` | `number` |  |
| `channelType` | [`PermanentChatChannelType`](#enumpermanentchatchanneltype) |  |

### ClickBindingInfo

Structure · from [ClickBindingsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClickBindingsConstantsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | [`ClickBindingType`](#enumclickbindingtype) |  |
| `actionID` | `number` | Base spellID for spell, macro index for macro, ClickBindingInteraction for interaction, spellID for PetAction |
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

### CombatLogEventInfo

Structure · from [CombatLogSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogSharedDocumentation.lua)

### CombatTextEventInfo

Structure · from [CombatTextSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatTextSharedDocumentation.lua)

### ConsoleCommandInfo

Structure · from [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `command` | `cstring` |  |
| `help` | `cstring` |  |
| `category` | [`ConsoleCategory`](#enumconsolecategory) |  |
| `commandType` | [`ConsoleCommandType`](#enumconsolecommandtype) |  |
| `scriptContents` | `cstring` |  |
| `scriptParameters` | `cstring` |  |

### Constants.AuctionConstants

Constants · from [AuctionHouseConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `DEFAULT_AUCTION_PRICE_MULTIPLIER` | `number` | `1.5` |

### Constants.CAAConstants

Constants · from [CombatAudioAlertConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `CAAEnabledDefault` | `bool` | `false` |
| `CAAVoiceDefault` | `number` | `0` |
| `CAASayCombatStartDefault` | `bool` | `true` |
| `CAASayCombatEndDefault` | `bool` | `true` |
| `CAAPlayerHealthPercentDefault` | `number` | `0` |
| `CAAPlayerHealthFormatDefault` | `number` | `1` |
| `CAAPulsePlayerHealthPercentDefault` | `number` | `0` |
| `CAATargetNameDefault` | `bool` | `true` |
| `CAATargetHealthPercentDefault` | `number` | `2` |
| `CAATargetHealthFormatDefault` | `number` | `3` |
| `CAATargetDeathBehaviorDefault` | `number` | `0` |
| `CAASayIfTargetedDefault` | `number` | `1` |
| `CAAPartyHealthPercentDefault` | `number` | `0` |
| `CAAPlayerCastModeDefault` | `number` | `0` |
| `CAAPlayerCastFormatDefault` | `number` | `4` |
| `CAATargetCastModeDefault` | `number` | `0` |
| `CAATargetCastFormatDefault` | `number` | `0` |
| `CAAInterruptCastDefault` | `number` | `0` |
| `CAAInterruptCastSuccessDefault` | `number` | `0` |
| `CAASayYourDebuffsDefault` | `bool` | `true` |
| `CAASayYourDebuffsFormatDefault` | `number` | `0` |
| `CAASayYourDebuffsMinDurationDefault` | `number` | `1.5` |
| `CAASayYourDebuffsMinDurationMin` | `number` | `0` |
| `CAASayYourDebuffsMinDurationMax` | `number` | `5` |
| `CAASayYourDebuffsMinDurationStep` | `number` | `0.5` |
| `CAADebuffSelfAlertDefault` | `number` | `0` |
| `CAAPlayerResourcePercentDefault` | `number` | `0` |
| `CAAPlayerResourceFormatDefault` | `number` | `1` |
| `CAAMinCastTimeMin` | `number` | `0` |
| `CAAMinCastTimeMax` | `number` | `5` |
| `CAAMinCastTimeDefault` | `number` | `1.5` |
| `CAAMinCastTimeStep` | `number` | `0.5` |
| `CAAThrottleMin` | `number` | `0` |
| `CAAThrottleMax` | `number` | `5` |
| `CAAThrottleDefault` | `number` | `0` |
| `CAAThrottleStep` | `number` | `0.5` |
| `CAAFrequencyMin` | `number` | `-10` |
| `CAAFrequencyMax` | `number` | `10` |
| `CAAFrequencyDefault` | `number` | `0` |
| `CAASampleTextThrottleTime` | `number` | `1` |
| `CAASamePercentThrottleTime` | `number` | `10` |

### Constants.CalendarGetEventTypeConstants

Constants · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `DEFAULT_CALENDAR_GET_EVENT_TYPE` | [`CalendarGetEventType`](#enumcalendargeteventtype) | `Enum.CalendarGetEventType.Get` |

### Constants.Callings

Constants · from [CovenantCallingsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantCallingsConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MaxCallings` | `number` | `3` |

### Constants.CatalogShopVirtualCurrencyConstants

Constants · from [CatalogShopConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CatalogShopConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `HEARTHSTEEL_VC_CURRENCY_CODE` | `cstring` | `"XVV"` |
| `TRADERS_TENDER_VC_CURRENCY_CODE` | `cstring` | `"XWP"` |

### Constants.CharCustomizationConstants

Constants · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `CHAR_CUSTOMIZE_CUSTOM_DISPLAY_OPTION_FIRST` | [`CharCustomizationType`](#enumcharcustomizationtype) | `"CustomOptionTattoo"` |
| `CHAR_CUSTOMIZE_CUSTOM_DISPLAY_OPTION_LAST` | [`CharCustomizationType`](#enumcharcustomizationtype) | `"CustomOptionTattooColor"` |
| `NUM_CUSTOM_DISPLAY` | `number` | `Constants.CharCustomizationConstants.CHAR_CUSTOMIZE_CUSTOM_DISPLAY_OPTION_LAST - Constants.CharCustomizationConstants.CHAR_CUSTOMIZE_CUSTOM_DISPLAY_OPTION_FIRST + 1` |
| `NAME_RESERVATION_DAYS` | `number` | `30` |

### Constants.ChatFrameConstants

Constants · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MaxChatWindows` | `number` | `10` |
| `MaxChatChannels` | `number` | `20` |
| `MaxCharacterNameBytes` | `number` | `FULLNAME_MAX_CHAR` |

### Constants.CombatLogMessageLimits

Constants · from [CombatLogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `CombatLogDefaultMessageLimit` | `number` | `300` |
| `CombatLogMaximumMessageLimit` | `number` | `1000` |

### Constants.CombatLogObjectMasks

Constants · from [CombatLogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `COMBATLOG_OBJECT_AFFILIATION_MASK` | [`CombatLogObject`](#enumcombatlogobject) | `15` |
| `COMBATLOG_OBJECT_REACTION_MASK` | [`CombatLogObject`](#enumcombatlogobject) | `240` |
| `COMBATLOG_OBJECT_CONTROL_MASK` | [`CombatLogObject`](#enumcombatlogobject) | `768` |
| `COMBATLOG_OBJECT_TYPE_MASK` | [`CombatLogObject`](#enumcombatlogobject) | `64512` |
| `COMBATLOG_OBJECT_SPECIAL_MASK` | [`CombatLogObject`](#enumcombatlogobject) | `4294901760` |

### Constants.CombatLogObjectTargetMasks

Constants · from [CombatLogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `COMBATLOG_OBJECT_RAID_TARGET_MASK` | [`CombatLogObjectTarget`](#enumcombatlogobjecttarget) | `255` |
| `COMBATLOG_OBJECT_RAID_MASK` | [`CombatLogObjectTarget`](#enumcombatlogobjecttarget) | `4294967295` |

### Constants.ContentTrackingConsts

Constants · from [ContentTrackingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingTypesDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MaxTrackedCollectableSources` | `number` | `15` |
| `MaxTrackedAchievements` | `number` | `10` |

### Constants.CooldownFrameDefaults

Constants · from [CooldownFrameConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownFrameConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `COOLDOWN_DEFAULT_COUNTDOWN_ABBREV_THRESHOLD_MS` | `number` | `120000` |
| `COOLDOWN_DEFAULT_COUNTDOWN_MILLISECOND_THRESHOLD_MS` | `number` | `0` |
| `COOLDOWN_DEFAULT_COUNTDOWN_MINIMUM_DURATION_MS` | `number` | `2000` |
| `COOLDOWN_DEFAULT_BLING_DURATION_MS` | `number` | `1000` |
| `COOLDOWN_DEFAULT_USE_AURA_DISPLAY_TIME` | `bool` | `false` |

### Constants.CooldownViewerUIConstants

Constants · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `COOLDOWN_VIEWER_LINKED_SPELLS_SIZE` | `number` | `4` |
| `COOLDOWN_VIEWER_CATEGORY_SET_SIZE` | `number` | `16` |
| `COOLDOWN_VIEWER_SPEC_AGNOSTIC_PARENT_ID` | `number` | `0` |
| `COOLDOWN_VIEWER_COMBAT_POTION_ICON_FID` | `number` | `134737` |
| `COOLDOWN_VIEWER_HEALTH_POTION_ICON_FID` | `number` | `134834` |
| `COOLDOWN_VIEWER_HEALTHSTONE_ICON_FID` | `number` | `538745` |

### Constants.CraftingOrderConsts

Constants · from [CraftingOrderUIConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MAX_CRAFTING_ORDER_FAVORITE_RECIPES` | `number` | `100` |
| `NPC_CRAFTING_ORDER_NUM_SUPPORTED_REWARDS` | `number` | `2` |

### Constants.CurrencyConsts

Constants · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `PLAYER_CURRENCY_CLIENT_FLAGS` | [`PlayerCurrencyFlagsDbFlags`](#enumplayercurrencyflagsdbflags) | `Enum.PlayerCurrencyFlagsDbFlags.InBackpack + Enum.PlayerCurrencyFlagsDbFlags.UnusedInUI` |
| `MAX_CURRENCY_QUANTITY` | `number` | `100000000` |
| `CONQUEST_ARENA_AND_BG_META_CURRENCY_ID` | `number` | `483` |
| `CONQUEST_RATED_BG_META_CURRENCY_ID` | `number` | `484` |
| `CONQUEST_ASHRAN_META_CURRENCY_ID` | `number` | `692` |
| `ACCOUNT_WIDE_HONOR_CURRENCY_ID` | `number` | `1585` |
| `ACCOUNT_WIDE_HONOR_LEVEL_CURRENCY_ID` | `number` | `1586` |
| `CONQUEST_CURRENCY_ID` | `number` | `1602` |
| `CONQUEST_POINTS_CURRENCY_ID` | `number` | `390` |
| `CONQUEST_ARENA_META_CURRENCY_ID` | `number` | `483` |
| `CONQUEST_BG_META_CURRENCY_ID` | `number` | `484` |
| `HONOR_CURRENCY_ID` | `number` | `1792` |
| `CLASSIC_HONOR_CURRENCY_ID` | `number` | `1901` |
| `ARTIFACT_KNOWLEDGE_CURRENCY_ID` | `number` | `1171` |
| `WAR_RESOURCES_CURRENCY_ID` | `number` | `1560` |
| `ECHOES_OF_NYALOTHA_CURRENCY_ID` | `number` | `1803` |
| `DRAGON_ISLES_SUPPLIES_CURRENCY_ID` | `number` | `2003` |
| `QUESTIONMARK_INV_ICON` | `number` | `134400` |
| `PVP_CURRENCY_CONQUEST_ALLIANCE_INV_ICON` | `number` | `463448` |
| `PVP_CURRENCY_CONQUEST_HORDE_INV_ICON` | `number` | `463449` |
| `PVP_CURRENCY_HONOR_ALLIANCE_INV_ICON` | `number` | `463450` |
| `PVP_CURRENCY_HONOR_HORDE_INV_ICON` | `number` | `463451` |
| `CURRENCY_ID_RENOWN` | `number` | `1822` |
| `CURRENCY_ID_RENOWN_KYRIAN` | `number` | `1829` |
| `CURRENCY_ID_RENOWN_VENTHYR` | `number` | `1830` |
| `CURRENCY_ID_RENOWN_NIGHT_FAE` | `number` | `1831` |
| `CURRENCY_ID_RENOWN_NECROLORD` | `number` | `1832` |
| `CURRENCY_ID_WILLING_SOUL` | `number` | `1810` |
| `CURRENCY_ID_RESERVOIR_ANIMA` | `number` | `1813` |
| `CURRENCY_ID_PERKS_PROGRAM_DISPLAY_INFO` | `number` | `2032` |
| `CURRENCY_ID_RENOWN_PVP_RANK` | `number` | `3473` |
| `CURRENCY_ID_RENOWN_LEGACY` | `number` | `3485` |
| `IMMEDIATE_CURRENCY_WALLET_ITEM_ID` | `number` | `276637` |
| `CURRENCY_WALLET_TYPE_WOWMONEY` | `number` | `0` |

### Constants.DeathRecapConsts

Constants · from [DeathRecapConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DeathRecapConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `SWING_DAMAGE_SPELL_ID` | `number` | `88163` |

### Constants.DelvesConsts

Constants · from [DelvesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `DELVES_MIN_PLAYER_LEVEL_CONTENT_TUNING_ID` | `number` | `2677` |
| `DELVES_NORMAL_KEY_CURRENCY_ID` | `number` | `3028` |
| `DELVES_COMPANION_INFO_SELECTION_CHARACTER_DATA_ELEMENT_ID` | `number` | `13` |
| `DELVES_COMPANION_TOOLTIP_WIDGET_SET_ID` | `number` | `1331` |
| `DELVES_COMPANION_BRANN_CREATURE_ID` | `number` | `210759` |
| `DELVES_COMPANION_VALEERA_CREATURE_ID` | `number` | `248567` |

### Constants.EditModeConsts

Constants · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `EditModeDefaultGridSpacing` | `number` | `100` |
| `EditModeMinGridSpacing` | `number` | `20` |
| `EditModeMaxGridSpacing` | `number` | `300` |
| `EditModeMaxLayoutsPerType` | `number` | `5` |

### Constants.EditModeLayoutConsts_Mainline

Constants · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `EditModeDefaultLayout` | [`EditModePresetLayouts`](#enumeditmodepresetlayouts) | `Enum.EditModePresetLayouts.Modern` |

### Constants.EncodingLimits

Constants · from [EncodingUtilConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncodingUtilConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `EncodingDecompressSizeLimit` | `size` | `104857600` |
| `EncodingStackSizeLimit` | `number` | `100` |

### Constants.EncounterTimelineEventConstants

Constants · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `ENCOUNTER_TIMELINE_INVALID_EVENT` | `number` | `0` |
| `ENCOUNTER_TIMELINE_RESERVED_EVENT_COUNT` | `number` | `40` |

### Constants.EncounterTimelineIconMasks

Constants · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `EncounterTimelineTankAlertIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `"TankRole"` |
| `EncounterTimelineHealerAlertIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `"HealerRole"` |
| `EncounterTimelineDamageAlertIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `"DpsRole"` |
| `EncounterTimelineDeadlyIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `"DeadlyEffect"` |
| `EncounterTimelineDispelIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `124` |
| `EncounterTimelineEnrageIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `"EnrageEffect"` |
| `EncounterTimelineAllIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `1023` |
| `EncounterTimelineRoleIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `896` |
| `EncounterTimelineOtherIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `127` |
| `EncounterTimelineNoIcons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | `0` |

### Constants.EventScheduler

Constants · from [EventSchedulerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EventSchedulerConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `SCHEDULED_EVENT_REMINDER_WARNING_SECONDS` | `number` | `300` |
| `SCHEDULED_EVENT_FUTURE_LIMIT` | `number` | `12` |
| `SCHEDULED_EVENT_REMINDER_DEAD_SECONDS` | `number` | `10` |
| `SCHEDULED_EVENT_PAST_LIMIT_SECONDS` | `number` | `3600` |

### Constants.GroupBuffUIConstants

Constants · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `GROUP_BUFF_ITEM_LIST_SIZE` | `number` | `16` |

### Constants.HousingCatalogConsts

Constants · from [HousingCatalogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `HOUSING_CATALOG_FEATURED_CATEGORY_ID` | `number` | `17` |
| `HOUSING_CATALOG_ALL_CATEGORY_ID` | `number` | `18` |
| `HOUSING_CATALOG_DECOR_MODELSCENEID_DEFAULT` | `number` | `1317` |

### Constants.HousingConsts

Constants · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `NeighborhoodNameMaxCharacters` | `number` | `0` |
| `NeighborhoodNameMinCharacters` | `number` | `0` |
| `BlueprintNameMaxCharacters` | `number` | `0` |
| `BlueprintNameMinCharacters` | `number` | `0` |
| `HOUSING_BLUEPRINTS_MAX_PER_BNET_ACCOUNT` | `number` | `50` |
| `HOUSING_BLUEPRINTS_MAX_BACKUPS_PER_BNET_ACCOUNT` | `number` | `10` |

### Constants.InventoryConstants

Constants · from [ItemConstants_MainlineDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstants_MainlineDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `NumBagSlots` | `number` | `NUM_BAG_SLOTS` |
| `NumCharacterBankSlots` | `number` | `NUM_CHARACTERBANK_SLOTS` |
| `NumReagentBagSlots` | `number` | `NUM_REAGENTBAG_SLOTS` |
| `NumAccountBankSlots` | `number` | `NUM_ACCOUNTBANK_SLOTS` |
| `MAX_TRANSACTION_BANK_TABS` | `number` | `0` |

### Constants.ITEM_WEAPON_SUBCLASSConstants

Constants · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `ITEM_WEAPON_SUBCLASS_NONE` | [`ItemWeaponSubclass`](#enumitemweaponsubclass) | `-1` |
| `ITEM_WEAPON_SUBCLASS_MASK` | `number` | `0` |
| `ITEM_WEAPON_SUBCLASS_IS2HWEAPON_MASK` | `number` | `0` |
| `ITEM_WEAPON_SUBCLASS_USES2HANDS_MASK` | `number` | `0` |
| `ITEM_WEAPON_SUBCLASS_ISRANGEDWEAPON_MASK` | `number` | `0` |
| `ITEM_WEAPON_SUBCLASS_ISTWOHANDEDRANGEDWEAPON_MASK` | `number` | `0` |
| `ITEM_WEAPON_SUBCLASS_ISMAINHANDWEAPON_NONRANGED_MASK` | `number` | `0` |

### Constants.ITEM_WEAPON_SUBCLASSConstants_PostMists

Constants · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `ITEM_WEAPON_SUBCLASS_ISTITANSGRIPWEAPON_MASK` | `number` | `0` |

### Constants.ItemConsts

Constants · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `NUM_ITEM_ENCHANTMENT_SOCKETS` | `number` | `3` |
| `MAX_LOOT_OBJECT_ITEMS` | `number` | `31` |
| `INVALID_BANK_TAB_SLOT` | `number` | `255` |
| `DEFAULT_ITEM_SAVE_VERSION` | `number` | `2` |
| `CURRENT_ITEM_SAVE_VERSION` | `number` | `DEFAULT_ITEM_SAVE_VERSION` |
| `DEFAULT_ARTIFACT_POWERS_VERSION` | `number` | `1` |
| `CURRENT_ARTIFACT_POWERS_VERSION` | `number` | `DEFAULT_ARTIFACT_POWERS_VERSION` |
| `DEFAULT_RETENTION` | `number` | `7` |
| `MAXIMUM_QUEST_ITEM_LOOT_PRIORITY_VALUES` | `number` | `16` |
| `NUM_RAND_PROP_POINTS_CATEGORIES` | `number` | `5` |
| `NUM_PROFESSION_PROP_POINTS_CATEGORIES` | `number` | `2` |
| `CASTER_WEAPON_DAMAGE_REDUCTION_DIVISOR_WITH_FLAG` | `number` | `3` |
| `CASTER_WEAPON_SPELL_POWER_MULT_WITH_FLAG` | `number` | `2` |
| `CASTER_WEAPON_SPELL_HEALING_MULT_WITH_FLAG` | `number` | `3.76` |
| `CASTER_WEAPON_SPELL_HEALING_DAMAGE_MULT_WITH_FLAG` | `number` | `1.253` |

### Constants.ItemConsts_Mainline

Constants · from [ItemConstants_MainlineDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstants_MainlineDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `HWM_SQUISH_ERA_PLAYER_DATA_ACCOUNT_ELEMENT_ID` | `number` | `212` |

### Constants.LegacyConsts

Constants · from [LegacyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LegacyConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `LEGACY_REWARD_TRACK_FACTION_ID` | `number` | `2802` |
| `LEGACY_POINTS_TRAIT_CURRENCY_ID` | `number` | `4225` |
| `LEGACY_TREE_PROFESSIONS_ID` | `number` | `1187` |
| `LEGACY_TREE_ADVENTURE_ID` | `number` | `1188` |
| `LEGACY_TREE_PROGRESSION_ID` | `number` | `1189` |
| `LEGACY_TREE_ADVENTURE_TALENTED_NODE_ID` | `number` | `110298` |
| `LEGACY_DEFAULT_CATEGORY_WARRIOR` | `number` | `15585` |
| `LEGACY_DEFAULT_CATEGORY_PALADIN` | `number` | `15580` |
| `LEGACY_DEFAULT_CATEGORY_HUNTER` | `number` | `15578` |
| `LEGACY_DEFAULT_CATEGORY_ROGUE` | `number` | `15582` |
| `LEGACY_DEFAULT_CATEGORY_PRIEST` | `number` | `15581` |
| `LEGACY_DEFAULT_CATEGORY_SHAMAN` | `number` | `15583` |
| `LEGACY_DEFAULT_CATEGORY_MAGE` | `number` | `15579` |
| `LEGACY_DEFAULT_CATEGORY_WARLOCK` | `number` | `15584` |
| `LEGACY_DEFAULT_CATEGORY_DRUID` | `number` | `15577` |

### Constants.LevelConstsExposed_Camelot

Constants · from [LevelConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LevelConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MIN_RES_SICKNESS_LEVEL` | `number` | `11` |
| `MIN_ACHIEVEMENT_LEVEL` | `number` | `10` |
| `MIN_TALENT_LEVEL` | `number` | `10` |

### Constants.LFG_ROLEConstants

Constants · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `LFG_ROLE_NO_ROLE` | [`LFGRole`](#enumlfgrole) | `-1` |
| `LFG_ROLE_ANY` | [`LFGRole`](#enumlfgrole) | `Enum.LFGRoleMeta.NumValues` |

### Constants.LFGConstsExposed

Constants · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `GROUP_FINDER_MAX_ACTIVITY_CAPACITY` | `number` | `16` |

### Constants.LootConsts_Camelot

Constants · from [LootConstants_MainlineDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootConstants_MainlineDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MasterLootQualityThreshold` | `number` | `4` |

### Constants.LossOfControlConsts

Constants · from [LossOfControlConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `LOSS_OF_CONTROL_ACTIVE_INDEX` | `number` | `1` |

### Constants.MacroConsts

Constants · from [MacroConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MacroConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MAX_ACCOUNT_MACROS` | `number` | `120` |
| `MAX_CHARACTER_MACROS` | `number` | `30` |

### Constants.MajorFactionsConsts

Constants · from [MajorFactionsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `WORLD_STATE_RENOWN_CAP_10_0` | `number` | `19735` |
| `WORLD_STATE_RAPID_RENOWN_CAP_10_0` | `number` | `20851` |
| `PVP_RANK_POINTS_FACTION_ID` | `number` | `2800` |
| `PLUNDERSTORM_MAJOR_FACTION_ID` | `number` | `2593` |

### Constants.MoneyFormattingConstants

Constants · from [MoneyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MoneyConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `GOLD_REWARD_THRESHOLD_TO_HIDE_COPPER` | `number` | `10` |

### Constants.MountDynamicFlightConsts

Constants · from [MountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `TRAIT_SYSTEM_ID` | `number` | `1` |
| `TREE_ID` | `number` | `672` |

### Constants.PartyCountdownConstants

Constants · from [PartyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MaxCountdownSeconds` | `number` | `3600` |

### Constants.PetBattleConsts

Constants · from [PetBattleConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetBattleConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `SUMMON_RANDOM_FAVORITE_BATTLEPET_SPELL_ID` | `number` | `243819` |

### Constants.PetConsts_Camelot

Constants · from [PetConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `PET_XP_LEVEL_MODIFIER` | `number` | `0.25` |
| `NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` | `number` | `1` |
| `MAX_SUMMONABLE_HUNTER_PETS` | `number` | `Constants.PetConsts.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `MAX_STABLE_SLOTS` | `number` | `2` |
| `EXTRA_PET_STABLE_SLOT` | `number` | `Constants.PetConsts.PETNUMBER_INVALIDSLOT` |
| `STABLED_PETS_FIRST_SLOT_INDEX` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_HUNTER_PETS` |
| `NUM_PET_SLOTS_HUNTER` | `number` | `Constants.PetConsts.MAX_STABLE_SLOTS + Constants.PetConsts.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `MAX_NUM_PET_SLOTS` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_PETS` |
| `DEFAULT_PET_PERSONALITY` | `number` | `1` |

### Constants.ProfessionConsts

Constants · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `NUM_PRIMARY_PROFESSIONS` | `number` | `2` |
| `CLASSIC_PROFESSION_PARENT_TIER_INDEX` | `number` | `4` |
| `RUNEFORGING_SKILL_LINE_ID` | `number` | `960` |
| `RUNEFORGING_ROOT_CATEGORY_ID` | `number` | `210` |
| `MAX_CRAFTING_REAGENT_SLOTS` | `number` | `12` |
| `CRAFTING_ORDER_CLAIM_DURATION` | `number` | `0` |
| `PUBLIC_CRAFTING_ORDER_STALE_THRESHOLD` | `number` | `0` |
| `CRAFTING_ORDER_ITEM_RETENTION` | `number` | `30` |
| `CRAFTING_ORDER_CURRENCY_WALLET_ITEM_ID` | `number` | `262724` |

### Constants.PvpInfoConsts

Constants · from [PvpInfoConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MaxPlayersPerInstance` | `number` | `80` |
| `MAX_PVP_LOCK_LIST_MAP` | `number` | `2` |

### Constants.QuestInfoLuaConsts

Constants · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `QUEST_INFO_ELITE_ID` | `number` | `1` |
| `QUEST_INFO_DUNGEON_ID` | `number` | `81` |
| `QUEST_INFO_PVP_ID` | `number` | `41` |
| `QUEST_INFO_RAID_ID` | `number` | `62` |

### Constants.QuestLogConstsMainlineCamelot

Constants · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MAXIMUM_NUM_QUESTS_LOG_CAN_ACCEPT` | `number` | `40` |

### Constants.QuestWatchConsts

Constants · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MAX_QUEST_WATCHES` | `number` | `25` |
| `MAX_WORLD_QUEST_WATCHES_AUTOMATIC` | `number` | `1` |
| `MAX_WORLD_QUEST_WATCHES_MANUAL` | `number` | `5` |

### Constants.RaidMarkerConsts

Constants · from [RaidMarkerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkerConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MAX_RAID_TARGETS_USER` | `number` | `8` |
| `MAX_RAID_TARGETS_RESTRICTED` | `number` | `8` |
| `MAX_VALID_RAID_TARGETS` | `number` | `0` |
| `MAX_RAID_MARKERS` | `number` | `8` |

### Constants.RecentAlliesConsts

Constants · from [RecentAlliesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `PIN_EXPIRATION_WARNING_DAYS` | `number` | `5` |

### Constants.SpellBookSpellIDs

Constants · from [SpellIDDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellIDDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `SPELL_ID_DISMISS_PET` | `number` | `2641` |

### Constants.SpellCooldownConsts

Constants · from [SpellConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `GLOBAL_RECOVERY_CATEGORY` | `number` | `133` |
| `COMBAT_POTION_CATEGORY` | `number` | `4` |
| `HEALTH_POTION_CATEGORY` | `number` | `30` |
| `HEALTHSTONE_CATEGORY` | `number` | `1711` |

### Constants.TalentConsts

Constants · from [TalentConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TalentConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `NumTalentColumns` | `number` | `Constants.TalentConsts.NUM_TALENT_COLUMNS` |

### Constants.TalentTierConstants

Constants · from [TalentAndGlyphConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TalentAndGlyphConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MAX_TALENT_TIERS` | `number` | `7` |

### Constants.TieredEntranceConsts

Constants · from [DelvesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `TIERED_ENTRANCE_TIER_SCORE_VALUE_TIER_LEVEL` | `number` | `1` |
| `TIERED_ENTRANCE_TIER_SCORE_VALUE_MAP_ID` | `number` | `3` |
| `TIERED_ENTRANCE_TIER_SCORE_VALUE_PLAYER_CONDITION_ID` | `number` | `6` |
| `TIERED_ENTRANCE_INFO_WORLD_TIER_DIFFICULTY_CHARACTER_ELEMENT_ID` | `number` | `522` |

### Constants.TimerunningConsts

Constants · from [TimerunningConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TimerunningConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `TIMERUNNING_SEASON_NONE` | `number` | `0` |
| `TIMERUNNING_SEASON_PANDARIA` | `number` | `1` |
| `TIMERUNNING_SEASON_LEGION` | `number` | `2` |
| `TIMERUNNING_ITEM_CTR` | `number` | `2905` |
| `TIMERUNNING_LEGION_ARTIFACT_CTR` | `number` | `4579` |

### Constants.TraitConsts

Constants · from [TraitConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TraitConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MAX_COMBAT_TRAIT_CONFIGS` | `number` | `40` |
| `COMMIT_COMBAT_TRAIT_CONFIG_CHANGES_SPELL_ID` | `number` | `384255` |
| `INSPECT_TRAIT_CONFIG_ID` | `number` | `-1` |
| `STARTER_BUILD_TRAIT_CONFIG_ID` | `number` | `-2` |
| `VIEW_TRAIT_CONFIG_ID` | `number` | `-3` |

### Constants.Transmog

Constants · from [TransmogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `NoTransmogID` | `number` | `0` |
| `MainHandTransmogIsIndividualWeapon` | `number` | `-1` |
| `MainHandTransmogIsPairedWeapon` | `number` | `0` |

### Constants.TransmogOutfitDataConsts

Constants · from [TransmogOutfitConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TransmogOutfitConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `EQUIP_TRANSMOG_OUTFIT_MANUAL_SPELL_ID` | `number` | `1247613` |
| `CLEAR_TRANSMOG_OUTFIT_MANUAL_SPELL_ID` | `number` | `1247917` |
| `TRANSMOG_OUTFIT_SLOT_NONE` | [`TransmogOutfitSlot`](types-2.md#enumtransmogoutfitslot) | `-1` |

### Constants.TTSConstants

Constants · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `TTSRateMin` | `number` | `-10` |
| `TTSRateMax` | `number` | `10` |
| `TTSRateDefault` | `number` | `0` |
| `TTSVolumeMin` | `number` | `0` |
| `TTSVolumeMax` | `number` | `100` |
| `TTSVolumeDefault` | `number` | `100` |

### Constants.UICharacterClasses

Constants · from [UICharacterClassConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UICharacterClassConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `Warrior` | `number` | `0` |
| `Paladin` | `number` | `0` |
| `Hunter` | `number` | `0` |
| `Rogue` | `number` | `0` |
| `Priest` | `number` | `0` |
| `DeathKnight` | `number` | `0` |
| `Shaman` | `number` | `0` |
| `Mage` | `number` | `0` |
| `Warlock` | `number` | `0` |
| `Monk` | `number` | `0` |
| `Druid` | `number` | `0` |
| `DemonHunter` | `number` | `0` |
| `Evoker` | `number` | `0` |

### Constants.UnitAuraUIConstants

Constants · from [UnitAuraConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitAuraConstantsDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `HIDDEN_GROUP_BUFF_LIST_SIZE` | `number` | `128` |
| `GROUP_BUFF_VISUAL_ALERT_LIST_SIZE` | `number` | `128` |

### Constants.UnitEventConstants

Constants · from [UnitSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitSharedDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `MAX_UNIT_TOKENS_IN_EVENT` | `number` | `4` |

### Constants.UnitPowerSpellIDs

Constants · from [SpellIDDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellIDDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `VOID_METAMORPHOSIS_SPELL_ID` | `number` | `1217607` |
| `DARK_HEART_SPELL_ID` | `number` | `1225789` |
| `SILENCE_THE_WHISPERS_SPELL_ID` | `number` | `1227702` |
| `COLLAPSING_STAR_PASSIVE_SPELL_ID` | `number` | `1221167` |
| `COLLAPSING_STAR_SPELL_ID` | `number` | `1221150` |

### ContentTrackingMapInfo

Structure · from [ContentTrackingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingTypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `trackableType` | [`ContentTrackingType`](#enumcontenttrackingtype) |  |
| `trackableID` | `number` |  |
| `targetType` | [`ContentTrackingTargetType`](#enumcontenttrackingtargettype) |  |
| `targetID` | `number` |  |
| `waypointText` | `string` |  |

### CorruptionEffectInfo

Structure · from [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
| `minCorruption` | `number` |  |

### CraftingCurrencyResultData

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` | default `0` |
| `quantity` | `number` | default `0` |
| `operationID` | `number` | default `0` |
| `firstCraftReward` | `bool` | default `false` |
| `showCurrencyText` | `bool` | default `true` |

### CraftingItemResultData

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `resourcesReturned` | `table`&lt;[`CraftingResourceReturnInfo`](#craftingresourcereturninfo)&gt; | nilable |
| `craftingQuality` | `number` | nilable |
| `qualityProgress` | `number` | default `0` |
| `itemID` | `number` | default `0` |
| `itemGUID` | `WOWGUID` |  |
| `quantity` | `number` | default `0` |
| `hyperlink` | `string` |  |
| `isCrit` | `bool` | default `false` |
| `critBonusSkill` | `number` | default `0` |
| `recraftable` | `bool` | default `false` |
| `bonusCraft` | `bool` | default `false` |
| `multicraft` | `number` | default `0` |
| `operationID` | `number` | default `0` |
| `firstCraftReward` | `bool` | default `false` |
| `isEnchant` | `bool` | default `false` |
| `hasIngenuityProc` | `bool` | default `false` |
| `concentrationCurrencyID` | `number` | default `0` |
| `concentrationSpent` | `number` | default `0` |
| `ingenuityRefund` | `number` | default `0` |

### CraftingItemSlotModification

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `dataSlotIndex` | `luaIndex` |  |
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |

### CraftingOperationBonusStatInfo

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `bonusStatName` | `string` |  |
| `bonusStatValue` | `number` |  |
| `ratingDescription` | `string` |  |
| `ratingPct` | `number` |  |
| `bonusRatingPct` | `number` |  |

### CraftingOperationInfo

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `baseDifficulty` | `number` |  |
| `bonusDifficulty` | `number` |  |
| `baseSkill` | `number` |  |
| `bonusSkill` | `number` |  |
| `isQualityCraft` | `bool` |  |
| `quality` | `number` |  |
| `craftingQuality` | `number` |  |
| `craftingQualityID` | `number` |  |
| `craftingDataID` | `number` |  |
| `lowerSkillThreshold` | `number` |  |
| `upperSkillTreshold` | `number` |  |
| `guaranteedCraftingQualityID` | `number` |  |
| `bonusStats` | `table`&lt;[`CraftingOperationBonusStatInfo`](#craftingoperationbonusstatinfo)&gt; |  |
| `concentrationCurrencyID` | `number` |  |
| `concentrationCost` | `number` |  |
| `ingenuityRefund` | `number` |  |

### CraftingOrderBucketInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `spellID` | `number` |  |
| `skillLineAbilityID` | `number` |  |
| `tipAmountAvg` | `WOWMONEY` |  |
| `tipAmountMax` | `WOWMONEY` |  |
| `numAvailable` | `number` |  |

### CraftingOrderClaimsRemainingInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `claimsRemaining` | `number` | default `0` |
| `secondsToRecharge` | `number` | nilable |

### CraftingOrderCustomerCategory

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `categoryName` | `string` |  |
| `categoryID` | `number` |  |
| `uiSortOrder` | `number` |  |
| `primaryCategorySortOrder` | `number` | nilable |
| `secondaryCategorySortOrder` | `number` | nilable |
| `type` | [`CraftingOrderCustomerCategoryType`](#enumcraftingordercustomercategorytype) |  |

### CraftingOrderCustomerCategoryFilters

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `primaryCategoryID` | `number` | nilable |
| `secondaryCategoryID` | `number` | nilable |
| `tertiaryCategoryID` | `number` | nilable |

### CraftingOrderCustomerOptionInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |
| `professionID` | `number` |  |
| `skillUpSkillLineID` | `number` |  |
| `spellID` | `number` |  |
| `itemID` | `number` |  |
| `itemName` | `string` |  |
| `primaryCategoryID` | `number` |  |
| `iLvlMin` | `number` |  |
| `iLvlMax` | `number` | nilable |
| `canUse` | `bool` |  |
| `bindOnPickup` | `bool` |  |
| `qualityIlvlBonuses` | `table`&lt;`number`&gt; | nilable |
| `craftingQualityIDs` | `table`&lt;`number`&gt; | nilable |
| `quality` | [`ItemQuality`](#enumitemquality) | nilable |
| `slots` | `number` | nilable |
| `level` | `number` | nilable |
| `skill` | `number` | nilable |
| `secondaryCategoryID` | `number` | nilable |
| `tertiaryCategoryID` | `number` | nilable |
| `expansionID` | `number` | nilable |

### CraftingOrderCustomerSearchParams

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `categoryFilters` | [`CraftingOrderCustomerCategoryFilters`](#craftingordercustomercategoryfilters) |  |
| `searchText` | `string` | nilable |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `uncollectedOnly` | `bool` |  |
| `usableOnly` | `bool` |  |
| `upgradesOnly` | `bool` |  |
| `currentExpansionOnly` | `bool` |  |
| `includePoor` | `bool` |  |
| `includeCommon` | `bool` |  |
| `includeUncommon` | `bool` |  |
| `includeRare` | `bool` |  |
| `includeEpic` | `bool` |  |
| `includeLegendary` | `bool` |  |
| `includeArtifact` | `bool` |  |
| `isFavoritesSearch` | `bool` |  |

### CraftingOrderCustomerSearchResults

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `options` | `table`&lt;[`CraftingOrderCustomerOptionInfo`](#craftingordercustomeroptioninfo)&gt; |  |
| `extraColumnType` | [`AuctionHouseExtraColumn`](#enumauctionhouseextracolumn) | nilable |

### CraftingOrderInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `itemID` | `number` |  |
| `spellID` | `number` |  |
| `skillLineAbilityID` | `number` |  |
| `orderType` | [`CraftingOrderType`](#enumcraftingordertype) |  |
| `orderState` | [`CraftingOrderState`](#enumcraftingorderstate) |  |
| `expirationTime` | `time_t` |  |
| `claimEndTime` | `time_t` |  |
| `minQuality` | `number` |  |
| `tipAmount` | `WOWMONEY` |  |
| `consortiumCut` | `WOWMONEY` |  |
| `isRecraft` | `bool` |  |
| `isFulfillable` | `bool` |  |
| `reagentState` | [`CraftingOrderReagentsType`](#enumcraftingorderreagentstype) |  |
| `customerGuid` | `WOWGUID` | nilable |
| `customerName` | `string` | nilable |
| `crafterGuid` | `WOWGUID` | nilable |
| `crafterName` | `string` | nilable |
| `npcCustomerCreatureID` | `number` | nilable |
| `customerNotes` | `string` |  |
| `reagents` | `table`&lt;[`CraftingOrderReagentInfo`](#craftingorderreagentinfo)&gt; |  |
| `outputItemHyperlink` | `string` | nilable |
| `outputItemGUID` | `WOWGUID` | nilable |
| `recraftItemHyperlink` | `string` | nilable |
| `npcOrderRewards` | `table`&lt;[`CraftingOrderRewardInfo`](#craftingorderrewardinfo)&gt; |  |
| `npcCraftingOrderSetID` | `number` |  |
| `npcTreasureID` | `number` |  |

### CraftingOrderMailInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `reason` | [`RcoCloseReason`](#enumrcoclosereason) |  |
| `recipeName` | `string` |  |
| `commissionPaid` | `WOWMONEY` | nilable |
| `crafterNote` | `string` | nilable |
| `crafterGUID` | `WOWGUID` | nilable |
| `crafterName` | `string` | nilable |
| `customerGUID` | `WOWGUID` | nilable |
| `customerName` | `string` | nilable |

### CraftingOrderPersonalOrdersInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](#enumprofession) |  |
| `numPersonalOrders` | `number` |  |
| `professionName` | `cstring` |  |

### CraftingOrderReagentInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `reagentInfo` | [`CraftingReagentInfo`](#craftingreagentinfo) |  |
| `slotIndex` | `luaIndex` |  |
| `source` | [`CraftingOrderReagentSource`](#enumcraftingorderreagentsource) |  |
| `isBasicReagent` | `bool` |  |

### CraftingOrderRequestCallback

CallbackType · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](#enumcraftingorderresult) |  |
| `orderType` | [`CraftingOrderType`](#enumcraftingordertype) |  |
| `displayBuckets` | `bool` |  |
| `expectMoreRows` | `bool` |  |
| `offset` | `number` |  |
| `isSorted` | `bool` |  |

### CraftingOrderRequestMyOrdersCallback

CallbackType · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](#enumcraftingorderresult) |  |
| `expectMoreRows` | `bool` |  |
| `offset` | `number` |  |
| `isSorted` | `bool` |  |

### CraftingOrderRewardInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemLink` | `string` | nilable |
| `currencyType` | `number` | nilable |
| `count` | `number` |  |

### CraftingOrderSortInfo

Structure · from [CraftingOrderUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUISharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `sortType` | [`CraftingOrderSortType`](#enumcraftingordersorttype) |  |
| `reversed` | `bool` |  |

### CraftingQualityInfo

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `quality` | `number` |  |
| `icon` | `textureAtlas` |  |
| `iconSmall` | `textureAtlas` |  |
| `iconInventory` | `textureAtlas` |  |
| `iconMixed` | `textureAtlas` |  |
| `iconAppear` | `textureAtlas` |  |
| `iconDissolve` | `textureAtlas` |  |
| `barFill` | `textureAtlas` |  |
| `barBackground` | `textureAtlas` |  |
| `barBackgroundCap` | `textureAtlas` |  |
| `barHighlight` | `textureAtlas` |  |
| `iconChat` | `textureAtlas` |  |
| `iconQuestObjective` | `textureAtlas` |  |

### CraftingReagent

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |
| `currencyID` | `number` | nilable |

### CraftingReagentInfo

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |
| `dataSlotIndex` | `luaIndex` |  |
| `quantity` | `number` |  |

### CraftingReagentSlotInfo

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `mcrSlotID` | `number` |  |
| `requiredSkillRank` | `number` |  |
| `slotText` | `cstring` | nilable |

### CraftingReagentSlotSchematic

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `reagents` | `table`&lt;[`CraftingReagent`](#craftingreagent)&gt; |  |
| `reagentType` | [`CraftingReagentType`](#enumcraftingreagenttype) |  |
| `variableQuantities` | `table`&lt;[`CraftingVariableQuantities`](#craftingvariablequantities)&gt; |  |
| `quantityRequired` | `number` |  |
| `slotInfo` | [`CraftingReagentSlotInfo`](#craftingreagentslotinfo) | nilable |
| `dataSlotType` | [`TradeskillSlotDataType`](types-2.md#enumtradeskillslotdatatype) | default `"Reagent"` |
| `dataSlotIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex` |  |
| `orderSource` | [`CraftingOrderReagentSource`](#enumcraftingorderreagentsource) | nilable |
| `required` | `bool` |  |
| `hiddenInCraftingForm` | `bool` |  |

### CraftingRecipeOutputInfo

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `icon` | `number` |  |
| `hyperlink` | `cstring` | nilable |
| `itemID` | `number` | nilable |

### CraftingRecipeRequirement

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `met` | `bool` |  |
| `type` | [`RecipeRequirementType`](#enumreciperequirementtype) |  |

### CraftingRecipeSchematic

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `icon` | `number` |  |
| `quantityMin` | `number` |  |
| `quantityMax` | `number` |  |
| `name` | `cstring` |  |
| `recipeType` | [`TradeskillRecipeType`](types-2.md#enumtradeskillrecipetype) | default `"Item"` |
| `productQuality` | `number` | nilable |
| `outputItemID` | `number` | nilable |
| `reagentSlotSchematics` | `table`&lt;[`CraftingReagentSlotSchematic`](#craftingreagentslotschematic)&gt; |  |
| `isRecraft` | `bool` |  |
| `hasCraftingOperationInfo` | `bool` |  |

### CraftingRecipeSkillLineInfo

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `professionSkillLineID` | `number` |  |
| `expansionSkillLineID` | `number` |  |

### CraftingResourceReturnInfo

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |
| `quantity` | `number` |  |

### CraftingTargetItem

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemGUID` | `WOWGUID` |  |
| `hyperlink` | `string` | nilable |
| `quantity` | `number` |  |

### CraftingVariableQuantities

Structure · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |
| `quantity` | `number` |  |

### CreateFontFamilyMemberInfo

Structure · from [Font](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FontDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `alphabet` | `FontAlphabet` |  |
| `file` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

### CreateFrameOptions

Structure · from [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `frameType` | `cstring` |  |
| `name` | `cstring` | nilable |
| `parent` | `SimpleFrame` | nilable |
| `inherits` | `table`&lt;`cstring`&gt; | nilable |
| `id` | `number` | nilable |
| `forbidden` | `bool` | default `false` |
| `hidden` | `bool` | default `false` |

### CreateRegionParams

Structure · from [SimpleFrameAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleFrameAPIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` | nilable |
| `drawLayer` | `DrawLayer` | nilable |
| `templateName` | `cstring` | nilable |
| `subLevel` | `number` | nilable |

### CreditsDisplayInfo

Structure · from [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isDefault` | `bool` |  |
| `creditsFileID` | `number` |  |
| `keyArt` | `string` |  |
| `background` | `string` |  |
| `name` | `string` |  |
| `logo` | `fileID` |  |
| `soundKit` | `number` | nilable |

### CriteriaRequiredValue

Structure · from [PerksVendorConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksVendorConstantsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `criteriaID` | `number` |  |
| `requiredValue` | `number` |  |

### CriteriaRequirement

Structure · from [PerksVendorConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksVendorConstantsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `completed` | `bool` |  |
| `requirementText` | `string` |  |

### CurrencyCost

Structure · from [LegendaryCraftingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LegendaryCraftingTypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `amount` | `number` |  |

### CurrencyParseResult

Structure · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

A parsed numeric amount and currency from a localized currency string.

| Field | Type | Notes |
|---|---|---|
| `amount` | `number` | The numeric amount parsed by the currency parser. |
| `currencyCode` | `string` | The ISO 4217 currency code parsed alongside the amount. |

### CursorFileInfo

Structure · from [CursorUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CursorUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `hasBaseBlp` | `bool` |  |

### DBColorExport

Structure · from [UIColorSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIColorSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `baseTag` | `cstring` |  |
| `color` | `colorRGBA` (`ColorMixin`) |  |

### DelveAssistActionData

Structure · from [DelvesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesConstantsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `assistedPlayer` | `string` |  |
| `mapName` | `cstring` | nilable |
| `creatureName` | `cstring` | nilable |
| `receivedSpellID` | `number` | nilable |
| `assistAction` | [`AssistActionType`](#enumassistactiontype) |  |

### DifficultyInfo

Structure · from [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `isHeroic` | `bool` |  |
| `isChallengeMode` | `bool` |  |
| `displayHeroic` | `bool` |  |
| `displayMythic` | `bool` |  |
| `toggleDifficultyID` | `number` | nilable |
| `isLFR` | `bool` |  |
| `minPlayers` | `number` | nilable |
| `maxPlayers` | `number` | nilable |
| `isUserSelectable` | `bool` |  |

### DiscordChatInfo

Structure · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `userID` | `DiscordMemberOpaqueID` |  |
| `globalName` | `string` |  |
| `type` | [`DiscordDisplayNameType`](#enumdiscorddisplaynametype) | default `"Default"` |
| `lastOnlineGUID` | `WOWGUID` |  |
| `lastOnlineName` | `string` |  |
| `hasAttachment` | `bool` |  |
| `hasPoll` | `bool` |  |
| `hasEmbed` | `bool` |  |
| `hasSticker` | `bool` |  |
| `hasEmoji` | `bool` |  |
| `hasError` | `bool` |  |
| `hasForwardedMessage` | `bool` |  |
| `forwardedMessage` | `string` |  |
| `fromDiscord` | `bool` |  |

### DoorConnectionInfo

Structure · from [HousingLayoutUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUITypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `doorID` | `number` |  |
| `connectionType` | [`HousingRoomComponentType`](#enumhousingroomcomponenttype) |  |
| `doorFacing` | `number` |  |

### DungeonEncounterInfo

Structure · from [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `encounterName` | `cstring` |  |
| `texture` | `cstring` |  |
| `isKilled` | `bool` |  |
| `ineligible` | `bool` |  |

### DurationTextBindingColorOptions

Structure · from [DurationTextBindingSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DurationTextBindingSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |
| `property` | [`DurationTextBindingProperty`](#enumdurationtextbindingproperty) |  |

### DurationTextBindingFormatComponent

Structure · from [DurationTextBindingSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DurationTextBindingSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `property` | [`DurationTextBindingProperty`](#enumdurationtextbindingproperty) | The duration property sampled for this format component. |
| `formatter` | `NumericFormatter` | The numeric formatter used to convert the sampled duration property into text. |

### DurationTextBindingFormatOptions

Structure · from [DurationTextBindingSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DurationTextBindingSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `formatString` | `stringView` |  |
| `components` | `table`&lt;[`DurationTextBindingFormatComponent`](#durationtextbindingformatcomponent)&gt; |  |

### DyeColorCategoryDisplayInfo

Structure · from [DyeColorInfoSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DyeColorInfoSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |

### DyeColorDisplayInfo

Structure · from [DyeColorInfoSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DyeColorInfoSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `dyeColorCategoryID` | `number` |  |
| `name` | `cstring` |  |
| `sortOrder` | `number` |  |
| `swatchColorStart` | `colorRGB` (`ColorMixin`) |  |
| `swatchColorEnd` | `colorRGB` (`ColorMixin`) |  |
| `itemID` | `number` | nilable; The consumable item used to apply this Dye Color; May be nil if dye color does not have an associated item |
| `numOwned` | `number` | The number of this dye's consumable item owned by the player; Includes both held and banked items; Will be 0 if dye has no associated item |

### EncounterEventInfo

Structure · from [EncounterEventsSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterEventsSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` | ID of the encounter event record. |
| `enabled` | `bool` | If true, this event should be displayed on boss ability HUD elements. |
| `spellID` | `number` | Spell ID that triggers this event. A single spell may be used by multiple encounter events. |
| `iconFileID` | `number` | Icon file ID for the event. Typically the same as the spell icon, but may be overridden. |
| `severity` | [`EncounterEventSeverity`](#enumencountereventseverity) | Severity level of this event. |
| `icons` | [`EncounterEventIconmask`](#enumencountereventiconmask) | Bitmask of spell support icons to show for this event. |

### EncounterEventSoundInfo

Structure · from [EncounterEventsSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterEventsSharedDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `file` | `FileAsset` | Sound file to be played when triggered. |
| `channel` | `UISoundSubType` | default `"g_defaultSI3UISoundSubTypeForLua"`; Sound channel to play this file on. |
| `volume` | `number` | default `1`; Volume scalar for the sound file. |

### EncounterTrackingInfo

Structure · from [ContentTrackingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingTypesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `encounterName` | `cstring` |  |
| `journalEncounterID` | `number` | nilable |
| `journalInstanceID` | `number` | nilable |
| `instanceName` | `cstring` |  |
| `subText` | `cstring` | nilable |
| `difficultyID` | `number` | nilable |
| `lfgDungeonID` | `number` | nilable |
| `groupFinderActivityID` | `number` | nilable |

### EncounterUnitStatus

Structure · from [EncounterInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |
| `creatureName` | `string` |  |
| `remainingHealthPercent` | `number` |  |

### Enum.AbbreviationDataError

Enumeration · from [LocalizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InvalidBreakpoint` | `1` |  |
| `InvalidSignificandDivisor` | `2` |  |
| `InvalidFractionDivisor` | `4` |  |
| `NotMultipleOfTen` | `8` |  |

NumValues 4, MinValue 1, MaxValue 8

### Enum.AccountCurrencyTransferResult

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `InvalidCharacter` | `1` |  |
| `CharacterLoggedIn` | `2` |  |
| `InsufficientCurrency` | `3` |  |
| `MaxQuantity` | `4` |  |
| `InvalidCurrency` | `5` |  |
| `NoValidSourceCharacter` | `6` |  |
| `ServerError` | `7` |  |
| `CannotUseCurrency` | `8` |  |
| `TransactionInProgress` | `9` |  |
| `CurrencyTransferDisabled` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.AccountData

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Config` | `0` |  |
| `Config2` | `1` |  |
| `Bindings` | `2` |  |
| `Bindings2` | `3` |  |
| `Macros` | `4` |  |
| `Macros2` | `5` |  |
| `UILayout` | `6` |  |
| `ChatSettings` | `7` |  |
| `TtsSettings` | `8` |  |
| `TtsSettings2` | `9` |  |
| `FlaggedIDs` | `10` |  |
| `FlaggedIDs2` | `11` |  |
| `ClickBindings` | `12` |  |
| `UIEditModeAccount` | `13` |  |
| `UIEditModeChar` | `14` |  |
| `FrontendChatSettings` | `15` |  |
| `CharacterListOrder` | `16` |  |
| `CooldownManager` | `17` |  |
| `CooldownManager2` | `18` |  |
| `Shop2PendingOrders` | `19` |  |

NumValues 20, MinValue 0, MaxValue 19

### Enum.AccountDataUpdateStatus

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `Failed` | `1` |  |
| `Corrupt` | `2` |  |
| `Toobig` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.AccountExportResult

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `UnknownError` | `1` |  |
| `Cancelled` | `2` |  |
| `ShuttingDown` | `3` |  |
| `TimedOut` | `4` |  |
| `NoAccountFound` | `5` |  |
| `RequestedInvalidCharacter` | `6` |  |
| `RpcError` | `7` |  |
| `FileInvalid` | `8` |  |
| `FileWriteFailed` | `9` |  |
| `Unavailable` | `10` |  |
| `AlreadyInProgress` | `11` |  |
| `FailedToLockAccount` | `12` |  |
| `FailedToGenerateFile` | `13` |  |

NumValues 14, MinValue 0, MaxValue 13

### Enum.AccountGetListRequestType

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Battlepets` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.AccountSequenceCacheType

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalid` | `0` |  |
| `Local` | `1` |  |
| `HouseDecor` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.AccountTransType

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ProxyForwarder` | `0` |  |
| `Purchase` | `1` |  |
| `Distribution` | `2` |  |
| `Battlepet` | `3` |  |
| `Achievements` | `4` |  |
| `Criteria` | `5` |  |
| `Mounts` | `6` |  |
| `Characters` | `7` |  |
| `Purchases` | `8` |  |
| `ArchivedPurchases` | `9` |  |
| `Distributions` | `10` |  |
| `CurrencyCaps` | `11` |  |
| `QuestLog` | `12` |  |
| `CriteriaNotif` | `13` |  |
| `Settings` | `14` |  |
| `FixedLicense` | `15` |  |
| `AddLicense` | `16` |  |
| `ItemCollections` | `17` |  |
| `AuctionableToken` | `18` |  |
| `ConsumableToken` | `19` |  |
| `VasTransaction` | `20` |  |
| `Productitem` | `21` |  |
| `TrialBoostHistory` | `22` |  |
| `TrialBoostHistories` | `23` |  |
| `QuestCriteria` | `24` |  |
| `BattlenetAccount` | `25` |  |
| `AccountCurrencies` | `26` |  |
| `RafRecruiterAcceptances` | `27` |  |
| `RafFriendMonth` | `28` |  |
| `RafReward` | `29` |  |
| `DynamicCriteria` | `30` |  |
| `RafActivity` | `31` |  |
| `CreateOrderInfo` | `32` |  |
| `ProxyHonorInitialConversion` | `33` |  |
| `ProxyCreateAccountHonor` | `34` |  |
| `ProxyValidateAccountHonor` | `35` |  |
| `ProxyGmSetHonor` | `36` |  |
| `ProxyGenerateBpayID` | `37` |  |
| `AccountNotifications` | `38` |  |
| `PerkItemHold` | `39` |  |
| `PerkPendingRewards` | `40` |  |
| `PerkPastRewards` | `41` |  |
| `PerkTransaction` | `42` |  |
| `OutstandingRpc` | `43` |  |
| `LoadWowlabs` | `44` |  |
| `UpgradeAccount` | `45` |  |
| `GetOrderStatusByPurchaseID` | `46` |  |
| `Items` | `47` |  |
| `BankTab` | `48` |  |
| `Factions` | `49` |  |
| `BitVectors` | `50` |  |
| `CombinedQuestLog` | `51` |  |
| `PlayerDataElements` | `52` |  |
| `CharacterDataMerge` | `53` |  |
| `AccountStore` | `54` |  |
| `WarbandGroups` | `55` |  |
| `Mapping` | `56` |  |
| `CharacterItems` | `57` |  |
| `CurrencyTransferLog` | `58` |  |
| `LgVendorPurchase` | `59` |  |
| `SaveWarbandGroups` | `60` |  |
| `Profile` | `61` |  |
| `WarbandSceneCollection` | `62` |  |
| `EventRecords` | `63` |  |
| `HousingItem` | `64` |  |
| `TransmogOutfitCollection` | `65` |  |
| `HouseInitiativeFavor` | `66` |  |

NumValues 67, MinValue 0, MaxValue 66

### Enum.ActionBarOrientation

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Horizontal` | `0` |  |
| `Vertical` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ActionBarVisibleSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Always` | `0` |  |
| `InCombat` | `1` |  |
| `OutOfCombat` | `2` |  |
| `Hidden` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.AddOnEnableState

Enumeration · from [AddOnConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Some` | `1` |  |
| `All` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.AddOnPerformanceMessageType

Enumeration · from [AddOnProfilerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnProfilerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SpecificAddOnChatWarning` | `0` | Warning in chat when an AddOn is close to exceeding thresholds. |
| `SpecificAddOnErrorDialog` | `1` | Error message modal dialog when an AddOn has exceeded thresholds. |
| `OverallAddOnErrorDialog` | `2` | Error message modal dialog when all AddOns combined have exceeded thresholds. |

NumValues 3, MinValue 0, MaxValue 2

### Enum.AddOnProfilerMetric

Enumeration · from [AddOnProfilerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnProfilerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SessionAverageTime` | `0` | Average time since application startup |
| `RecentAverageTime` | `1` | Average time over the last 60 ticks |
| `EncounterAverageTime` | `2` | Average time over the duration of a boss encounter |
| `LastTime` | `3` | Total time in the most recent tick |
| `PeakTime` | `4` | Highest time recorded since application startup |
| `CountTimeOver1Ms` | `5` | Number of ticks where time exceeded 1ms |
| `CountTimeOver5Ms` | `6` | Number of ticks where time exceeded 5ms |
| `CountTimeOver10Ms` | `7` | Number of ticks where time exceeded 10ms |
| `CountTimeOver50Ms` | `8` | Number of ticks where time exceeded 50ms |
| `CountTimeOver100Ms` | `9` | Number of ticks where time exceeded 100ms |
| `CountTimeOver500Ms` | `10` | Number of ticks where time exceeded 500ms |
| `CountTimeOver1000Ms` | `11` | Number of ticks where time exceeded 1000ms |

NumValues 12, MinValue 0, MaxValue 11

### Enum.AddOnRestrictionState

Enumeration · from [RestrictedActionsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Inactive` | `0` | State used when an addon restriction is not being enforced. |
| `Activating` | `1` | State used during the dispatch of ADDON_RESTRICTION_STATE_CHANGED to infer that a restriction is about to become active, but won't be enforced until event dispatch has completed. |
| `Active` | `2` | State used when an addon restriction is presently being enforced. |

NumValues 3, MinValue 0, MaxValue 2

### Enum.AddOnRestrictionType

Enumeration · from [RestrictedActionsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Combat` | `0` | The player is actively affecting combat. |
| `Encounter` | `1` | The player is actively participating in an instance encounter. |
| `ChallengeMode` | `2` | The player is in an active and incomplete challenge mode or mythic keystone dungeon. |
| `PvPMatch` | `3` | The player is in an active and incomplete PvP match. |
| `Map` | `4` | The player is on a map that applies addon restrictions. |
| `Chat` | `5` | The player is in a state where addon chat communications are restricted. |

NumValues 6, MinValue 0, MaxValue 5

### Enum.AddOnSecurityStatus

Enumeration · from [AddOnConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Secure` | `0` |  |
| `Insecure` | `1` |  |
| `Banned` | `2` |  |
| `NotAvailable` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.AddSoulbindConduitReason

Enumeration · from [SoulbindsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoulbindsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Cheat` | `1` |  |
| `SpellEffect` | `2` |  |
| `Upgrade` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ArrowCalloutDirection

Enumeration · from [ArrowCalloutConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArrowCalloutConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Up` | `0` |  |
| `Down` | `1` |  |
| `Left` | `2` |  |
| `Right` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ArrowCalloutType

Enumeration · from [ArrowCalloutConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArrowCalloutConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Generic` | `1` |  |
| `WorldLootObject` | `2` |  |
| `Tutorial` | `3` |  |
| `WidgetContainerNoBorder` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.AssistActionType

Enumeration · from [AsyncAssistActionsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AsyncAssistActionsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `LoungingPlayer` | `1` |  |
| `GraveMarker` | `2` |  |
| `PlacedVo` | `3` |  |
| `PlayerGuardian` | `4` |  |
| `PlayerSlayer` | `5` |  |
| `CapturedBuff` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.AuctionHouseCommoditySortOrder

Enumeration · from [AuctionHouseEnumsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseEnumsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `UnitPrice` | `0` |  |
| `Quantity` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.AuctionHouseError

Enumeration · from [AuctionHouseEnumsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseEnumsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NotEnoughMoney` | `0` |  |
| `HigherBid` | `1` |  |
| `BidIncrement` | `2` |  |
| `BidOwn` | `3` |  |
| `ItemNotFound` | `4` |  |
| `RestrictedAccountTrial` | `5` |  |
| `HasRestriction` | `6` |  |
| `IsBusy` | `7` |  |
| `Unavailable` | `8` |  |
| `ItemHasQuote` | `9` |  |
| `DatabaseError` | `10` |  |
| `MinBid` | `11` |  |
| `NotEnoughItems` | `12` |  |
| `RepairItem` | `13` |  |
| `UsedCharges` | `14` |  |
| `QuestItem` | `15` |  |
| `BoundItem` | `16` |  |
| `ConjuredItem` | `17` |  |
| `LimitedDurationItem` | `18` |  |
| `IsBag` | `19` |  |
| `EquippedBag` | `20` |  |
| `WrappedItem` | `21` |  |
| `LootItem` | `22` |  |
| `DoubleBid` | `23` |  |
| `FavoritesMaxed` | `24` |  |
| `ItemNotAvailable` | `25` |  |
| `ItemBoundToAccountUntilEquip` | `26` |  |

NumValues 27, MinValue 0, MaxValue 26

### Enum.AuctionHouseExtraColumn

Enumeration · from [AuctionHouseEnumsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseEnumsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Ilvl` | `1` |  |
| `Slots` | `2` |  |
| `Level` | `3` |  |
| `Skill` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.AuctionHouseFilter

Enumeration · from [AuctionHouseEnumsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseEnumsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `UncollectedOnly` | `1` |  |
| `UsableOnly` | `2` |  |
| `CurrentExpansionOnly` | `3` |  |
| `UpgradesOnly` | `4` |  |
| `ExactMatch` | `5` |  |
| `PoorQuality` | `6` |  |
| `CommonQuality` | `7` |  |
| `UncommonQuality` | `8` |  |
| `RareQuality` | `9` |  |
| `EpicQuality` | `10` |  |
| `LegendaryQuality` | `11` |  |
| `ArtifactQuality` | `12` |  |
| `LegendaryCraftedItemOnly` | `13` |  |

NumValues 14, MinValue 0, MaxValue 13

### Enum.AuctionHouseItemSortOrder

Enumeration · from [AuctionHouseEnumsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseEnumsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Bid` | `0` |  |
| `Buyout` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.AuctionHouseNotification

Enumeration · from [AuctionHouseEnumsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseEnumsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `BidPlaced` | `0` |  |
| `AuctionRemoved` | `1` |  |
| `AuctionWon` | `2` |  |
| `AuctionOutbid` | `3` |  |
| `AuctionSold` | `4` |  |
| `AuctionExpired` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.AuctionHouseSortOrder

Enumeration · from [AuctionHouseEnumsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseEnumsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Price` | `0` |  |
| `Name` | `1` |  |
| `Level` | `2` |  |
| `Bid` | `3` |  |
| `Buyout` | `4` |  |
| `TimeRemaining` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.AuctionHouseTimeLeftBand

Enumeration · from [AuctionHouseEnumsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuctionHouseEnumsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Short` | `0` |  |
| `Medium` | `1` |  |
| `Long` | `2` |  |
| `VeryLong` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.AuraFrameIconDirection

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Down` | `0` |  |
| `Up` | `1` |  |
| `Left` | `0` |  |
| `Right` | `1` |  |

NumValues 4, MinValue 0, MaxValue 1

### Enum.AuraFrameIconWrap

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Down` | `0` |  |
| `Up` | `1` |  |
| `Left` | `0` |  |
| `Right` | `1` |  |

NumValues 4, MinValue 0, MaxValue 1

### Enum.AuraFrameOrientation

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Horizontal` | `0` |  |
| `Vertical` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.AuraFrameVisibleSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Always` | `0` |  |
| `InCombat` | `1` |  |
| `Hidden` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.AutoCompleteEntryFlag

Enumeration · from [AutoCompleteSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AutoCompleteSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InGroup` | `1` |  |
| `InGuild` | `2` |  |
| `Friend` | `4` |  |
| `Bnet` | `8` |  |
| `InteractedWith` | `16` |  |
| `Online` | `32` |  |
| `InAOI` | `64` |  |
| `AccountCharacter` | `128` |  |
| `RecentPlayer` | `256` |  |

NumValues 9, MinValue 1, MaxValue 256

### Enum.AutoCompletePriority

Enumeration · from [AutoCompleteSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AutoCompleteSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Other` | `0` |  |
| `Interacted` | `1` |  |
| `InGroup` | `2` |  |
| `Guild` | `3` |  |
| `Friend` | `4` |  |
| `AccountCharacter` | `5` |  |
| `AccountCharacterSameRealm` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.AvgItemLevelCategories

Enumeration · from [PartyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Base` | `0` |  |
| `EquippedBase` | `1` |  |
| `EquippedEffective` | `2` |  |
| `PvP` | `3` |  |
| `PvPWeighted` | `4` |  |
| `EquippedEffectiveWeighted` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.AzeriteEssenceSlot

Enumeration · from [AzeriteConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `MainSlot` | `0` |  |
| `PassiveOneSlot` | `1` |  |
| `PassiveTwoSlot` | `2` |  |
| `PassiveThreeSlot` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.BagFlag

Enumeration · from [BagConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BagConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DontFindStack` | `1` |  |
| `AlreadyOwner` | `2` |  |
| `AlreadyBound` | `4` |  |
| `Swap` | `8` |  |
| `BagIsEmpty` | `16` |  |
| `LookInInventory` | `32` |  |
| `IgnoreBoundItemCheck` | `64` |  |
| `StackOnly` | `128` |  |
| `RecurseQuivers` | `256` |  |
| `IgnoreBankcheck` | `512` |  |
| `AllowBagsInNonBagSlots` | `1024` |  |
| `PreferQuivers` | `2048` |  |
| `SwapBags` | `4096` |  |
| `IgnoreExisting` | `8192` |  |
| `AllowPartialStack` | `16384` |  |
| `LookInCharacterBankOnly` | `32768` |  |
| `AllowBuyback` | `65536` |  |
| `IgnorePetBankcheck` | `131072` |  |
| `PreferPriorityBags` | `262144` |  |
| `PreferNeutralPriorityBags` | `524288` |  |
| `AsymmetricSwap` | `1048576` |  |
| `PreferReagentBags` | `2097152` |  |
| `IgnoreReagentBags` | `8388608` |  |
| `LookInAccountBankOnly` | `16777216` |  |
| `HasRefund` | `33554432` |  |
| `SkipValidCountCheck` | `67108864` |  |
| `AllowSoulboundItemInAccountBank` | `134217728` |  |

NumValues 27, MinValue 1, MaxValue 134217728

### Enum.BagIndex

Enumeration · from [BagIndexConstants](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BagIndexConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Accountbanktab` | `-3` |  |
| `Characterbanktab` | `-2` |  |
| `Keyring` | `-1` |  |
| `Backpack` | `0` |  |
| `Bag_1` | `1` |  |
| `Bag_2` | `2` |  |
| `Bag_3` | `3` |  |
| `Bag_4` | `4` |  |
| `ReagentBag` | `5` |  |
| `CharacterBankTab_1` | `6` |  |
| `CharacterBankTab_2` | `7` |  |
| `CharacterBankTab_3` | `8` |  |
| `CharacterBankTab_4` | `9` |  |
| `CharacterBankTab_5` | `10` |  |
| `CharacterBankTab_6` | `11` |  |
| `CharacterBankTab_7` | `12` |  |
| `CharacterBankTab_8` | `13` |  |
| `CharacterBankTab_9` | `14` |  |
| `AccountBankTab_1` | `15` |  |
| `AccountBankTab_2` | `16` |  |
| `AccountBankTab_3` | `17` |  |
| `AccountBankTab_4` | `18` |  |
| `AccountBankTab_5` | `19` |  |
| `AccountBankTab_6` | `20` |  |
| `AccountBankTab_7` | `21` |  |
| `AccountBankTab_8` | `22` |  |
| `AccountBankTab_9` | `23` |  |

NumValues 27, MinValue -3, MaxValue 23

### Enum.BagsDirection

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Left` | `0` |  |
| `Right` | `1` |  |
| `Up` | `0` |  |
| `Down` | `1` |  |

NumValues 4, MinValue 0, MaxValue 1

### Enum.BagSlotFlags

Enumeration · from [BagConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BagConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DisableAutoSort` | `1` |  |
| `ClassEquipment` | `2` |  |
| `ClassConsumables` | `4` |  |
| `ClassProfessionGoods` | `8` |  |
| `ClassJunk` | `16` |  |
| `ClassQuestItems` | `32` |  |
| `ExcludeJunkSell` | `64` |  |
| `ClassReagents` | `128` |  |
| `ExpansionCurrent` | `256` |  |
| `ExpansionLegacy` | `512` |  |

NumValues 10, MinValue 1, MaxValue 512

### Enum.BagsOrientation

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Horizontal` | `0` |  |
| `Vertical` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.BalanceType

Enumeration · from [PowerTypeConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PowerTypeConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `-1` |  |
| `Eclipse` | `0` |  |

NumValues 2, MinValue -1, MaxValue 0

### Enum.BankTabFlags

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `AllowMissingBag` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.BankType

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Character` | `0` |  |
| `Guild` | `1` |  |
| `Account` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.BattleNetFriendLevel

Enumeration · from [BattleNetSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattleNetSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `BattleTag` | `1` |  |
| `RealID` | `2` |  |
| `Title` | `3` |  |

NumValues 3, MinValue 1, MaxValue 3

### Enum.BattleNetFriendTag

Enumeration · from [BattleNetSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattleNetSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Professions` | `0` |  |
| `PvP` | `1` |  |
| `Raiding` | `2` |  |
| `Dungeons` | `3` |  |
| `Delves` | `4` |  |
| `Questing` | `5` |  |
| `Roleplaying` | `6` |  |
| `DamagerRole` | `7` |  |
| `HealerRole` | `8` |  |
| `TankRole` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.BattlePetAction

Enumeration · from [BattlePetConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Ability` | `1` |  |
| `SwitchPet` | `2` |  |
| `Trap` | `3` |  |
| `Skip` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.BattlePetBreedQuality

Enumeration · from [BattlePetConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Poor` | `0` |  |
| `Common` | `1` |  |
| `Uncommon` | `2` |  |
| `Rare` | `3` |  |
| `Epic` | `4` |  |
| `Legendary` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.BattlePetOwner

Enumeration · from [BattlePetConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Weather` | `0` |  |
| `Ally` | `1` |  |
| `Enemy` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.BattlePetSources

Enumeration · from [BattlePetConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlePetConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Drop` | `0` |  |
| `Quest` | `1` |  |
| `Vendor` | `2` |  |
| `Profession` | `3` |  |
| `WildPet` | `4` |  |
| `Achievement` | `5` |  |
| `WorldEvent` | `6` |  |
| `Promotion` | `7` |  |
| `Tcg` | `8` |  |
| `PetStore` | `9` |  |
| `Discovery` | `10` |  |
| `TradingPost` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.BnetAccountFlag

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `BattlePetTrainer` | `1` |  |
| `RafVeteranNotified` | `2` |  |
| `TwitterLinked` | `4` |  |
| `TwitterHasTempSecret` | `8` |  |
| `Employee` | `16` |  |
| `EmployeeFlagIsManual` | `32` |  |
| `AccountQuestBitFixUp` | `64` |  |
| `AchievementsToBi` | `128` |  |
| `InvalidTransmogsFixUp` | `256` |  |
| `InvalidTransmogsFixUp2` | `512` |  |
| `GdprErased` | `1024` |  |
| `DarkRealmLightCopy` | `2048` |  |
| `QuestLogFlagsFixUp` | `4096` |  |
| `WasSecured` | `8192` |  |
| `LockedForExport` | `16384` |  |
| `CanBuyAhGameTimeTokens` | `32768` |  |
| `PetAchievementFixUp` | `65536` |  |
| `IsLegacy` | `131072` |  |
| `CataLegendaryMountChecked` | `262144` |  |
| `CataLegendaryMountObtained` | `524288` |  |
| `MopQuestLogFlagsFixUp` | `1048576` |  |
| `Unused` | `2097152` |  |

NumValues 23, MinValue 0, MaxValue 2097152

### Enum.BonusStatIndex

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Mana` | `0` |  |
| `Health` | `1` |  |
| `Endurance` | `2` |  |
| `Agility` | `3` |  |
| `Strength` | `4` |  |
| `Intellect` | `5` |  |
| `Spirit` | `6` |  |
| `Stamina` | `7` |  |
| `Energy` | `8` |  |
| `Rage` | `9` |  |
| `Focus` | `10` |  |
| `WeaponSkillRating` | `11` |  |
| `DefenseSkillRating` | `12` |  |
| `DodgeRating` | `13` |  |
| `ParryRating` | `14` |  |
| `BlockRating` | `15` |  |
| `HitMeleeRating` | `16` |  |
| `HitRangedRating` | `17` |  |
| `HitSpellRating` | `18` |  |
| `CritMeleeRating` | `19` |  |
| `CritRangedRating` | `20` |  |
| `CritSpellRating` | `21` |  |
| `Corruption` | `22` |  |
| `CorruptionResistance` | `23` |  |
| `ModifiedCraftingStat_1` | `24` |  |
| `ModifiedCraftingStat_2` | `25` |  |
| `CritTakenRangedRatingObsolete` | `26` |  |
| `CritTakenSpellRatingObsolete` | `27` |  |
| `HasteMeleeRatingObsolete` | `28` |  |
| `HasteRangedRatingObsolete` | `29` |  |
| `HasteSpellRatingObsolete` | `30` |  |
| `HitRating` | `31` |  |
| `CritRating` | `32` |  |
| `HitTakenRatingObsolete` | `33` |  |
| `CritTakenRatingObsolete` | `34` |  |
| `ResilienceRating` | `35` |  |
| `HasteRating` | `36` |  |
| `ExpertiseRating` | `37` |  |
| `AttackPower` | `38` |  |
| `RangedAttackPower` | `39` |  |
| `Versatility` | `40` |  |
| `SpellHealingDone` | `41` |  |
| `SpellDamageDone` | `42` |  |
| `ManaRegeneration` | `43` |  |
| `ArmorPenetrationRating` | `44` |  |
| `SpellPower` | `45` |  |
| `HealthRegen` | `46` |  |
| `SpellPenetration` | `47` |  |
| `BlockValue` | `48` |  |
| `MasteryRating` | `49` |  |
| `ExtraArmor` | `50` |  |
| `FireResistance` | `51` |  |
| `FrostResistance` | `52` |  |
| `HolyResistance` | `53` |  |
| `ShadowResistance` | `54` |  |
| `NatureResistance` | `55` |  |
| `ArcaneResistance` | `56` |  |
| `PvPPower` | `57` |  |
| `CombatRatingUnused_0` | `58` |  |
| `CombatRatingUnused_2` | `59` |  |
| `CombatRatingUnused_3` | `60` |  |
| `CombatRatingSpeed` | `61` |  |
| `CombatRatingLifesteal` | `62` |  |
| `CombatRatingAvoidance` | `63` |  |
| `CombatRatingSturdiness` | `64` |  |
| `CombatRatingUnused_7` | `65` |  |
| `CombatRatingUnused_27` | `66` |  |
| `CombatRatingUnused_9` | `67` |  |
| `CombatRatingUnused_10` | `68` |  |
| `CombatRatingUnused_11` | `69` |  |
| `CombatRatingUnused_12` | `70` |  |
| `AgilityOrStrengthOrIntellect` | `71` |  |
| `AgilityOrStrength` | `72` |  |
| `AgilityOrIntellect` | `73` |  |
| `StrengthOrIntellect` | `74` |  |
| `ProfessionInspiration` | `75` |  |
| `ProfessionResourcefulness` | `76` |  |
| `ProfessionFinesse` | `77` |  |
| `ProfessionDeftness` | `78` |  |
| `ProfessionPerception` | `79` |  |
| `ProfessionCraftingSpeed` | `80` |  |
| `ProfessionMulticraft` | `81` |  |
| `ProfessionIngenuity` | `82` |  |
| `PhysicalDamageDone` | `83` |  |
| `HolyDamageDone` | `84` |  |
| `FireDamageDone` | `85` |  |
| `NatureDamageDone` | `86` |  |
| `FrostDamageDone` | `87` |  |
| `ShadowDamageDone` | `88` |  |
| `ArcaneDamageDone` | `89` |  |
| `TwohandedAxesSkill` | `90` |  |
| `TwohandedMacesSkill` | `91` |  |
| `TwohandedSwordsSkill` | `92` |  |
| `AxesSkill` | `93` |  |
| `BowsSkill` | `94` |  |
| `CrossbowsSkill` | `95` |  |
| `DaggersSkill` | `96` |  |
| `DualWieldSkill` | `97` |  |
| `FistWeaponsSkill` | `98` |  |
| `GunsSkill` | `99` |  |
| `MacesSkill` | `100` |  |
| `PolearmsSkill` | `101` |  |
| `StavesSkill` | `102` |  |
| `SwordsSkill` | `103` |  |
| `ThrownSkill` | `104` |  |
| `WandsSkill` | `105` |  |
| `AlchemySkill` | `106` |  |
| `BlacksmithingSkill` | `107` |  |
| `EnchantingSkill` | `108` |  |
| `EngineeringSkill` | `109` |  |
| `JewelcraftingSkill` | `110` |  |
| `LeatherworkingSkill` | `111` |  |
| `HerbalismSkill` | `112` |  |
| `MiningSkill` | `113` |  |
| `SkinningSkill` | `114` |  |
| `CookingSkill` | `115` |  |
| `FirstAidSkill` | `116` |  |
| `FishingSkill` | `117` |  |
| `TailoringSkill` | `118` |  |
| `FirePenetration` | `119` |  |
| `NaturePenetration` | `120` |  |
| `FrostPenetration` | `121` |  |
| `ShadowPenetration` | `122` |  |
| `ArcanePenetration` | `123` |  |
| `SpellResistanceAllSchools` | `124` |  |
| `AttackPowerVsHumanoid` | `125` |  |
| `AttackPowerVsElemental` | `126` |  |
| `AttackPowerVsDemon` | `127` |  |
| `AttackPowerVsUndead` | `128` |  |
| `AttackPowerVsDragonkin` | `129` |  |
| `AttackPowerVsGiant` | `130` |  |
| `AttackPowerVsBeast` | `131` |  |
| `AttackPowerVsMechanical` | `132` |  |
| `SpellDamageVsHumanoid` | `133` |  |
| `SpellDamageVsElemental` | `134` |  |
| `SpellDamageVsDemon` | `135` |  |
| `SpellDamageVsUndead` | `136` |  |
| `SpellDamageVsDragonkin` | `137` |  |
| `SpellDamageVsGiant` | `138` |  |
| `SpellDamageVsBeast` | `139` |  |
| `SpellDamageVsMechanical` | `140` |  |
| `Reserved_141` | `141` |  |

NumValues 142, MinValue 0, MaxValue 141

### Enum.BreakType

Enumeration · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Character` | `0` | Locate extended grapheme cluster boundaries, which are treated as user-perceived character units. |
| `Word` | `1` | Locate word boundaries for selection, search, and whole-word operations, including locale dictionary support where available. |
| `Sentence` | `2` | Locate sentence boundaries while handling cases such as periods in numbers or abbreviations and trailing punctuation. |
| `Line` | `3` | Locate positions where text can wrap, using Unicode line-breaking rules that handle punctuation and hyphenated words. |

NumValues 4, MinValue 0, MaxValue 3

### Enum.BulkPurchaseResult

Enumeration · from [BattlepayConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlepayConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ResultOk` | `0` |  |
| `ResultInProgress` | `1` |  |
| `ResultPartialSuccess` | `2` |  |
| `ResultFailed` | `3` |  |
| `ResultTooManyProducts` | `4` |  |
| `ResultSystemDisabled` | `5` |  |
| `ResultInsufficientFunds` | `6` |  |
| `ResultPurchaseTimeout` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.BulkPurchaseStatus

Enumeration · from [BattlepayConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlepayConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `PlacingOrders` | `0` |  |
| `PurchasesPending` | `1` |  |
| `FetchEntitlements` | `2` |  |
| `Done` | `3` |  |
| `Failed` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.BulkRefundResult

Enumeration · from [BattlepayConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlepayConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ResultOk` | `0` |  |
| `ResultFailed` | `1` |  |
| `ResultInvalidRequest` | `2` |  |
| `ResultRefundWindowExpired` | `3` |  |
| `ResultSystemDisabled` | `4` |  |
| `ResultTimeout` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.CalendarCommandType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Create` | `0` |  |
| `Invite` | `1` |  |
| `Rsvp` | `2` |  |
| `RemoveInvite` | `3` |  |
| `RemoveEvent` | `4` |  |
| `Status` | `5` |  |
| `ModeratorStatus` | `6` |  |
| `GetCalendar` | `7` |  |
| `GetEvent` | `8` |  |
| `UpdateEvent` | `9` |  |
| `Complain` | `10` |  |
| `Notes` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.CalendarErrorType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `CommunityEventsExceeded` | `1` |  |
| `EventsExceeded` | `2` |  |
| `SelfInvitesExceeded` | `3` |  |
| `OtherInvitesExceeded` | `4` |  |
| `NoPermission` | `5` |  |
| `EventInvalid` | `6` |  |
| `NotInvited` | `7` |  |
| `UnknownError` | `8` |  |
| `NotInGuild` | `9` |  |
| `NotInCommunity` | `10` |  |
| `TargetAlreadyInvited` | `11` |  |
| `NameNotFound` | `12` |  |
| `WrongFaction` | `13` |  |
| `Ignored` | `14` |  |
| `InvitesExceeded` | `15` |  |
| `InvalidMaxSize` | `16` |  |
| `InvalidDate` | `17` |  |
| `InvalidTime` | `18` |  |
| `NoInvites` | `19` |  |
| `NeedsTitle` | `20` |  |
| `EventPassed` | `21` |  |
| `EventLocked` | `22` |  |
| `DeleteCreatorFailed` | `23` |  |
| `DataAlreadySet` | `24` |  |
| `CalendarDisabled` | `25` |  |
| `RestrictedAccount` | `26` |  |
| `ArenaEventsExceeded` | `27` |  |
| `RestrictedLevel` | `28` |  |
| `Squelched` | `29` |  |
| `NoInvite` | `30` |  |
| `ComplaintDisabled` | `31` |  |
| `ComplaintSelf` | `32` |  |
| `ComplaintSameGuild` | `33` |  |
| `ComplaintGm` | `34` |  |
| `ComplaintLimit` | `35` |  |
| `ComplaintNotFound` | `36` |  |
| `EventWrongServer` | `37` |  |
| `NoCommunityInvites` | `38` |  |
| `InvalidSignup` | `39` |  |
| `NoModerator` | `40` |  |
| `ModeratorRestricted` | `41` |  |
| `InvalidNotes` | `42` |  |
| `InvalidTitle` | `43` |  |
| `InvalidDescription` | `44` |  |
| `InvalidClub` | `45` |  |
| `CreatorNotFound` | `46` |  |
| `EventThrottled` | `47` |  |
| `InviteThrottled` | `48` |  |
| `Internal` | `49` |  |
| `ComplaintAdded` | `50` |  |

NumValues 51, MinValue 0, MaxValue 50

### Enum.CalendarEventBits

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Player` | `1` |  |
| `GuildDeprecated` | `2` |  |
| `System` | `4` |  |
| `Holiday` | `8` |  |
| `Locked` | `16` |  |
| `AutoApprove` | `32` |  |
| `CommunityAnnouncement` | `64` |  |
| `RaidLockout` | `128` |  |
| `ArenaDeprecated` | `256` |  |
| `RaidResetDeprecated` | `512` |  |
| `CommunitySignup` | `1024` |  |
| `GuildSignup` | `2048` |  |
| `CommunityWide` | `3136` |  |
| `PlayerCreated` | `3395` |  |
| `CantComplain` | `3788` |  |

NumValues 15, MinValue 1, MaxValue 3788

### Enum.CalendarEventRepeatOptions

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Never` | `0` |  |
| `Weekly` | `1` |  |
| `Biweekly` | `2` |  |
| `Monthly` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.CalendarEventType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Raid` | `0` |  |
| `Dungeon` | `1` |  |
| `PvP` | `2` |  |
| `Meeting` | `3` |  |
| `Other` | `4` |  |
| `HeroicDeprecated` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.CalendarFilterFlags

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `WeeklyHoliday` | `1` |  |
| `Darkmoon` | `2` |  |
| `Battleground` | `4` |  |
| `RaidLockout` | `8` |  |
| `RaidReset` | `16` |  |

NumValues 5, MinValue 1, MaxValue 16

### Enum.CalendarGetEventType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Get` | `0` |  |
| `Add` | `1` |  |
| `Copy` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CalendarHolidayFilterType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Weekly` | `0` |  |
| `Darkmoon` | `1` |  |
| `Battleground` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CalendarInviteBits

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `PendingInvite` | `1` |  |
| `Moderator` | `2` |  |
| `Creator` | `4` |  |
| `Signup` | `8` |  |

NumValues 5, MinValue 0, MaxValue 8

### Enum.CalendarInviteSortType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Name` | `0` |  |
| `Level` | `1` |  |
| `Class` | `2` |  |
| `Status` | `3` |  |
| `Party` | `4` |  |
| `Notes` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.CalendarInviteType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Normal` | `0` |  |
| `Signup` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CalendarModeratorStatus

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Moderator` | `1` |  |
| `Creator` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CalendarStatus

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invited` | `0` |  |
| `Available` | `1` |  |
| `Declined` | `2` |  |
| `Confirmed` | `3` |  |
| `Out` | `4` |  |
| `Standby` | `5` |  |
| `Signedup` | `6` |  |
| `NotSignedup` | `7` |  |
| `Tentative` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.CalendarTexturesType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Dungeons` | `0` |  |
| `Raid` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CalendarType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Player` | `0` |  |
| `Community` | `1` |  |
| `RaidLockout` | `2` |  |
| `RaidResetDeprecated` | `3` |  |
| `Holiday` | `4` |  |
| `HolidayWeekly` | `5` |  |
| `HolidayDarkmoon` | `6` |  |
| `HolidayBattleground` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.CalendarWebActionType

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Accept` | `0` |  |
| `Decline` | `1` |  |
| `Remove` | `2` |  |
| `ReportSpam` | `3` |  |
| `Signup` | `4` |  |
| `Tentative` | `5` |  |
| `TentativeSignup` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.CallingStates

Enumeration · from [CovenantCallingsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantCallingsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `QuestOffer` | `0` |  |
| `QuestActive` | `1` |  |
| `QuestCompleted` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CameraModeAspectRatio

Enumeration · from [CameraConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CameraConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `LegacyLetterbox` | `1` |  |
| `HighDefinition_16_X_9` | `2` |  |
| `Cinemascope_2_Dot_4_X_1` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.CanRedeemTokenForBalanceResult

Enumeration · from [BattlepayConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlepayConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Ok` | `0` |  |
| `FailureCap` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.Causeofdeath

Enumeration · from [DamageConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `PlayerPvP` | `1` |  |
| `PlayerDuel` | `2` |  |
| `Creature` | `3` |  |
| `Falling` | `4` |  |
| `Drowning` | `5` |  |
| `Fatigue` | `6` |  |
| `Slime` | `7` |  |
| `Lava` | `8` |  |
| `Fire` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.CauseofdeathFlags

Enumeration · from [DamageConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NoneNeeded` | `0` |  |
| `PlayerNameNeeded` | `1` |  |
| `CreatureNameNeeded` | `2` |  |
| `ZoneNameNeeded` | `4` |  |

NumValues 4, MinValue 0, MaxValue 4

### Enum.ChallengeModeHistoryFlags

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `ConfirmedLeaver` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ChallengeModeHistoryResult

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Successful` | `0` |  |
| `Leaver` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ChallengeModeHistoryStatus

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Normal` | `0` |  |
| `Leaver` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ChannelPlayerFlags

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ChannelPlayerNone` | `0` |  |
| `ChannelPlayerOwner` | `1` |  |
| `ChannelPlayerModerator` | `2` |  |
| `ChannelPlayerTextAllow` | `4` |  |
| `ChannelPlayerHidden` | `8` |  |

NumValues 5, MinValue 0, MaxValue 8

### Enum.CharacterServiceInfoFlag

Enumeration · from [CharacterServicesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterServicesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `RestrictToRecommendedSpecs` | `1` |  |
| `AllowMaxLevelBoost` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.CharCreateAnimTurnType

Enumeration · from [CharacterCreationConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCreationConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Normal` | `0` |  |
| `Torso` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CharCustomizationType

Enumeration · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Skin` | `0` |  |
| `Face` | `1` |  |
| `Hair` | `2` |  |
| `HairColor` | `3` |  |
| `FacialHair` | `4` |  |
| `CustomOptionTattoo` | `5` |  |
| `CustomOptionHorn` | `6` |  |
| `CustomOptionFacewear` | `7` |  |
| `CustomOptionTattooColor` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.CharSectionCondition

Enumeration · from [CharacterCreationConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCreationConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `AlliedRace` | `0` |  |
| `HeritageArmor` | `1` |  |
| `ConditionalAppeareance` | `2` |  |
| `RaceClassCombo` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ChatChannelRuleset

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Mentor` | `1` |  |
| `Disabled` | `2` |  |
| `ChromieTimeCataclysm` | `3` |  |
| `ChromieTimeBuringCrusade` | `4` |  |
| `ChromieTimeWrath` | `5` |  |
| `ChromieTimeMists` | `6` |  |
| `ChromieTimeWoD` | `7` |  |
| `ChromieTimeLegion` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.ChatChannelType

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Custom` | `1` |  |
| `PrivateParty` | `2` |  |
| `PublicParty` | `3` |  |
| `Communities` | `4` |  |
| `DiscordParty` | `5` |  |
| `DiscordGuild` | `6` |  |
| `DiscordSolo` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.ChatToxityFilterOptOut

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FilterAll` | `0` |  |
| `ExcludeFilterFriend` | `1` |  |
| `ExcludeFilterGuild` | `2` |  |
| `ExcludeFilterAll` | `4294967295` |  |

NumValues 4, MinValue 0, MaxValue 4294967295

### Enum.ChatWhisperTargetStatus

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `CanWhisper` | `0` |  |
| `CanWhisperGuild` | `1` |  |
| `Offline` | `2` |  |
| `WrongFaction` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ChrCustomizationCategoryFlag

Enumeration · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `UndressModel` | `1` |  |
| `Subcategory` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.ChrCustomizationOptionType

Enumeration · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Dropdown` | `0` |  |
| `Checkbox` | `1` |  |
| `Slider` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ChrModelFeatureFlags

Enumeration · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Summons` | `1` |  |
| `Forms` | `2` |  |
| `Identity` | `4` |  |
| `Deprecated0` | `8` |  |
| `Mounts` | `16` |  |
| `HunterPets` | `32` |  |
| `Players` | `64` |  |

NumValues 8, MinValue 0, MaxValue 64

### Enum.ChrSpecializationFlags

Enumeration · from [SpecializationConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IsCaster` | `1` |  |
| `IsRanged` | `2` |  |
| `IsMelee` | `4` |  |
| `ChallengeModeSpiritAsHit` | `8` |  |
| `SheatheInvertedForDualWield` | `16` |  |
| `OverrideSpec` | `32` |  |
| `RecommendedSpec` | `64` |  |
| `DisabledForTesting` | `128` |  |
| `AllowedSpecForBoost` | `256` |  |

NumValues 9, MinValue 1, MaxValue 256

### Enum.CinematicType

Enumeration · from [CinematicConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `GlueMovie` | `0` |  |
| `GameMovie` | `1` |  |
| `GameClientScene` | `2` |  |
| `GameCinematicSequence` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ClickBindingInteraction

Enumeration · from [ClickBindingsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClickBindingsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Target` | `1` |  |
| `OpenContextMenu` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.ClickBindingType

Enumeration · from [ClickBindingsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClickBindingsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Spell` | `1` |  |
| `Macro` | `2` |  |
| `Interaction` | `3` |  |
| `PetAction` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.ClientPlatformType

Enumeration · from [Platform](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlatformDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Windows` | `0` |  |
| `Macintosh` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ClientSettingsConfigFlag

Enumeration · from [ClientSettingsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientSettingsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ClientSettingsConfigDebug` | `1` |  |
| `ClientSettingsConfigInternal` | `2` |  |
| `ClientSettingsConfigPerf` | `4` |  |
| `ClientSettingsConfigGm` | `8` |  |
| `ClientSettingsConfigTest` | `16` |  |
| `ClientSettingsConfigTestRetail` | `32` |  |
| `ClientSettingsConfigBeta` | `64` |  |
| `ClientSettingsConfigBetaRetail` | `128` |  |
| `ClientSettingsConfigRetail` | `256` |  |

NumValues 9, MinValue 1, MaxValue 256

### Enum.ClubRoleIdentifier

Enumeration · from [ClubSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Owner` | `1` |  |
| `Leader` | `2` |  |
| `Moderator` | `3` |  |
| `Member` | `4` |  |

NumValues 4, MinValue 1, MaxValue 4

### Enum.CollationStrength

Enumeration · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Primary` | `0` | Compare base-character differences and ignore accents, case, and later collation levels. |
| `Secondary` | `1` | Compare accent or diacritic differences after base characters match, while ignoring tertiary differences such as case. |
| `Tertiary` | `2` | Compare case, letter variants, and similar tertiary differences after primary and secondary differences match. |
| `Quaternary` | `3` | Distinguish punctuation, whitespace, symbols, or Japanese Hiragana/Katakana differences after the first three levels match. |
| `Identical` | `4` | Use NFD Unicode code point order as a final tie-breaker after all other collation levels match. |

NumValues 5, MinValue 0, MaxValue 4

### Enum.ColorOverride

Enumeration · from [ColorOverrideConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ColorOverrideConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ItemQualityPoor` | `0` |  |
| `ItemQualityCommon` | `1` |  |
| `ItemQualityUncommon` | `2` |  |
| `ItemQualityRare` | `3` |  |
| `ItemQualityEpic` | `4` |  |
| `ItemQualityLegendary` | `5` |  |
| `ItemQualityArtifact` | `6` |  |
| `ItemQualityAccount` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.CombatAudioAlertCastState

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Off` | `0` |  |
| `OnCastStart` | `1` |  |
| `OnCastEnd` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CombatAudioAlertCategory

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `General` | `0` |  |
| `PlayerHealth` | `1` |  |
| `TargetHealth` | `2` |  |
| `PlayerCast` | `3` |  |
| `TargetCast` | `4` |  |
| `PlayerResource1` | `5` |  |
| `PlayerResource2` | `6` |  |
| `PartyHealth` | `7` |  |
| `PlayerDebuffs` | `8` |  |
| `PlayerHealthPulse` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.CombatAudioAlertDebuffSelfAlertValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Off` | `0` |  |
| `DispelType` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CombatAudioAlertPartyPercentValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Off` | `0` |  |
| `Under100Percent` | `1` |  |
| `Under90Percent` | `2` |  |
| `Under80Percent` | `3` |  |
| `Under70Percent` | `4` |  |
| `Under60Percent` | `5` |  |
| `Under50Percent` | `6` |  |
| `Under40Percent` | `7` |  |
| `Under30Percent` | `8` |  |
| `Under20Percent` | `9` |  |
| `Under10Percent` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.CombatAudioAlertPercentValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Off` | `0` |  |
| `Every10Percent` | `1` |  |
| `Every20Percent` | `2` |  |
| `Every30Percent` | `3` |  |
| `Every40Percent` | `4` |  |
| `Every50Percent` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.CombatAudioAlertPlayerCastFormatValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `CastingSpellname` | `0` |  |
| `CastSpellname` | `1` |  |
| `Casting` | `2` |  |
| `Cast` | `3` |  |
| `Spellname` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.CombatAudioAlertPlayerDebuffFormatValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Full` | `0` |  |
| `NoSpellname` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CombatAudioAlertPlayerHealthFormatValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HealthFull` | `0` |  |
| `HealthNoPercent` | `1` |  |
| `HealthNoPercentDiv10` | `2` |  |
| `NoHealthFull` | `3` |  |
| `NoHealthNoPercent` | `4` |  |
| `NoHealthNoPercentDiv10` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.CombatAudioAlertPlayerResourceFormatValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ResourceFull` | `0` |  |
| `ResourceNoPercent` | `1` |  |
| `ResourceNoPercentDiv10` | `2` |  |
| `NoResourceFull` | `3` |  |
| `NoResourceNoPercent` | `4` |  |
| `NoResourceNoPercentDiv10` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.CombatAudioAlertPulsePercentValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Off` | `0` |  |
| `Under90Percent` | `1` |  |
| `Under80Percent` | `2` |  |
| `Under70Percent` | `3` |  |
| `Under60Percent` | `4` |  |
| `Under50Percent` | `5` |  |
| `Under40Percent` | `6` |  |
| `Under30Percent` | `7` |  |
| `Under20Percent` | `8` |  |
| `Under10Percent` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.CombatAudioAlertSayIfTargetedType

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Aggro` | `1` |  |
| `Targeted` | `2` |  |
| `TargetedBy` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.CombatAudioAlertSpecSetting

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Resource1Percent` | `0` |  |
| `Resource1Format` | `1` |  |
| `Resource1Voice` | `2` |  |
| `Resource1Volume` | `3` |  |
| `Resource2Percent` | `4` |  |
| `Resource2Format` | `5` |  |
| `Resource2Voice` | `6` |  |
| `Resource2Volume` | `7` |  |
| `SayIfTargeted` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.CombatAudioAlertTargetCastFormatValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TargetCastingSpellname` | `0` |  |
| `TargetCastSpellname` | `1` |  |
| `CastingSpellname` | `2` |  |
| `CastSpellname` | `3` |  |
| `Casting` | `4` |  |
| `Cast` | `5` |  |
| `Spellname` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.CombatAudioAlertTargetDeathBehavior

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `SayTargetDead` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CombatAudioAlertTargetHealthFormatValues

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NoHealthFull` | `0` |  |
| `NoHealthNoPercent` | `1` |  |
| `NoHealthNoPercentDiv10` | `2` |  |
| `HealthFull` | `3` |  |
| `HealthNoPercent` | `4` |  |
| `HealthNoPercentDiv10` | `5` |  |
| `TargetFull` | `6` |  |
| `TargetNoPercent` | `7` |  |
| `TargetNoPercentDiv10` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.CombatAudioAlertThrottle

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Sample` | `0` |  |
| `PlayerHealth` | `1` |  |
| `TargetHealth` | `2` |  |
| `PlayerCast` | `3` |  |
| `TargetCast` | `4` |  |
| `PlayerResource1` | `5` |  |
| `PlayerResource2` | `6` |  |
| `PlayerHealthSamePercent` | `7` |  |
| `TargetHealthSamePercent` | `8` |  |
| `PlayerResource1SamePercent` | `9` |  |
| `PlayerResource2SamePercent` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.CombatAudioAlertType

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Health` | `0` |  |
| `Cast` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CombatAudioAlertUnit

Enumeration · from [CombatAudioAlertSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Player` | `0` |  |
| `Target` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CombatLogMessageOrder

Enumeration · from [CombatLogSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Newest` | `0` |  |
| `Oldest` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CombatLogObject

Enumeration · from [CombatLogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Empty` | `0` |  |
| `AffiliationMine` | `1` |  |
| `AffiliationParty` | `2` |  |
| `AffiliationRaid` | `4` |  |
| `AffiliationOutsider` | `8` |  |
| `ReactionFriendly` | `16` |  |
| `ReactionNeutral` | `32` |  |
| `ReactionHostile` | `64` |  |
| `ControlPlayer` | `256` |  |
| `ControlNpc` | `512` |  |
| `TypePlayer` | `1024` |  |
| `TypeNpc` | `2048` |  |
| `TypePet` | `4096` |  |
| `TypeGuardian` | `8192` |  |
| `TypeObject` | `16384` |  |
| `Target` | `65536` |  |
| `Focus` | `131072` |  |
| `Maintank` | `262144` |  |
| `Mainassist` | `524288` |  |
| `None` | `2147483648` |  |

NumValues 20, MinValue 0, MaxValue 2147483648

### Enum.CombatLogObjectTarget

Enumeration · from [CombatLogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Raidtarget1` | `1` |  |
| `Raidtarget2` | `2` |  |
| `Raidtarget3` | `4` |  |
| `Raidtarget4` | `8` |  |
| `Raidtarget5` | `16` |  |
| `Raidtarget6` | `32` |  |
| `Raidtarget7` | `64` |  |
| `Raidtarget8` | `128` |  |
| `RaidNone` | `2147483648` |  |

NumValues 9, MinValue 1, MaxValue 2147483648

### Enum.CombinedQuestLogStatus

Enumeration · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Available` | `0` |  |
| `Complete` | `1` |  |
| `CompleteDaily` | `2` |  |
| `CompleteWeekly` | `3` |  |
| `CompleteMonthly` | `4` |  |
| `CompleteYearly` | `5` |  |
| `CompleteGameReset` | `6` |  |
| `Reset` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.CombinedQuestStatus

Enumeration · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalid` | `0` |  |
| `Completed` | `1` |  |
| `NotCompleted` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CompanionConfigSlotTypes

Enumeration · from [DelvesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Role` | `0` |  |
| `Utility` | `1` |  |
| `Combat` | `2` |  |
| `Flavor` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ConfigurationWarning

Enumeration · from [ConfigurationWarningConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConfigurationWarningConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ShaderModelWillBeOutdated` | `0` |  |
| `ShaderModelIsOutdated` | `1` |  |
| `ConsoleDeviceSseOutdated` | `2` |  |
| `DriverBlocklisted` | `3` |  |
| `DriverOutOfDate` | `4` |  |
| `DeviceBlocklisted` | `5` |  |
| `GraphicsApiWillBeOutdated` | `6` |  |
| `OsBitsWillBeOutdated` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.ConfirmationPromptUIType

Enumeration · from [SpellConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `StaticText` | `0` |  |
| `BonusRoll` | `1` |  |
| `SimpleWarning` | `2` |  |
| `StaticTextAlert` | `3` |  |
| `SimpleWarningAlert` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.ConsoleCategory

Enumeration · from [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Debug` | `0` |  |
| `Graphics` | `1` |  |
| `Console` | `2` |  |
| `Combat` | `3` |  |
| `Game` | `4` |  |
| `Default` | `5` |  |
| `Net` | `6` |  |
| `Sound` | `7` |  |
| `Gm` | `8` |  |
| `Reveal` | `9` |  |
| `None` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.ConsoleColorType

Enumeration · from [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DefaultColor` | `0` |  |
| `InputColor` | `1` |  |
| `EchoColor` | `2` |  |
| `ErrorColor` | `3` |  |
| `WarningColor` | `4` |  |
| `GlobalColor` | `5` |  |
| `AdminColor` | `6` |  |
| `HighlightColor` | `7` |  |
| `BackgroundColor` | `8` |  |
| `ClickbufferColor` | `9` |  |
| `PrivateColor` | `10` |  |
| `DefaultGreen` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.ConsoleCommandType

Enumeration · from [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Cvar` | `0` |  |
| `Command` | `1` |  |
| `Macro` | `2` |  |
| `Script` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ContentTrackingError

Enumeration · from [ContentTrackingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Untrackable` | `0` |  |
| `MaxTracked` | `1` |  |
| `AlreadyTracked` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ContentTrackingResult

Enumeration · from [ContentTrackingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `DataPending` | `1` |  |
| `Failure` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ContentTrackingStopType

Enumeration · from [ContentTrackingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalidated` | `0` |  |
| `Collected` | `1` |  |
| `Manual` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ContentTrackingTargetType

Enumeration · from [ContentTrackingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `JournalEncounter` | `0` |  |
| `Vendor` | `1` |  |
| `Achievement` | `2` |  |
| `Profession` | `3` |  |
| `Quest` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.ContentTrackingType

Enumeration · from [ContentTrackingTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ContentTrackingTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Appearance` | `0` |  |
| `Mount` | `1` |  |
| `Achievement` | `2` |  |
| `Decor` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ContributionAppearanceFlags

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TooltipUseTimeRemaining` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.ContributionState

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Building` | `1` |  |
| `Active` | `2` |  |
| `UnderAttack` | `3` |  |
| `Destroyed` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.CooldownSetLinkedSpellFlags

Enumeration · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `UseAsTooltip` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.CooldownSetSpellFlags

Enumeration · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HideAura` | `1` |  |
| `HideByDefault` | `2` |  |
| `SelectHighestLevelLinkedSpell` | `4` |  |

NumValues 3, MinValue 1, MaxValue 4

### Enum.CooldownViewerAddAlertStatus

Enumeration · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `InvalidAlertType` | `1` |  |
| `InvalidEventType` | `2` |  |
| `DuplicateAlert` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.CooldownViewerAlertEventType

Enumeration · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Available` | `1` |  |
| `PandemicTime` | `2` |  |
| `OnCooldown` | `3` |  |
| `ChargeGained` | `4` |  |
| `OnAuraApplied` | `5` |  |
| `OnAuraRemoved` | `6` |  |

NumValues 6, MinValue 1, MaxValue 6

### Enum.CooldownViewerAlertType

Enumeration · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Sound` | `1` |  |
| `Visual` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.CooldownViewerBarContent

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IconAndName` | `0` |  |
| `IconOnly` | `1` |  |
| `NameOnly` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CooldownViewerCategory

Enumeration · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Essential` | `0` |  |
| `Utility` | `1` |  |
| `TrackedBuff` | `2` |  |
| `TrackedBar` | `3` |  |
| `GroupBuff` | `4` |  |
| `SpecAgnosticEssential` | `5` |  |
| `SpecAgnosticTracked` | `6` |  |
| `EquipSlotEssential` | `7` |  |
| `EquipSlotTracked` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.CooldownViewerIconDirection

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Left` | `0` |  |
| `Right` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CooldownViewerOrientation

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Horizontal` | `0` |  |
| `Vertical` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CooldownViewerSound

Enumeration · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TextToSpeech` | `0` |  |
| `AnimalsCat` | `1` |  |
| `AnimalsChicken` | `2` |  |
| `AnimalsCow` | `3` |  |
| `AnimalsGnoll` | `4` |  |
| `AnimalsGoat` | `5` |  |
| `AnimalsLion` | `6` |  |
| `AnimalsPanther` | `7` |  |
| `AnimalsRattlesnake` | `8` |  |
| `AnimalsSheep` | `9` |  |
| `AnimalsWolf` | `10` |  |
| `DevicesBoatHorn` | `11` |  |
| `DevicesAirHorn` | `12` |  |
| `DevicesBikeHorn` | `13` |  |
| `DevicesCashRegister` | `14` |  |
| `DevicesJackpotBell` | `15` |  |
| `DevicesJackpotCoins` | `16` |  |
| `DevicesJackpotFail` | `17` |  |
| `DevicesRotaryPhoneDial` | `18` |  |
| `DevicesRotaryPhoneRing` | `19` |  |
| `DevicesStovePipe` | `20` |  |
| `DevicesTrashcanLid` | `21` |  |
| `ImpactsAnvilStrike` | `22` |  |
| `ImpactsBubbleSmash` | `23` |  |
| `ImpactsLowThud` | `24` |  |
| `ImpactsMetalClanks` | `25` |  |
| `ImpactsMetalRattle` | `26` |  |
| `ImpactsMetalScrape` | `27` |  |
| `ImpactsMetalWarble` | `28` |  |
| `ImpactsPopClick` | `29` |  |
| `ImpactsStrangeClang` | `30` |  |
| `ImpactsSwordScrape` | `31` |  |
| `InstrumentsBellRing` | `32` |  |
| `InstrumentsBellTrill` | `33` |  |
| `InstrumentsBrass` | `34` |  |
| `InstrumentsChimeAscending` | `35` |  |
| `InstrumentsGuitarChug` | `36` |  |
| `InstrumentsGuitarPinch` | `37` |  |
| `InstrumentsPitchPipeDistressed` | `38` |  |
| `InstrumentsPitchPipeNote` | `39` |  |
| `InstrumentsSynthBig` | `40` |  |
| `InstrumentsSynthBuzz` | `41` |  |
| `InstrumentsSynthHigh` | `42` |  |
| `InstrumentsWarhorn` | `43` |  |
| `War2AbstractWhoosh` | `44` |  |
| `War2Choir` | `45` |  |
| `War2Construction` | `46` |  |
| `War2MagicChimes` | `47` |  |
| `War2PigSqueal` | `48` |  |
| `War2Saws` | `49` |  |
| `War2Seal` | `50` |  |
| `War2Slow` | `51` |  |
| `War2Smith` | `52` |  |
| `War2SynthStinger` | `53` |  |
| `War2TrumpetRally` | `54` |  |
| `War2ZippyMagic` | `55` |  |
| `War3Bell` | `56` |  |
| `War3CrunchyBell` | `57` |  |
| `War3DrumSplash` | `58` |  |
| `War3Error` | `59` |  |
| `War3Fanfare` | `60` |  |
| `War3GateOpen` | `61` |  |
| `War3Gold` | `62` |  |
| `War3MagicShimmer` | `63` |  |
| `War3Ringout` | `64` |  |
| `War3Rooster` | `65` |  |
| `War3ShimmerBell` | `66` |  |
| `War3WolfHowl` | `67` |  |
| `ShortBellStrike` | `68` |  |
| `ShortBellTree` | `69` |  |
| `ShortBigPot` | `70` |  |
| `ShortBlades` | `71` |  |
| `ShortCoffeeMug` | `72` |  |
| `ShortCowBell` | `73` |  |
| `ShortFingerSnap` | `74` |  |
| `ShortGuitar` | `75` |  |
| `ShortKalimba` | `76` |  |
| `ShortMetalBladeDrop` | `77` |  |
| `ShortMetalBladeOnRod` | `78` |  |
| `ShortMetalImpact` | `79` |  |
| `ShortMiniWoodXylophone` | `80` |  |
| `ShortPaperCup` | `81` |  |
| `ShortSheetMetal` | `82` |  |
| `ShortStovePipe` | `83` |  |
| `ShortStovePipeBlade` | `84` |  |
| `ShortSwordShing` | `85` |  |
| `ShortSynthBleep` | `86` |  |
| `ShortSynthBlurp` | `87` |  |
| `ShortSynthError` | `88` |  |
| `ShortSynthHigh` | `89` |  |
| `ShortTriangle` | `90` |  |
| `ShortWaterDrop` | `91` |  |
| `ShortWineBottle` | `92` |  |
| `ShortWoodXylophone` | `93` |  |

NumValues 94, MinValue 0, MaxValue 93

### Enum.CooldownViewerVisibleSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Always` | `0` |  |
| `InCombat` | `1` |  |
| `Hidden` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CovenantAbilityType

Enumeration · from [CovenantsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Class` | `0` |  |
| `Signature` | `1` |  |
| `Soulbind` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CovenantSkill

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Kyrian` | `2730` |  |
| `Venthyr` | `2731` |  |
| `NightFae` | `2732` |  |
| `Necrolord` | `2733` |  |

NumValues 4, MinValue 2730, MaxValue 2733

### Enum.CovenantType

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Kyrian` | `1` |  |
| `Venthyr` | `2` |  |
| `NightFae` | `3` |  |
| `Necrolord` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.CraftingOrderCustomerCategoryType

Enumeration · from [CraftingOrderUIConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Primary` | `0` |  |
| `Secondary` | `1` |  |
| `Tertiary` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CraftingOrderDuration

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Short` | `0` |  |
| `Medium` | `1` |  |
| `Long` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CraftingOrderFlags

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `IsRecraft` | `1` |  |
| `HasNoneReagents` | `2` |  |
| `HasSomeReagents` | `4` |  |
| `HasAllReagents` | `8` |  |
| `IsFulfillable` | `16` |  |

NumValues 6, MinValue 0, MaxValue 16

### Enum.CraftingOrderItemFlags

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `NpcProvided` | `1` |  |
| `HasEnchantmentData` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CraftingOrderItemType

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Item` | `0` |  |
| `Recraft` | `1` |  |
| `CraftedResult` | `2` |  |
| `RemoveReagent` | `3` |  |
| `Deprecated` | `4` |  |
| `Currency` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.CraftingOrderReagentSource

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Any` | `0` |  |
| `Customer` | `1` |  |
| `Crafter` | `2` |  |
| `None` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.CraftingOrderReagentsType

Enumeration · from [CraftingOrderUIConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CraftingOrderUIConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `All` | `0` |  |
| `Some` | `1` |  |
| `None` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CraftingOrderResult

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Ok` | `0` |  |
| `Aborted` | `1` |  |
| `AlreadyClaimed` | `2` |  |
| `AlreadyCrafted` | `3` |  |
| `CannotBeOrdered` | `4` |  |
| `CannotCancel` | `5` |  |
| `CannotClaim` | `6` |  |
| `CannotClaimOwnOrder` | `7` |  |
| `CannotCraft` | `8` |  |
| `CannotCreate` | `9` |  |
| `CannotFulfill` | `10` |  |
| `CannotRecraft` | `11` |  |
| `CannotReject` | `12` |  |
| `CannotRelease` | `13` |  |
| `CrafterIsIgnored` | `14` |  |
| `DatabaseError` | `15` |  |
| `Expired` | `16` |  |
| `Locked` | `17` |  |
| `InvalidDuration` | `18` |  |
| `InvalidMinQuality` | `19` |  |
| `InvalidNotes` | `20` |  |
| `InvalidReagent` | `21` |  |
| `InvalidRealm` | `22` |  |
| `InvalidRecipe` | `23` |  |
| `InvalidRecraftItem` | `24` |  |
| `InvalidSort` | `25` |  |
| `InvalidTarget` | `26` |  |
| `InvalidType` | `27` |  |
| `MaxOrdersReached` | `28` |  |
| `MissingCraftingTable` | `29` |  |
| `MissingCurrency` | `30` |  |
| `MissingItem` | `31` |  |
| `MissingNpc` | `32` |  |
| `MissingOrder` | `33` |  |
| `MissingRecraftItem` | `34` |  |
| `NoAccountItems` | `35` |  |
| `NotClaimed` | `36` |  |
| `NotCrafted` | `37` |  |
| `NotInGuild` | `38` |  |
| `NotYetImplemented` | `39` |  |
| `OutOfPublicOrderCapacity` | `40` |  |
| `ServerIsNotAvailable` | `41` |  |
| `ThrottleViolation` | `42` |  |
| `TargetCannotCraft` | `43` |  |
| `TargetLocked` | `44` |  |
| `Timeout` | `45` |  |
| `TooManyCurrencies` | `46` |  |
| `TooManyItems` | `47` |  |
| `WrongVersion` | `48` |  |

NumValues 49, MinValue 0, MaxValue 48

### Enum.CraftingOrderSortType

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ItemName` | `0` |  |
| `AveTip` | `1` |  |
| `MaxTip` | `2` |  |
| `Quantity` | `3` |  |
| `Reagents` | `4` |  |
| `Tip` | `5` |  |
| `TimeRemaining` | `6` |  |
| `Status` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.CraftingOrderState

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Creating` | `1` |  |
| `Created` | `2` |  |
| `Claiming` | `3` |  |
| `Claimed` | `4` |  |
| `Rejecting` | `5` |  |
| `Rejected` | `6` |  |
| `Releasing` | `7` |  |
| `Crafting` | `8` |  |
| `Recrafting` | `9` |  |
| `Fulfilling` | `10` |  |
| `Fulfilled` | `11` |  |
| `Canceling` | `12` |  |
| `Canceled` | `13` |  |
| `Expiring` | `14` |  |
| `Expired` | `15` |  |

NumValues 16, MinValue 0, MaxValue 15

### Enum.CraftingOrderType

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Public` | `0` |  |
| `Guild` | `1` |  |
| `Personal` | `2` |  |
| `Npc` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.CraftingReagentItemFlag

Enumeration · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TooltipShowsAsStatModifications` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.CraftingReagentType

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Modifying` | `0` |  |
| `Basic` | `1` |  |
| `Finishing` | `2` |  |
| `Automatic` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.CurioRarity

Enumeration · from [DelvesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Common` | `1` |  |
| `Uncommon` | `2` |  |
| `Rare` | `3` |  |
| `Epic` | `4` |  |
| `EpicTier2` | `5` |  |

NumValues 5, MinValue 1, MaxValue 5

### Enum.CurrencyConversionResult

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NoConversion` | `0` |  |
| `Conversion` | `1` |  |
| `SkippedAccountCurrency` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CurrencyDestroyReason

Enumeration · from [CurrencyConstants_MainlineDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstants_MainlineDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Cheat` | `0` |  |
| `Spell` | `1` |  |
| `VersionUpdate` | `2` |  |
| `QuestTurnin` | `3` |  |
| `Vendor` | `4` |  |
| `Trade` | `5` |  |
| `Capped` | `6` |  |
| `Garrison` | `7` |  |
| `DroppedToCorpse` | `8` |  |
| `BonusRoll` | `9` |  |
| `FactionConversion` | `10` |  |
| `FulfillCraftingOrder` | `11` |  |
| `Script` | `12` |  |
| `ConcentrationCast` | `13` |  |
| `AccountTransfer` | `14` |  |
| `HonorLoss` | `15` |  |
| `CraftingOrderReagent` | `16` |  |
| `AccountServerConversion` | `17` |  |

NumValues 18, MinValue 0, MaxValue 17

### Enum.CurrencyFilterType

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `DiscoveredOnly` | `1` |  |
| `DiscoveredAndAllAccountTransferable` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CurrencyFlags

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `CurrencyTradable` | `1` |  |
| `CurrencyAppearsInLootWindow` | `2` |  |
| `CurrencyComputedWeeklyMaximum` | `4` |  |
| `Currency_100_Scaler` | `8` |  |
| `CurrencyNoLowLevelDrop` | `16` |  |
| `CurrencyIgnoreMaxQtyOnLoad` | `32` |  |
| `CurrencyLogOnWorldChange` | `64` |  |
| `CurrencyTrackQuantity` | `128` |  |
| `CurrencyResetTrackedQuantity` | `256` |  |
| `CurrencyUpdateVersionIgnoreMax` | `512` |  |
| `CurrencySuppressChatMessageOnVersionChange` | `1024` |  |
| `CurrencySingleDropInLoot` | `2048` |  |
| `CurrencyHasWeeklyCatchup` | `4096` |  |
| `CurrencyDoNotCompressChat` | `8192` |  |
| `CurrencyDoNotLogAcquisitionToBi` | `16384` |  |
| `CurrencyNoRaidDrop` | `32768` |  |
| `CurrencyNotPersistent` | `65536` |  |
| `CurrencyDeprecated` | `131072` |  |
| `CurrencyDynamicMaximum` | `262144` |  |
| `CurrencySuppressChatMessages` | `524288` |  |
| `CurrencyDoNotToast` | `1048576` |  |
| `CurrencyDestroyExtraOnLoot` | `2097152` |  |
| `CurrencyDontShowTotalInTooltip` | `4194304` |  |
| `CurrencyDontCoalesceInLootWindow` | `8388608` |  |
| `CurrencyAccountWide` | `16777216` |  |
| `CurrencyAllowOverflowMailer` | `33554432` |  |
| `CurrencyHideAsReward` | `67108864` |  |
| `CurrencyHasWarmodeBonus` | `134217728` |  |
| `CurrencyIsAllianceOnly` | `268435456` |  |
| `CurrencyIsHordeOnly` | `536870912` |  |
| `CurrencyLimitWarmodeBonusOncePerTooltip` | `1073741824` |  |
| `CurrencyUsesLedgerBalance` | `2147483648` |  |

NumValues 32, MinValue 1, MaxValue 2147483648

### Enum.CurrencyFlagsB

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `CurrencyBUseTotalEarnedForEarned` | `1` |  |
| `CurrencyBShowQuestXPGainInTooltip` | `2` |  |
| `CurrencyBNoNotificationMailOnOfflineProgress` | `4` |  |
| `CurrencyBBattlenetVirtualCurrency` | `8` |  |
| `FutureCurrencyFlag` | `16` |  |
| `CurrencyBDontDisplayIfZero` | `32` |  |
| `CurrencyBScaleMaxQuantityBySeasonWeeks` | `64` |  |
| `CurrencyBScaleMaxQuantityByWeeksSinceStart` | `128` |  |
| `CurrencyBForceMaxQuantityOnConversion` | `256` |  |
| `CurrencyBUnearnableBeforeMaxQuantityStart` | `512` |  |
| `CurrencyBAllowReductionByResourcefulness` | `1024` |  |
| `CurrencyBNoBonusXP` | `2048` |  |

NumValues 12, MinValue 1, MaxValue 2048

### Enum.CurrencyGainFlags

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `BonusAward` | `1` |  |
| `DroppedFromDeath` | `2` |  |
| `FromAccountServer` | `4` |  |
| `Autotracking` | `8` |  |

NumValues 5, MinValue 0, MaxValue 8

### Enum.CurrencyNameStyle

Enumeration · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Symbol` | `0` | A symbolic name for a currency, such as '$' for USD. |
| `NarrowSymbol` | `1` | The shortest narrow currency symbol, such as '$' instead of 'US$' for USD in en-CA. |
| `Long` | `2` | The long name for a currency, such as 'US Dollar' for USD. |
| `FormalSymbol` | `3` | The formal currency symbol is similar to the regular currency symbol, but it always takes the form used in formal settings such as banking; for example, 'NT$' instead of '$' for TWD in zh-TW. |
| `VariantSymbol` | `4` | The variant symbol for a currency is an alternative symbol that is not necessarily as widely used as the regular symbol. |

NumValues 5, MinValue 0, MaxValue 4

### Enum.CurrencyTokenCategoryFlags

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FlagSortLast` | `1` |  |
| `FlagPlayerItemAssignment` | `2` |  |
| `Hidden` | `4` |  |
| `Virtual` | `8` |  |
| `StartsCollapsed` | `16` |  |

NumValues 5, MinValue 1, MaxValue 16

### Enum.CurrencyType

Enumeration · from [MoneyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MoneyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Copper` | `0` |  |
| `Silver` | `1` |  |
| `Gold` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CurrencyWeeksFromStartOption

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DebugLogging` | `1` |  |
| `IgnoreTimeBeforeStart` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.Cursormode

Enumeration · from [CursorConstDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CursorConstDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NoCursor` | `0` |  |
| `PointCursor` | `1` |  |
| `CastCursor` | `2` |  |
| `BuyCursor` | `3` |  |
| `AttackCursor` | `4` |  |
| `InteractCursor` | `5` |  |
| `SpeakCursor` | `6` |  |
| `InspectCursor` | `7` |  |
| `PickupCursor` | `8` |  |
| `TaxiCursor` | `9` |  |
| `TrainerCursor` | `10` |  |
| `MineCursor` | `11` |  |
| `SkinCursor` | `12` |  |
| `GatherCursor` | `13` |  |
| `LockCursor` | `14` |  |
| `MailCursor` | `15` |  |
| `LootAllCursor` | `16` |  |
| `RepairCursor` | `17` |  |
| `RepairnpcCursor` | `18` |  |
| `ItemCursor` | `19` |  |
| `SkinHordeCursor` | `20` |  |
| `SkinAllianceCursor` | `21` |  |
| `InnkeeperCursor` | `22` |  |
| `CampaignQuestCursor` | `23` |  |
| `CampaignQuestTurninCursor` | `24` |  |
| `QuestCursor` | `25` |  |
| `QuestRepeatableCursor` | `26` |  |
| `QuestTurninCursor` | `27` |  |
| `QuestLegendaryCursor` | `28` |  |
| `QuestLegendaryTurninCursor` | `29` |  |
| `QuestImportantCursor` | `30` |  |
| `QuestImportantTurninCursor` | `31` |  |
| `QuestMetaCursor` | `32` |  |
| `QuestMetaTurninCursor` | `33` |  |
| `QuestRecurringCursor` | `34` |  |
| `QuestRecurringTurninCursor` | `35` |  |
| `VehicleCursor` | `36` |  |
| `MapPinCursor` | `37` |  |
| `PingCursor` | `38` |  |
| `EnchantCursor` | `39` |  |
| `StablemasterCursor` | `40` |  |
| `PaletteCursor` | `41` |  |
| `BroomCursor` | `42` |  |
| `HoldingHandCursor` | `43` |  |
| `GrabbingHandCursor` | `44` |  |
| `UIMoveCursor` | `45` |  |
| `UIResizeCursor` | `46` |  |
| `GamepadInteractCursor` | `47` |  |
| `PointErrorCursor` | `48` |  |
| `CastErrorCursor` | `49` |  |
| `BuyErrorCursor` | `50` |  |
| `AttackErrorCursor` | `51` |  |
| `InteractErrorCursor` | `52` |  |
| `SpeakErrorCursor` | `53` |  |
| `InspectErrorCursor` | `54` |  |
| `PickupErrorCursor` | `55` |  |
| `TaxiErrorCursor` | `56` |  |
| `TrainerErrorCursor` | `57` |  |
| `MineErrorCursor` | `58` |  |
| `SkinErrorCursor` | `59` |  |
| `GatherErrorCursor` | `60` |  |
| `LockErrorCursor` | `61` |  |
| `MailErrorCursor` | `62` |  |
| `LootAllErrorCursor` | `63` |  |
| `RepairErrorCursor` | `64` |  |
| `RepairnpcErrorCursor` | `65` |  |
| `ItemErrorCursor` | `66` |  |
| `SkinHordeErrorCursor` | `67` |  |
| `SkinAllianceErrorCursor` | `68` |  |
| `InnkeeperErrorCursor` | `69` |  |
| `CampaignQuestErrorCursor` | `70` |  |
| `CampaignQuestTurninErrorCursor` | `71` |  |
| `QuestErrorCursor` | `72` |  |
| `QuestRepeatableErrorCursor` | `73` |  |
| `QuestTurninErrorCursor` | `74` |  |
| `QuestLegendaryErrorCursor` | `75` |  |
| `QuestLegendaryTurninErrorCursor` | `76` |  |
| `QuestImportantErrorCursor` | `77` |  |
| `QuestImportantTurninErrorCursor` | `78` |  |
| `QuestMetaErrorCursor` | `79` |  |
| `QuestMetaTurninErrorCursor` | `80` |  |
| `QuestRecurringErrorCursor` | `81` |  |
| `QuestRecurringTurninErrorCursor` | `82` |  |
| `VehicleErrorCursor` | `83` |  |
| `MapPinErrorCursor` | `84` |  |
| `PingErrorCursor` | `85` |  |
| `EnchantErrorCursor` | `86` |  |
| `StablemasterErrorCursor` | `87` |  |
| `PaletteErrorCursor` | `88` |  |
| `BroomErrorCursor` | `89` |  |
| `HoldingHandErrorCursor` | `90` |  |
| `GrabbingHandErrorCursor` | `91` |  |
| `CustomCursor` | `92` |  |

NumValues 93, MinValue 0, MaxValue 92

### Enum.CursorStyle

Enumeration · from [CursorConstDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CursorConstDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Mouse` | `0` |  |
| `Crosshair` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CustomAuraButtonDispelTypeStealableFilter

Enumeration · from [AuraContainerSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Stealable` | `0` | Shows the dispel type only for stealable auras. |
| `NotStealable` | `1` | Shows the dispel type only for non-stealable auras. |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CustomAuraButtonDispelTypeTextureStyle

Enumeration · from [AuraContainerSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Border` | `0` | Uses a built-in border based on the aura's dispel type. |
| `BorderWithIcon` | `1` | Uses a built-in border with a corner icon based on the aura's dispel type. |
| `Icon` | `2` | Uses a built-in icon based on the aura's dispel type. |
| `PreserveAsset` | `3` | Preserves the texture's existing asset. |
| `CustomAsset` | `4` | Uses a custom texture asset selected from the configured dispel type asset map. |

NumValues 5, MinValue 0, MaxValue 4

### Enum.CustomAuraButtonUpdateMode

Enumeration · from [AuraContainerSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Assignment` | `0` | Applies a newly assigned aura, resetting presentation state rather than transitioning from the previous aura. |
| `Update` | `1` | Refreshes the current aura assignment, allowing presentation state to retain continuity. |

NumValues 2, MinValue 0, MaxValue 1

### Enum.Damageclass

Enumeration · from [DamageConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Physical` | `0` |  |
| `Holy` | `1` |  |
| `Fire` | `2` |  |
| `Nature` | `3` |  |
| `Frost` | `4` |  |
| `Shadow` | `5` |  |
| `Arcane` | `6` |  |
| `FirstResist` | `2` |  |
| `LastResist` | `6` |  |
| `MaskNone` | `0` |  |
| `MaskPhysical` | `1` |  |
| `MaskHoly` | `2` |  |
| `MaskFire` | `4` |  |
| `MaskNature` | `8` |  |
| `MaskFrost` | `16` |  |
| `MaskShadow` | `32` |  |
| `MaskArcane` | `64` |  |
| `AllPhysical` | `1` |  |
| `AllMagical` | `126` |  |
| `All` | `127` |  |
| `MaskFlamestrike` | `5` |  |
| `MaskFroststrike` | `17` |  |
| `MaskSpellstrike` | `65` |  |
| `MaskShadowstrike` | `33` |  |
| `MaskStormstrike` | `9` |  |
| `MaskHolystrike` | `3` |  |
| `MaskFrostfire` | `20` |  |
| `MaskSpellfire` | `68` |  |
| `MaskFirestorm` | `12` |  |
| `MaskShadowflame` | `36` |  |
| `MaskHolyfire` | `6` |  |
| `MaskSpellfrost` | `80` |  |
| `MaskFroststorm` | `24` |  |
| `MaskShadowfrost` | `48` |  |
| `MaskHolyfrost` | `18` |  |
| `MaskSpellstorm` | `72` |  |
| `MaskSpellshadow` | `96` |  |
| `MaskDivine` | `66` |  |
| `MaskShadowstorm` | `40` |  |
| `MaskHolystorm` | `10` |  |
| `MaskTwilight` | `34` |  |
| `MaskElemental` | `28` |  |
| `MaskChromatic` | `62` |  |
| `MaskMagical` | `126` |  |
| `MaskChaos` | `124` |  |
| `MaskCosmic` | `106` |  |

NumValues 46, MinValue 0, MaxValue 127

### Enum.DamageclassType

Enumeration · from [DamageConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Physical` | `0` |  |
| `Magical` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.DamageMeterCombineSessionType

Enumeration · from [DamageMeterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `ChallengeMode` | `1` |  |
| `Arena` | `2` |  |
| `ArenaMultiRound` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.DamageMeterNumbers

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Minimal` | `0` |  |
| `Compact` | `1` |  |
| `Complete` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.DamageMeterOverrideType

Enumeration · from [DamageMeterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Ignore` | `0` |  |
| `AllowFriendlyFire` | `1` |  |
| `RedirectSourceToOwner` | `2` |  |
| `RedirectSourceToAuraCaster` | `3` |  |
| `IgnoreForAbsorbSpell` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.DamageMeterSessionType

Enumeration · from [DamageMeterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Overall` | `0` |  |
| `Current` | `1` |  |
| `Expired` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.DamageMeterSourceDisplayType

Enumeration · from [DamageMeterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Ally` | `1` |  |
| `Enemy` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.DamageMeterSpellDetailsDisplayType

Enumeration · from [DamageMeterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SpellCasted` | `0` |  |
| `UnitSpecificSpellCasted` | `1` |  |
| `SpellAffected` | `2` |  |
| `Deaths` | `3` |  |
| `EnemyDamageTaken` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.DamageMeterStorageType

Enumeration · from [DamageMeterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Damage` | `0` |  |
| `HealingAndAbsorbs` | `1` |  |
| `Absorbs` | `2` |  |
| `Interrupts` | `3` |  |
| `Dispels` | `4` |  |
| `DamageTaken` | `5` |  |
| `AvoidableDamageTaken` | `6` |  |
| `Deaths` | `7` |  |
| `EnemyDamageTaken` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.DamageMeterStyle

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `Thin` | `1` |  |
| `Bordered` | `2` |  |
| `FullBackground` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.DamageMeterType

Enumeration · from [DamageMeterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DamageDone` | `0` |  |
| `Dps` | `1` |  |
| `HealingDone` | `2` |  |
| `Hps` | `3` |  |
| `Absorbs` | `4` |  |
| `Interrupts` | `5` |  |
| `Dispels` | `6` |  |
| `DamageTaken` | `7` |  |
| `AvoidableDamageTaken` | `8` |  |
| `Deaths` | `9` |  |
| `EnemyDamageTaken` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.DamageMeterVisibility

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Always` | `0` |  |
| `InCombat` | `1` |  |
| `Hidden` | `2` |  |
| `InGroup` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.DateTimeStyle

Enumeration · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` | Do not include this date or time portion in the formatter. |
| `Short` | `1` | Use the shortest locale format, generally numeric, such as 12/13/52 or 3:30pm. |
| `Medium` | `2` | Use a longer locale format than Short, such as abbreviated month names for dates. |
| `Long` | `3` | Use a longer locale format with fuller names or time fields than Medium. |
| `Full` | `4` | Use the most completely specified locale format, such as weekday, era, or time zone when applicable. |

NumValues 5, MinValue 0, MaxValue 4

### Enum.DisableAccountProfilesFlags

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Document` | `1` |  |
| `SharedCollections` | `2` |  |
| `MountsCollections` | `4` |  |
| `PetsCollections` | `8` |  |
| `ItemsCollections` | `16` |  |
| `DecorsCollections` | `32` |  |

NumValues 7, MinValue 0, MaxValue 32

### Enum.DiscordAccountType

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Normal` | `0` |  |
| `Provisional` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.DiscordChannelID

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InvalidDiscordID` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.DiscordDisplayNameType

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `LastOnline` | `1` |  |
| `GlobalName` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.DiscordGuildID

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InvalidDiscordID` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.DiscordGuildSettings

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SeparateStream` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.DiscordID

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InvalidDiscordID` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.DiscordLobbyID

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InvalidDiscordID` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.DiscordMemberID

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InvalidDiscordID` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.DiscordMessageID

Enumeration · from [DiscordConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InvalidDiscordID` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.DurationTextBindingProperty

Enumeration · from [DurationTextBindingSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DurationTextBindingSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `RemainingDuration` | `0` |  |
| `RemainingPercent` | `1` |  |
| `ElapsedDuration` | `2` |  |
| `ElapsedPercent` | `3` |  |
| `TotalDuration` | `4` |  |
| `StartTime` | `5` |  |
| `EndTime` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.DurationTimeModifier

Enumeration · from [LuaDurationObjectSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaDurationObjectSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `RealTime` | `0` | Use real time for duration calculations. Durations will speed up or slow down based on the applied mod time. |
| `BaseTime` | `1` | Use base time for duration calculations. Durations will be unaffected the applied mod time. |

NumValues 2, MinValue 0, MaxValue 1

### Enum.EditModeAccountSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ShowGrid` | `0` |  |
| `GridSpacing` | `1` |  |
| `SettingsExpanded` | `2` |  |
| `ShowTargetAndFocus` | `3` |  |
| `ShowStanceBar` | `4` |  |
| `ShowPetActionBar` | `5` |  |
| `ShowPossessActionBar` | `6` |  |
| `ShowCastBar` | `7` |  |
| `ShowEncounterBar` | `8` |  |
| `ShowExtraAbilities` | `9` |  |
| `ShowBuffsAndDebuffs` | `10` |  |
| `DeprecatedShowDebuffFrame` | `11` |  |
| `ShowPartyFrames` | `12` |  |
| `ShowRaidFrames` | `13` |  |
| `ShowTalkingHeadFrame` | `14` |  |
| `ShowVehicleLeaveButton` | `15` |  |
| `ShowBossFrames` | `16` |  |
| `ShowArenaFrames` | `17` |  |
| `ShowLootFrame` | `18` |  |
| `ShowHudTooltip` | `19` |  |
| `ShowStatusTrackingBar2` | `20` |  |
| `ShowDurabilityFrame` | `21` |  |
| `EnableSnap` | `22` |  |
| `EnableAdvancedOptions` | `23` |  |
| `ShowPetFrame` | `24` |  |
| `ShowTimerBars` | `25` |  |
| `ShowVehicleSeatIndicator` | `26` |  |
| `ShowArchaeologyBar` | `27` |  |
| `ShowCooldownViewer` | `28` |  |
| `ShowPersonalResourceDisplay` | `29` |  |
| `ShowEncounterEvents` | `30` |  |
| `ShowDamageMeter` | `31` |  |
| `ShowExternalDefensives` | `32` |  |
| `ShowRaidWarning` | `33` |  |
| `ShowTotemActionBar` | `34` |  |
| `ShowGroupFinder` | `35` |  |
| `ShowLossOfControl` | `36` |  |
| `ShowSwingTimer` | `37` |  |

NumValues 38, MinValue 0, MaxValue 37

### Enum.EditModeActionBarSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Orientation` | `0` |  |
| `NumRows` | `1` |  |
| `NumIcons` | `2` |  |
| `IconSize` | `3` |  |
| `IconPadding` | `4` |  |
| `VisibleSetting` | `5` |  |
| `HideBarArt` | `6` |  |
| `DeprecatedSnapToSide` | `7` |  |
| `HideBarScrolling` | `8` |  |
| `AlwaysShowButtons` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.EditModeActionBarSystemIndices

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `MainBar` | `1` |  |
| `Bar2` | `2` |  |
| `Bar3` | `3` |  |
| `RightBar1` | `4` |  |
| `RightBar2` | `5` |  |
| `ExtraBar1` | `6` |  |
| `ExtraBar2` | `7` |  |
| `ExtraBar3` | `8` |  |
| `StanceBar` | `11` |  |
| `PetActionBar` | `12` |  |
| `PossessActionBar` | `13` |  |

NumValues 11, MinValue 1, MaxValue 13

### Enum.EditModeArchaeologyBarSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Size` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.EditModeAuraFrameSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Orientation` | `0` |  |
| `IconWrap` | `1` |  |
| `IconDirection` | `2` |  |
| `IconLimitBuffFrame` | `3` |  |
| `IconLimitDebuffFrame` | `4` |  |
| `IconSize` | `5` |  |
| `IconPadding` | `6` |  |
| `DeprecatedShowFull` | `7` |  |
| `VisibleSetting` | `8` |  |
| `Opacity` | `9` |  |
| `ShowDispelType` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.EditModeAuraFrameSystemIndices

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `BuffFrame` | `1` |  |
| `DebuffFrame` | `2` |  |
| `ExternalDefensivesFrame` | `3` |  |

NumValues 3, MinValue 1, MaxValue 3

### Enum.EditModeBagsSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Orientation` | `0` |  |
| `Direction` | `1` |  |
| `Size` | `2` |  |
| `BagSlotPadding` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.EditModeCastBarSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `BarSize` | `0` |  |
| `LockToPlayerFrame` | `1` |  |
| `ShowCastTime` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EditModeChatFrameSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `WidthHundreds` | `0` |  |
| `WidthTensAndOnes` | `1` |  |
| `HeightHundreds` | `2` |  |
| `HeightTensAndOnes` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.EditModeCooldownViewerSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Orientation` | `0` |  |
| `IconLimit` | `1` |  |
| `IconDirection` | `2` |  |
| `IconSize` | `3` |  |
| `IconPadding` | `4` |  |
| `Opacity` | `5` |  |
| `VisibleSetting` | `6` |  |
| `BarContent` | `7` |  |
| `HideWhenInactive` | `8` |  |
| `ShowTimer` | `9` |  |
| `ShowTooltips` | `10` |  |
| `BarWidthScale` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.EditModeCooldownViewerSystemIndices

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Essential` | `1` |  |
| `Utility` | `2` |  |
| `BuffIcon` | `3` |  |
| `BuffBar` | `4` |  |

NumValues 4, MinValue 1, MaxValue 4

### Enum.EditModeDamageMeterSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Visibility` | `0` |  |
| `Style` | `1` |  |
| `Numbers` | `2` |  |
| `FrameWidth` | `3` |  |
| `FrameHeight` | `4` |  |
| `Padding` | `5` |  |
| `Transparency` | `6` |  |
| `ObsoleteReuse1` | `7` |  |
| `ShowSpecIcon` | `8` |  |
| `ShowClassColor` | `9` |  |
| `BarHeight` | `10` |  |
| `TextSize` | `11` |  |
| `BackgroundTransparency` | `12` |  |

NumValues 13, MinValue 0, MaxValue 12

### Enum.EditModeDurabilityFrameSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Size` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.EditModeEncounterEventsSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Orientation` | `0` |  |
| `IconDirection` | `1` |  |
| `ShowSpellName` | `2` |  |
| `IconSize` | `3` |  |
| `OverallSize` | `4` |  |
| `BackgroundTransparency` | `5` |  |
| `Transparency` | `6` |  |
| `Visibility` | `7` |  |
| `TooltipAnchor` | `8` |  |
| `ShowTimer` | `9` |  |
| `ViewType` | `10` |  |
| `FlipHorizontally` | `11` |  |
| `BarWidth` | `12` |  |
| `Padding` | `13` |  |

NumValues 14, MinValue 0, MaxValue 13

### Enum.EditModeEncounterEventsSystemIndices

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Timeline` | `1` |  |
| `CriticalWarnings` | `2` |  |
| `MediumWarnings` | `3` |  |
| `NormalWarnings` | `4` |  |

NumValues 4, MinValue 1, MaxValue 4

### Enum.EditModeGamepadMainActionBarSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Compact` | `0` |  |
| `ShowEmptyBars` | `1` |  |
| `ShowButtonPrompts` | `2` |  |
| `ShowHighlight` | `3` |  |
| `ShouldExpand` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.EditModeGroupFinderSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Size` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.EditModeLayoutType

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Preset` | `0` |  |
| `Account` | `1` |  |
| `Character` | `2` |  |
| `Override` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.EditModeLossOfControlSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Size` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.EditModeMainActionBarEndCapSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Hidden` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.EditModeMainActionBarEndCapSystemIndices

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `EndCapLeft` | `1` |  |
| `EndCapRight` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.EditModeMicroMenuSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Orientation` | `0` |  |
| `Order` | `1` |  |
| `Size` | `2` |  |
| `DeprecatedEyeSize` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.EditModeMinimapSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HeaderUnderneath` | `0` |  |
| `RotateMinimap` | `1` |  |
| `Size` | `2` |  |
| `IconScale` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.EditModeObjectiveTrackerSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Height` | `0` |  |
| `Opacity` | `1` |  |
| `TextSize` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EditModePersonalResourceDisplaySetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HideHealth` | `0` |  |
| `DeprecatedOnlyShowInCombat` | `1` |  |
| `HidePower` | `2` |  |
| `HideClassInfo` | `3` |  |
| `HealthBarHeight` | `4` |  |
| `PowerBarHeight` | `5` |  |
| `Padding` | `6` |  |
| `Opacity` | `7` |  |
| `VisibleSetting` | `8` |  |
| `Size` | `9` |  |
| `HideClassInfoOnPlayerFrame` | `10` |  |
| `ShowClassColor` | `11` |  |
| `BarWidth` | `12` |  |
| `ShowBarText` | `13` |  |
| `HideAltPower` | `14` |  |

NumValues 15, MinValue 0, MaxValue 14

### Enum.EditModePresetLayouts

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Modern` | `0` |  |
| `Classic` | `1` |  |
| `Gamepad` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EditModeRaidWarningSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.EditModeSettingDisplayType

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Dropdown` | `0` |  |
| `Checkbox` | `1` |  |
| `Slider` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EditModeStatusTrackingBarSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Height` | `0` |  |
| `Width` | `1` |  |
| `TextSize` | `2` |  |
| `Size` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.EditModeStatusTrackingBarSystemIndices

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `StatusTrackingBar1` | `1` |  |
| `StatusTrackingBar2` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.EditModeSwingTimerSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Scale` | `0` |  |
| `Opacity` | `1` |  |
| `Visibility` | `2` |  |
| `Width` | `3` |  |
| `Height` | `4` |  |
| `ShowBarTitle` | `5` |  |
| `ShowTime` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.EditModeSwingTimerSystemIndices

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `MainHand` | `1` |  |
| `OffHand` | `2` |  |
| `Ranged` | `3` |  |

NumValues 3, MinValue 1, MaxValue 3

### Enum.EditModeSwingTimerVisibility

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Always` | `0` |  |
| `InCombat` | `1` |  |
| `Hidden` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EditModeSystem

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ActionBar` | `0` |  |
| `CastBar` | `1` |  |
| `Minimap` | `2` |  |
| `UnitFrame` | `3` |  |
| `EncounterBar` | `4` |  |
| `ExtraAbilities` | `5` |  |
| `AuraFrame` | `6` |  |
| `TalkingHeadFrame` | `7` |  |
| `ChatFrame` | `8` |  |
| `VehicleLeaveButton` | `9` |  |
| `LootFrame` | `10` |  |
| `HudTooltip` | `11` |  |
| `ObjectiveTracker` | `12` |  |
| `MicroMenu` | `13` |  |
| `Bags` | `14` |  |
| `StatusTrackingBar` | `15` |  |
| `DurabilityFrame` | `16` |  |
| `TimerBars` | `17` |  |
| `VehicleSeatIndicator` | `18` |  |
| `ArchaeologyBar` | `19` |  |
| `CooldownViewer` | `20` |  |
| `PersonalResourceDisplay` | `21` |  |
| `EncounterEvents` | `22` |  |
| `DamageMeter` | `23` |  |
| `RaidWarning` | `24` |  |
| `TotemActionBar` | `25` |  |
| `MainActionBarEndCap` | `26` |  |
| `GroupFinder` | `27` |  |
| `LossOfControl` | `28` |  |
| `SwingTimer` | `29` |  |
| `GamepadMainActionBar` | `30` |  |

NumValues 31, MinValue 0, MaxValue 30

### Enum.EditModeTimerBarsSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Size` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.EditModeUnitFrameSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HidePortrait` | `0` |  |
| `CastBarUnderneath` | `1` |  |
| `BuffsOnTop` | `2` |  |
| `UseLargerFrame` | `3` |  |
| `UseRaidStylePartyFrames` | `4` |  |
| `ShowPartyFrameBackground` | `5` |  |
| `UseHorizontalGroups` | `6` |  |
| `CastBarOnSide` | `7` |  |
| `ShowCastTime` | `8` |  |
| `ViewRaidSize` | `9` |  |
| `FrameWidth` | `10` |  |
| `FrameHeight` | `11` |  |
| `DisplayBorder` | `12` |  |
| `RaidGroupDisplayType` | `13` |  |
| `SortPlayersBy` | `14` |  |
| `RowSize` | `15` |  |
| `FrameSize` | `16` |  |
| `ViewArenaSize` | `17` |  |
| `AuraOrganizationType` | `18` |  |
| `DebuffIconSize` | `19` |  |
| `Opacity` | `20` |  |
| `BigDefensiveIconSize` | `21` |  |
| `BuffIconSize` | `22` |  |

NumValues 23, MinValue 0, MaxValue 22

### Enum.EditModeUnitFrameSystemIndices

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Player` | `1` |  |
| `Target` | `2` |  |
| `Focus` | `3` |  |
| `Party` | `4` |  |
| `Raid` | `5` |  |
| `Boss` | `6` |  |
| `Arena` | `7` |  |
| `Pet` | `8` |  |

NumValues 8, MinValue 1, MaxValue 8

### Enum.EditModeVehicleSeatIndicatorSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Size` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.EncounterEventCastState

Enumeration · from [DungeonEncounterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DungeonEncounterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Casting` | `1` |  |
| `NotCasting` | `2` |  |
| `Expired` | `3` |  |

NumValues 3, MinValue 1, MaxValue 3

### Enum.EncounterEventColorTrigger

Enumeration · from [EncounterEventsSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterEventsSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TextWarning` | `0` | Color to be used when an encounter event shown as a text warning alert. |
| `TimelineEvent` | `1` | Color to be used when an encounter event is placed on the timeline. |
| `TimelineEventHighlight` | `2` | Color to be used when an encounter event reaches its 'highlight' duration on the timeline (typically, ~5s before the cast is due). |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EncounterEventIconmask

Enumeration · from [DungeonEncounterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DungeonEncounterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DeadlyEffect` | `1` |  |
| `EnrageEffect` | `2` |  |
| `BleedEffect` | `4` |  |
| `MagicEffect` | `8` |  |
| `DiseaseEffect` | `16` |  |
| `CurseEffect` | `32` |  |
| `PoisonEffect` | `64` |  |
| `TankRole` | `128` |  |
| `HealerRole` | `256` |  |
| `DpsRole` | `512` |  |

NumValues 10, MinValue 1, MaxValue 512

### Enum.EncounterEventSeverity

Enumeration · from [DungeonEncounterConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DungeonEncounterConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Low` | `0` |  |
| `Medium` | `1` |  |
| `High` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EncounterEventsIconDirection

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Left` | `0` |  |
| `Right` | `1` |  |
| `Top` | `0` |  |
| `Bottom` | `1` |  |

NumValues 4, MinValue 0, MaxValue 1

### Enum.EncounterEventsOrientation

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Horizontal` | `0` |  |
| `Vertical` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.EncounterEventSoundTrigger

Enumeration · from [EncounterEventsSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterEventsSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `OnTextWarningShown` | `0` | Trigger to be activated when an text warning is initially shown for an encounter event. |
| `OnTimelineEventFinished` | `1` | Trigger to be activated when an encounter event on the timeline transitions to a finished (ie. casted, or resolved) state. |
| `OnTimelineEventHighlight` | `2` | Trigger to be activated when an encounter event reaches its 'highlight' duration on the timeline (typically, ~5s before the cast is due). |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EncounterEventsTooltipAnchor

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Hidden` | `0` |  |
| `Default` | `1` |  |
| `Cursor` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EncounterEventsViewType

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Timeline` | `0` |  |
| `Bars` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.EncounterEventsVisibility

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Always` | `0` |  |
| `InEncounter` | `1` |  |
| `DeprecatedHidden` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EncounterTimelineEventSortDirection

Enumeration · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Descending` | `0` | Events are sorted in descending order (longest time remaining to shortest). |
| `Ascending` | `1` | Events are sorted in ascending order (shortest time remaining to longest). |

NumValues 2, MinValue 0, MaxValue 1

### Enum.EncounterTimelineEventSource

Enumeration · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

Enumeration of all encounter timeline event sources.

| Name | Value | Notes |
|---|---|---|
| `Encounter` | `0` | Source used for events added by an instance encounter. |
| `Script` | `1` | Source used for events added by Lua scripting APIs. This is used to apply API restrictions; the Pause/Cancel/ResumeScriptEvent functions only work on Script events. |
| `EditMode` | `2` | Source used for events added by the AddEditModeEvents script API. |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EncounterTimelineEventState

Enumeration · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

Enumeration of all encounter timeline event states.

| Name | Value | Notes |
|---|---|---|
| `Active` | `0` |  |
| `Paused` | `1` |  |
| `Finished` | `2` |  |
| `Canceled` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.EncounterTimelineIconSet

Enumeration · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TankAlert` | `1` |  |
| `HealerAlert` | `2` |  |
| `DamageAlert` | `3` |  |
| `Deadly` | `4` |  |
| `Dispel` | `5` |  |
| `Enrage` | `6` |  |

NumValues 6, MinValue 1, MaxValue 6

### Enum.EncounterTimelineTrack

Enumeration · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

Enumeration of all encounter timeline tracks., Tracks are not permitted to overlap (but may have a zero duration span), and are contiguously ordered from shortest maximum duration to longest.

| Name | Value | Notes |
|---|---|---|
| `Queued` | `0` |  |
| `Short` | `1` | This track always has a zero minimum duration. |
| `Medium` | `2` |  |
| `Long` | `3` |  |
| `Indeterminate` | `4` | This track is used as a placeholder for events whose position is not calculated and shouldn't appear on the timeline. |

NumValues 5, MinValue 0, MaxValue 4

### Enum.EncounterTimelineTrackType

Enumeration · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

Enumeration of all encounter timeline track types. Track types infer behavioral aspects of the track, for example whether or not we associate sort orders to events in the track.

| Name | Value | Notes |
|---|---|---|
| `Hidden` | `0` |  |
| `Sorted` | `1` |  |
| `Linear` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EncounterTimelineViewType

Enumeration · from [EncounterTimelineConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterTimelineConstantsDocumentation.lua)

Enumeration of view types for the timeline., View types control layout parameters for the timeline such as maximum track durations and event counts, and optimize event processing for expected display behaviors.

| Name | Value | Notes |
|---|---|---|
| `None` | `0` | Configures the view for an empty timeline display. This mode is recommended for user addons that take full control of the timeline display. |
| `Timeline` | `1` | Configures the view for a linear timeline display. |
| `Bars` | `2` | Configures the view for a sorted timer bar display. |

NumValues 3, MinValue 0, MaxValue 2

### Enum.EnvironmentalDamageFlags

Enumeration · from [DamageConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `OneTime` | `1` |  |
| `DmgIsPct` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.Environmentaldamagetype

Enumeration · from [DamageConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Fatigue` | `0` |  |
| `Drowning` | `1` |  |
| `Falling` | `2` |  |
| `Lava` | `3` |  |
| `Slime` | `4` |  |
| `Fire` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.EventRealmQueues

Enumeration · from [GameRulesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `PlunderstormSolo` | `1` |  |
| `PlunderstormDuo` | `2` |  |
| `PlunderstormTrio` | `4` |  |
| `PlunderstormTraining` | `8` |  |

NumValues 5, MinValue 0, MaxValue 8

### Enum.EventToastDisplayType

Enumeration · from [UIEventToastConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIEventToastConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NormalSingleLine` | `0` |  |
| `NormalBlockText` | `1` |  |
| `NormalTitleAndSubTitle` | `2` |  |
| `NormalTextWithIcon` | `3` |  |
| `LargeTextWithIcon` | `4` |  |
| `NormalTextWithIconAndRarity` | `5` |  |
| `Scenario` | `6` |  |
| `ChallengeMode` | `7` |  |
| `ScenarioClickExpand` | `8` |  |
| `WeeklyRewardUnlock` | `9` |  |
| `WeeklyRewardUpgrade` | `10` |  |
| `FlightpointDiscovered` | `11` |  |
| `CapstoneUnlocked` | `12` |  |
| `SingleLineWithIcon` | `13` |  |
| `Scoreboard` | `14` |  |
| `HouseUpgradeAvailable` | `15` |  |

NumValues 16, MinValue 0, MaxValue 15

### Enum.EventToastEventType

Enumeration · from [UIEventToastConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIEventToastConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `LevelUp` | `0` |  |
| `LevelUpSpell` | `1` |  |
| `LevelUpDungeon` | `2` |  |
| `LevelUpRaid` | `3` |  |
| `LevelUpPvP` | `4` |  |
| `PetBattleNewAbility` | `5` |  |
| `PetBattleFinalRound` | `6` |  |
| `PetBattleCapture` | `7` |  |
| `BattlePetLevelChanged` | `8` |  |
| `BattlePetLevelUpAbility` | `9` |  |
| `QuestBossEmote` | `10` |  |
| `MythicPlusWeeklyRecord` | `11` |  |
| `QuestTurnedIn` | `12` |  |
| `WorldStateChange` | `13` |  |
| `Scenario` | `14` |  |
| `LevelUpOther` | `15` |  |
| `PlayerAuraAdded` | `16` |  |
| `PlayerAuraRemoved` | `17` |  |
| `SpellScript` | `18` |  |
| `CriteriaUpdated` | `19` |  |
| `PvPTierUpdate` | `20` |  |
| `SpellLearned` | `21` |  |
| `TreasureItem` | `22` |  |
| `WeeklyRewardUnlock` | `23` |  |
| `WeeklyRewardUpgrade` | `24` |  |
| `FlightpointDiscovered` | `25` |  |
| `HouseUpgradeAvailable` | `26` |  |
| `RenownFactionLeveledUp` | `27` |  |

NumValues 28, MinValue 0, MaxValue 27

### Enum.EventToastFlags

Enumeration · from [UIEventToastConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIEventToastConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DisableRightClickDismiss` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.EvictionType

Enumeration · from [DistrictConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DistrictConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Outsider` | `0` |  |
| `OutsiderParty` | `1` |  |
| `JoinParty` | `2` |  |
| `LeaveParty` | `3` |  |
| `ServerExpiryNormal` | `4` |  |
| `ServerExpiryAggressive` | `5` |  |
| `ServerExpiryParty` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.ExcludedCensorSources

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Friends` | `1` |  |
| `Guild` | `2` |  |
| `Reserve1` | `4` |  |
| `Reserve2` | `8` |  |
| `Reserve3` | `16` |  |
| `Reserve4` | `32` |  |
| `Reserve5` | `64` |  |
| `Reserve6` | `128` |  |
| `All` | `255` |  |

NumValues 10, MinValue 0, MaxValue 255

### Enum.ExpansionLandingPageType

Enumeration · from [ExpansionLandingPageConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionLandingPageConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Midnight` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ExpansionLevel

Enumeration · from [ExpansionLevelConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionLevelConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `BurningCrusade` | `1` |  |
| `Northrend` | `2` |  |
| `Cataclysm` | `3` |  |
| `MistsOfPandaria` | `4` |  |
| `Draenor` | `5` |  |
| `Legion` | `6` |  |
| `BattleForAzeroth` | `7` |  |
| `Shadowlands` | `8` |  |
| `Dragonflight` | `9` |  |
| `WarWithin` | `10` |  |
| `Midnight` | `11` |  |
| `LastTitan` | `12` |  |

NumValues 13, MinValue 0, MaxValue 12

### Enum.FollowerAbilityCastResult

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `Failure` | `1` |  |
| `NoPendingCast` | `2` |  |
| `InvalidTarget` | `3` |  |
| `InvalidFollowerSpell` | `4` |  |
| `RerollNotAllowed` | `5` |  |
| `SingleMissionDuration` | `6` |  |
| `MustTargetFollower` | `7` |  |
| `MustTargetTrait` | `8` |  |
| `InvalidFollowerType` | `9` |  |
| `MustBeUnique` | `10` |  |
| `CannotTargetLimitedUseFollower` | `11` |  |
| `MustTargetLimitedUseFollower` | `12` |  |
| `AlreadyAtMaxDurability` | `13` |  |
| `CannotTargetNonAutoMissionFollower` | `14` |  |

NumValues 15, MinValue 0, MaxValue 14

### Enum.FontStringScaleAnimationMode

Enumeration · from [UISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UISharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FontSize` | `0` | Scale animations apply to the height of the font. This will cause small jumps between different font heights as the animation progresses, and may adjust the layout of text if used on a fixed-size font string. |
| `Vertex` | `1` | Scale animations apply to the vertices of the font. Scaling is smoother, but if used on non-slug fonts may cause significant pixelation of the font text, Layout of the text is not adjusted as the animation progresses, and the direction of scaling respects horizontal and vertical justification settings (eg. text at the bottom-right scaling up grows toward the top-left). |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ForbiddenAspect

Enumeration · from [ForbiddenAspectConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ForbiddenAspectConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SetToDefaults` | `1` | Restricts resetting this object to a default state. Implied automatically when any other forbidden aspect is set. |
| `ScriptBindings` | `2` | Restricts querying, replacement, or hooks of scripts on this object. |
| `UntrustedScriptExecution` | `4` | Restricts execution of all scripts for this object. Propagates to any children of this object. |
| `UntrustedLayoutScriptExecution` | `8` | Restricts execution of layout scripts (eg. OnSizeChanged) for this object. Propagates to any children of this object, and anything anchored to to this object. |
| `EventRegistrations` | `16` | Restricts querying or modifying registered script events for this object. |
| `AlwaysPropagateInput` | `32` | Forces propagation of mouse and keypress input for this object. Propagates to any children. |
| `ScriptedInput` | `64` | Restricts APIs that trigger synthetic input interactions on objects from Lua scripts. |
| `QueryFocus` | `128` | Restricts APIs that query input focus state. |
| `ChangeAnimationTarget` | `256` | Restricts APIs that can change the target object of an animation. |
| `RemoveSecretAspects` | `512` | Restricts APIs that clear secret aspects from objects. |
| `ChangeParent` | `1024` | Restricts APIs that change the parent of an object. |
| `SetTexture` | `2048` | Restricts APIs that set the texture on a texture object. |
| `QueryRotation` | `4096` | Restricts APIs that query texture rotation. |
| `QueryAnimationProgress` | `8192` | Restricts APIs that query the progress or state of animations. |
| `AddAnimations` | `16384` | Restricts APIs that add animations to animation groups. |

NumValues 15, MinValue 1, MaxValue 16384

### Enum.FragmentID

Enumeration · from [WowCSConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowCSConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `MirrorState` | `0` |  |
| `AuthMirrorState` | `1` |  |
| `EntityPosition` | `2` |  |
| `CgObject` | `3` |  |
| `JamDispatcher` | `4` |  |
| `HeartbeatData` | `5` |  |
| `FTransportLink` | `6` |  |
| `ClientObservablesData` | `7` |  |
| `TimerQueues` | `8` |  |
| `TransferSuspensionData` | `9` |  |
| `DeferredMessages` | `10` |  |
| `FPersistableJamServers` | `11` |  |
| `FPlayerJamServers` | `12` |  |
| `FLootObjectList` | `13` |  |
| `FPlayerOwnershipLink` | `14` |  |
| `FUnitAreaTriggerLink` | `15` |  |
| `Actor` | `16` |  |
| `FPhaseShiftData` | `17` |  |
| `FVendor` | `18` |  |
| `MirroredObjectC` | `19` |  |
| `FMeshObjectData` | `20` |  |
| `FHousingDecor` | `21` |  |
| `FHousingRoom` | `22` |  |
| `FHousingRoomComponentMesh` | `23` |  |
| `FHousingPlayerHouse` | `24` |  |
| `FHousingHouseDecorSet` | `25` |  |
| `FHousingHouseRoomSet` | `26` |  |
| `FHousingDecorProxy` | `27` |  |
| `FJamHousingCornerstone` | `28` |  |
| `FHousingDecorActor` | `29` |  |
| `FHousingPlotAreaTrigger` | `30` |  |
| `FNeighborhoodMirrorData` | `31` |  |
| `FMirroredPositionData` | `32` |  |
| `FPlayerHouseInfo` | `33` |  |
| `FHousingStorageMirrorData` | `34` |  |
| `FHousingFixture` | `35` |  |
| `FHousingHouseFixtureSet` | `36` |  |
| `Timer` | `37` |  |
| `FPlayerInitiativeInfo` | `38` |  |
| `FNeighborhoodStateData` | `39` |  |
| `FUnitAIGroupLink` | `40` |  |
| `FPathingDynamicLinks` | `41` |  |
| `FPathingDoor` | `42` |  |
| `FWorldStateListenerData` | `43` |  |
| `FMapObject` | `44` |  |
| `TagItem` | `200` |  |
| `TagContainer` | `201` |  |
| `TagAzeriteEmpoweredItem` | `202` |  |
| `TagAzeriteItem` | `203` |  |
| `TagUnit` | `204` |  |
| `TagPlayer` | `205` |  |
| `TagGameObject` | `206` |  |
| `TagDynamicObject` | `207` |  |
| `TagCorpse` | `208` |  |
| `TagAreaTrigger` | `209` |  |
| `TagSceneObject` | `210` |  |
| `TagConversation` | `211` |  |
| `TagAIGroup` | `212` |  |
| `TagScenario` | `213` |  |
| `TagLootObject` | `214` |  |
| `TagActivePlayer` | `215` |  |
| `TagActiveClientS` | `216` |  |
| `TagActiveObjectC` | `217` |  |
| `TagVisibleObjectC` | `218` |  |
| `TagUnitVehicle` | `219` |  |
| `TagHousingRoom` | `220` |  |
| `TagMeshObject` | `221` |  |
| `TagHousingSubdivisionObject` | `222` |  |
| `TagHousingPoolObject` | `223` |  |
| `TagHouseExteriorPiece` | `224` |  |
| `TagHouseExteriorRoot` | `225` |  |
| `TagHousingDecorProxyGameObject` | `226` |  |
| `TestFragment_1` | `250` |  |
| `TestFragment_2` | `251` |  |
| `TestFragment_3` | `252` |  |
| `TestFragment_4` | `253` |  |
| `TestFragment_5` | `254` |  |
| `ReservedArchetypeSeparator` | `255` |  |

NumValues 78, MinValue 0, MaxValue 255

### Enum.GamePadPowerLevel

Enumeration · from [GamePadConstDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadConstDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Critical` | `0` |  |
| `Low` | `1` |  |
| `Medium` | `2` |  |
| `High` | `3` |  |
| `Wired` | `4` |  |
| `Unknown` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.GameRuleFlags

Enumeration · from [GameRulesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `AllowClient` | `1` |  |
| `RequiresDefault` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.GameRuleType

Enumeration · from [GameRulesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameRulesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Int` | `0` |  |
| `Float` | `1` |  |
| `Bool` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.GarrAutoBoardIndex

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `-1` |  |
| `AllyLeftBack` | `0` |  |
| `AllyRightBack` | `1` |  |
| `AllyLeftFront` | `2` |  |
| `AllyCenterFront` | `3` |  |
| `AllyRightFront` | `4` |  |
| `EnemyLeftFront` | `5` |  |
| `EnemyCenterLeftFront` | `6` |  |
| `EnemyCenterRightFront` | `7` |  |
| `EnemyRightFront` | `8` |  |
| `EnemyLeftBack` | `9` |  |
| `EnemyCenterLeftBack` | `10` |  |
| `EnemyCenterRightBack` | `11` |  |
| `EnemyRightBack` | `12` |  |

NumValues 14, MinValue -1, MaxValue 12

### Enum.GarrAutoCombatantRole

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Melee` | `1` |  |
| `RangedPhysical` | `2` |  |
| `RangedMagic` | `3` |  |
| `HealSupport` | `4` |  |
| `Tank` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.GarrAutoCombatSpellTutorialFlag

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Single` | `1` |  |
| `Column` | `2` |  |
| `Row` | `3` |  |
| `All` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.GarrAutoCombatTutorial

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SelectMission` | `1` |  |
| `PlaceCompanion` | `2` |  |
| `HealCompanion` | `4` |  |
| `LevelHeal` | `8` |  |
| `BeneficialEffect` | `16` |  |
| `AttackSingle` | `32` |  |
| `AttackColumn` | `64` |  |
| `AttackRow` | `128` |  |
| `AttackAll` | `256` |  |
| `TroopTutorial` | `512` |  |
| `EnvironmentalEffect` | `1024` |  |

NumValues 11, MinValue 1, MaxValue 1024

### Enum.GarrAutoEventFlags

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `AutoAttack` | `1` |  |
| `Passive` | `2` |  |
| `Environment` | `4` |  |

NumValues 4, MinValue 0, MaxValue 4

### Enum.GarrAutoMissionEventType

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `MeleeDamage` | `0` |  |
| `RangeDamage` | `1` |  |
| `SpellMeleeDamage` | `2` |  |
| `SpellRangeDamage` | `3` |  |
| `Heal` | `4` |  |
| `PeriodicDamage` | `5` |  |
| `PeriodicHeal` | `6` |  |
| `ApplyAura` | `7` |  |
| `RemoveAura` | `8` |  |
| `Died` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.GarrAutoPreviewTargetType

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Damage` | `1` |  |
| `Heal` | `2` |  |
| `Buff` | `4` |  |
| `Debuff` | `8` |  |

NumValues 5, MinValue 0, MaxValue 8

### Enum.GarrFollowerMissionCompleteState

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Alive` | `0` |  |
| `KilledByMissionFailure` | `1` |  |
| `SavedByPreventDeath` | `2` |  |
| `OutOfDurability` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.GarrFollowerQuality

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Common` | `1` |  |
| `Uncommon` | `2` |  |
| `Rare` | `3` |  |
| `Epic` | `4` |  |
| `Legendary` | `5` |  |
| `Title` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.GarrisonFollowerType

Enumeration · from [GARRISON_FOLLOWER_TYPEConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GARRISON_FOLLOWER_TYPEConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FollowerType_6_0_GarrisonFollower` | `1` |  |
| `FollowerType_6_0_Boat` | `2` |  |
| `FollowerType_7_0_GarrisonFollower` | `4` |  |
| `FollowerType_8_0_GarrisonFollower` | `22` |  |
| `FollowerType_9_0_GarrisonFollower` | `123` |  |

NumValues 5, MinValue 1, MaxValue 123

### Enum.GarrisonTalentAvailability

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Available` | `0` |  |
| `Unavailable` | `1` |  |
| `UnavailableAnotherIsResearching` | `2` |  |
| `UnavailableNotEnoughResources` | `3` |  |
| `UnavailableNotEnoughGold` | `4` |  |
| `UnavailableTierUnavailable` | `5` |  |
| `UnavailablePlayerCondition` | `6` |  |
| `UnavailableAlreadyHave` | `7` |  |
| `UnavailableRequiresPrerequisiteTalent` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.GarrisonType

Enumeration · from [GARRISON_TYPEConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GARRISON_TYPEConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Type_6_0_Garrison` | `2` |  |
| `Type_7_0_Garrison` | `3` |  |
| `Type_8_0_Garrison` | `9` |  |
| `Type_9_0_Garrison` | `111` |  |

NumValues 4, MinValue 2, MaxValue 111

### Enum.GarrTalentCostType

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Initial` | `0` |  |
| `Respec` | `1` |  |
| `MakePermanent` | `2` |  |
| `TreeReset` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.GarrTalentFeatureSubtype

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Generic` | `0` |  |
| `Bastion` | `1` |  |
| `Revendreth` | `2` |  |
| `Ardenweald` | `3` |  |
| `Maldraxxus` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.GarrTalentFeatureType

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Generic` | `0` |  |
| `AnimaDiversion` | `1` |  |
| `TravelPortals` | `2` |  |
| `Adventures` | `3` |  |
| `ReservoirUpgrades` | `4` |  |
| `SanctumUnique` | `5` |  |
| `SoulBinds` | `6` |  |
| `AnimaDiversionMap` | `7` |  |
| `Cyphers` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.GarrTalentResearchCostSource

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Talent` | `0` |  |
| `Tree` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.GarrTalentSocketType

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Spell` | `1` |  |
| `Conduit` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.GarrTalentTreeType

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Tiers` | `0` |  |
| `Classic` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.GarrTalentType

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Standard` | `0` |  |
| `Minor` | `1` |  |
| `Major` | `2` |  |
| `Socket` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.GarrTalentUI

Enumeration · from [GarrisonConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GarrisonConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Generic` | `0` |  |
| `CovenantSanctum` | `1` |  |
| `SoulBinds` | `2` |  |
| `AnimaDiversionMap` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.GossipNpcOption

Enumeration · from [GossipConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Vendor` | `1` |  |
| `Taxinode` | `2` |  |
| `Trainer` | `3` |  |
| `SpiritHealer` | `4` |  |
| `Binder` | `5` |  |
| `Banker` | `6` |  |
| `PetitionVendor` | `7` |  |
| `GuildTabardVendor` | `8` |  |
| `Battlemaster` | `9` |  |
| `Auctioneer` | `10` |  |
| `TalentMaster` | `11` |  |
| `Stablemaster` | `12` |  |
| `PetSpecializationMaster` | `13` |  |
| `GuildBanker` | `14` |  |
| `Spellclick` | `15` |  |
| `DisableXPGain` | `16` |  |
| `EnableXPGain` | `17` |  |
| `Mailbox` | `18` |  |
| `WorldPvPQueue` | `19` |  |
| `LFGDungeon` | `20` |  |
| `ArtifactRespec` | `21` |  |
| `CemeterySelect` | `22` |  |
| `SpecializationMaster` | `23` |  |
| `GlyphMaster` | `24` |  |
| `QueueScenario` | `25` |  |
| `GarrisonArchitect` | `26` |  |
| `GarrisonMissionNpc` | `27` |  |
| `ShipmentCrafter` | `28` |  |
| `GarrisonTradeskillNpc` | `29` |  |
| `GarrisonRecruitment` | `30` |  |
| `AdventureMap` | `31` |  |
| `GarrisonTalent` | `32` |  |
| `ContributionCollector` | `33` |  |
| `Transmogrify` | `34` |  |
| `AzeriteRespec` | `35` |  |
| `IslandsMissionNpc` | `36` |  |
| `UIItemInteraction` | `37` |  |
| `WorldMap` | `38` |  |
| `Soulbind` | `39` |  |
| `ChromieTimeNpc` | `40` |  |
| `CovenantPreviewNpc` | `41` |  |
| `RuneforgeLegendaryCrafting` | `42` |  |
| `NewPlayerGuide` | `43` |  |
| `RuneforgeLegendaryUpgrade` | `44` |  |
| `CovenantRenownNpc` | `45` |  |
| `BlackMarketAuctionHouse` | `46` |  |
| `PerksProgramVendor` | `47` |  |
| `ProfessionsCraftingOrder` | `48` |  |
| `ProfessionsOpen` | `49` |  |
| `ProfessionsCustomerOrder` | `50` |  |
| `TraitSystem` | `51` |  |
| `BarbersChoice` | `52` |  |
| `MajorFactionRenown` | `53` |  |
| `PersonalTabardVendor` | `54` |  |
| `ForgeMaster` | `55` |  |
| `CharacterBanker` | `56` |  |
| `AccountBanker` | `57` |  |
| `ProfessionRespec` | `58` |  |
| `RenameNeighborhood` | `59` |  |
| `HousingCreateGuildNeighborhood` | `60` |  |
| `HousingGetNeighborhoodCharter` | `61` |  |
| `GuildRename` | `62` |  |
| `HousingOpenCharterConfirmation` | `63` |  |
| `ItemUpgrade` | `64` |  |
| `HouseFinder` | `65` |  |
| `TieredEntrance` | `66` |  |
| `PetUntrainer` | `67` |  |
| `TransmogOptIn` | `68` |  |
| `TransmogOptOut` | `69` |  |
| `RewardsShop` | `70` |  |

NumValues 71, MinValue 0, MaxValue 70

### Enum.GossipNpcOptionDisplayFlags

Enumeration · from [GossipConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ForceInteractionOnSingleChoice` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.GossipOptionRecFlags

Enumeration · from [GossipConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GossipConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `QuestLabelPrepend` | `1` |  |
| `HideOptionIDFromClient` | `2` |  |
| `PlayMovieLabelPrepend` | `4` |  |

NumValues 3, MinValue 1, MaxValue 4

### Enum.GroupBuffItemFlags

Enumeration · from [CooldownViewerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HideByDefault` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.GuildErrorType

Enumeration · from [GuildConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `UnknownError` | `1` |  |
| `AlreadyInGuild` | `2` |  |
| `TargetAlreadyInGuild` | `3` |  |
| `InvitedToGuild` | `4` |  |
| `TargetInvitedToGuild` | `5` |  |
| `NameInvalid` | `6` |  |
| `NameAlreadyExists` | `7` |  |
| `NoPermisson` | `8` |  |
| `NotInGuild` | `9` |  |
| `TargetNotInGuild` | `10` |  |
| `PlayerNotFound` | `11` |  |
| `WrongFaction` | `12` |  |
| `TargetTooHigh` | `13` |  |
| `TargetTooLow` | `14` |  |
| `TooManyRanks` | `15` |  |
| `TooFewRanks` | `16` |  |
| `RanksLocked` | `17` |  |
| `RankInUse` | `18` |  |
| `Ignored` | `19` |  |
| `Busy` | `20` |  |
| `TargetLevelTooLow` | `21` |  |
| `TargetLevelTooHigh` | `22` |  |
| `TooManyMembers` | `23` |  |
| `InvalidBankTab` | `24` |  |
| `WithdrawLimit` | `25` |  |
| `NotEnoughMoney` | `26` |  |
| `TeamNotFound` | `27` |  |
| `BankTabFull` | `28` |  |
| `BadItem` | `29` |  |
| `TeamsLocked` | `30` |  |
| `TooMuchMoney` | `31` |  |
| `WrongBankTab` | `32` |  |
| `TooManyCreate` | `33` |  |
| `RankRequiresAuthenticator` | `34` |  |
| `BankTabLocked` | `35` |  |
| `TrialAccount` | `36` |  |
| `VeteranAccount` | `37` |  |
| `UndeletableDueToLevel` | `38` |  |
| `LockedForMove` | `39` |  |
| `GuildRepTooLow` | `40` |  |
| `CantInviteSelf` | `41` |  |
| `HasRestriction` | `42` |  |
| `BankNotFound` | `43` |  |
| `NewLeaderWrongFaction` | `44` |  |
| `GuildBankNotAvailable` | `45` |  |
| `NewLeaderWrongRealm` | `46` |  |
| `DeleteNoAppropriateLeader` | `47` |  |
| `RealmMismatch` | `48` |  |
| `InCooldown` | `49` |  |
| `ReservationExpired` | `50` |  |
| `HousingEvictError` | `51` |  |
| `Throttled` | `52` |  |
| `BankSelfFound` | `53` |  |
| `InviteBadSuperDistrict` | `54` |  |

NumValues 55, MinValue 0, MaxValue 54

### Enum.HolidayCalendarFlags

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Alliance` | `1` |  |
| `Horde` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.HolidayFlags

Enumeration · from [CalendarConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IsRegionwide` | `1` |  |
| `DontShowInCalendar` | `2` |  |
| `DontDisplayEnd` | `4` |  |
| `DontDisplayBanner` | `8` |  |
| `NotAvailableClientSide` | `16` |  |
| `DurationUseMinutes` | `32` |  |
| `BeginEventOnlyOnStageChange` | `64` |  |
| `StagesUseDatetimes` | `128` |  |

NumValues 8, MinValue 1, MaxValue 128

### Enum.HouseEditingContext

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Decor` | `1` |  |
| `Room` | `2` |  |
| `Fixture` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.HouseEditorMode

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `BasicDecor` | `1` |  |
| `ExpertDecor` | `2` |  |
| `Layout` | `3` |  |
| `Customize` | `4` |  |
| `Cleanup` | `5` |  |
| `ExteriorCustomization` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.HouseExteriorWMODataFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `UnlockedByDefault` | `1` |  |
| `AllowedInHordeNeighborhoods` | `2` |  |
| `AllowedInAllianceNeighborhoods` | `4` |  |
| `HiddenUnlessOwned` | `8` |  |

NumValues 5, MinValue 0, MaxValue 8

### Enum.HouseFinderSuggestionReason

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Owner` | `1` |  |
| `CharterInvite` | `2` |  |
| `Guild` | `4` |  |
| `BNetFriends` | `8` |  |
| `PartySync` | `16` |  |
| `Random` | `32` |  |
| `HomeOwner` | `64` |  |
| `Relinquished` | `128` |  |

NumValues 9, MinValue 0, MaxValue 128

### Enum.HouseLevelRewardType

Enumeration · from [HousingUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUISharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Value` | `0` |  |
| `Object` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HouseLevelRewardValueType

Enumeration · from [HousingUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUISharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ExteriorDecor` | `0` |  |
| `InteriorDecor` | `1` |  |
| `Rooms` | `2` |  |
| `Fixtures` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.HouseOwnerError

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Faction` | `1` |  |
| `Guild` | `2` |  |
| `GenericPermission` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.HouseVisitType

Enumeration · from [HousingUISharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUISharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unknown` | `0` |  |
| `Friend` | `1` |  |
| `Guild` | `2` |  |
| `Party` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.HousingBlueprintContentType

Enumeration · from [HousingBlueprintConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `HouseType` | `1` |  |
| `Room` | `2` |  |
| `Decor` | `3` |  |
| `Dye` | `4` |  |
| `Fixture` | `5` |  |
| `Other` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.HousingBlueprintFlag

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `AutomaticBackup` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingBlueprintType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `House` | `1` |  |
| `Room` | `2` |  |
| `Interior` | `3` |  |
| `Exterior` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.HousingBlueprintUnmetRequirementFlags

Enumeration · from [HousingBlueprintConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InsufficientBudget` | `1` |  |
| `MissingRoom` | `2` |  |
| `MissingFixture` | `4` |  |
| `MissingDecor` | `8` |  |
| `MissingDye` | `16` |  |
| `MismatchedExteriorFaction` | `32` |  |
| `HouseTypeLocked` | `64` |  |
| `HouseSizeLocked` | `128` |  |

NumValues 8, MinValue 1, MaxValue 128

### Enum.HousingBudgetType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `RoomPlacement` | `0` |  |
| `DecorPlacement` | `1` |  |
| `PetDecor` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.HousingCatalogEntryModelScenePresets

Enumeration · from [HousingCatalogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DecorDefault` | `1317` |  |
| `DecorTiny` | `1333` |  |
| `DecorSmall` | `1334` |  |
| `DecorMedium` | `1335` |  |
| `DecorLarge` | `1336` |  |
| `DecorHuge` | `1337` |  |
| `DecorCeiling` | `1338` |  |
| `DecorWall` | `1339` |  |
| `DecorFlat` | `1318` |  |
| `DecorHorizontalSurface` | `1452` |  |

NumValues 10, MinValue 1317, MaxValue 1452

### Enum.HousingCatalogEntrySize

Enumeration · from [HousingCatalogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Tiny` | `65` |  |
| `Small` | `66` |  |
| `Medium` | `67` |  |
| `Large` | `68` |  |
| `Huge` | `69` |  |

NumValues 6, MinValue 0, MaxValue 69

### Enum.HousingCatalogEntryType

Enumeration · from [HousingCatalogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalid` | `0` |  |
| `Decor` | `1` |  |
| `Room` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.HousingCatalogSortType

Enumeration · from [HousingCatalogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCatalogConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DateAdded` | `0` |  |
| `Alphabetical` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingDecorPlacementRestriction

Enumeration · from [HousingDecorSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingDecorSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TooFarAway` | `1` |  |
| `OutsideRoomBounds` | `2` |  |
| `OutsidePlotBounds` | `4` |  |
| `ChildOutsideBounds` | `8` |  |
| `InvalidTarget` | `16` |  |
| `InvalidCollision` | `32` |  |
| `InvalidLightOverlap` | `64` |  |

NumValues 7, MinValue 1, MaxValue 64

### Enum.HousingDecorTheme

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Folk` | `1` |  |
| `Rugged` | `2` |  |
| `Generic` | `3` |  |
| `NightElf` | `4` |  |
| `BloodElf` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.HousingFixtureDecorAction

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

Kinds of actions that can be taken to deal with decor attached to an Exterior Fixture that is being removed or swapped

| Name | Value | Notes |
|---|---|---|
| `Store` | `0` | Return any currently-attached decor back into storage |
| `Detach` | `1` | Detach any currently-attached decor, and leave it floating in its current position; It will NOT be re-attached to the new Exterior Fixtures |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingFixtureFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `IsDefaultFixture` | `1` |  |
| `UnlockedByDefault` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.HousingFixtureSize

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Any` | `1` |  |
| `Small` | `2` |  |
| `Medium` | `3` |  |
| `Large` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.HousingFixtureType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Base` | `9` |  |
| `Roof` | `10` |  |
| `Door` | `11` |  |
| `Window` | `12` |  |
| `RoofDetail` | `13` |  |
| `RoofWindow` | `14` |  |
| `Tower` | `15` |  |
| `Chimney` | `16` |  |

NumValues 9, MinValue 0, MaxValue 16

### Enum.HousingHouseScope

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Interior` | `1` |  |
| `Exterior` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.HousingLayoutCameraDirection

Enumeration · from [HousingLayoutUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUITypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Up` | `1` |  |
| `Down` | `2` |  |
| `Left` | `4` |  |
| `Right` | `8` |  |

NumValues 5, MinValue 0, MaxValue 8

### Enum.HousingLayoutPinType

Enumeration · from [HousingLayoutUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUITypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Door` | `0` |  |
| `Room` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingLayoutRestriction

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `RoomNotFound` | `1` |  |
| `NotInsideHouse` | `2` |  |
| `NotHouseOwner` | `3` |  |
| `IsBaseRoom` | `4` |  |
| `RoomNotLeaf` | `5` |  |
| `StairwellConnection` | `6` |  |
| `LastRoom` | `7` |  |
| `UnreachableRoom` | `8` |  |
| `SingleDoor` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.HousingLayoutStairDirection

Enumeration · from [HousingLayoutUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUITypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Up` | `0` |  |
| `Down` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingPetBehaviorType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Stationary` | `0` |  |
| `Wander` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingPlotOwnerType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Stranger` | `1` |  |
| `Friend` | `2` |  |
| `Self` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.HousingResult

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `AccountBanned` | `1` |  |
| `ActionLockedByCombat` | `2` |  |
| `BlueprintCodeInvalid` | `3` |  |
| `BlueprintDyeFailed` | `4` |  |
| `BlueprintGenericExportError` | `5` |  |
| `BlueprintGenericImportError` | `6` |  |
| `BlueprintLocationInvalid` | `7` |  |
| `BlueprintNameInvalid` | `8` |  |
| `BlueprintNotFound` | `9` |  |
| `BlueprintRequirementsUnmet` | `10` |  |
| `BlueprintRoomPlacementRequired` | `11` |  |
| `BlueprintTypeInvalid` | `12` |  |
| `BlueprintTypeLocationInvalid` | `13` |  |
| `BlueprintStorageLimit` | `14` |  |
| `BlueprintVersionInvalid` | `15` |  |
| `BoundsFailureChildren` | `16` |  |
| `BoundsFailurePlot` | `17` |  |
| `BoundsFailureRoom` | `18` |  |
| `BoundToStartingArea` | `19` |  |
| `CannotAfford` | `20` |  |
| `CharterComplete` | `21` |  |
| `CollisionInvalid` | `22` |  |
| `DbError` | `23` |  |
| `DecorCannotBeRedeemed` | `24` |  |
| `DecorItemNotDestroyable` | `25` |  |
| `DecorNotFound` | `26` |  |
| `DecorNotFoundInStorage` | `27` |  |
| `DuplicateCharterSignature` | `28` |  |
| `FilterRejected` | `29` |  |
| `FixtureCantDeleteDoor` | `30` |  |
| `FixtureHookEmpty` | `31` |  |
| `FixtureHookOccupied` | `32` |  |
| `FixtureHouseTypeMismatch` | `33` |  |
| `FixtureNotFound` | `34` |  |
| `FixtureSizeMismatch` | `35` |  |
| `FixtureTypeMismatch` | `36` |  |
| `GenericFailure` | `37` |  |
| `GuildMoreAccountsNeeded` | `38` |  |
| `GuildMoreActivePlayersNeeded` | `39` |  |
| `GuildNotLoaded` | `40` |  |
| `HouseEditLockFailed` | `41` |  |
| `HouseExteriorAlreadyThatSize` | `42` |  |
| `HouseExteriorAlreadyThatType` | `43` |  |
| `HouseExteriorRootNotFound` | `44` |  |
| `HouseExteriorTypeNeighborhoodMismatch` | `45` |  |
| `HouseExteriorTypeNotFound` | `46` |  |
| `HouseExteriorTypeSizeMismatch` | `47` |  |
| `HouseExteriorSizeNotAvailable` | `48` |  |
| `HookNotChildOfFixture` | `49` |  |
| `HouseNotFound` | `50` |  |
| `IncorrectFaction` | `51` |  |
| `InvalidDecorItem` | `52` |  |
| `InvalidDistance` | `53` |  |
| `InvalidExteriorDocument` | `54` |  |
| `InvalidGuild` | `55` |  |
| `InvalidHouse` | `56` |  |
| `InvalidInstance` | `57` |  |
| `InvalidInteraction` | `58` |  |
| `InvalidInteriorDocument` | `59` |  |
| `InvalidLightOverlap` | `60` |  |
| `InvalidMap` | `61` |  |
| `InvalidNeighborhoodName` | `62` |  |
| `InvalidRoomLayout` | `63` |  |
| `InsufficientRoomBudget` | `64` |  |
| `LockedByOtherPlayer` | `65` |  |
| `LockOperationFailed` | `66` |  |
| `MaxPlacedDecorReached` | `67` |  |
| `MaxPetDecorReached` | `68` |  |
| `MaxPreviewDecorReached` | `69` |  |
| `MaxStorageDecorReached` | `70` |  |
| `MessageTooLong` | `71` |  |
| `MissingCoreFixture` | `72` |  |
| `MissingDye` | `73` |  |
| `MissingExpansionAccess` | `74` |  |
| `MissingFactionMap` | `75` |  |
| `MissingPrivateNeighborhoodInvite` | `76` |  |
| `MoreHouseSlotsNeeded` | `77` |  |
| `MoreSignaturesNeeded` | `78` |  |
| `NeighborhoodNotFound` | `79` |  |
| `NoNeighborhoodOwnershipRequests` | `80` |  |
| `NotInDecorEditMode` | `81` |  |
| `NotInFixtureEditMode` | `82` |  |
| `NotInLayoutEditMode` | `83` |  |
| `NotInsideHouse` | `84` |  |
| `NotOnOwnedPlot` | `85` |  |
| `OperationAborted` | `86` |  |
| `OwnerNotInGuild` | `87` |  |
| `PermissionDenied` | `88` |  |
| `PlacementTargetInvalid` | `89` |  |
| `PlayerNotFound` | `90` |  |
| `PlayerNotInInstance` | `91` |  |
| `PlotNotFound` | `92` |  |
| `PlotNotVacant` | `93` |  |
| `PlotReservationCooldown` | `94` |  |
| `PlotReserved` | `95` |  |
| `RoomNotFound` | `96` |  |
| `RoomPlacementOutOfBounds` | `97` |  |
| `RoomUpdateFailed` | `98` |  |
| `RpcFailure` | `99` |  |
| `ServiceNotAvailable` | `100` |  |
| `StaticDataNotFound` | `101` |  |
| `TimeoutLimit` | `102` |  |
| `TimerunningNotAllowed` | `103` |  |
| `TokenRequired` | `104` |  |
| `TooManyRequests` | `105` |  |
| `TransactionFailure` | `106` |  |
| `UncollectedExteriorFixture` | `107` |  |
| `UncollectedHouseType` | `108` |  |
| `UncollectedRoom` | `109` |  |
| `UncollectedRoomMaterial` | `110` |  |
| `UncollectedRoomTheme` | `111` |  |
| `UnlockOperationFailed` | `112` |  |

NumValues 113, MinValue 0, MaxValue 112

### Enum.HousingRoomComponentCeilingType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Flat` | `0` |  |
| `Vaulted` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingRoomComponentDoorType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Doorway` | `1` |  |
| `Threshold` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.HousingRoomComponentFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `HiddenInLayoutMode` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingRoomComponentFloorType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Floor` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### Enum.HousingRoomComponentOptionFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `IsDefault` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingRoomComponentOptionType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Cosmetic` | `0` |  |
| `DoorwayWall` | `1` |  |
| `Doorway` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.HousingRoomComponentStairType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `StartToEnd` | `1` |  |
| `StartToMiddle` | `2` |  |
| `MiddleToMiddle` | `3` |  |
| `MiddleToEnd` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.HousingRoomComponentTextureFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `UnlockedByDefault` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.HousingRoomComponentType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Wall` | `1` |  |
| `Floor` | `2` |  |
| `Ceiling` | `3` |  |
| `Stairs` | `4` |  |
| `Pillar` | `5` |  |
| `DoorwayWall` | `6` |  |
| `Doorway` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.HousingRoomFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `BaseRoom` | `1` |  |
| `HasStairs` | `2` |  |
| `UnlockedByDefault` | `4` |  |
| `HasCustomGeometry` | `8` |  |

NumValues 5, MinValue 0, MaxValue 8

### Enum.HousingThemeFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `UnlockedByDefault` | `1` |  |
| `ShowInStyleSelector` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.HousingThrottleType

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `General` | `0` |  |
| `Decoration` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ImageSharingResult

Enumeration · from [ImageSharingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ImageSharingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Failure` | `0` |  |
| `Success` | `1` |  |
| `NotConfigured` | `2` |  |
| `RetrievedExisting` | `3` |  |
| `PlatformApiError` | `4` |  |
| `MissingFieldApiError` | `5` |  |
| `AccountDataRequestFailure` | `6` |  |
| `GetAccountDataRequestFailure` | `7` |  |
| `SetAccountDataRequestFailure` | `8` |  |
| `RefreshTokenExpired` | `9` |  |
| `FailedToCreateHeader` | `10` |  |
| `EncryptionFailure` | `11` |  |
| `InvalidOAuthExpiration` | `12` |  |
| `InvalidRefreshExpiration` | `13` |  |
| `EncryptionSecretNotSet` | `14` |  |

NumValues 15, MinValue 0, MaxValue 14

### Enum.InitiativeMilestoneFlags

Enumeration · from [NeighborhoodInitiativesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FinalMilestone` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.InitiativeRewardFlags

Enumeration · from [NeighborhoodInitiativesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `PermanentWorldState` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.InputContext

Enumeration · from [InputConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Keyboard` | `1` |  |
| `Mouse` | `2` |  |
| `GamePad` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.InputDeviceInterfaceType

Enumeration · from [InputConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Mkb` | `0` |  |
| `Gamepad` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.InventoryType

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IndexNonEquipType` | `0` |  |
| `IndexHeadType` | `1` |  |
| `IndexNeckType` | `2` |  |
| `IndexShoulderType` | `3` |  |
| `IndexBodyType` | `4` |  |
| `IndexChestType` | `5` |  |
| `IndexWaistType` | `6` |  |
| `IndexLegsType` | `7` |  |
| `IndexFeetType` | `8` |  |
| `IndexWristType` | `9` |  |
| `IndexHandType` | `10` |  |
| `IndexFingerType` | `11` |  |
| `IndexTrinketType` | `12` |  |
| `IndexWeaponType` | `13` |  |
| `IndexShieldType` | `14` |  |
| `IndexRangedType` | `15` |  |
| `IndexCloakType` | `16` |  |
| `Index2HweaponType` | `17` |  |
| `IndexBagType` | `18` |  |
| `IndexTabardType` | `19` |  |
| `IndexRobeType` | `20` |  |
| `IndexWeaponmainhandType` | `21` |  |
| `IndexWeaponoffhandType` | `22` |  |
| `IndexHoldableType` | `23` |  |
| `IndexAmmoType` | `24` |  |
| `IndexThrownType` | `25` |  |
| `IndexRangedrightType` | `26` |  |
| `IndexQuiverType` | `27` |  |
| `IndexRelicType` | `28` |  |
| `IndexProfessionToolType` | `29` |  |
| `IndexProfessionGearType` | `30` |  |
| `IndexEquipablespellOffensiveType` | `31` |  |
| `IndexEquipablespellUtilityType` | `32` |  |
| `IndexEquipablespellDefensiveType` | `33` |  |
| `IndexEquipablespellWeaponType` | `34` |  |

NumValues 35, MinValue 0, MaxValue 34

### Enum.ItemArmorSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Generic` | `0` |  |
| `Cloth` | `1` |  |
| `Leather` | `2` |  |
| `Mail` | `3` |  |
| `Plate` | `4` |  |
| `Cosmetic` | `5` |  |
| `Shield` | `6` |  |
| `Libram` | `7` |  |
| `Idol` | `8` |  |
| `Totem` | `9` |  |
| `Sigil` | `10` |  |
| `Relic` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.ItemBind

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `OnAcquire` | `1` |  |
| `OnEquip` | `2` |  |
| `OnUse` | `3` |  |
| `Quest` | `4` |  |
| `Unused1` | `5` |  |
| `Unused2` | `6` |  |
| `ToWoWAccount` | `7` |  |
| `ToBnetAccount` | `8` |  |
| `ToBnetAccountUntilEquipped` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.ItemClass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Consumable` | `0` |  |
| `Container` | `1` |  |
| `Weapon` | `2` |  |
| `Gem` | `3` |  |
| `Armor` | `4` |  |
| `Reagent` | `5` |  |
| `Projectile` | `6` |  |
| `Tradegoods` | `7` |  |
| `ItemEnhancement` | `8` |  |
| `Recipe` | `9` |  |
| `CurrencyTokenObsolete` | `10` |  |
| `Quiver` | `11` |  |
| `Questitem` | `12` |  |
| `Key` | `13` |  |
| `PermanentObsolete` | `14` |  |
| `Miscellaneous` | `15` |  |
| `Glyph` | `16` |  |
| `Battlepet` | `17` |  |
| `WoWToken` | `18` |  |
| `Profession` | `19` |  |
| `Housing` | `20` |  |

NumValues 21, MinValue 0, MaxValue 20

### Enum.Itemclassfilterflags

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Consumable` | `1` |  |
| `Container` | `2` |  |
| `Weapon` | `4` |  |
| `Gem` | `8` |  |
| `Armor` | `16` |  |
| `Reagent` | `32` |  |
| `Projectile` | `64` |  |
| `Tradegoods` | `128` |  |
| `ItemEnhancement` | `256` |  |
| `Recipe` | `512` |  |
| `CurrencyTokenObsolete` | `1024` |  |
| `Quiver` | `2048` |  |
| `Questitemclassfilterflags` | `4096` |  |
| `Key` | `8192` |  |
| `PermanentObsolete` | `16384` |  |
| `Miscellaneous` | `32768` |  |
| `Glyph` | `65536` |  |
| `Battlepet` | `131072` |  |

NumValues 18, MinValue 1, MaxValue 131072

### Enum.ItemCollectionType

Enumeration · from [AccountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Toy` | `1` |  |
| `Heirloom` | `2` |  |
| `Transmog` | `3` |  |
| `TransmogSetFavorite` | `4` |  |
| `RuneforgeLegendaryAbility` | `5` |  |
| `TransmogIllusion` | `6` |  |
| `WarbandScene` | `7` |  |
| `Room` | `8` |  |
| `ExteriorFixture` | `9` |  |
| `RoomTheme` | `10` |  |
| `RoomMaterial` | `11` |  |
| `TransmogOutfit` | `12` |  |
| `HouseType` | `13` |  |

NumValues 14, MinValue 0, MaxValue 13

### Enum.ItemConsumableSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Generic` | `0` |  |
| `Potion` | `1` |  |
| `Elixir` | `2` |  |
| `Flasksphials` | `3` |  |
| `Scroll` | `4` |  |
| `Fooddrink` | `5` |  |
| `Itemenhancement` | `6` |  |
| `Bandage` | `7` |  |
| `Other` | `8` |  |
| `VantusRune` | `9` |  |
| `UtilityCurio` | `10` |  |
| `CombatCurio` | `11` |  |
| `Relic` | `12` |  |
| `Draught` | `13` |  |
| `Device` | `14` |  |
| `ItemenhancementTemporary` | `15` |  |

NumValues 16, MinValue 0, MaxValue 15

### Enum.ItemContainerSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Bag` | `0` |  |
| `Soul` | `1` |  |
| `Herb` | `2` |  |
| `Enchanting` | `3` |  |
| `Engineering` | `4` |  |
| `Gem` | `5` |  |
| `Mining` | `6` |  |
| `Leatherworking` | `7` |  |
| `Inscription` | `8` |  |
| `Tacklebox` | `9` |  |
| `Cooking` | `10` |  |
| `Reagent` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.ItemConversionFlags

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `UseInputItemStats` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.ItemDiscoverySource

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unknown` | `-1` |  |
| `ItemCreated` | `1` |  |
| `SpellVisualKit` | `2` |  |
| `Quest` | `3` |  |
| `LootItem` | `4` |  |
| `VendorItem` | `5` |  |
| `MailItem` | `6` |  |
| `GameObjectKey` | `7` |  |
| `PlayerCollection` | `8` |  |
| `GuildReward` | `9` |  |
| `SpellLearned` | `10` |  |
| `SpellTrainer` | `11` |  |
| `Miscellaneous` | `12` |  |

NumValues 13, MinValue -1, MaxValue 12

### Enum.ItemEnchantType

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Permanent` | `1` |  |
| `Temporary` | `2` |  |
| `Imbue` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ItemGemColor

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Meta` | `1` |  |
| `Red` | `2` |  |
| `Yellow` | `4` |  |
| `Blue` | `8` |  |
| `Hydraulic` | `16` |  |
| `Cogwheel` | `32` |  |
| `Iron` | `64` |  |
| `Blood` | `128` |  |
| `Shadow` | `256` |  |
| `Fel` | `512` |  |
| `Arcane` | `1024` |  |
| `Frost` | `2048` |  |
| `Fire` | `4096` |  |
| `Water` | `8192` |  |
| `Life` | `16384` |  |
| `Wind` | `32768` |  |
| `Holy` | `65536` |  |
| `PunchcardRed` | `131072` |  |
| `PunchcardYellow` | `262144` |  |
| `PunchcardBlue` | `524288` |  |
| `DominationBlood` | `1048576` |  |
| `DominationFrost` | `2097152` |  |
| `DominationUnholy` | `4194304` |  |
| `Cypher` | `8388608` |  |
| `Tinker` | `16777216` |  |
| `Primordial` | `33554432` |  |
| `Fragrance` | `67108864` |  |
| `SingingThunder` | `134217728` |  |
| `SingingSea` | `268435456` |  |
| `SingingWind` | `536870912` |  |
| `Fiber` | `1073741824` |  |

NumValues 31, MinValue 1, MaxValue 1073741824

### Enum.ItemGemSubclass

Enumeration · from [ItemConstants_MainlineDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstants_MainlineDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Intellect` | `0` |  |
| `Agility` | `1` |  |
| `Strength` | `2` |  |
| `Stamina` | `3` |  |
| `Spirit` | `4` |  |
| `Criticalstrike` | `5` |  |
| `Mastery` | `6` |  |
| `Haste` | `7` |  |
| `Versatility` | `8` |  |
| `Other` | `9` |  |
| `Multiplestats` | `10` |  |
| `Artifactrelic` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.ItemHousingSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Decor` | `0` |  |
| `Dye` | `1` |  |
| `Room` | `2` |  |
| `RoomCustomization` | `3` |  |
| `ExteriorCustomization` | `4` |  |
| `ServiceItem` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.ItemMiscellaneousSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Junk` | `0` |  |
| `Reagent` | `1` |  |
| `CompanionPet` | `2` |  |
| `Holiday` | `3` |  |
| `Other` | `4` |  |
| `Mount` | `5` |  |
| `MountEquipment` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.ItemProfessionSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Blacksmithing` | `0` |  |
| `Leatherworking` | `1` |  |
| `Alchemy` | `2` |  |
| `Herbalism` | `3` |  |
| `Cooking` | `4` |  |
| `Mining` | `5` |  |
| `Tailoring` | `6` |  |
| `Engineering` | `7` |  |
| `Enchanting` | `8` |  |
| `Fishing` | `9` |  |
| `Skinning` | `10` |  |
| `Jewelcrafting` | `11` |  |
| `Inscription` | `12` |  |
| `Archaeology` | `13` |  |

NumValues 14, MinValue 0, MaxValue 13

### Enum.ItemQuality

Enumeration · from [ItemQualitiesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemQualitiesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Poor` | `0` |  |
| `Common` | `1` |  |
| `Uncommon` | `2` |  |
| `Rare` | `3` |  |
| `Epic` | `4` |  |
| `Legendary` | `5` |  |
| `Artifact` | `6` |  |
| `Heirloom` | `7` |  |
| `WoWToken` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.ItemQuiverSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ObsoleteQuiver` | `0` |  |
| `ObsoleteBolts` | `1` |  |
| `Quiver` | `2` |  |
| `Ammopouch` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ItemReagentSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Reagent` | `0` |  |
| `Keystone` | `1` |  |
| `ContextToken` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ItemRecipeSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Book` | `0` |  |
| `Leatherworking` | `1` |  |
| `Tailoring` | `2` |  |
| `Engineering` | `3` |  |
| `Blacksmithing` | `4` |  |
| `Cooking` | `5` |  |
| `Alchemy` | `6` |  |
| `FirstAid` | `7` |  |
| `Enchanting` | `8` |  |
| `Fishing` | `9` |  |
| `Jewelcrafting` | `10` |  |
| `Inscription` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.ItemRecraftFlags

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalid` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.ItemRedundancySlot

Enumeration · from [ItemConstants_MainlineDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstants_MainlineDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Head` | `0` |  |
| `Neck` | `1` |  |
| `Shoulder` | `2` |  |
| `Chest` | `3` |  |
| `Waist` | `4` |  |
| `Legs` | `5` |  |
| `Feet` | `6` |  |
| `Wrist` | `7` |  |
| `Hand` | `8` |  |
| `Finger` | `9` |  |
| `Trinket` | `10` |  |
| `Cloak` | `11` |  |
| `Twohand` | `12` |  |
| `MainhandWeapon` | `13` |  |
| `OnehandWeapon` | `14` |  |
| `OnehandWeaponSecond` | `15` |  |
| `Offhand` | `16` |  |

NumValues 17, MinValue 0, MaxValue 16

### Enum.Itemsetflags

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Legacy` | `1` |  |
| `UseItemHistorySetSlots` | `2` |  |
| `RequiresPvPTalentsActive` | `4` |  |

NumValues 3, MinValue 1, MaxValue 4

### Enum.ItemSocketType

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Meta` | `1` |  |
| `Red` | `2` |  |
| `Yellow` | `3` |  |
| `Blue` | `4` |  |
| `Hydraulic` | `5` |  |
| `Cogwheel` | `6` |  |
| `Prismatic` | `7` |  |
| `Iron` | `8` |  |
| `Blood` | `9` |  |
| `Shadow` | `10` |  |
| `Fel` | `11` |  |
| `Arcane` | `12` |  |
| `Frost` | `13` |  |
| `Fire` | `14` |  |
| `Water` | `15` |  |
| `Life` | `16` |  |
| `Wind` | `17` |  |
| `Holy` | `18` |  |
| `PunchcardRed` | `19` |  |
| `PunchcardYellow` | `20` |  |
| `PunchcardBlue` | `21` |  |
| `Domination` | `22` |  |
| `Cypher` | `23` |  |
| `Tinker` | `24` |  |
| `Primordial` | `25` |  |
| `Fragrance` | `26` |  |
| `SingingThunder` | `27` |  |
| `SingingSea` | `28` |  |
| `SingingWind` | `29` |  |
| `Fiber` | `30` |  |

NumValues 31, MinValue 0, MaxValue 30

### Enum.ItemSubclassDisplay

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HideSubclassInTooltips` | `1` |  |
| `HideSubclassInAuction` | `2` |  |
| `ShowItemCount` | `4` |  |

NumValues 3, MinValue 1, MaxValue 4

### Enum.ItemSubclassFlag

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `WeaponsubclassCanparry` | `1` |  |
| `WeaponsubclassSetfingerseq` | `2` |  |
| `WeaponsubclassIsunarmed` | `4` |  |
| `WeaponsubclassIsrifle` | `8` |  |
| `WeaponsubclassIsthrown` | `16` |  |
| `WeaponsubclassRighthandRanged` | `32` |  |
| `ItemsubclassQuivernotrequired` | `64` |  |
| `WeaponsubclassRanged` | `128` |  |
| `WeaponsubclassDeprecatedReuseMe` | `256` |  |
| `ItemsubclassUsesInvtype` | `512` |  |
| `ArmorsubclassLfgscalingarmor` | `1024` |  |

NumValues 11, MinValue 1, MaxValue 1024

### Enum.ItemTryOnReason

Enumeration · from [UIModelInfoSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModelInfoSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `WrongRace` | `1` |  |
| `NotEquippable` | `2` |  |
| `DataPending` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ItemWeaponSubclass

Enumeration · from [ItemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Axe1H` | `0` |  |
| `Axe2H` | `1` |  |
| `Bows` | `2` |  |
| `Guns` | `3` |  |
| `Mace1H` | `4` |  |
| `Mace2H` | `5` |  |
| `Polearm` | `6` |  |
| `Sword1H` | `7` |  |
| `Sword2H` | `8` |  |
| `Warglaive` | `9` |  |
| `Staff` | `10` |  |
| `Bearclaw` | `11` |  |
| `Catclaw` | `12` |  |
| `Unarmed` | `13` |  |
| `Generic` | `14` |  |
| `Dagger` | `15` |  |
| `Thrown` | `16` |  |
| `Obsolete3` | `17` |  |
| `Crossbow` | `18` |  |
| `Wand` | `19` |  |
| `Fishingpole` | `20` |  |

NumValues 21, MinValue 0, MaxValue 20

### Enum.JournalEncounterFlags

Enumeration · from [EncounterJournalConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Obsolete` | `1` |  |
| `LimitDifficulties` | `2` |  |
| `AllianceOnly` | `4` |  |
| `HordeOnly` | `8` |  |
| `NoMap` | `16` |  |
| `InternalOnly` | `32` |  |
| `DoNotDisplayEncounter` | `64` |  |

NumValues 7, MinValue 1, MaxValue 64

### Enum.JournalEncounterIconFlags

Enumeration · from [EncounterJournalConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Tank` | `1` |  |
| `Dps` | `2` |  |
| `Healer` | `4` |  |
| `Heroic` | `8` |  |
| `Deadly` | `16` |  |
| `Important` | `32` |  |
| `Interruptible` | `64` |  |
| `Magic` | `128` |  |
| `Curse` | `256` |  |
| `Poison` | `512` |  |
| `Disease` | `1024` |  |
| `Enrage` | `2048` |  |
| `Mythic` | `4096` |  |
| `Bleed` | `8192` |  |

NumValues 14, MinValue 1, MaxValue 8192

### Enum.JournalEncounterItemFlags

Enumeration · from [EncounterJournalConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Obsolete` | `1` |  |
| `LimitDifficulties` | `2` |  |
| `DisplayAsPerPlayerLoot` | `4` |  |
| `DisplayAsVeryRare` | `8` |  |
| `DisplayAsExtremelyRare` | `16` |  |

NumValues 5, MinValue 1, MaxValue 16

### Enum.JournalEncounterLocFlags

Enumeration · from [EncounterJournalConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Primary` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.JournalEncounterSectionFlags

Enumeration · from [EncounterJournalConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `StartExpanded` | `1` |  |
| `LimitDifficulties` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.JournalEncounterSecTypes

Enumeration · from [EncounterJournalConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Generic` | `0` |  |
| `Creature` | `1` |  |
| `Ability` | `2` |  |
| `Overview` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.JournalInstanceFlags

Enumeration · from [EncounterJournalConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Timewalker` | `1` |  |
| `HideUserSelectableDifficulty` | `2` |  |
| `DoNotDisplayInstance` | `4` |  |

NumValues 3, MinValue 1, MaxValue 4

### Enum.JournalLinkTypes

Enumeration · from [EncounterJournalConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterJournalConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Instance` | `0` |  |
| `Encounter` | `1` |  |
| `Section` | `2` |  |
| `Tier` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.LanguageFlag

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IsExotic` | `1` |  |
| `HiddenFromPlayer` | `2` |  |
| `HideLanguageNameInChat` | `4` |  |

NumValues 3, MinValue 1, MaxValue 4

### Enum.LFGEntryGeneralPlaystyle

Enumeration · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Learning` | `1` |  |
| `FunRelaxed` | `2` |  |
| `FunSerious` | `3` |  |
| `Expert` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.LFGEntryPlaystyle

Enumeration · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Standard` | `1` |  |
| `Casual` | `2` |  |
| `Hardcore` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.LFGEntryVoiceMode

Enumeration · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Legacy` | `1` |  |
| `Discord` | `2` |  |
| `Custom` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.LFGListDisplayType

Enumeration · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `RoleCount` | `0` |  |
| `RoleEnumerate` | `1` |  |
| `ClassEnumerate` | `2` |  |
| `HideAll` | `3` |  |
| `PlayerCount` | `4` |  |
| `Comment` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.LFGListFilter

Enumeration · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Recommended` | `1` |  |
| `NotRecommended` | `2` |  |
| `PvE` | `4` |  |
| `PvP` | `8` |  |
| `Timerunning` | `16` |  |
| `CurrentExpansion` | `32` |  |
| `CurrentSeason` | `64` |  |
| `NotCurrentSeason` | `128` |  |

NumValues 8, MinValue 1, MaxValue 128

### Enum.LFGRole

Enumeration · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Tank` | `0` |  |
| `Healer` | `1` |  |
| `Damage` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.LFGSlotInvalidReason

Enumeration · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `ExpansionTooLow` | `1` |  |
| `LevelTooLow` | `2` |  |
| `LevelTooHigh` | `3` |  |
| `GearTooLow` | `4` |  |
| `GearTooHigh` | `5` |  |
| `RaidLocked` | `6` |  |
| `LevelTargetTooLow` | `7` |  |
| `LevelTargetTooHigh` | `8` |  |
| `AreaNotExplored` | `9` |  |
| `WrongFaction` | `10` |  |
| `NoValidRoles` | `11` |  |
| `EngagedInPvP` | `12` |  |
| `NoSpec` | `13` |  |
| `CannotRunAnyChildDungeon` | `14` |  |
| `Restricted` | `15` |  |
| `ChromieTime` | `16` |  |
| `Npe` | `17` |  |
| `Timerunning` | `18` |  |
| `PlayerConditionFailed` | `19` |  |

NumValues 20, MinValue 0, MaxValue 19

### Enum.LinkedCurrencyFlags

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IgnoreAdd` | `1` |  |
| `IgnoreSubtract` | `2` |  |
| `SuppressChatLog` | `4` |  |
| `AddIgnoresMax` | `8` |  |

NumValues 4, MinValue 1, MaxValue 8

### Enum.LocaleTransform

Enumeration · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Canonicalize` | `0` | Canonicalizes the locale identifier into ICU's canonical locale ID form. |
| `AddLikelySubtags` | `1` | Adds likely script and region subtags according to CLDR likely-subtags data. |
| `RemoveLikelySubtags` | `2` | Minimizes script and region subtags according to CLDR likely-subtags data. |
| `Language` | `3` | Gets the language code from the locale identifier. |
| `Script` | `4` | Gets the script code from the locale identifier. |
| `Region` | `5` | Gets the region code from the locale identifier. |
| `Variant` | `6` | Gets the variant code from the locale identifier. |
| `ParentLocale` | `7` | Gets the parent locale identifier. |

NumValues 8, MinValue 0, MaxValue 7

### Enum.LogicLogicop

Enumeration · from [LogicConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LogicConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `And` | `1` |  |
| `Or` | `2` |  |
| `Xor` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.LogicMathop

Enumeration · from [LogicConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LogicConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Plus` | `1` |  |
| `Minus` | `2` |  |
| `Times` | `3` |  |
| `Div` | `4` |  |
| `Mod` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.LogicRelop

Enumeration · from [LogicConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LogicConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Equal` | `1` |  |
| `Notequal` | `2` |  |
| `Lt` | `3` |  |
| `Lteq` | `4` |  |
| `Gt` | `5` |  |
| `Gteq` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.LoginTicketLicenses

Enumeration · from [BattlepayConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlepayConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `GmLicense` | `11486` |  |

NumValues 1, MinValue 11486, MaxValue 11486

### Enum.LogPriority

Enumeration · from [LogConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LogConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Fatal` | `1` |  |
| `Error` | `2` |  |
| `Warning` | `3` |  |
| `Normal` | `10` |  |
| `Debug` | `30` |  |
| `Spam` | `40` |  |

NumValues 6, MinValue 1, MaxValue 40

### Enum.LootMethod

Enumeration · from [LootConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Freeforall` | `0` |  |
| `Roundrobin` | `1` |  |
| `Masterlooter` | `2` |  |
| `Group` | `3` |  |
| `Needbeforegreed` | `4` |  |
| `Personal` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.LootMethodStyles

Enumeration · from [LootConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Mainline` | `0` |  |
| `Vanilla` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.LootRollDisabledReason

Enumeration · from [LootConstants_MainlineDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootConstants_MainlineDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `NotAllowed` | `1` |  |
| `UniqueRestriction` | `2` |  |
| `NotDisenchantable` | `3` |  |
| `InsufficientEnchantSkill` | `4` |  |
| `GreedOnly` | `5` |  |
| `HasBetterExactItem` | `6` |  |
| `MissingProfession` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.LootRollType

Enumeration · from [LootConstants_MainlineDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootConstants_MainlineDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Pass` | `0` |  |
| `Need` | `1` |  |
| `Greed` | `2` |  |
| `Disenchant` | `3` |  |
| `Transmog` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.LootSlotType

Enumeration · from [LootConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Item` | `1` |  |
| `Money` | `2` |  |
| `Currency` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.LuaCurveType

Enumeration · from [LuaCurveObjectConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaCurveObjectConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Linear` | `0` | Linearly interpolates between points. |
| `Step` | `1` | Performs no interpolation between points, instead snapping to values exactly. |
| `Cosine` | `2` | Interpolates between points with cosine smoothing applied. |
| `Cubic` | `3` | Interpolates between points with cubic smoothing applied. Requires a minimum of four points be defined; less than this will fall back to Cosine interpolation. |

NumValues 4, MinValue 0, MaxValue 3

### Enum.MajorFactionFeatureAbility

Enumeration · from [MajorFactionsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Generic` | `0` |  |
| `Fishing` | `1` |  |
| `Hunts` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.MajorFactionType

Enumeration · from [MajorFactionsConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MajorFactionsConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `DragonscaleExpedition` | `1` |  |
| `MaruukCentaur` | `2` |  |
| `IskaaraTuskarr` | `3` |  |
| `ValdrakkenAccord` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.MapCanvasPosition

Enumeration · from [MapConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `BottomLeft` | `1` |  |
| `BottomRight` | `2` |  |
| `TopLeft` | `3` |  |
| `TopRight` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.MapIconUIWidgetSetType

Enumeration · from [UIWidgetManagerSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Tooltip` | `0` |  |
| `BehindIcon` | `1` |  |
| `AdventureMapDetails` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.MapobjEventTypes

Enumeration · from [MapConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MapConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `PlayAnim` | `0` |  |
| `SetAnimSpeed` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.MicroMenuOrder

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `Reverse` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.MicroMenuOrientation

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Horizontal` | `0` |  |
| `Vertical` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.MinimapTrackingFilter

Enumeration · from [MinimapConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MinimapConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unfiltered` | `0` |  |
| `Auctioneer` | `1` |  |
| `Banker` | `2` |  |
| `Battlemaster` | `4` |  |
| `TaxiNode` | `8` |  |
| `VenderFood` | `16` |  |
| `Innkeeper` | `32` |  |
| `Mailbox` | `64` |  |
| `TrainerProfession` | `128` |  |
| `VendorReagent` | `256` |  |
| `Repair` | `512` |  |
| `TrivialQuests` | `1024` |  |
| `Stablemaster` | `2048` |  |
| `Transmogrifier` | `4096` |  |
| `POI` | `8192` |  |
| `Target` | `16384` |  |
| `Focus` | `32768` |  |
| `QuestPOIs` | `65536` |  |
| `Digsites` | `131072` |  |
| `Barber` | `262144` |  |
| `ItemUpgrade` | `524288` |  |
| `VendorPoison` | `1048576` |  |
| `AccountCompletedQuests` | `2097152` |  |
| `AccountBanker` | `4194304` |  |
| `TrainerClass` | `8388608` |  |
| `VendorAmmo` | `16777216` |  |

NumValues 26, MinValue 0, MaxValue 16777216

### Enum.ModelBlendOperation

Enumeration · from [ModelAnimationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ModelAnimationSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Anim` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ModelLightType

Enumeration · from [FrameAPIModelSceneFrameSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameAPIModelSceneFrameSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Directional` | `0` |  |
| `Point` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ModelSceneSetting

Enumeration · from [UIModelInfoSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModelInfoSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `AlignLightToOrbitDelta` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.ModelSceneType

Enumeration · from [UIModelInfoSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModelInfoSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `MountJournal` | `0` |  |
| `PetJournalCard` | `1` |  |
| `ShopCard` | `2` |  |
| `EncounterJournal` | `3` |  |
| `PetJournalLoadout` | `4` |  |
| `ArtifactTier2` | `5` |  |
| `ArtifactTier2ForgingScene` | `6` |  |
| `ArtifactTier2SlamEffect` | `7` |  |
| `CommentatorVictoryFanfare` | `8` |  |
| `ArtifactRelicTalentEffect` | `9` |  |
| `PvPWarModeOrb` | `10` |  |
| `PvPWarModeFire` | `11` |  |
| `PartyPose` | `12` |  |
| `AzeriteItemLevelUpToast` | `13` |  |
| `AzeritePowers` | `14` |  |
| `AzeriteRewardGlow` | `15` |  |
| `HeartOfAzeroth` | `16` |  |
| `WorldMapThreat` | `17` |  |
| `Soulbinds` | `18` |  |
| `JailersTowerAnimaGlow` | `19` |  |

NumValues 20, MinValue 0, MaxValue 19

### Enum.MountType

Enumeration · from [MountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Ground` | `0` |  |
| `Flying` | `1` |  |
| `Aquatic` | `2` |  |
| `Dragonriding` | `3` |  |
| `RideAlong` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.MountTypeFlag

Enumeration · from [MountConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MountConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IsFlyingMount` | `1` |  |
| `IsAquaticMount` | `2` |  |
| `IsDragonRidingMount` | `4` |  |
| `IsRideAlongMount` | `8` |  |

NumValues 4, MinValue 1, MaxValue 8

### Enum.NamegenType

Enumeration · from [NameGenConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NameGenConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `CharacterName` | `0` |  |
| `Surname` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.NamePartType

Enumeration · from [LocalizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Firstname` | `0` |  |
| `Surname` | `1` |  |
| `Combined` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.NamePlateCastBarDisplay

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `SpellName` | `1` |  |
| `SpellIcon` | `2` |  |
| `SpellTarget` | `3` |  |
| `HighlightImportantCasts` | `4` |  |
| `HighlightWhenCastTarget` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.NamePlateEnemyNpcAuraDisplay

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Buffs` | `1` |  |
| `Debuffs` | `2` |  |
| `CrowdControl` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.NamePlateEnemyPlayerAuraDisplay

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Buffs` | `1` |  |
| `Debuffs` | `2` |  |
| `LossOfControl` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.NamePlateFriendlyPlayerAuraDisplay

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Buffs` | `1` |  |
| `Debuffs` | `2` |  |
| `LossOfControl` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.NamePlateInfoDisplay

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `CurrentHealthPercent` | `1` |  |
| `CurrentHealthValue` | `2` |  |
| `RarityIcon` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.NamePlateSimplifiedType

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Minion` | `1` |  |
| `MinusMob` | `2` |  |
| `FriendlyPlayer` | `3` |  |
| `FriendlyNpc` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.NamePlateSize

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Small` | `1` |  |
| `Medium` | `2` |  |
| `Large` | `3` |  |
| `ExtraLarge` | `4` |  |
| `Huge` | `5` |  |

NumValues 5, MinValue 1, MaxValue 5

### Enum.NamePlateStackType

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Enemy` | `1` |  |
| `Friendly` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.NamePlateStyle

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Modern` | `0` |  |
| `Thin` | `1` |  |
| `Block` | `2` |  |
| `HealthFocus` | `3` |  |
| `CastFocus` | `4` |  |
| `Legacy` | `5` |  |
| `Classic` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.NamePlateThreatDisplay

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Progressive` | `1` |  |
| `Flash` | `2` |  |
| `HealthBarColor` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.NamePlateType

Enumeration · from [NamePlateConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Friendly` | `0` |  |
| `Enemy` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.NeighborhoodFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `PoolParent` | `1` |  |
| `OpenToPublic` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.NeighborhoodInitiativeChestResult

Enumeration · from [NeighborhoodInitiativesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NiSuccess` | `0` |  |
| `NiUnspecifiedFailure` | `1` |  |
| `NiNoHouseFound` | `2` |  |
| `NiNoRewards` | `3` |  |
| `NiThrottled` | `4` |  |
| `NiServiceDisabled` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.NeighborhoodInitiativeFlags

Enumeration · from [NeighborhoodInitiativesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `1` |  |
| `NoAbandon` | `2` |  |
| `NoRepeat` | `4` |  |

NumValues 3, MinValue 1, MaxValue 4

### Enum.NeighborhoodInitiativeNeighborhoodTypes

Enumeration · from [NeighborhoodInitiativesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NiNeighborhoodTypeSingleton` | `0` |  |
| `NiNeighborhoodTypePool` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.NeighborhoodInitiativesCompletionStates

Enumeration · from [NeighborhoodInitiativesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NiCompletionStateNotCompleted` | `0` |  |
| `NiCompletionStatePlayerCompleted` | `1` |  |
| `NiCompletionStateSystemAbandoned` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.NeighborhoodInitiativeTaskType

Enumeration · from [NeighborhoodInitiativesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Single` | `0` |  |
| `RepeatableFinite` | `1` |  |
| `RepeatableInfinite` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.NeighborhoodInitiativeUpdateStatus

Enumeration · from [NeighborhoodInitiativesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NeighborhoodInitiativesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Started` | `0` |  |
| `MilestoneCompleted` | `1` |  |
| `Completed` | `2` |  |
| `Failed` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.NeighborhoodInviteResult

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `DbError` | `1` |  |
| `RpcFailure` | `2` |  |
| `GenericFailure` | `3` |  |
| `Permission` | `4` |  |
| `Faction` | `5` |  |
| `PendingInvitation` | `6` |  |
| `InviteLimit` | `7` |  |
| `NotEnoughPlots` | `8` |  |
| `NotFound` | `9` |  |
| `TooManyRequests` | `10` |  |
| `AlreadyInNeighborhood` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.NeighborhoodMapFlags

Enumeration · from [PlayerHousingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerHousingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `AlliancePurchasable` | `1` |  |
| `HordePurchasable` | `2` |  |
| `CanSystemGenerate` | `4` |  |

NumValues 4, MinValue 0, MaxValue 4

### Enum.NewCharGear

Enumeration · from [CharacterCustomizationSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterCustomizationSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Start` | `0` |  |
| `Preview` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.NodeOpFailureReason

Enumeration · from [TraitConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TraitConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `MissingEdgeConnection` | `1` |  |
| `RequiredForEdge` | `2` |  |
| `MissingRequiredEdge` | `3` |  |
| `HasMutuallyExclusiveEdge` | `4` |  |
| `NotEnoughSourcedCurrencySpent` | `5` |  |
| `NotEnoughCurrencySpent` | `6` |  |
| `NotEnoughGoldSpent` | `7` |  |
| `MissingAchievement` | `8` |  |
| `MissingQuest` | `9` |  |
| `WrongSpec` | `10` |  |
| `WrongSelection` | `11` |  |
| `MaxRank` | `12` |  |
| `DataError` | `13` |  |
| `NotEnoughSourcedCurrency` | `14` |  |
| `NotEnoughCurrency` | `15` |  |
| `NotEnoughGold` | `16` |  |
| `SameSelection` | `17` |  |
| `NodeNotFound` | `18` |  |
| `EntryNotFound` | `19` |  |
| `RequiredForCondition` | `20` |  |
| `WrongTreeID` | `21` |  |
| `LevelTooLow` | `22` |  |
| `TreeFlaggedNoRefund` | `23` |  |
| `NodeNeverPurchasable` | `24` |  |
| `AccountDataNoMatch` | `25` |  |
| `NotEnoughRanksInEntry` | `26` |  |

NumValues 27, MinValue 0, MaxValue 26

### Enum.NormalizationForm

Enumeration · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Nfc` | `0` | Canonical decomposition followed by canonical composition. |
| `Nfd` | `1` | Canonical decomposition. |
| `Nfkc` | `2` | Compatibility decomposition followed by canonical composition. |
| `Nfkd` | `3` | Compatibility decomposition. |

NumValues 4, MinValue 0, MaxValue 3

### Enum.NoRPEReason

Enumeration · from [CharacterServicesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CharacterServicesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HasRPE` | `0` |  |
| `LowLevel` | `1` |  |
| `Timerunner` | `2` |  |
| `IneligibleMap` | `3` |  |
| `RecentlyActive` | `4` |  |
| `RecentlyBoosted` | `5` |  |
| `UpgradeInProgress` | `6` |  |
| `FactionOrRaceChange` | `7` |  |
| `BNetToken` | `8` |  |
| `PlayerLocked` | `9` |  |
| `RPEDisabled` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.NpcCraftingOrderSetFlags

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `AllowMultiple` | `1` |  |
| `AllowDuplicate` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.NumberStyle

Enumeration · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Decimal` | `0` | Use normal decimal number format for the locale. |
| `Integer` | `1` | Use decimal formatting with zero minimum and maximum fraction digits in this wrapper. |
| `Percent` | `2` | Use percent number format for the locale. |
| `Currency` | `3` | Use generic currency format with a currency symbol and non-accounting minus-sign negatives. |

NumValues 4, MinValue 0, MaxValue 3

### Enum.NumericRuleFormatRounding

Enumeration · from [NumericRuleFormatterSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NumericRuleFormatterSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Nearest` | `0` |  |
| `Up` | `1` |  |
| `Down` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.OnUpdateMode

Enumeration · from [SimpleFrameScriptObjectConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleFrameScriptObjectConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `0` | Disable OnUpdate execution. |
| `RunWhenVisible` | `1` | Run OnUpdate only while object is visible. |
| `RunWhenVisibleOnce` | `2` | Run OnUpdate once while object is visible; resets to Disabled before running. |
| `RunOnce` | `3` | Run OnUpdate once regardless of visibility; resets to Disabled before running. |
| `RunAlways` | `4` | Run OnUpdate regardless of visibility. |

NumValues 5, MinValue 0, MaxValue 4

### Enum.PartyPoseFlags

Enumeration · from [PartyPoseUIConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyPoseUIConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HideLeaveInstanceButton` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.PartyRequestJoinRelation

Enumeration · from [PartyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Friend` | `1` |  |
| `Guild` | `2` |  |
| `Club` | `3` |  |
| `RecentAllies` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.PerksVendorCategoryType

Enumeration · from [PerksVendorConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerksVendorConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Transmog` | `1` |  |
| `Mount` | `2` |  |
| `Pet` | `3` |  |
| `Toy` | `5` |  |
| `Illusion` | `7` |  |
| `Transmogset` | `8` |  |
| `WarbandScene` | `9` |  |
| `Stipend` | `20` |  |
| `Activity` | `21` |  |
| `GmAdjustment` | `22` |  |
| `Achievement` | `23` |  |
| `RefundUnused` | `24` |  |

NumValues 12, MinValue 1, MaxValue 24

### Enum.PermanentChatChannelType

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Zone` | `1` |  |
| `Communities` | `2` |  |
| `Custom` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.PersonalResourceDisplayVisibleSetting

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Always` | `0` |  |
| `InCombat` | `1` |  |
| `Hidden` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.PetActionbuttonType

Enumeration · from [PetConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Spell` | `1` |  |
| `Slot1Obsolete` | `2` |  |
| `Slot2Obsolete` | `3` |  |
| `Slot3Obsolete` | `4` |  |
| `Slot4Obsolete` | `5` |  |
| `Mode` | `6` |  |
| `Orders` | `7` |  |
| `Slot1` | `8` |  |
| `Slot2` | `9` |  |
| `Slot3` | `10` |  |
| `Slot4` | `11` |  |
| `Slot5` | `12` |  |
| `Slot6` | `13` |  |
| `Slot7` | `14` |  |
| `Slot8` | `15` |  |
| `Slot9` | `16` |  |
| `Slot10` | `17` |  |
| `Slot11` | `18` |  |
| `Slot12` | `19` |  |
| `Slot13` | `20` |  |
| `Slot14` | `21` |  |
| `Slot15` | `22` |  |
| `Slot16` | `23` |  |
| `Slot17` | `24` |  |
| `Slot18` | `25` |  |
| `Max` | `26` |  |
| `VehicleAction` | `27` |  |

NumValues 28, MinValue 0, MaxValue 27

### Enum.PetActionFeedback

Enumeration · from [PetConstants_SharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetConstants_SharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `Dead` | `1` |  |
| `InvalidTarget` | `2` |  |
| `FriendlyTarget` | `3` |  |
| `NoPath` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.PetBattleQueueStatus

Enumeration · from [PetBattleConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetBattleConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Queued` | `1` |  |
| `QueuedUpdate` | `2` |  |
| `AlreadyQueued` | `3` |  |
| `JoinFailed` | `4` |  |
| `JoinFailedSlots` | `5` |  |
| `JoinFailedJournalLock` | `6` |  |
| `JoinFailedNeutral` | `7` |  |
| `MatchAccepted` | `8` |  |
| `MatchDeclined` | `9` |  |
| `MatchOpponentDeclined` | `10` |  |
| `ProposalTimedOut` | `11` |  |
| `Removed` | `12` |  |
| `RequeuedAfterInternalError` | `13` |  |
| `RequeuedAfterOpponentRemoved` | `14` |  |
| `Matchmaking` | `15` |  |
| `LostConnection` | `16` |  |
| `Shutdown` | `17` |  |
| `Suspended` | `18` |  |
| `Unsuspended` | `19` |  |
| `InBattle` | `20` |  |
| `NoBattlingHere` | `21` |  |

NumValues 22, MinValue 0, MaxValue 21

### Enum.PetbattleSlot

Enumeration · from [PetBattleConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetBattleConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Slot_0` | `0` |  |
| `Slot_1` | `1` |  |
| `Slot_2` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.PetbattleState

Enumeration · from [PetBattleConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetBattleConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Created` | `0` |  |
| `WaitingPreBattle` | `1` |  |
| `RoundInProgress` | `2` |  |
| `WaitingForFrontPets` | `3` |  |
| `CreatedFailed` | `4` |  |
| `FinalRound` | `5` |  |
| `Finished` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.PetMode

Enumeration · from [PetConstants_SharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetConstants_SharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Passive` | `0` |  |
| `Defensive` | `1` |  |
| `Aggressive` | `2` |  |
| `Assist` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.PetOrders

Enumeration · from [PetConstants_SharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetConstants_SharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Wait` | `0` |  |
| `Follow` | `1` |  |
| `Attack` | `2` |  |
| `Dismiss` | `3` |  |
| `MoveTo` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.PetOverride

Enumeration · from [PetConstants_SharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetConstants_SharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `AICombatControl` | `1` |  |
| `AICombatPassive` | `2` |  |
| `OwnerMounted` | `4` |  |

NumValues 4, MinValue 0, MaxValue 4

### Enum.Pettameresult

Enumeration · from [PetConstants_SharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetConstants_SharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Ok` | `0` |  |
| `Invalidcreature` | `1` |  |
| `Toomany` | `2` |  |
| `Creaturealreadyowned` | `3` |  |
| `Nottameable` | `4` |  |
| `Anothersummonactive` | `5` |  |
| `Unitscanttame` | `6` |  |
| `Nopetavailable` | `7` |  |
| `Internalerror` | `8` |  |
| `Toohighlevel` | `9` |  |
| `Dead` | `10` |  |
| `Notdead` | `11` |  |
| `Cantcontrolexotic` | `12` |  |
| `Invalidslot` | `13` |  |
| `EliteToohighlevel` | `14` |  |
| `Numresults` | `15` |  |

NumValues 16, MinValue 0, MaxValue 15

### Enum.PhaseReason

Enumeration · from [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Phasing` | `0` |  |
| `Sharding` | `1` |  |
| `WarMode` | `2` |  |
| `ChromieTime` | `3` |  |
| `TimerunningHwt` | `4` |  |
| `RuleSet` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.PhotoSharingStatus

Enumeration · from [ImageSharingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ImageSharingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `0` |  |
| `NotConfigured` | `1` |  |
| `Configured` | `2` |  |
| `Expired` | `3` |  |
| `ParentalControl` | `4` |  |
| `TrialOrVeteran` | `5` |  |
| `AADCRestricted` | `6` |  |
| `Error` | `7` |  |
| `FailedToClear` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.PhotoSharingUploadStatus

Enumeration · from [ImageSharingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ImageSharingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `0` |  |
| `Failed` | `1` |  |
| `Success` | `2` |  |
| `Locked` | `3` |  |
| `ListPagesApiCallFailed` | `4` |  |
| `ListPagesBadRequest` | `5` |  |
| `ListPagesUnauthorized` | `6` |  |
| `ListPagesForbidden` | `7` |  |
| `ListPagesNotFound` | `8` |  |
| `ListPagesTooManyRequests` | `9` |  |
| `ListPagesGenericFailure` | `10` |  |
| `ListPagesEmptyBoardID` | `11` |  |
| `ListPagesInvalidBookmark` | `12` |  |
| `CreatePageApiCallFailed` | `13` |  |
| `CreatePageBadRequest` | `14` |  |
| `CreatePageUnauthorized` | `15` |  |
| `CreatePageForbidden` | `16` |  |
| `CreatePageNotFound` | `17` |  |
| `CreatePageTooManyRequests` | `18` |  |
| `CreatePageGenericFailure` | `19` |  |
| `CreatePageNoBoardIDFound` | `20` |  |
| `CreatePostApiCallFailed` | `21` |  |
| `CreatePostBadRequest` | `22` |  |
| `CreatePostUnauthorized` | `23` |  |
| `CreatePostForbidden` | `24` |  |
| `CreatePostNotFound` | `25` |  |
| `CreatePostTooManyRequests` | `26` |  |
| `CreatePostGenericFailure` | `27` |  |
| `CreatePostNoIDFound` | `28` |  |
| `CreatePostThrottled` | `29` |  |

NumValues 30, MinValue 0, MaxValue 29

### Enum.PingMode

Enumeration · from [PingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `KeyDown` | `0` |  |
| `ClickDrag` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.PingResult

Enumeration · from [PingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `FailedGeneric` | `1` |  |
| `FailedSpamming` | `2` |  |
| `FailedDisabledByLeader` | `3` |  |
| `FailedDisabledBySettings` | `4` |  |
| `FailedOutOfPingArea` | `5` |  |
| `FailedSquelched` | `6` |  |
| `FailedUnspecified` | `7` |  |
| `FailedSilent` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.PingSetTargetState

Enumeration · from [PingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Ok` | `0` |  |
| `Failed` | `1` |  |
| `FailedSilent` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.PingSubjectType

Enumeration · from [PingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Attack` | `0` |  |
| `Warning` | `1` |  |
| `Assist` | `2` |  |
| `OnMyWay` | `3` |  |
| `AlertThreat` | `4` |  |
| `AlertNotThreat` | `5` |  |
| `ActionReady` | `6` |  |
| `ActionOnCooldown` | `7` |  |
| `ActionUnavailable` | `8` |  |
| `ActionNotReady` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.PingTargetOption

Enumeration · from [PingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `All` | `0` |  |
| `Environment` | `1` |  |
| `Units` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.PingTargetType

Enumeration · from [PingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unit` | `0` |  |
| `Point` | `1` |  |
| `Action` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.PingTextureType

Enumeration · from [SharedScriptObjectUnitPositionFrameDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SharedScriptObjectUnitPositionFrameDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Center` | `0` |  |
| `Expand` | `1` |  |
| `Rotation` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.PingTypeFlags

Enumeration · from [PingConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DefaultPing` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.PlayerChoiceFlags

Enumeration · from [PlayerChoiceConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InfiniteRange` | `1` |  |
| `HideWarboardHeader` | `2` |  |
| `KeepOpenAfterChoice` | `4` |  |
| `DoNotRefresh` | `8` |  |
| `ShowChoicesAsList` | `16` |  |
| `RequiresSelection` | `32` |  |
| `ShowChoicesAsGrid` | `64` |  |
| `HideAnswerArt` | `128` |  |
| `ShowChoicesAsColumns` | `256` |  |

NumValues 9, MinValue 1, MaxValue 256

### Enum.PlayerChoiceLayout

Enumeration · from [PlayerChoiceConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `Grid` | `1` |  |
| `List` | `2` |  |
| `Columns` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.PlayerChoiceResponseFlags

Enumeration · from [PlayerChoiceConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerChoiceConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `ShowAnswerDisabled` | `1` |  |
| `ShowArtDesaturated` | `2` |  |
| `ShowOptionDisabled` | `4` |  |
| `InvertCondition` | `8` |  |
| `ShowAnswerDisabledWhenConditionFails` | `16` |  |
| `ConsolidateWidgets` | `32` |  |
| `CheckmarkOnlyButton` | `64` |  |
| `HideButton` | `128` |  |
| `ShowAnswerSelected` | `256` |  |

NumValues 10, MinValue 0, MaxValue 256

### Enum.PlayerCompanionInfoFlags

Enumeration · from [DelvesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DelvesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IgnoreSeasonInScenarios` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.PlayerCurrencyFlags

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Incremented` | `1` |  |
| `Loading` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.PlayerCurrencyFlagsDbFlags

Enumeration · from [CurrencyConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurrencyConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `IgnoreMaxQtyOnload` | `1` |  |
| `Reuse1` | `2` |  |
| `InBackpack` | `4` |  |
| `UnusedInUI` | `8` |  |
| `Reuse2` | `16` |  |

NumValues 5, MinValue 1, MaxValue 16

### Enum.PlayerDataElementAccountFlags

Enumeration · from [PlayerDataConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerDataConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Log` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.PlayerDataElementCharacterFlags

Enumeration · from [PlayerDataConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerDataConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Log` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.PlayerDataElementType

Enumeration · from [PlayerDataConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerDataConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Int` | `0` |  |
| `Float` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.PlayerInteractionType

Enumeration · from [PlayerInteractionManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerInteractionManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `TradePartner` | `1` |  |
| `Item` | `2` |  |
| `Gossip` | `3` |  |
| `QuestGiver` | `4` |  |
| `Merchant` | `5` |  |
| `TaxiNode` | `6` |  |
| `Trainer` | `7` |  |
| `Banker` | `8` |  |
| `AlliedRaceDetailsGiver` | `9` |  |
| `GuildBanker` | `10` |  |
| `Registrar` | `11` |  |
| `Vendor` | `12` |  |
| `PetitionVendor` | `13` |  |
| `GuildTabardVendor` | `14` |  |
| `TalentMaster` | `15` |  |
| `SpecializationMaster` | `16` |  |
| `MailInfo` | `17` |  |
| `SpiritHealer` | `18` |  |
| `AreaSpiritHealer` | `19` |  |
| `Binder` | `20` |  |
| `Auctioneer` | `21` |  |
| `StableMaster` | `22` |  |
| `BattleMaster` | `23` |  |
| `Transmogrifier` | `24` |  |
| `LFGDungeon` | `25` |  |
| `VoidStorageBanker` | `26` |  |
| `BlackMarketAuctioneer` | `27` |  |
| `AdventureMap` | `28` |  |
| `WorldMap` | `29` |  |
| `GarrArchitect` | `30` |  |
| `GarrTradeskill` | `31` |  |
| `GarrMission` | `32` |  |
| `ShipmentCrafter` | `33` |  |
| `GarrRecruitment` | `34` |  |
| `GarrTalent` | `35` |  |
| `Trophy` | `36` |  |
| `PlayerChoice` | `37` |  |
| `ArtifactForge` | `38` |  |
| `ObliterumForge` | `39` |  |
| `ScrappingMachine` | `40` |  |
| `ContributionCollector` | `41` |  |
| `AzeriteRespec` | `42` |  |
| `IslandQueue` | `43` |  |
| `ItemInteraction` | `44` |  |
| `ChromieTime` | `45` |  |
| `CovenantPreview` | `46` |  |
| `AnimaDiversion` | `47` |  |
| `LegendaryCrafting` | `48` |  |
| `WeeklyRewards` | `49` |  |
| `Soulbind` | `50` |  |
| `CovenantSanctum` | `51` |  |
| `NewPlayerGuide` | `52` |  |
| `ItemUpgrade` | `53` |  |
| `AdventureJournal` | `54` |  |
| `Renown` | `55` |  |
| `AzeriteForge` | `56` |  |
| `PerksProgramVendor` | `57` |  |
| `ProfessionsCraftingOrder` | `58` |  |
| `Professions` | `59` |  |
| `ProfessionsCustomerOrder` | `60` |  |
| `TraitSystem` | `61` |  |
| `BarbersChoice` | `62` |  |
| `JailersTowerBuffs` | `63` |  |
| `MajorFactionRenown` | `64` |  |
| `PersonalTabardVendor` | `65` |  |
| `ForgeMaster` | `66` |  |
| `CharacterBanker` | `67` |  |
| `AccountBanker` | `68` |  |
| `ProfessionRespec` | `69` |  |
| `CornerstoneInteraction` | `70` |  |
| `RenameNeighborhood` | `71` |  |
| `HousingBulletinBoard` | `72` |  |
| `HousingPedestal` | `73` |  |
| `CreateGuildNeighborhood` | `74` |  |
| `NeighborhoodCharter` | `75` |  |
| `GuildRename` | `76` |  |
| `OpenNeighborhoodCharterConfirmation` | `77` |  |
| `OpenHouseFinder` | `78` |  |
| `TieredEntrance` | `79` |  |
| `PetUntrainer` | `80` |  |
| `RewardsShop` | `81` |  |

NumValues 82, MinValue 0, MaxValue 81

### Enum.PlayerMentorshipApplicationResult

Enumeration · from [PlayerMentorshipConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerMentorshipConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `AlreadyMentor` | `1` |  |
| `Ineligible` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.PlayerMentorshipStatus

Enumeration · from [PlayerMentorshipConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerMentorshipConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Newcomer` | `1` |  |
| `Mentor` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.PluralType

Enumeration · from [IntlSharedTypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/IntlSharedTypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Cardinal` | `0` | Use plural rules for counted quantities, such as 1 file vs. 2 files. |
| `Ordinal` | `1` | Use plural rules for ordered values, such as 1st, 2nd, 3rd, and 4th. |

NumValues 2, MinValue 0, MaxValue 1

### Enum.PowerType

Enumeration · from [PowerTypeConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PowerTypeConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Mana` | `0` |  |
| `Rage` | `1` |  |
| `Focus` | `2` |  |
| `Energy` | `3` |  |
| `ComboPoints` | `4` |  |
| `Runes` | `5` |  |
| `RunicPower` | `6` |  |
| `SoulShards` | `7` |  |
| `LunarPower` | `8` |  |
| `HolyPower` | `9` |  |
| `Alternate` | `10` |  |
| `Maelstrom` | `11` |  |
| `Chi` | `12` |  |
| `Insanity` | `13` |  |
| `BurningEmbers` | `14` |  |
| `DemonicFury` | `15` |  |
| `ArcaneCharges` | `16` |  |
| `Fury` | `17` |  |
| `Pain` | `18` |  |
| `Essence` | `19` |  |
| `RuneBlood` | `20` |  |
| `RuneFrost` | `21` |  |
| `RuneUnholy` | `22` |  |
| `AlternateQuest` | `23` |  |
| `AlternateEncounter` | `24` |  |
| `AlternateMount` | `25` |  |
| `Balance` | `26` |  |
| `Happiness` | `27` |  |
| `ShadowOrbs` | `28` |  |
| `RuneChromatic` | `29` |  |

NumValues 30, MinValue 0, MaxValue 29

### Enum.PowerTypeSign

Enumeration · from [PowerTypeConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PowerTypeConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `-1` |  |
| `Positive` | `0` |  |
| `Negative` | `1` |  |

NumValues 3, MinValue -1, MaxValue 1

### Enum.PowerTypeSlot

Enumeration · from [PowerTypeConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PowerTypeConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Slot_0` | `0` |  |
| `Slot_1` | `1` |  |
| `Slot_2` | `2` |  |
| `Slot_3` | `3` |  |
| `Slot_4` | `4` |  |
| `Slot_5` | `5` |  |
| `Slot_6` | `6` |  |
| `Slot_7` | `7` |  |
| `Slot_8` | `8` |  |
| `Slot_9` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.PremadeGroupFinderStyle

Enumeration · from [LFGConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `0` |  |
| `Mainline` | `1` |  |
| `Vanilla` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ProceduralSpawnInteractionMode

Enumeration · from [ProceduralSpawnConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProceduralSpawnConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Paint` | `1` |  |
| `Manipulate` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ProceduralSpawnVolumeChunkFlags

Enumeration · from [ProceduralSpawnConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProceduralSpawnConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `AllSubChunksSet` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.Profession

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FirstAid` | `0` |  |
| `Blacksmithing` | `1` |  |
| `Leatherworking` | `2` |  |
| `Alchemy` | `3` |  |
| `Herbalism` | `4` |  |
| `Cooking` | `5` |  |
| `Mining` | `6` |  |
| `Tailoring` | `7` |  |
| `Engineering` | `8` |  |
| `Enchanting` | `9` |  |
| `Fishing` | `10` |  |
| `Skinning` | `11` |  |
| `Jewelcrafting` | `12` |  |
| `Inscription` | `13` |  |
| `Archaeology` | `14` |  |

NumValues 15, MinValue 0, MaxValue 14

### Enum.ProfessionActionType

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Craft` | `0` |  |
| `Gather` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ProfessionEffect

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Skill` | `0` |  |
| `StatInspiration` | `1` |  |
| `StatResourcefulness` | `2` |  |
| `StatFinesse` | `3` |  |
| `StatDeftness` | `4` |  |
| `StatPerception` | `5` |  |
| `StatCraftingSpeed` | `6` |  |
| `StatMulticraft` | `7` |  |
| `UnlockReagentSlot` | `8` |  |
| `ModInspiration` | `9` |  |
| `ModResourcefulness` | `10` |  |
| `ModFinesse` | `11` |  |
| `ModDeftness` | `12` |  |
| `ModPerception` | `13` |  |
| `ModCraftingSpeed` | `14` |  |
| `ModMulticraft` | `15` |  |
| `ModUnused_1` | `16` |  |
| `ModUnused_2` | `17` |  |
| `ModCraftExtraQuantity` | `18` |  |
| `ModGatherExtraQuantity` | `19` |  |
| `ModCraftCritSize` | `20` |  |
| `ModCraftReductionQuantity` | `21` |  |
| `DecreaseDifficulty` | `22` |  |
| `IncreaseDifficulty` | `23` |  |
| `ModSkillGain` | `24` |  |
| `AccumulateRanksByLabel` | `25` |  |
| `StatIngenuity` | `26` |  |
| `ModConcentration` | `27` |  |
| `Tokenizer` | `28` |  |
| `ModIngenuity` | `29` |  |
| `ConcentrationRefund` | `30` |  |

NumValues 31, MinValue 0, MaxValue 30

### Enum.ProfessionRating

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Inspiration` | `0` |  |
| `Resourcefulness` | `1` |  |
| `Finesse` | `2` |  |
| `Deftness` | `3` |  |
| `Perception` | `4` |  |
| `CraftingSpeed` | `5` |  |
| `Multicraft` | `6` |  |
| `Ingenuity` | `7` |  |
| `Unused_2` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.ProfessionRatingType

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Craft` | `0` |  |
| `Gather` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ProfessionsSpecPathState

Enumeration · from [ProfessionSpecConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionSpecConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Locked` | `0` |  |
| `Progressing` | `1` |  |
| `Completed` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ProfessionsSpecPerkState

Enumeration · from [ProfessionSpecConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionSpecConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unearned` | `0` |  |
| `Pending` | `1` |  |
| `Earned` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ProfessionsSpecTabState

Enumeration · from [ProfessionSpecConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionSpecConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Locked` | `0` |  |
| `Unlocked` | `1` |  |
| `Unlockable` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ProfTraitPerkNodeFlags

Enumeration · from [ProfessionSpecConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionSpecConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `UnlocksSubpath` | `1` |  |
| `IsMajorBonus` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.PurchaseResult

Enumeration · from [BattlepayConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattlepayConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Ok` | `0` |  |
| `ErrorRiskDenied` | `1` |  |
| `ErrorOrderFailed` | `2` |  |
| `ErrorClientTimeout` | `3` |  |
| `ErrorClientDeclined` | `4` |  |
| `ErrorFailedToCreatePurchaseRecord` | `5` |  |
| `ErrorFailedToGetPurchaseID` | `6` |  |
| `ErrorFailedToSaveMopAndRiskStatus` | `7` |  |
| `ErrorFailedToSaveMopAndRiskResponse` | `8` |  |
| `ErrorClientGone` | `9` |  |
| `ErrorFailedToSavePlaceOrderStatus` | `10` |  |
| `ErrorBattlepayTimeoutMopAndRisk` | `11` |  |
| `ErrorCurrencyInvalidInRegion` | `12` |  |
| `ErrorBattlepayTemporarilyUnavailable` | `13` |  |
| `ErrorBattlepayDisabled` | `14` |  |
| `ErrorServerRestarted` | `15` |  |
| `ErrorInvalidProduct` | `16` |  |
| `ErrorInvalidRegionGroupMask` | `17` |  |
| `ErrorProductInvalidInRegion` | `18` |  |
| `ErrorDistributionObjectNotFound` | `19` |  |
| `ErrorDistributionObjectAlreadyAssigned` | `20` |  |
| `ErrorRiskResponseMissingScore` | `21` |  |
| `ErrorMopAndRiskAmqpRpcFailed` | `22` |  |
| `ErrorMopAndRiskRpcErrorFromBattlepay` | `23` |  |
| `ErrorMopAndRiskUnexpectedResponseFromBattlepay` | `24` |  |
| `ErrorMopAndRiskNoValidPaymentMethods` | `25` |  |
| `ErrorOrderCanceledPriceChange` | `26` |  |
| `ErrorBuyingProductNotAllowedInGlueScreen` | `27` |  |
| `ErrorMopAndRiskNotEnoughBalance` | `28` |  |
| `ErrorPlaceOrderNotEnoughBalance` | `29` |  |
| `ErrorProgrammerManualFail` | `30` |  |
| `ErrorThrottledByUserServer` | `31` |  |
| `ErrorBuyingProductNotAllowedInWorld` | `32` |  |
| `ErrorBlockedByParentalControls` | `33` |  |
| `ErrorNoStorePurchaseFlagIsSet` | `34` |  |
| `ErrorDistributionObjectInvalidChoice` | `35` |  |
| `ErrorInvalidCreditCardExpiryDate` | `36` |  |
| `ErrorAuthorizingPayment` | `37` |  |
| `ErrorPaymentProviderDeniedPayment` | `38` |  |
| `ErrorOverSpendingLimit` | `39` |  |
| `ErrorClientTimeoutChallenge` | `40` |  |
| `ErrorClientDeclinedChallenge` | `41` |  |
| `ErrorDistributionObjectInvalidTarget` | `42` |  |
| `ErrorFixedLicenseProductAlreadyExists` | `43` |  |
| `ErrorDistributionObjectTrialBlocked` | `44` |  |
| `ErrorDistributionObjectExpansionBlocked` | `45` |  |
| `ErrorOwnsConsumableToken` | `46` |  |
| `ErrorTooManyTokens` | `47` |  |
| `ErrorCommerceServerDisabled` | `48` |  |
| `ErrorFailedToWriteVasPurchaseID` | `49` |  |
| `ErrorFailedToWriteVasLicenseID` | `50` |  |
| `ErrorCharacterUpgradeOperationInProgress` | `51` |  |
| `ErrorInvalidPlatform` | `52` |  |
| `ErrorInvalidDeviceID` | `53` |  |
| `ErrorFailedToSaveValidatePurchaseStatus` | `54` |  |
| `ErrorFailedToSaveValidatePurchaseResponse` | `55` |  |
| `ErrorBattlepayTimeoutValidatePurchase` | `56` |  |
| `ErrorProductNotPurchasable` | `57` |  |
| `ErrorFailedToSaveClientCheckoutStatus` | `58` |  |
| `ErrorFailedOldPurchaseFlow` | `59` |  |
| `ErrorClientCheckoutTimeout` | `60` |  |
| `ErrorFailedToSaveValidationHashStatus` | `61` |  |
| `ErrorBattlepayTimeoutValidationHash` | `62` |  |
| `ErrorClientCheckoutCanceledOrFailed` | `63` |  |
| `ErrorCouldNotGetValidationHash` | `64` |  |
| `ErrorDistributionObjectWrongGameAccount` | `65` |  |
| `ErrorClientRestricted` | `66` |  |
| `ErrorFailedToSaveRedeemTokenStatus` | `67` |  |
| `ErrorInvalidPurchaseID` | `68` |  |
| `ErrorTokenRedemptionOrderFailed` | `69` |  |
| `ErrorVasTransactionCreateFailed` | `70` |  |
| `ErrorInManualReview` | `71` |  |

NumValues 72, MinValue 0, MaxValue 71

### Enum.PvPFaction

Enumeration · from [PvPFactionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvPFactionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Horde` | `0` |  |
| `Alliance` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.PvPMatchmakingType

Enumeration · from [PVPMgrConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PVPMgrConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Battleground` | `0` |  |
| `Arena` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.PvPRanks

Enumeration · from [PvpInfoConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `RankNone` | `0` |  |
| `RankPariah` | `1` |  |
| `RankOutlaw` | `2` |  |
| `RankExiled` | `3` |  |
| `RankDishonored` | `4` |  |
| `Rank_1` | `5` |  |
| `Rank_2` | `6` |  |
| `Rank_3` | `7` |  |
| `Rank_4` | `8` |  |
| `Rank_5` | `9` |  |
| `Rank_6` | `10` |  |
| `Rank_7` | `11` |  |
| `Rank_8` | `12` |  |
| `Rank_9` | `13` |  |
| `Rank_10` | `14` |  |
| `Rank_11` | `15` |  |
| `Rank_12` | `16` |  |
| `Rank_13` | `17` |  |
| `Rank_14` | `18` |  |

NumValues 19, MinValue 0, MaxValue 18

### Enum.PvPUnitClassification

Enumeration · from [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FlagCarrierHorde` | `0` |  |
| `FlagCarrierAlliance` | `1` |  |
| `FlagCarrierNeutral` | `2` |  |
| `CartRunnerHorde` | `3` |  |
| `CartRunnerAlliance` | `4` |  |
| `AssassinHorde` | `5` |  |
| `AssassinAlliance` | `6` |  |
| `OrbCarrierBlue` | `7` |  |
| `OrbCarrierGreen` | `8` |  |
| `OrbCarrierOrange` | `9` |  |
| `OrbCarrierPurple` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.QuestClassification

Enumeration · from [QuestInfoSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestInfoSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Important` | `0` |  |
| `Legendary` | `1` |  |
| `Campaign` | `2` |  |
| `Calling` | `3` |  |
| `Meta` | `4` |  |
| `Recurring` | `5` |  |
| `Questline` | `6` |  |
| `Normal` | `7` |  |
| `BonusObjective` | `8` |  |
| `Threat` | `9` |  |
| `WorldQuest` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.QuestCompleteSpellType

Enumeration · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `LegacyBehavior` | `0` |  |
| `Follower` | `1` |  |
| `Tradeskill` | `2` |  |
| `Ability` | `3` |  |
| `Aura` | `4` |  |
| `Spell` | `5` |  |
| `Unlock` | `6` |  |
| `Companion` | `7` |  |
| `QuestlineUnlock` | `8` |  |
| `QuestlineReward` | `9` |  |
| `QuestlineUnlockPart` | `10` |  |
| `PossibleReward` | `11` |  |

NumValues 12, MinValue 0, MaxValue 11

### Enum.QuestRepeatability

Enumeration · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Daily` | `1` |  |
| `Weekly` | `2` |  |
| `Turnin` | `3` |  |
| `World` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.QuestRewardContextFlags

Enumeration · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `FirstCompletionBonus` | `1` |  |
| `RepeatCompletionBonus` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.QuestSessionCommand

Enumeration · from [QuestSessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Start` | `1` |  |
| `Stop` | `2` |  |
| `SessionActiveNoCommand` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.QuestSessionResult

Enumeration · from [QuestSessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Ok` | `0` |  |
| `NotInParty` | `1` |  |
| `InvalidOwner` | `2` |  |
| `AlreadyActive` | `3` |  |
| `NotActive` | `4` |  |
| `InRaid` | `5` |  |
| `OwnerRefused` | `6` |  |
| `Timeout` | `7` |  |
| `Disabled` | `8` |  |
| `Started` | `9` |  |
| `Stopped` | `10` |  |
| `Joined` | `11` |  |
| `Left` | `12` |  |
| `OwnerLeft` | `13` |  |
| `ReadyCheckFailed` | `14` |  |
| `PartyDestroyed` | `15` |  |
| `MemberTimeout` | `16` |  |
| `AlreadyMember` | `17` |  |
| `NotOwner` | `18` |  |
| `AlreadyOwner` | `19` |  |
| `AlreadyJoined` | `20` |  |
| `NotMember` | `21` |  |
| `Busy` | `22` |  |
| `JoinRejected` | `23` |  |
| `Logout` | `24` |  |
| `Empty` | `25` |  |
| `QuestNotCompleted` | `26` |  |
| `Resync` | `27` |  |
| `Restricted` | `28` |  |
| `InPetBattle` | `29` |  |
| `InvalidPublicParty` | `30` |  |
| `Unknown` | `31` |  |
| `InCombat` | `32` |  |
| `MemberInCombat` | `33` |  |
| `RestrictedCrossFaction` | `34` |  |

NumValues 35, MinValue 0, MaxValue 34

### Enum.QuestTagType

Enumeration · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Tag` | `0` |  |
| `Profession` | `1` |  |
| `Normal` | `2` |  |
| `PvP` | `3` |  |
| `PetBattle` | `4` |  |
| `Bounty` | `5` |  |
| `Dungeon` | `6` |  |
| `Invasion` | `7` |  |
| `Raid` | `8` |  |
| `Contribution` | `9` |  |
| `RatedReward` | `10` |  |
| `InvasionWrapper` | `11` |  |
| `FactionAssault` | `12` |  |
| `Islands` | `13` |  |
| `Threat` | `14` |  |
| `CovenantCalling` | `15` |  |
| `DragonRiderRacing` | `16` |  |
| `Capstone` | `17` |  |
| `WorldBoss` | `18` |  |
| `Prey` | `19` |  |

NumValues 20, MinValue 0, MaxValue 19

### Enum.QuestTreasurePickerType

Enumeration · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Visible` | `0` |  |
| `Hidden` | `1` |  |
| `Select` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.RafLinkType

Enumeration · from [RecruitAFriendSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Recruit` | `1` |  |
| `Friend` | `2` |  |
| `Both` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.RaidAuraOrganizationType

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Legacy` | `0` |  |
| `BuffsTopDebuffsBottom` | `1` |  |
| `BuffsRightDebuffsLeft` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.RaidDispelDisplayType

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `0` |  |
| `DispellableByMe` | `1` |  |
| `DisplayAll` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.RaidDispelOverlayType

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `0` |  |
| `UseDebuffColor` | `1` |  |
| `UseBlack` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.RaidGroupDisplayType

Enumeration · from [EditModeManagerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EditModeManagerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SeparateGroupsVertical` | `0` |  |
| `SeparateGroupsHorizontal` | `1` |  |
| `CombineGroupsVertical` | `2` |  |
| `CombineGroupsHorizontal` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.RaidMarkerSpellids

Enumeration · from [RaidMarkerConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkerConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `RaidMarker_0` | `84996` |  |
| `RaidMarker_1` | `84997` |  |
| `RaidMarker_2` | `84998` |  |
| `RaidMarker_3` | `84999` |  |
| `RaidMarker_4` | `85000` |  |
| `RaidMarker_5` | `171555` |  |
| `RaidMarker_6` | `171556` |  |
| `RaidMarker_7` | `171557` |  |

NumValues 8, MinValue 84996, MaxValue 171557

### Enum.RcoCloseReason

Enumeration · from [ProfessionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ProfessionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Fulfill` | `0` |  |
| `Expire` | `1` |  |
| `Cancel` | `2` |  |
| `Reject` | `3` |  |
| `GmCancel` | `4` |  |
| `CrafterFulfill` | `5` |  |
| `Invalid` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.RecentAlliesInteractionCategoryFilter

Enumeration · from [RecentAlliesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Professions` | `0` |  |
| `PvP` | `1` |  |
| `Raiding` | `2` |  |
| `Dungeons` | `3` |  |
| `Delves` | `4` |  |
| `Questing` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.RecentAllyPinResult

Enumeration · from [RecentAlliesConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `ServerError` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.RecipeRequirementType

Enumeration · from [TradeSkillUITypesDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TradeSkillUITypesDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SpellFocus` | `0` |  |
| `Totem` | `1` |  |
| `Area` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.RecruitAFriendFailure

Enumeration · from [RecruitAFriendSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `NotLinked` | `1` |  |
| `NotNow` | `2` |  |
| `NoTarget` | `3` |  |
| `NotInParty` | `4` |  |
| `SummonLevelMax` | `5` |  |
| `SummonCooldown` | `6` |  |
| `InsufExpanLvl` | `7` |  |
| `Offline` | `8` |  |
| `MapIncomingTransferNotAllowed` | `9` |  |
| `NotInClassic` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.RecruitAFriendRewardsVersion

Enumeration · from [RecruitAFriendSharedDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecruitAFriendSharedDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InvalidVersion` | `0` |  |
| `UnusedVersionOne` | `1` |  |
| `VersionTwo` | `2` |  |
| `VersionThree` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.RegisterAddonMessagePrefixResult

Enumeration · from [ChatConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `DuplicatePrefix` | `1` |  |
| `InvalidPrefix` | `2` |  |
| `MaxPrefixes` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.RelativeContentDifficulty

Enumeration · from [QuestConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Trivial` | `0` |  |
| `Easy` | `1` |  |
| `Fair` | `2` |  |
| `Difficult` | `3` |  |
| `Impossible` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.ReleaseType

Enumeration · from [ExpansionConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Original` | `1` |  |
| `Classic` | `2` |  |

NumValues 2, MinValue 1, MaxValue 2

### Enum.RenownRewardDisplayType

Enumeration · from [RenownConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RenownConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Item` | `1` |  |
| `Spell` | `2` |  |
| `Mount` | `3` |  |
| `Transmog` | `4` |  |
| `TransmogSet` | `5` |  |
| `TransmogIllusion` | `6` |  |
| `Title` | `7` |  |
| `GarrFollower` | `8` |  |
| `Currency` | `9` |  |

NumValues 10, MinValue 0, MaxValue 9

### Enum.RenownRewardsFlags

Enumeration · from [RenownConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RenownConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Milestone` | `1` |  |
| `Capstone` | `2` |  |
| `Hidden` | `4` |  |
| `AccountUnlock` | `8` |  |

NumValues 4, MinValue 1, MaxValue 8

### Enum.ReportEvidenceType

Enumeration · from [ReportSystemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReportSystemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalid` | `0` |  |
| `HouseScreenshot` | `1` |  |
| `HouseLayoutJson` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ReportMajorCategory

Enumeration · from [ReportSystemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReportSystemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `InappropriateCommunication` | `0` |  |
| `GameplaySabotage` | `1` |  |
| `Cheating` | `2` |  |
| `InappropriateName` | `3` |  |
| `InappropriateDecor` | `4` |  |
| `InappropriateBlueprint` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.ReportMinorCategory

Enumeration · from [ReportSystemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReportSystemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `TextChat` | `1` |  |
| `Boosting` | `2` |  |
| `Spam` | `4` |  |
| `Afk` | `8` |  |
| `IntentionallyFeeding` | `16` |  |
| `BlockingProgress` | `32` |  |
| `Hacking` | `64` |  |
| `Botting` | `128` |  |
| `Advertisement` | `256` |  |
| `BTag` | `512` |  |
| `GroupName` | `1024` |  |
| `CharacterName` | `2048` |  |
| `GuildName` | `4096` |  |
| `Description` | `8192` |  |
| `Name` | `16384` |  |
| `HarmfulToMinors` | `32768` |  |
| `Disruption` | `65536` |  |
| `TerroristAndViolentExtremistContent` | `131072` |  |
| `ChildSexualExploitationAndAbuse` | `262144` |  |
| `NeighborhoodName` | `524288` |  |
| `HousingBlueprint` | `1048576` |  |

NumValues 21, MinValue 1, MaxValue 1048576

### Enum.ReportSubComplaintTypes

Enumeration · from [ReportSystemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReportSystemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Inappropriate` | `0` |  |
| `Advertising` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ReportThrottleType

Enumeration · from [ReportSystemConstantsDocumentation.lua](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReportSystemConstantsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalid` | `0` |  |
| `General` | `1` |  |
| `Expensive` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2
