# C_GuildInfo

[API index](README.md)

Namespace · 39 functions on WoW Forever, 39 documented by Blizzard

Blizzard system [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua)

**Functions:** [`AreGuildEventsEnabled`](#c_guildinfoareguildeventsenabled) · [`CanEditOfficerNote`](#c_guildinfocaneditofficernote) · [`CanSpeakInGuildChat`](#c_guildinfocanspeakinguildchat) · [`CanViewOfficerNote`](#c_guildinfocanviewofficernote) · [`Demote`](#c_guildinfodemote) · [`Disband`](#c_guildinfodisband) · [`GetGuildNewsInfo`](#c_guildinfogetguildnewsinfo) · [`GetGuildRankOrder`](#c_guildinfogetguildrankorder) · [`GetGuildTabardInfo`](#c_guildinfogetguildtabardinfo) · [`GetInfoText`](#c_guildinfogetinfotext) · [`GetMOTD`](#c_guildinfogetmotd) · [`GetPreferredPlaySettings`](#c_guildinfogetpreferredplaysettings) · [`GetPreferredPlaySettingsFeatures`](#c_guildinfogetpreferredplaysettingsfeatures) · [`GuildControlGetRankFlags`](#c_guildinfoguildcontrolgetrankflags) · [`GuildRoster`](#c_guildinfoguildroster) · [`Invite`](#c_guildinfoinvite) · [`IsDiscordStreamSeparate`](#c_guildinfoisdiscordstreamseparate) · [`IsEncounterGuildNewsEnabled`](#c_guildinfoisencounterguildnewsenabled) · [`IsGuildOfficer`](#c_guildinfoisguildofficer) · [`IsGuildRankAssignmentAllowed`](#c_guildinfoisguildrankassignmentallowed) · [`IsGuildReputationEnabled`](#c_guildinfoisguildreputationenabled) · [`Leave`](#c_guildinfoleave) · [`MemberExistsByName`](#c_guildinfomemberexistsbyname) · [`Promote`](#c_guildinfopromote) · [`QueryGuildMemberRecipes`](#c_guildinfoqueryguildmemberrecipes) · [`QueryGuildMembersForRecipe`](#c_guildinfoqueryguildmembersforrecipe) · [`RemoveFromGuild`](#c_guildinforemovefromguild) · [`RequestGuildRename`](#c_guildinforequestguildrename) · [`RequestGuildRenameRefund`](#c_guildinforequestguildrenamerefund) · [`RequestPreferredPlaySettings`](#c_guildinforequestpreferredplaysettings) · [`RequestRenameNameCheck`](#c_guildinforequestrenamenamecheck) · [`RequestRenameStatus`](#c_guildinforequestrenamestatus) · [`SetGuildRankOrder`](#c_guildinfosetguildrankorder) · [`SetInfoText`](#c_guildinfosetinfotext) · [`SetLeader`](#c_guildinfosetleader) · [`SetMOTD`](#c_guildinfosetmotd) · [`SetNote`](#c_guildinfosetnote) · [`SetPreferredPlaySettings`](#c_guildinfosetpreferredplaysettings) · [`Uninvite`](#c_guildinfouninvite)

**Events:** [`CLOSE_TABARD_FRAME`](events-1.md#close_tabard_frame) · [`DISABLE_DECLINE_GUILD_INVITE`](events-1.md#disable_decline_guild_invite) · [`ENABLE_DECLINE_GUILD_INVITE`](events-1.md#enable_decline_guild_invite) · [`GUILDTABARD_UPDATE`](events-1.md#guildtabard_update) · [`GUILD_CHALLENGE_COMPLETED`](events-1.md#guild_challenge_completed) · [`GUILD_CHALLENGE_UPDATED`](events-1.md#guild_challenge_updated) · [`GUILD_EVENT_LOG_UPDATE`](events-1.md#guild_event_log_update) · [`GUILD_INVITE_CANCEL`](events-1.md#guild_invite_cancel) · [`GUILD_INVITE_REQUEST`](events-1.md#guild_invite_request) · [`GUILD_MOTD`](events-1.md#guild_motd) · [`GUILD_NEWS_UPDATE`](events-1.md#guild_news_update) · [`GUILD_PARTY_STATE_UPDATED`](events-1.md#guild_party_state_updated) · [`GUILD_PREFERRED_PLAY_SETTINGS_UPDATED`](events-1.md#guild_preferred_play_settings_updated) · [`GUILD_RANKS_UPDATE`](events-1.md#guild_ranks_update) · [`GUILD_RANKS_UPDATE_ACTIVE_PLAYER`](events-1.md#guild_ranks_update_active_player) · [`GUILD_RECIPE_KNOWN_BY_MEMBERS`](events-1.md#guild_recipe_known_by_members) · [`GUILD_REGISTRAR_CLOSED`](events-1.md#guild_registrar_closed) · [`GUILD_REGISTRAR_SHOW`](events-1.md#guild_registrar_show) · [`GUILD_RENAME_NAME_CHECK`](events-1.md#guild_rename_name_check) · [`GUILD_RENAME_REFUND_RESULT`](events-1.md#guild_rename_refund_result) · [`GUILD_RENAME_REQUIRED`](events-1.md#guild_rename_required) · [`GUILD_RENAME_STATUS_UPDATE`](events-1.md#guild_rename_status_update) · [`GUILD_REWARDS_LIST`](events-1.md#guild_rewards_list) · [`GUILD_REWARDS_LIST_UPDATE`](events-1.md#guild_rewards_list_update) · [`GUILD_ROSTER_UPDATE`](events-1.md#guild_roster_update) · [`GUILD_TRADESKILL_UPDATE`](events-1.md#guild_tradeskill_update) · [`OPEN_TABARD_FRAME`](events-2.md#open_tabard_frame) · [`PLAYER_GUILD_UPDATE`](events-2.md#player_guild_update) · [`REQUESTED_GUILD_RENAME_RESULT`](events-2.md#requested_guild_rename_result) · [`REQUIRED_GUILD_RENAME_RESULT`](events-2.md#required_guild_rename_result) · [`TABARD_CANSAVE_CHANGED`](events-2.md#tabard_cansave_changed) · [`TABARD_SAVE_PENDING`](events-2.md#tabard_save_pending) · [`UNIT_GUILD_LEVEL`](events-2.md#unit_guild_level)

**Types:** [`GuildNewsInfo`](#guildnewsinfo) · [`GuildRenameStatus`](#guildrenamestatus)

## Functions

### C_GuildInfo.AreGuildEventsEnabled

```lua
enabled = C_GuildInfo.AreGuildEventsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GuildInfo.CanEditOfficerNote

```lua
canEditOfficerNote = C_GuildInfo.CanEditOfficerNote()
```

| Returns | Type | Notes |
|---|---|---|
| `canEditOfficerNote` | `bool` |  |

### C_GuildInfo.CanSpeakInGuildChat

```lua
canSpeakInGuildChat = C_GuildInfo.CanSpeakInGuildChat()
```

| Returns | Type | Notes |
|---|---|---|
| `canSpeakInGuildChat` | `bool` |  |

### C_GuildInfo.CanViewOfficerNote

```lua
canViewOfficerNote = C_GuildInfo.CanViewOfficerNote()
```

| Returns | Type | Notes |
|---|---|---|
| `canViewOfficerNote` | `bool` |  |

### C_GuildInfo.Demote

```lua
C_GuildInfo.Demote(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.Disband

```lua
C_GuildInfo.Disband()
```

### C_GuildInfo.GetGuildNewsInfo

```lua
newsInfo = C_GuildInfo.GetGuildNewsInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `newsInfo` | [`GuildNewsInfo`](#guildnewsinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.GetGuildRankOrder

```lua
rankOrder = C_GuildInfo.GetGuildRankOrder(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `rankOrder` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.GetGuildTabardInfo

```lua
tabardInfo? = C_GuildInfo.GetGuildTabardInfo(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` | optional |

| Returns | Type | Notes |
|---|---|---|
| `tabardInfo` | [`GuildTabardInfo`](types-2.md#guildtabardinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.GetInfoText

```lua
infoText = C_GuildInfo.GetInfoText()
```

| Returns | Type | Notes |
|---|---|---|
| `infoText` | `string` |  |

Flags: `HasRestrictions`

### C_GuildInfo.GetMOTD

```lua
motd = C_GuildInfo.GetMOTD()
```

| Returns | Type | Notes |
|---|---|---|
| `motd` | `string` |  |

Flags: `HasRestrictions`

### C_GuildInfo.GetPreferredPlaySettings

```lua
loaded, preferredLocaleID, preferredDatacenterLocalityID, lastPreferredLocaleChangeDate, lastPreferredDatacenterLocalityChangeDate, changeCooldownDays = C_GuildInfo.GetPreferredPlaySettings()
```

| Returns | Type | Notes |
|---|---|---|
| `loaded` | `bool` |  |
| `preferredLocaleID` | `number` |  |
| `preferredDatacenterLocalityID` | `number` |  |
| `lastPreferredLocaleChangeDate` | `time_t` |  |
| `lastPreferredDatacenterLocalityChangeDate` | `time_t` |  |
| `changeCooldownDays` | `number` |  |

### C_GuildInfo.GetPreferredPlaySettingsFeatures

```lua
canChangeLocale, canChangeDatacenterLocality = C_GuildInfo.GetPreferredPlaySettingsFeatures()
```

| Returns | Type | Notes |
|---|---|---|
| `canChangeLocale` | `bool` |  |
| `canChangeDatacenterLocality` | `bool` |  |

### C_GuildInfo.GuildControlGetRankFlags

```lua
permissions = C_GuildInfo.GuildControlGetRankFlags(rankOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `rankOrder` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `permissions` | `table`&lt;`bool`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.GuildRoster

```lua
C_GuildInfo.GuildRoster()
```

### C_GuildInfo.Invite

```lua
C_GuildInfo.Invite(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.IsDiscordStreamSeparate

```lua
separateStream = C_GuildInfo.IsDiscordStreamSeparate()
```

| Returns | Type | Notes |
|---|---|---|
| `separateStream` | `bool` |  |

### C_GuildInfo.IsEncounterGuildNewsEnabled

```lua
enabled = C_GuildInfo.IsEncounterGuildNewsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GuildInfo.IsGuildOfficer

```lua
isOfficer = C_GuildInfo.IsGuildOfficer()
```

| Returns | Type | Notes |
|---|---|---|
| `isOfficer` | `bool` |  |

### C_GuildInfo.IsGuildRankAssignmentAllowed

```lua
isGuildRankAssignmentAllowed = C_GuildInfo.IsGuildRankAssignmentAllowed(guid, rankOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `rankOrder` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isGuildRankAssignmentAllowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.IsGuildReputationEnabled

```lua
enabled = C_GuildInfo.IsGuildReputationEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GuildInfo.Leave

```lua
C_GuildInfo.Leave()
```

### C_GuildInfo.MemberExistsByName

```lua
exists = C_GuildInfo.MemberExistsByName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.Promote

```lua
C_GuildInfo.Promote(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.QueryGuildMemberRecipes

```lua
C_GuildInfo.QueryGuildMemberRecipes(guildMemberGUID, skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `guildMemberGUID` | `WOWGUID` |  |
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.QueryGuildMembersForRecipe

```lua
updatedRecipeSpellID = C_GuildInfo.QueryGuildMembersForRecipe(skillLineID, recipeSpellID, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |
| `recipeSpellID` | `number` |  |
| `recipeLevel` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `updatedRecipeSpellID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.RemoveFromGuild

```lua
C_GuildInfo.RemoveFromGuild(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.RequestGuildRename

```lua
C_GuildInfo.RequestGuildRename(desiredName)
```

| Argument | Type | Notes |
|---|---|---|
| `desiredName` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.RequestGuildRenameRefund

```lua
C_GuildInfo.RequestGuildRenameRefund()
```

Flags: `HasRestrictions`

### C_GuildInfo.RequestPreferredPlaySettings

```lua
startedSuccessfully = C_GuildInfo.RequestPreferredPlaySettings()
```

| Returns | Type | Notes |
|---|---|---|
| `startedSuccessfully` | `bool` |  |

### C_GuildInfo.RequestRenameNameCheck

```lua
C_GuildInfo.RequestRenameNameCheck(desiredName)
```

| Argument | Type | Notes |
|---|---|---|
| `desiredName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.RequestRenameStatus

```lua
ableToRequest = C_GuildInfo.RequestRenameStatus()
```

| Returns | Type | Notes |
|---|---|---|
| `ableToRequest` | `bool` |  |

### C_GuildInfo.SetGuildRankOrder

```lua
C_GuildInfo.SetGuildRankOrder(guid, rankOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `rankOrder` | `luaIndex` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.SetInfoText

```lua
C_GuildInfo.SetInfoText(infoText)
```

| Argument | Type | Notes |
|---|---|---|
| `infoText` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.SetLeader

```lua
C_GuildInfo.SetLeader(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.SetMOTD

```lua
C_GuildInfo.SetMOTD(motd)
```

| Argument | Type | Notes |
|---|---|---|
| `motd` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.SetNote

```lua
C_GuildInfo.SetNote(guid, note, isPublic)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `note` | `cstring` |  |
| `isPublic` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.SetPreferredPlaySettings

```lua
startedSuccessfully = C_GuildInfo.SetPreferredPlaySettings(preferredLocaleID, preferredDatacenterLocalityID)
```

| Argument | Type | Notes |
|---|---|---|
| `preferredLocaleID` | `number` | default `0` |
| `preferredDatacenterLocalityID` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `startedSuccessfully` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GuildInfo.Uninvite

```lua
C_GuildInfo.Uninvite(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### GuildNewsInfo

Structure · from [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isSticky` | `bool` |  |
| `isHeader` | `bool` |  |
| `newsType` | `number` |  |
| `whoText` | `string` | nilable |
| `whatText` | `string` | nilable |
| `newsDataID` | `number` |  |
| `data` | `table`&lt;`number`&gt; |  |
| `weekday` | `number` |  |
| `day` | `number` |  |
| `month` | `number` |  |
| `year` | `number` |  |
| `guildMembersPresent` | `number` |  |

### GuildRenameStatus

Structure · from [GuildInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GuildInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isNameChangeEnabled` | `bool` |  |
| `isPlayerGuildMaster` | `bool` |  |
| `refundEligibleEndTime` | `time_t` |  |
| `nextRenameTime` | `time_t` |  |
| `renamePrice` | `WOWMONEY` |  |
| `refundAmount` | `WOWMONEY` |  |
| `currentGuildMoney` | `WOWMONEY` |  |
| `result` | [`GuildErrorType`](types.md#enumguilderrortype) |  |
| `oldGuildName` | `cstring` |  |
| `reservedName` | `cstring` |  |
| `reservedNameExpirationTime` | `time_t` |  |
