# C_ChatInfo

[API index](README.md)

Namespace · 45 functions on WoW Forever, 45 documented by Blizzard

Blizzard system [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua)

**Functions:** [`AreOutgoingAddonChatMessagesRestricted`](#c_chatinfoareoutgoingaddonchatmessagesrestricted) · [`CancelEmote`](#c_chatinfocancelemote) · [`CanPlayerSpeakLanguage`](#c_chatinfocanplayerspeaklanguage) · [`DropCautionaryChatMessage`](#c_chatinfodropcautionarychatmessage) · [`GetChannelInfoFromIdentifier`](#c_chatinfogetchannelinfofromidentifier) · [`GetChannelRosterInfo`](#c_chatinfogetchannelrosterinfo) · [`GetChannelRuleset`](#c_chatinfogetchannelruleset) · [`GetChannelRulesetForChannelID`](#c_chatinfogetchannelrulesetforchannelid) · [`GetChannelShortcut`](#c_chatinfogetchannelshortcut) · [`GetChannelShortcutForChannelID`](#c_chatinfogetchannelshortcutforchannelid) · [`GetChatLineSenderGUID`](#c_chatinfogetchatlinesenderguid) · [`GetChatLineSenderName`](#c_chatinfogetchatlinesendername) · [`GetChatLineText`](#c_chatinfogetchatlinetext) · [`GetChatTypeName`](#c_chatinfogetchattypename) · [`GetClubStreamIDs`](#c_chatinfogetclubstreamids) · [`GetColorForChatType`](#c_chatinfogetcolorforchattype) · [`GetGeneralChannelID`](#c_chatinfogetgeneralchannelid) · [`GetGeneralChannelLocalID`](#c_chatinfogetgeneralchannellocalid) · [`GetMentorChannelID`](#c_chatinfogetmentorchannelid) · [`GetNumActiveChannels`](#c_chatinfogetnumactivechannels) · [`GetNumReservedChatWindows`](#c_chatinfogetnumreservedchatwindows) · [`GetRegisteredAddonMessagePrefixes`](#c_chatinfogetregisteredaddonmessageprefixes) · [`InChatMessagingLockdown`](#c_chatinfoinchatmessaginglockdown) · [`IsAddonMessagePrefixRegistered`](#c_chatinfoisaddonmessageprefixregistered) · [`IsChannelRegional`](#c_chatinfoischannelregional) · [`IsChannelRegionalForChannelID`](#c_chatinfoischannelregionalforchannelid) · [`IsChatLineCensored`](#c_chatinfoischatlinecensored) · [`IsLoggingChat`](#c_chatinfoisloggingchat) · [`IsLoggingCombat`](#c_chatinfoisloggingcombat) · [`IsPartyChannelType`](#c_chatinfoispartychanneltype) · [`IsRegionalServiceAvailable`](#c_chatinfoisregionalserviceavailable) · [`IsTimerunningPlayer`](#c_chatinfoistimerunningplayer) · [`IsValidChatLine`](#c_chatinfoisvalidchatline) · [`IsValidCombatFilterName`](#c_chatinfoisvalidcombatfiltername) · [`PerformEmote`](#c_chatinfoperformemote) · [`RegisterAddonMessagePrefix`](#c_chatinforegisteraddonmessageprefix) · [`ReplaceIconAndGroupExpressions`](#c_chatinforeplaceiconandgroupexpressions) · [`RequestCanLocalWhisperTarget`](#c_chatinforequestcanlocalwhispertarget) · [`ResetDefaultZoneChannels`](#c_chatinforesetdefaultzonechannels) · [`SendAddonMessage`](#c_chatinfosendaddonmessage) · [`SendAddonMessageLogged`](#c_chatinfosendaddonmessagelogged) · [`SendCautionaryChatMessage`](#c_chatinfosendcautionarychatmessage) · [`SendChatMessage`](#c_chatinfosendchatmessage) · [`SwapChatChannelsByChannelIndex`](#c_chatinfoswapchatchannelsbychannelindex) · [`UncensorChatLine`](#c_chatinfouncensorchatline)

**Events:** [`ALTERNATIVE_DEFAULT_LANGUAGE_CHANGED`](events-1.md#alternative_default_language_changed) · [`BN_CHAT_MSG_ADDON`](events-1.md#bn_chat_msg_addon) · [`CAN_LOCAL_WHISPER_TARGET_RESPONSE`](events-1.md#can_local_whisper_target_response) · [`CAN_PLAYER_SPEAK_LANGUAGE_CHANGED`](events-1.md#can_player_speak_language_changed) · [`CAUTIONARY_CHANNEL_MESSAGE`](events-1.md#cautionary_channel_message) · [`CAUTIONARY_CHAT_MESSAGE`](events-1.md#cautionary_chat_message) · [`CHANNEL_COUNT_UPDATE`](events-1.md#channel_count_update) · [`CHANNEL_FLAGS_UPDATED`](events-1.md#channel_flags_updated) · [`CHANNEL_INVITE_REQUEST`](events-1.md#channel_invite_request) · [`CHANNEL_LEFT`](events-1.md#channel_left) · [`CHANNEL_PASSWORD_REQUEST`](events-1.md#channel_password_request) · [`CHANNEL_ROSTER_UPDATE`](events-1.md#channel_roster_update) · [`CHANNEL_UI_UPDATE`](events-1.md#channel_ui_update) · [`CHAT_COMBAT_MSG_ARENA_POINTS_GAIN`](events-1.md#chat_combat_msg_arena_points_gain) · [`CHAT_LOGGING_CHANGED`](events-1.md#chat_logging_changed) · [`CHAT_MSG_ACHIEVEMENT`](events-1.md#chat_msg_achievement) · [`CHAT_MSG_ADDON`](events-1.md#chat_msg_addon) · [`CHAT_MSG_ADDON_LOGGED`](events-1.md#chat_msg_addon_logged) · [`CHAT_MSG_AFK`](events-1.md#chat_msg_afk) · [`CHAT_MSG_BG_SYSTEM_ALLIANCE`](events-1.md#chat_msg_bg_system_alliance) · [`CHAT_MSG_BG_SYSTEM_HORDE`](events-1.md#chat_msg_bg_system_horde) · [`CHAT_MSG_BG_SYSTEM_NEUTRAL`](events-1.md#chat_msg_bg_system_neutral) · [`CHAT_MSG_BN`](events-1.md#chat_msg_bn) · [`CHAT_MSG_BN_INLINE_TOAST_ALERT`](events-1.md#chat_msg_bn_inline_toast_alert) · [`CHAT_MSG_BN_INLINE_TOAST_BROADCAST`](events-1.md#chat_msg_bn_inline_toast_broadcast) · [`CHAT_MSG_BN_INLINE_TOAST_BROADCAST_INFORM`](events-1.md#chat_msg_bn_inline_toast_broadcast_inform) · [`CHAT_MSG_BN_INLINE_TOAST_CONVERSATION`](events-1.md#chat_msg_bn_inline_toast_conversation) · [`CHAT_MSG_BN_WHISPER`](events-1.md#chat_msg_bn_whisper) · [`CHAT_MSG_BN_WHISPER_INFORM`](events-1.md#chat_msg_bn_whisper_inform) · [`CHAT_MSG_BN_WHISPER_PLAYER_OFFLINE`](events-1.md#chat_msg_bn_whisper_player_offline) · [`CHAT_MSG_CHANNEL`](events-1.md#chat_msg_channel) · [`CHAT_MSG_CHANNEL_JOIN`](events-1.md#chat_msg_channel_join) · [`CHAT_MSG_CHANNEL_LEAVE`](events-1.md#chat_msg_channel_leave) · [`CHAT_MSG_CHANNEL_LEAVE_PREVENTED`](events-1.md#chat_msg_channel_leave_prevented) · [`CHAT_MSG_CHANNEL_LIST`](events-1.md#chat_msg_channel_list) · [`CHAT_MSG_CHANNEL_NOTICE`](events-1.md#chat_msg_channel_notice) · [`CHAT_MSG_CHANNEL_NOTICE_USER`](events-1.md#chat_msg_channel_notice_user) · [`CHAT_MSG_COLLECTED_APPEARANCE`](events-1.md#chat_msg_collected_appearance) · [`CHAT_MSG_COMBAT_FACTION_CHANGE`](events-1.md#chat_msg_combat_faction_change) · [`CHAT_MSG_COMBAT_HONOR_GAIN`](events-1.md#chat_msg_combat_honor_gain) · [`CHAT_MSG_COMBAT_MISC_INFO`](events-1.md#chat_msg_combat_misc_info) · [`CHAT_MSG_COMBAT_XP_GAIN`](events-1.md#chat_msg_combat_xp_gain) · [`CHAT_MSG_COMMUNITIES_CHANNEL`](events-1.md#chat_msg_communities_channel) · [`CHAT_MSG_CURRENCY`](events-1.md#chat_msg_currency) · [`CHAT_MSG_DND`](events-1.md#chat_msg_dnd) · [`CHAT_MSG_EMOTE`](events-1.md#chat_msg_emote) · [`CHAT_MSG_FILTERED`](events-1.md#chat_msg_filtered) · [`CHAT_MSG_GUILD`](events-1.md#chat_msg_guild) · [`CHAT_MSG_GUILD_ACHIEVEMENT`](events-1.md#chat_msg_guild_achievement) · [`CHAT_MSG_GUILD_DISCORD`](events-1.md#chat_msg_guild_discord) · [`CHAT_MSG_GUILD_ITEM_LOOTED`](events-1.md#chat_msg_guild_item_looted) · [`CHAT_MSG_IGNORED`](events-1.md#chat_msg_ignored) · [`CHAT_MSG_INSTANCE_CHAT`](events-1.md#chat_msg_instance_chat) · [`CHAT_MSG_INSTANCE_CHAT_LEADER`](events-1.md#chat_msg_instance_chat_leader) · [`CHAT_MSG_LOOT`](events-1.md#chat_msg_loot) · [`CHAT_MSG_MONEY`](events-1.md#chat_msg_money) · [`CHAT_MSG_MONSTER_EMOTE`](events-1.md#chat_msg_monster_emote) · [`CHAT_MSG_MONSTER_PARTY`](events-1.md#chat_msg_monster_party) · [`CHAT_MSG_MONSTER_SAY`](events-1.md#chat_msg_monster_say) · [`CHAT_MSG_MONSTER_WHISPER`](events-1.md#chat_msg_monster_whisper) · [`CHAT_MSG_MONSTER_YELL`](events-1.md#chat_msg_monster_yell) · [`CHAT_MSG_OFFICER`](events-1.md#chat_msg_officer) · [`CHAT_MSG_OPENING`](events-1.md#chat_msg_opening) · [`CHAT_MSG_PARTY`](events-1.md#chat_msg_party) · [`CHAT_MSG_PARTY_LEADER`](events-1.md#chat_msg_party_leader) · [`CHAT_MSG_PET_BATTLE_COMBAT_LOG`](events-1.md#chat_msg_pet_battle_combat_log) · [`CHAT_MSG_PET_BATTLE_INFO`](events-1.md#chat_msg_pet_battle_info) · [`CHAT_MSG_PET_INFO`](events-1.md#chat_msg_pet_info) · [`CHAT_MSG_PING`](events-1.md#chat_msg_ping) · [`CHAT_MSG_RAID`](events-1.md#chat_msg_raid) · [`CHAT_MSG_RAID_BOSS_EMOTE`](events-1.md#chat_msg_raid_boss_emote) · [`CHAT_MSG_RAID_BOSS_WHISPER`](events-1.md#chat_msg_raid_boss_whisper) · [`CHAT_MSG_RAID_LEADER`](events-1.md#chat_msg_raid_leader) · [`CHAT_MSG_RAID_WARNING`](events-1.md#chat_msg_raid_warning) · [`CHAT_MSG_RESTRICTED`](events-1.md#chat_msg_restricted) · [`CHAT_MSG_SAY`](events-1.md#chat_msg_say) · [`CHAT_MSG_SKILL`](events-1.md#chat_msg_skill) · [`CHAT_MSG_SYSTEM`](events-1.md#chat_msg_system) · [`CHAT_MSG_TARGETICONS`](events-1.md#chat_msg_targeticons) · [`CHAT_MSG_TEXT_EMOTE`](events-1.md#chat_msg_text_emote) · [`CHAT_MSG_TRADESKILLS`](events-1.md#chat_msg_tradeskills) · [`CHAT_MSG_VOICE_TEXT`](events-1.md#chat_msg_voice_text) · [`CHAT_MSG_WHISPER`](events-1.md#chat_msg_whisper) · [`CHAT_MSG_WHISPER_INFORM`](events-1.md#chat_msg_whisper_inform) · [`CHAT_MSG_YELL`](events-1.md#chat_msg_yell) · [`CHAT_REGIONAL_SEND_FAILED`](events-1.md#chat_regional_send_failed) · [`CHAT_REGIONAL_STATUS_CHANGED`](events-1.md#chat_regional_status_changed) · [`CHAT_SERVER_DISCONNECTED`](events-1.md#chat_server_disconnected) · [`CHAT_SERVER_RECONNECTED`](events-1.md#chat_server_reconnected) · [`CLEAR_BOSS_EMOTES`](events-1.md#clear_boss_emotes) · [`DAILY_RESET_INSTANCE_WELCOME`](events-1.md#daily_reset_instance_welcome) · [`INSTANCE_RESET_WARNING`](events-2.md#instance_reset_warning) · [`LANGUAGE_LIST_CHANGED`](events-2.md#language_list_changed) · [`NOTIFY_CHAT_SUPPRESSED`](events-2.md#notify_chat_suppressed) · [`QUEST_BOSS_EMOTE`](events-2.md#quest_boss_emote) · [`RAID_BOSS_EMOTE`](events-2.md#raid_boss_emote) · [`RAID_BOSS_WHISPER`](events-2.md#raid_boss_whisper) · [`RAID_INSTANCE_WELCOME`](events-2.md#raid_instance_welcome) · [`UPDATE_CHAT_COLOR`](events-2.md#update_chat_color) · [`UPDATE_CHAT_COLOR_NAME_BY_CLASS`](events-2.md#update_chat_color_name_by_class) · [`UPDATE_CHAT_WINDOWS`](events-2.md#update_chat_windows) · [`UPDATE_FLOATING_CHAT_WINDOWS`](events-2.md#update_floating_chat_windows)

**Types:** [`ChatMessageEventParams`](#chatmessageeventparams) · [`SendChatMessageParams`](#sendchatmessageparams)

## Functions

### C_ChatInfo.AreOutgoingAddonChatMessagesRestricted

```lua
isRestricted = C_ChatInfo.AreOutgoingAddonChatMessagesRestricted()
```

Returns false if addons are allowed to send outgoing chat messages. This is controlled on a realm-by-realm basis (tournament realms allow it), and the ability for addons to receive comms is controlled separately.

| Returns | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

### C_ChatInfo.CancelEmote

```lua
C_ChatInfo.CancelEmote()
```

### C_ChatInfo.CanPlayerSpeakLanguage

```lua
canSpeakLanguage = C_ChatInfo.CanPlayerSpeakLanguage(languageId)
```

| Argument | Type | Notes |
|---|---|---|
| `languageId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canSpeakLanguage` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.DropCautionaryChatMessage

```lua
C_ChatInfo.DropCautionaryChatMessage(confirmNumber)
```

| Argument | Type | Notes |
|---|---|---|
| `confirmNumber` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelInfoFromIdentifier

```lua
info? = C_ChatInfo.GetChannelInfoFromIdentifier(channelIdentifier)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIdentifier` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ChatChannelInfo`](types.md#chatchannelinfo) | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelRosterInfo

```lua
name, owner, moderator, guid = C_ChatInfo.GetChannelRosterInfo(channelIndex, rosterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIndex` | `luaIndex` |  |
| `rosterIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `owner` | `bool` |  |
| `moderator` | `bool` |  |
| `guid` | `WOWGUID` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelRuleset

```lua
ruleset = C_ChatInfo.GetChannelRuleset(channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `ruleset` | [`ChatChannelRuleset`](types.md#enumchatchannelruleset) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelRulesetForChannelID

```lua
ruleset = C_ChatInfo.GetChannelRulesetForChannelID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ruleset` | [`ChatChannelRuleset`](types.md#enumchatchannelruleset) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelShortcut

```lua
shortcut = C_ChatInfo.GetChannelShortcut(channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `shortcut` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChannelShortcutForChannelID

```lua
shortcut = C_ChatInfo.GetChannelShortcutForChannelID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `shortcut` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChatLineSenderGUID

```lua
guid = C_ChatInfo.GetChatLineSenderGUID(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChatLineSenderName

```lua
name = C_ChatInfo.GetChatLineSenderName(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChatLineText

```lua
text = C_ChatInfo.GetChatLineText(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetChatTypeName

```lua
name? = C_ChatInfo.GetChatTypeName(typeID)
```

| Argument | Type | Notes |
|---|---|---|
| `typeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetClubStreamIDs

```lua
ids = C_ChatInfo.GetClubStreamIDs(clubID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubID` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `ids` | `table`&lt;`ClubStreamId`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetColorForChatType

```lua
color? = C_ChatInfo.GetColorForChatType(chatType)
```

| Argument | Type | Notes |
|---|---|---|
| `chatType` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGB` (`ColorMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.GetGeneralChannelID

```lua
channelID = C_ChatInfo.GetGeneralChannelID()
```

| Returns | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

### C_ChatInfo.GetGeneralChannelLocalID

```lua
localID? = C_ChatInfo.GetGeneralChannelLocalID()
```

| Returns | Type | Notes |
|---|---|---|
| `localID` | `number` | nilable |

### C_ChatInfo.GetMentorChannelID

```lua
channelID = C_ChatInfo.GetMentorChannelID()
```

| Returns | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

### C_ChatInfo.GetNumActiveChannels

```lua
numChannels = C_ChatInfo.GetNumActiveChannels()
```

| Returns | Type | Notes |
|---|---|---|
| `numChannels` | `number` |  |

### C_ChatInfo.GetNumReservedChatWindows

```lua
numReserved = C_ChatInfo.GetNumReservedChatWindows()
```

| Returns | Type | Notes |
|---|---|---|
| `numReserved` | `number` |  |

### C_ChatInfo.GetRegisteredAddonMessagePrefixes

```lua
registeredPrefixes = C_ChatInfo.GetRegisteredAddonMessagePrefixes()
```

| Returns | Type | Notes |
|---|---|---|
| `registeredPrefixes` | `table`&lt;`cstring`&gt; |  |

### C_ChatInfo.InChatMessagingLockdown

```lua
isRestricted = C_ChatInfo.InChatMessagingLockdown()
```

Returns true if API security restrictions regarding chat messaging are in effect.

| Returns | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

### C_ChatInfo.IsAddonMessagePrefixRegistered

```lua
isRegistered = C_ChatInfo.IsAddonMessagePrefixRegistered(prefix)
```

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRegistered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsChannelRegional

```lua
isRegional = C_ChatInfo.IsChannelRegional(channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `channelIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRegional` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsChannelRegionalForChannelID

```lua
isRegional = C_ChatInfo.IsChannelRegionalForChannelID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRegional` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsChatLineCensored

```lua
isCensored = C_ChatInfo.IsChatLineCensored(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCensored` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsLoggingChat

```lua
enabled = C_ChatInfo.IsLoggingChat()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_ChatInfo.IsLoggingCombat

```lua
enabled, advanced = C_ChatInfo.IsLoggingCombat()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `advanced` | `bool` |  |

### C_ChatInfo.IsPartyChannelType

```lua
isPartyChannelType = C_ChatInfo.IsPartyChannelType(channelType)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) |  |

| Returns | Type | Notes |
|---|---|---|
| `isPartyChannelType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsRegionalServiceAvailable

```lua
available = C_ChatInfo.IsRegionalServiceAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `available` | `bool` |  |

### C_ChatInfo.IsTimerunningPlayer

```lua
isTimerunning = C_ChatInfo.IsTimerunningPlayer(playerGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTimerunning` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ChatInfo.IsValidChatLine

```lua
isValid = C_ChatInfo.IsValidChatLine(chatLine?)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.IsValidCombatFilterName

```lua
isApproved = C_ChatInfo.IsValidCombatFilterName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.PerformEmote

```lua
success = C_ChatInfo.PerformEmote(emoteName, targetName?, suppressMoveError)
```

| Argument | Type | Notes |
|---|---|---|
| `emoteName` | `cstring` |  |
| `targetName` | `cstring` | optional |
| `suppressMoveError` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.RegisterAddonMessagePrefix

```lua
result = C_ChatInfo.RegisterAddonMessagePrefix(prefix)
```

Registers interest in addon messages with this prefix, cannot be an empty string.

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`RegisterAddonMessagePrefixResult`](types.md#enumregisteraddonmessageprefixresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.ReplaceIconAndGroupExpressions

```lua
output = C_ChatInfo.ReplaceIconAndGroupExpressions(input, noIconReplacement?, noGroupReplacement?)
```

| Argument | Type | Notes |
|---|---|---|
| `input` | `string` |  |
| `noIconReplacement` | `bool` | optional; `NeverSecret` |
| `noGroupReplacement` | `bool` | optional; `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ChatInfo.RequestCanLocalWhisperTarget

```lua
C_ChatInfo.RequestCanLocalWhisperTarget(whisperTarget)
```

| Argument | Type | Notes |
|---|---|---|
| `whisperTarget` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.ResetDefaultZoneChannels

```lua
C_ChatInfo.ResetDefaultZoneChannels()
```

### C_ChatInfo.SendAddonMessage

```lua
result = C_ChatInfo.SendAddonMessage(prefix, message, chatType?, target?)
```

Sends a text payload to other clients specified by chatChannel and target which are registered to listen for prefix.

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring` | optional; ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring` | optional; Only applies for targeted channels |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult`](types-2.md#enumsendaddonmessageresult) |  |

Flags: `SecretArguments=NotAllowed`

### C_ChatInfo.SendAddonMessageLogged

```lua
result? = C_ChatInfo.SendAddonMessageLogged(prefix, message, chatType?, target?)
```

Sends a text payload to other clients specified by chatChannel and target which are registered to listen for prefix. Intended for plain text payloads; logged and throttled.

| Argument | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring` | optional; ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring` | optional; Only applies for targeted channels |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult`](types-2.md#enumsendaddonmessageresult) | nilable |

Flags: `SecretArguments=NotAllowed`

### C_ChatInfo.SendCautionaryChatMessage

```lua
C_ChatInfo.SendCautionaryChatMessage(confirmNumber)
```

| Argument | Type | Notes |
|---|---|---|
| `confirmNumber` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.SendChatMessage

```lua
C_ChatInfo.SendChatMessage(message, chatType?, languageID?, target?)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |
| `chatType` | `SendChatMessageType` | optional; Chat type string ('SAY', 'EMOTE', etc.). Defaults to 'SAY' if not specified. |
| `languageID` | `number` | optional; Language to send the message in. |
| `target` | `cstring` | optional; Name of the player to send a message to. Only applies to chat types that support targeted messages. |

Flags: `HasRestrictions` `RestrictedForMacroChatMessages` `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.SwapChatChannelsByChannelIndex

```lua
C_ChatInfo.SwapChatChannelsByChannelIndex(firstChannelIndex, secondChannelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `firstChannelIndex` | `luaIndex` |  |
| `secondChannelIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChatInfo.UncensorChatLine

```lua
C_ChatInfo.UncensorChatLine(chatLine)
```

| Argument | Type | Notes |
|---|---|---|
| `chatLine` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ChatMessageEventParams

Structure · from [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua)

| Field | Type | Notes |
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

### SendChatMessageParams

Structure · from [ChatInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChatInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |
| `chatType` | `SendChatMessageType` | nilable; Chat type string ('SAY', 'EMOTE', etc.). Defaults to 'SAY' if not specified. |
| `languageID` | `number` | nilable; Language to send the message in. |
| `target` | `cstring` | nilable; Name of the player to send a message to. Only applies to chat types that support targeted messages. |
