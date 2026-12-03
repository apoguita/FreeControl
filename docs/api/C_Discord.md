# C_Discord

[API index](README.md)

Namespace · 21 functions on WoW Forever, 21 documented by Blizzard

Blizzard system [Discord](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DiscordDocumentation.lua)

**Functions:** [`Authorize`](#c_discordauthorize) · [`GetDiscordChannelName`](#c_discordgetdiscordchannelname) · [`GetDiscordUserID`](#c_discordgetdiscorduserid) · [`GetDiscordUserName`](#c_discordgetdiscordusername) · [`GetDisplayNameType`](#c_discordgetdisplaynametype) · [`GetGuildLinkStatus`](#c_discordgetguildlinkstatus) · [`GetNumDiscordChannels`](#c_discordgetnumdiscordchannels) · [`GetNumDiscordServers`](#c_discordgetnumdiscordservers) · [`GetServerLinkableChannels`](#c_discordgetserverlinkablechannels) · [`GetServerName`](#c_discordgetservername) · [`GuildLink`](#c_discordguildlink) · [`GuildUnlink`](#c_discordguildunlink) · [`IsEnabled`](#c_discordisenabled) · [`IsGuildChannelLinked`](#c_discordisguildchannellinked) · [`IsGuildSettingSet`](#c_discordisguildsettingset) · [`IsUserOAuthed`](#c_discordisuseroauthed) · [`IsVoiceEnabled`](#c_discordisvoiceenabled) · [`RefreshAuth`](#c_discordrefreshauth) · [`SetGuildSetting`](#c_discordsetguildsetting) · [`UpdateDiscordServers`](#c_discordupdatediscordservers) · [`UpdateGuildLobby`](#c_discordupdateguildlobby)

**Events:** [`DISCORD_GUILD_ACHIEVEMENT`](events-1.md#discord_guild_achievement) · [`DISCORD_GUILD_LOBBY_UPDATE`](events-1.md#discord_guild_lobby_update) · [`DISCORD_GUILD_SETTINGS_UPDATE`](events-1.md#discord_guild_settings_update) · [`DISCORD_LINK_UPDATE`](events-1.md#discord_link_update) · [`DISCORD_SERVER_LIST_UPDATE`](events-1.md#discord_server_list_update) · [`DISCORD_STATUS_UPDATE`](events-1.md#discord_status_update)

## Functions

### C_Discord.Authorize

```lua
C_Discord.Authorize()
```

Flags: `HasRestrictions`

### C_Discord.GetDiscordChannelName

```lua
name = C_Discord.GetDiscordChannelName(serverIndex, channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `serverIndex` | `luaIndex` |  |
| `channelIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Discord.GetDiscordUserID

```lua
userID = C_Discord.GetDiscordUserID()
```

| Returns | Type | Notes |
|---|---|---|
| `userID` | `DiscordMemberOpaqueID` |  |

Flags: `HasRestrictions`

### C_Discord.GetDiscordUserName

```lua
userName = C_Discord.GetDiscordUserName(userID)
```

| Argument | Type | Notes |
|---|---|---|
| `userID` | `DiscordMemberOpaqueID` |  |

| Returns | Type | Notes |
|---|---|---|
| `userName` | `KStringDiscordUserName` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Discord.GetDisplayNameType

```lua
type = C_Discord.GetDisplayNameType()
```

| Returns | Type | Notes |
|---|---|---|
| `type` | [`DiscordDisplayNameType`](types.md#enumdiscorddisplaynametype) |  |

Flags: `HasRestrictions`

### C_Discord.GetGuildLinkStatus

```lua
isFullyLinked, linkedChannelName, linkedServerName = C_Discord.GetGuildLinkStatus()
```

| Returns | Type | Notes |
|---|---|---|
| `isFullyLinked` | `bool` |  |
| `linkedChannelName` | `string` |  |
| `linkedServerName` | `string` |  |

Flags: `HasRestrictions`

### C_Discord.GetNumDiscordChannels

```lua
count, valid = C_Discord.GetNumDiscordChannels(serverIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `serverIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |
| `valid` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Discord.GetNumDiscordServers

```lua
count = C_Discord.GetNumDiscordServers()
```

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `HasRestrictions`

### C_Discord.GetServerLinkableChannels

```lua
C_Discord.GetServerLinkableChannels(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Discord.GetServerName

```lua
name = C_Discord.GetServerName(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Discord.GuildLink

```lua
C_Discord.GuildLink(serverIndex, channelIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `serverIndex` | `luaIndex` |  |
| `channelIndex` | `luaIndex` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Discord.GuildUnlink

```lua
C_Discord.GuildUnlink()
```

Flags: `HasRestrictions`

### C_Discord.IsEnabled

```lua
enabled = C_Discord.IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_Discord.IsGuildChannelLinked

```lua
isLinked = C_Discord.IsGuildChannelLinked()
```

| Returns | Type | Notes |
|---|---|---|
| `isLinked` | `bool` |  |

Flags: `HasRestrictions`

### C_Discord.IsGuildSettingSet

```lua
isSet = C_Discord.IsGuildSettingSet(setting)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`DiscordGuildSettings`](types.md#enumdiscordguildsettings) |  |

| Returns | Type | Notes |
|---|---|---|
| `isSet` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Discord.IsUserOAuthed

```lua
hasOAuth = C_Discord.IsUserOAuthed()
```

| Returns | Type | Notes |
|---|---|---|
| `hasOAuth` | `bool` |  |

Flags: `HasRestrictions`

### C_Discord.IsVoiceEnabled

```lua
enabled = C_Discord.IsVoiceEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_Discord.RefreshAuth

```lua
C_Discord.RefreshAuth()
```

Flags: `HasRestrictions`

### C_Discord.SetGuildSetting

```lua
C_Discord.SetGuildSetting(setting, set)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`DiscordGuildSettings`](types.md#enumdiscordguildsettings) |  |
| `set` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Discord.UpdateDiscordServers

```lua
C_Discord.UpdateDiscordServers()
```

Flags: `HasRestrictions`

### C_Discord.UpdateGuildLobby

```lua
C_Discord.UpdateGuildLobby()
```

Flags: `HasRestrictions`
