# C_LobbyMatchmakerInfo

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [LobbyMatchmakerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LobbyMatchmakerInfoDocumentation.lua)

**Functions:** [`AbandonQueue`](#c_lobbymatchmakerinfoabandonqueue) · [`EnterQueue`](#c_lobbymatchmakerinfoenterqueue) · [`GetCurrQueuePlaylistEntry`](#c_lobbymatchmakerinfogetcurrqueueplaylistentry) · [`GetCurrQueueState`](#c_lobbymatchmakerinfogetcurrqueuestate) · [`GetQueueFromMainlineEnabled`](#c_lobbymatchmakerinfogetqueuefrommainlineenabled) · [`GetQueueStartTime`](#c_lobbymatchmakerinfogetqueuestarttime) · [`IsInQueue`](#c_lobbymatchmakerinfoisinqueue) · [`RespondToQueuePop`](#c_lobbymatchmakerinforespondtoqueuepop)

**Events:** [`LOBBY_MATCHMAKER_QUEUE_ABANDONED`](events-2.md#lobby_matchmaker_queue_abandoned) · [`LOBBY_MATCHMAKER_QUEUE_ERROR`](events-2.md#lobby_matchmaker_queue_error) · [`LOBBY_MATCHMAKER_QUEUE_EXPIRED`](events-2.md#lobby_matchmaker_queue_expired) · [`LOBBY_MATCHMAKER_QUEUE_POPPED`](events-2.md#lobby_matchmaker_queue_popped) · [`LOBBY_MATCHMAKER_QUEUE_STATUS_UPDATE`](events-2.md#lobby_matchmaker_queue_status_update)

**Types:** [`Enum.PlunderstormQueueState`](#enumplunderstormqueuestate) · [`LobbyMatchmakerQueueInfo`](#lobbymatchmakerqueueinfo)

## Functions

### C_LobbyMatchmakerInfo.AbandonQueue

```lua
C_LobbyMatchmakerInfo.AbandonQueue()
```

### C_LobbyMatchmakerInfo.EnterQueue

```lua
C_LobbyMatchmakerInfo.EnterQueue(playlistEntry)
```

| Argument | Type | Notes |
|---|---|---|
| `playlistEntry` | `PartyPlaylistEntry` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LobbyMatchmakerInfo.GetCurrQueuePlaylistEntry

```lua
playlistEntry = C_LobbyMatchmakerInfo.GetCurrQueuePlaylistEntry()
```

| Returns | Type | Notes |
|---|---|---|
| `playlistEntry` | `PartyPlaylistEntry` |  |

### C_LobbyMatchmakerInfo.GetCurrQueueState

```lua
queueState = C_LobbyMatchmakerInfo.GetCurrQueueState()
```

| Returns | Type | Notes |
|---|---|---|
| `queueState` | [`PlunderstormQueueState`](#enumplunderstormqueuestate) |  |

### C_LobbyMatchmakerInfo.GetQueueFromMainlineEnabled

```lua
queueFromMainlineEnabled = C_LobbyMatchmakerInfo.GetQueueFromMainlineEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `queueFromMainlineEnabled` | `bool` |  |

### C_LobbyMatchmakerInfo.GetQueueStartTime

```lua
queueStartTime = C_LobbyMatchmakerInfo.GetQueueStartTime()
```

| Returns | Type | Notes |
|---|---|---|
| `queueStartTime` | `number` |  |

### C_LobbyMatchmakerInfo.IsInQueue

```lua
isInQueue = C_LobbyMatchmakerInfo.IsInQueue()
```

| Returns | Type | Notes |
|---|---|---|
| `isInQueue` | `bool` |  |

### C_LobbyMatchmakerInfo.RespondToQueuePop

```lua
C_LobbyMatchmakerInfo.RespondToQueuePop(acceptQueue)
```

| Argument | Type | Notes |
|---|---|---|
| `acceptQueue` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.PlunderstormQueueState

Enumeration · from [LobbyMatchmakerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LobbyMatchmakerInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Queued` | `1` |  |
| `Proposed` | `2` |  |
| `Suspended` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### LobbyMatchmakerQueueInfo

Structure · from [LobbyMatchmakerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LobbyMatchmakerInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isQueueActive` | `bool` | default `false` |
| `playlistEntryID` | `PartyPlaylistEntry` |  |
| `queueState` | [`PlunderstormQueueState`](#enumplunderstormqueuestate) |  |
| `queueStartTime` | `number` |  |
