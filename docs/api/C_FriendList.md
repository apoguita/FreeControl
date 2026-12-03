# C_FriendList

[API index](README.md)

Namespace · 32 functions on WoW Forever, 32 documented by Blizzard

Blizzard system [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua)

**Functions:** [`AddFriend`](#c_friendlistaddfriend) · [`AddIgnore`](#c_friendlistaddignore) · [`AddOrDelIgnore`](#c_friendlistaddordelignore) · [`AddOrRemoveFriend`](#c_friendlistaddorremovefriend) · [`DelIgnore`](#c_friendlistdelignore) · [`DelIgnoreByIndex`](#c_friendlistdelignorebyindex) · [`GetFriendInfo`](#c_friendlistgetfriendinfo) · [`GetFriendInfoByIndex`](#c_friendlistgetfriendinfobyindex) · [`GetIgnoreName`](#c_friendlistgetignorename) · [`GetNumFriends`](#c_friendlistgetnumfriends) · [`GetNumIgnores`](#c_friendlistgetnumignores) · [`GetNumOnlineFriends`](#c_friendlistgetnumonlinefriends) · [`GetNumWhoResults`](#c_friendlistgetnumwhoresults) · [`GetSelectedFriend`](#c_friendlistgetselectedfriend) · [`GetSelectedIgnore`](#c_friendlistgetselectedignore) · [`GetWhoInfo`](#c_friendlistgetwhoinfo) · [`GetWhoRaceFilters`](#c_friendlistgetwhoracefilters) · [`IsFriend`](#c_friendlistisfriend) · [`IsIgnored`](#c_friendlistisignored) · [`IsIgnoredByGuid`](#c_friendlistisignoredbyguid) · [`IsLegacyFriendSystemEnabled`](#c_friendlistislegacyfriendsystemenabled) · [`IsOnIgnoredList`](#c_friendlistisonignoredlist) · [`RemoveFriend`](#c_friendlistremovefriend) · [`RemoveFriendByIndex`](#c_friendlistremovefriendbyindex) · [`SendWho`](#c_friendlistsendwho) · [`SetFriendNotes`](#c_friendlistsetfriendnotes) · [`SetFriendNotesByIndex`](#c_friendlistsetfriendnotesbyindex) · [`SetSelectedFriend`](#c_friendlistsetselectedfriend) · [`SetSelectedIgnore`](#c_friendlistsetselectedignore) · [`SetWhoToUi`](#c_friendlistsetwhotoui) · [`ShowFriends`](#c_friendlistshowfriends) · [`SortWho`](#c_friendlistsortwho)

**Events:** [`BATTLE_NET_FRIEND_TAG_ENABLED_STATUS_UPDATED`](events-1.md#battle_net_friend_tag_enabled_status_updated) · [`BATTLE_NET_TITLE_FRIEND_CUSTOM_NAME_ENABLED_STATUS_UPDATED`](events-1.md#battle_net_title_friend_custom_name_enabled_status_updated) · [`BN_BLOCK_FAILED_TOO_MANY`](events-1.md#bn_block_failed_too_many) · [`BN_BLOCK_LIST_UPDATED`](events-1.md#bn_block_list_updated) · [`BN_CHAT_WHISPER_UNDELIVERABLE`](events-1.md#bn_chat_whisper_undeliverable) · [`BN_CONNECTED`](events-1.md#bn_connected) · [`BN_CUSTOM_MESSAGE_CHANGED`](events-1.md#bn_custom_message_changed) · [`BN_CUSTOM_MESSAGE_LOADED`](events-1.md#bn_custom_message_loaded) · [`BN_DISCONNECTED`](events-1.md#bn_disconnected) · [`BN_FRIEND_ACCOUNT_OFFLINE`](events-1.md#bn_friend_account_offline) · [`BN_FRIEND_ACCOUNT_ONLINE`](events-1.md#bn_friend_account_online) · [`BN_FRIEND_INFO_CHANGED`](events-1.md#bn_friend_info_changed) · [`BN_FRIEND_INVITE_ADDED`](events-1.md#bn_friend_invite_added) · [`BN_FRIEND_INVITE_LIST_INITIALIZED`](events-1.md#bn_friend_invite_list_initialized) · [`BN_FRIEND_INVITE_REMOVED`](events-1.md#bn_friend_invite_removed) · [`BN_FRIEND_LIST_SIZE_CHANGED`](events-1.md#bn_friend_list_size_changed) · [`BN_INFO_CHANGED`](events-1.md#bn_info_changed) · [`BN_REQUEST_FOF_SUCCEEDED`](events-1.md#bn_request_fof_succeeded) · [`CONFIRM_BATTLE_NET_FRIEND_INVITE_SHOW`](events-1.md#confirm_battle_net_friend_invite_show) · [`FRIENDLIST_UPDATE`](events-1.md#friendlist_update) · [`IGNORELIST_UPDATE`](events-2.md#ignorelist_update) · [`LEGACY_FRIEND_SYSTEM_STATUS_UPDATED`](events-2.md#legacy_friend_system_status_updated) · [`MUTELIST_UPDATE`](events-2.md#mutelist_update) · [`NEW_MATCHMAKING_PARTY_INVITE`](events-2.md#new_matchmaking_party_invite) · [`REJECTED_MATCHMAKING_PARTY_INVITE`](events-2.md#rejected_matchmaking_party_invite) · [`SOCIAL_UI_FRIENDS_LIST_SYSTEM_STATUS_UPDATED`](events-2.md#social_ui_friends_list_system_status_updated) · [`WHO_LIST_UPDATE`](events-2.md#who_list_update)

**Types:** [`FriendInfo`](#friendinfo) · [`SendWhoFilters`](#sendwhofilters) · [`WhoFilter`](#whofilter) · [`WhoInfo`](#whoinfo)

## Functions

### C_FriendList.AddFriend

```lua
C_FriendList.AddFriend(name, notes?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `notes` | `cstring` | optional |

Flags: `HasRestrictions` `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.AddIgnore

```lua
added = C_FriendList.AddIgnore(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `added` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.AddOrDelIgnore

```lua
C_FriendList.AddOrDelIgnore(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.AddOrRemoveFriend

```lua
C_FriendList.AddOrRemoveFriend(name, notes)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `notes` | `cstring` |  |

Flags: `HasRestrictions` `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.DelIgnore

```lua
removed = C_FriendList.DelIgnore(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `removed` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.DelIgnoreByIndex

```lua
C_FriendList.DelIgnoreByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetFriendInfo

```lua
info = C_FriendList.GetFriendInfo(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`FriendInfo`](#friendinfo) |  |

Flags: `MayReturnNothing` `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetFriendInfoByIndex

```lua
info = C_FriendList.GetFriendInfoByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`FriendInfo`](#friendinfo) |  |

Flags: `MayReturnNothing` `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetIgnoreName

```lua
name? = C_FriendList.GetIgnoreName(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetNumFriends

```lua
numFriends = C_FriendList.GetNumFriends()
```

| Returns | Type | Notes |
|---|---|---|
| `numFriends` | `number` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetNumIgnores

```lua
numIgnores = C_FriendList.GetNumIgnores()
```

| Returns | Type | Notes |
|---|---|---|
| `numIgnores` | `number` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetNumOnlineFriends

```lua
numOnline = C_FriendList.GetNumOnlineFriends()
```

| Returns | Type | Notes |
|---|---|---|
| `numOnline` | `number` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetNumWhoResults

```lua
numWhos, totalNumWhos = C_FriendList.GetNumWhoResults()
```

| Returns | Type | Notes |
|---|---|---|
| `numWhos` | `number` |  |
| `totalNumWhos` | `number` |  |

Flags: `RequiresFriendList`

### C_FriendList.GetSelectedFriend

```lua
index? = C_FriendList.GetSelectedFriend()
```

| Returns | Type | Notes |
|---|---|---|
| `index` | `luaIndex` | nilable |

Flags: `RequiresFriendList`

### C_FriendList.GetSelectedIgnore

```lua
index? = C_FriendList.GetSelectedIgnore()
```

| Returns | Type | Notes |
|---|---|---|
| `index` | `luaIndex` | nilable |

Flags: `RequiresFriendList`

### C_FriendList.GetWhoInfo

```lua
info = C_FriendList.GetWhoInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`WhoInfo`](#whoinfo) |  |

Flags: `MayReturnNothing` `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.GetWhoRaceFilters

```lua
filters = C_FriendList.GetWhoRaceFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `filters` | `table`&lt;[`WhoFilter`](#whofilter)&gt; |  |

Flags: `RequiresFriendList`

### C_FriendList.IsFriend

```lua
isFriend = C_FriendList.IsFriend(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFriend` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.IsIgnored

```lua
isIgnored = C_FriendList.IsIgnored(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isIgnored` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.IsIgnoredByGuid

```lua
isIgnored = C_FriendList.IsIgnoredByGuid(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isIgnored` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.IsLegacyFriendSystemEnabled

```lua
isLegacyFriendSystemEnabled = C_FriendList.IsLegacyFriendSystemEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isLegacyFriendSystemEnabled` | `bool` |  |

Flags: `RequiresFriendList`

### C_FriendList.IsOnIgnoredList

```lua
isIgnored = C_FriendList.IsOnIgnoredList(token)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isIgnored` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.RemoveFriend

```lua
removed = C_FriendList.RemoveFriend(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `removed` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.RemoveFriendByIndex

```lua
C_FriendList.RemoveFriendByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SendWho

```lua
C_FriendList.SendWho(filter, origin?, filters?)
```

| Argument | Type | Notes |
|---|---|---|
| `filter` | `cstring` |  |
| `origin` | `number` | optional |
| `filters` | [`SendWhoFilters`](#sendwhofilters) | optional |

Flags: `HasRestrictions` `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetFriendNotes

```lua
found = C_FriendList.SetFriendNotes(name, notes)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `notes` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `found` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetFriendNotesByIndex

```lua
C_FriendList.SetFriendNotesByIndex(index, notes)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `notes` | `cstring` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetSelectedFriend

```lua
C_FriendList.SetSelectedFriend(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetSelectedIgnore

```lua
C_FriendList.SetSelectedIgnore(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.SetWhoToUi

```lua
C_FriendList.SetWhoToUi(whoToUi)
```

| Argument | Type | Notes |
|---|---|---|
| `whoToUi` | `bool` |  |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

### C_FriendList.ShowFriends

```lua
C_FriendList.ShowFriends()
```

Flags: `RequiresFriendList`

### C_FriendList.SortWho

```lua
C_FriendList.SortWho(sorting, ascending?)
```

| Argument | Type | Notes |
|---|---|---|
| `sorting` | `cstring` |  |
| `ascending` | `bool` | optional |

Flags: `RequiresFriendList` `SecretArguments=AllowedWhenUntainted`

## Types

### FriendInfo

Structure · from [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `connected` | `bool` |  |
| `name` | `string` |  |
| `className` | `string` | nilable |
| `area` | `string` | nilable |
| `notes` | `string` | nilable |
| `guid` | `WOWGUID` |  |
| `level` | `number` |  |
| `dnd` | `bool` |  |
| `afk` | `bool` |  |
| `rafLinkType` | [`RafLinkType`](types.md#enumraflinktype) |  |

### SendWhoFilters

Structure · from [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `classIDs` | `table`&lt;`number`&gt; |  |
| `raceIDs` | `table`&lt;`number`&gt; |  |
| `uiMapIDs` | `table`&lt;`number`&gt; |  |

### WhoFilter

Structure · from [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `ID` | `number` |  |

### WhoInfo

Structure · from [FriendList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FriendListDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `fullName` | `string` |  |
| `fullGuildName` | `string` |  |
| `level` | `number` |  |
| `raceStr` | `string` |  |
| `classStr` | `string` |  |
| `area` | `string` |  |
| `filename` | `string` | nilable |
| `gender` | `number` |  |
| `timerunningSeasonID` | `number` | nilable |
