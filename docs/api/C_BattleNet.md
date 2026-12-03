# C_BattleNet

[API index](README.md)

Namespace · 36 functions on WoW Forever, 35 documented by Blizzard

Blizzard system [BattleNet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattleNetDocumentation.lua)

**Functions:** [`AreFriendTagsEnabled`](#c_battlenetarefriendtagsenabled) · [`AreHighResTexturesInstalled`](#c_battlenetarehighrestexturesinstalled) · [`AreRealIDFriendsEnabled`](#c_battlenetarerealidfriendsenabled) · [`AreTitleFriendCustomNamesEnabled`](#c_battlenetaretitlefriendcustomnamesenabled) · [`AreTitleFriendsEnabled`](#c_battlenetaretitlefriendsenabled) · [`BNCheckBattleTagInviteToRecentAlly`](#c_battlenetbncheckbattletaginvitetorecentally) · [`BNCheckTitleFriendInviteToUnit`](#c_battlenetbnchecktitlefriendinvitetounit) · [`CanToggleHighResTexturesWithoutClientReload`](#c_battlenetcantogglehighrestextureswithoutclientreload) · [`GetAccountInfoByGUID`](#c_battlenetgetaccountinfobyguid) · [`GetAccountInfoByID`](#c_battlenetgetaccountinfobyid) · [`GetCustomTitleFriendName`](#c_battlenetgetcustomtitlefriendname) · [`GetDefaultTitleWhisperTarget`](#c_battlenetgetdefaulttitlewhispertarget) · [`GetFriendAccountInfo`](#c_battlenetgetfriendaccountinfo) · [`GetFriendGameAccountInfo`](#c_battlenetgetfriendgameaccountinfo) · [`GetFriendInviteInfo`](#c_battlenetgetfriendinviteinfo) · [`GetFriendLevelFromInviteText`](#c_battlenetgetfriendlevelfrominvitetext) · [`GetFriendNumGameAccounts`](#c_battlenetgetfriendnumgameaccounts) · [`GetGameAccountInfoByGUID`](#c_battlenetgetgameaccountinfobyguid) · [`GetGameAccountInfoByID`](#c_battlenetgetgameaccountinfobyid) · [`InstallHighResTextures`](#c_battlenetinstallhighrestextures) · [`InviteFriend`](#c_battlenetinvitefriend) · [`IsBattleNetFriendsListEnabled`](#c_battlenetisbattlenetfriendslistenabled) · [`IsBattleNetFriendsListSupported`](#c_battlenetisbattlenetfriendslistsupported) · [`IsFriendTagSupportedForCurrentGameType`](#c_battlenetisfriendtagsupportedforcurrentgametype) · [`SearchFriends`](#c_battlenetsearchfriends) · [`SendGameData`](#c_battlenetsendgamedata) · [`SendTitleFriendInviteByName`](#c_battlenetsendtitlefriendinvitebyname) · [`SendVerifiedBattleNetFriendInvite`](#c_battlenetsendverifiedbattlenetfriendinvite) · [`SendWhisper`](#c_battlenetsendwhisper) · [`SetAFK`](#c_battlenetsetafk) · [`SetAppearOffline`](#c_battlenetsetappearoffline) · [`SetBlocked`](#c_battlenetsetblocked) · [`SetCustomMessage`](#c_battlenetsetcustommessage) · [`SetCustomTitleFriendName`](#c_battlenetsetcustomtitlefriendname) · [`SetDND`](#c_battlenetsetdnd) · [`SetFriendTags`](#c_battlenetsetfriendtags)

**Types:** [`AuroraFriendsSearchInfo`](#aurorafriendssearchinfo) · [`BNetAccountInfo`](#bnetaccountinfo) · [`BNetFriendInviteInfo`](#bnetfriendinviteinfo) · [`BNetGameAccountInfo`](#bnetgameaccountinfo)

## Functions

### C_BattleNet.AreFriendTagsEnabled

```lua
areFriendTagsEnabled = C_BattleNet.AreFriendTagsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `areFriendTagsEnabled` | `bool` |  |

### C_BattleNet.AreHighResTexturesInstalled

```lua
installed = C_BattleNet.AreHighResTexturesInstalled()
```

| Returns | Type | Notes |
|---|---|---|
| `installed` | `bool` |  |

### C_BattleNet.AreRealIDFriendsEnabled

```lua
areRealIDFriendsEnabled = C_BattleNet.AreRealIDFriendsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `areRealIDFriendsEnabled` | `bool` |  |

### C_BattleNet.AreTitleFriendCustomNamesEnabled

```lua
areTitleFriendCustomNamesEnabled = C_BattleNet.AreTitleFriendCustomNamesEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `areTitleFriendCustomNamesEnabled` | `bool` |  |

### C_BattleNet.AreTitleFriendsEnabled

```lua
areTitleFriendsEnabled = C_BattleNet.AreTitleFriendsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `areTitleFriendsEnabled` | `bool` |  |

### C_BattleNet.BNCheckBattleTagInviteToRecentAlly

```lua
C_BattleNet.BNCheckBattleTagInviteToRecentAlly(recentAllyGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `recentAllyGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.BNCheckTitleFriendInviteToUnit

```lua
C_BattleNet.BNCheckTitleFriendInviteToUnit(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.CanToggleHighResTexturesWithoutClientReload

```lua
canToggle = C_BattleNet.CanToggleHighResTexturesWithoutClientReload()
```

| Returns | Type | Notes |
|---|---|---|
| `canToggle` | `bool` |  |

### C_BattleNet.GetAccountInfoByGUID

```lua
accountInfo? = C_BattleNet.GetAccountInfoByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `accountInfo` | [`BNetAccountInfo`](#bnetaccountinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetAccountInfoByID

```lua
accountInfo? = C_BattleNet.GetAccountInfoByID(id, wowAccountGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `wowAccountGUID` | `WOWGUID` | optional |

| Returns | Type | Notes |
|---|---|---|
| `accountInfo` | [`BNetAccountInfo`](#bnetaccountinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetCustomTitleFriendName

```lua
customName = C_BattleNet.GetCustomTitleFriendName(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `customName` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetDefaultTitleWhisperTarget

```lua
whisperTarget = C_BattleNet.GetDefaultTitleWhisperTarget(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `whisperTarget` | `string` |  |

**Not in Blizzard's docs** · Forever (wowless): `mayreturnnothing`

### C_BattleNet.GetFriendAccountInfo

```lua
accountInfo? = C_BattleNet.GetFriendAccountInfo(friendIndex, wowAccountGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `friendIndex` | `luaIndex` |  |
| `wowAccountGUID` | `WOWGUID` | optional |

| Returns | Type | Notes |
|---|---|---|
| `accountInfo` | [`BNetAccountInfo`](#bnetaccountinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendGameAccountInfo

```lua
gameAccountInfo? = C_BattleNet.GetFriendGameAccountInfo(friendIndex, accountIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `friendIndex` | `luaIndex` |  |
| `accountIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `gameAccountInfo` | [`BNetGameAccountInfo`](#bnetgameaccountinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendInviteInfo

```lua
inviteInfo? = C_BattleNet.GetFriendInviteInfo(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `inviteInfo` | [`BNetFriendInviteInfo`](#bnetfriendinviteinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendLevelFromInviteText

```lua
friendLevel = C_BattleNet.GetFriendLevelFromInviteText(inviteText)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteText` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `friendLevel` | [`BattleNetFriendLevel`](types.md#enumbattlenetfriendlevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetFriendNumGameAccounts

```lua
numGameAccounts = C_BattleNet.GetFriendNumGameAccounts(friendIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `friendIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `numGameAccounts` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetGameAccountInfoByGUID

```lua
gameAccountInfo? = C_BattleNet.GetGameAccountInfoByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `gameAccountInfo` | [`BNetGameAccountInfo`](#bnetgameaccountinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.GetGameAccountInfoByID

```lua
gameAccountInfo? = C_BattleNet.GetGameAccountInfoByID(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `gameAccountInfo` | [`BNetGameAccountInfo`](#bnetgameaccountinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.InstallHighResTextures

```lua
C_BattleNet.InstallHighResTextures()
```

Flags: `HasRestrictions`

### C_BattleNet.InviteFriend

```lua
C_BattleNet.InviteFriend(gameAccountID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.IsBattleNetFriendsListEnabled

```lua
isBattleNetFriendsListEnabled = C_BattleNet.IsBattleNetFriendsListEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isBattleNetFriendsListEnabled` | `bool` |  |

### C_BattleNet.IsBattleNetFriendsListSupported

```lua
isBattleNetFriendsListSupported = C_BattleNet.IsBattleNetFriendsListSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isBattleNetFriendsListSupported` | `bool` |  |

### C_BattleNet.IsFriendTagSupportedForCurrentGameType

```lua
isFriendTagSupportedForCurrentGameType = C_BattleNet.IsFriendTagSupportedForCurrentGameType(friendTag)
```

| Argument | Type | Notes |
|---|---|---|
| `friendTag` | [`BattleNetFriendTag`](types.md#enumbattlenetfriendtag) |  |

| Returns | Type | Notes |
|---|---|---|
| `isFriendTagSupportedForCurrentGameType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SearchFriends

```lua
friendsData = C_BattleNet.SearchFriends(searchInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `searchInfo` | [`AuroraFriendsSearchInfo`](#aurorafriendssearchinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `friendsData` | `table`&lt;`luaIndex`&gt; |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SendGameData

```lua
result = C_BattleNet.SendGameData(gameAccountID, prefix, data)
```

| Argument | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |
| `prefix` | `stringView` |  |
| `data` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendAddonMessageResult`](types-2.md#enumsendaddonmessageresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SendTitleFriendInviteByName

```lua
C_BattleNet.SendTitleFriendInviteByName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SendVerifiedBattleNetFriendInvite

```lua
C_BattleNet.SendVerifiedBattleNetFriendInvite()
```

### C_BattleNet.SendWhisper

```lua
success = C_BattleNet.SendWhisper(bnetAccountID, text)
```

| Argument | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `text` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `RestrictedForMacroChatMessages` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetAFK

```lua
C_BattleNet.SetAFK(isAFK)
```

| Argument | Type | Notes |
|---|---|---|
| `isAFK` | `bool` | default `true` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetAppearOffline

```lua
C_BattleNet.SetAppearOffline(isAppearOffline)
```

| Argument | Type | Notes |
|---|---|---|
| `isAppearOffline` | `bool` | default `true` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetBlocked

```lua
C_BattleNet.SetBlocked(bnetAccountID, block)
```

| Argument | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `block` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetCustomMessage

```lua
success = C_BattleNet.SetCustomMessage(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetCustomTitleFriendName

```lua
C_BattleNet.SetCustomTitleFriendName(id, customName)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `customName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetDND

```lua
C_BattleNet.SetDND(isDND)
```

| Argument | Type | Notes |
|---|---|---|
| `isDND` | `bool` | default `true` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_BattleNet.SetFriendTags

```lua
C_BattleNet.SetFriendTags(id, friendTags)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `friendTags` | `table`&lt;[`BattleNetFriendTag`](types.md#enumbattlenetfriendtag)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AuroraFriendsSearchInfo

Structure · from [BattleNet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattleNetDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `searchText` | `string` |  |
| `isOnline` | `bool` |  |
| `isOffline` | `bool` |  |
| `isDND` | `bool` |  |
| `isAFK` | `bool` |  |
| `isInQueue` | `bool` |  |
| `isAvailableForQueue` | `bool` |  |
| `tags` | `table`&lt;[`BattleNetFriendTag`](types.md#enumbattlenetfriendtag)&gt; |  |

### BNetAccountInfo

Structure · from [BattleNet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattleNetDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `accountName` | `string` |  |
| `battleTag` | `string` |  |
| `isFriend` | `bool` |  |
| `isBattleTagFriend` | `bool` |  |
| `friendLevel` | [`BattleNetFriendLevel`](types.md#enumbattlenetfriendlevel) | nilable |
| `lastOnlineTime` | `number` |  |
| `isAFK` | `bool` |  |
| `isDND` | `bool` |  |
| `isFavorite` | `bool` |  |
| `friendTags` | `table`&lt;[`BattleNetFriendTag`](types.md#enumbattlenetfriendtag)&gt; |  |
| `appearOffline` | `bool` |  |
| `customMessage` | `string` |  |
| `customMessageTime` | `number` |  |
| `note` | `string` |  |
| `rafLinkType` | [`RafLinkType`](types.md#enumraflinktype) |  |
| `gameAccountInfo` | [`BNetGameAccountInfo`](#bnetgameaccountinfo) |  |

### BNetFriendInviteInfo

Structure · from [BattleNet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattleNetDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `inviteID` | `number` |  |
| `accountName` | `kstringAuroraName` |  |
| `creationTimestamp` | `number` |  |
| `friendLevel` | [`BattleNetFriendLevel`](types.md#enumbattlenetfriendlevel) | nilable |

### BNetGameAccountInfo

Structure · from [BattleNet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BattleNetDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `gameAccountID` | `number` |  |
| `clientProgram` | `string` |  |
| `isOnline` | `bool` |  |
| `isGameBusy` | `bool` |  |
| `isGameAFK` | `bool` |  |
| `isAppearOffline` | `bool` |  |
| `wowProjectID` | `number` | nilable |
| `characterName` | `string` | nilable |
| `realmName` | `string` | nilable |
| `realmDisplayName` | `string` | nilable |
| `realmID` | `number` | nilable |
| `factionName` | `string` | nilable |
| `raceName` | `string` | nilable |
| `classID` | `number` | nilable |
| `className` | `string` | nilable |
| `classFilename` | `cstring` | nilable |
| `areaName` | `string` | nilable |
| `characterLevel` | `number` | nilable |
| `richPresence` | `string` | nilable |
| `playerGuid` | `WOWGUID` | nilable |
| `canSummon` | `bool` |  |
| `hasFocus` | `bool` |  |
| `regionID` | `number` |  |
| `isInCurrentRegion` | `bool` |  |
| `timerunningSeasonID` | `number` | nilable |
