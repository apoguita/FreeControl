# C_QuestSession

[API index](README.md)

Namespace · 14 functions on WoW Forever, 14 documented by Blizzard

Blizzard system [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua)

**Functions:** [`CanStart`](#c_questsessioncanstart) · [`CanStop`](#c_questsessioncanstop) · [`Exists`](#c_questsessionexists) · [`GetAvailableSessionCommand`](#c_questsessiongetavailablesessioncommand) · [`GetPendingCommand`](#c_questsessiongetpendingcommand) · [`GetProposedMaxLevelForSession`](#c_questsessiongetproposedmaxlevelforsession) · [`GetSessionBeginDetails`](#c_questsessiongetsessionbegindetails) · [`GetSuperTrackedQuest`](#c_questsessiongetsupertrackedquest) · [`HasJoined`](#c_questsessionhasjoined) · [`HasPendingCommand`](#c_questsessionhaspendingcommand) · [`RequestSessionStart`](#c_questsessionrequestsessionstart) · [`RequestSessionStop`](#c_questsessionrequestsessionstop) · [`SendSessionBeginResponse`](#c_questsessionsendsessionbeginresponse) · [`SetQuestIsSuperTracked`](#c_questsessionsetquestissupertracked)

**Events:** [`QUEST_SESSION_CREATED`](events-2.md#quest_session_created) · [`QUEST_SESSION_DESTROYED`](events-2.md#quest_session_destroyed) · [`QUEST_SESSION_ENABLED_STATE_CHANGED`](events-2.md#quest_session_enabled_state_changed) · [`QUEST_SESSION_JOINED`](events-2.md#quest_session_joined) · [`QUEST_SESSION_LEFT`](events-2.md#quest_session_left) · [`QUEST_SESSION_MEMBER_CONFIRM`](events-2.md#quest_session_member_confirm) · [`QUEST_SESSION_MEMBER_START_RESPONSE`](events-2.md#quest_session_member_start_response) · [`QUEST_SESSION_NOTIFICATION`](events-2.md#quest_session_notification)

**Types:** [`QuestSessionPlayerDetails`](#questsessionplayerdetails)

## Functions

### C_QuestSession.CanStart

```lua
allowed = C_QuestSession.CanStart()
```

| Returns | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

### C_QuestSession.CanStop

```lua
allowed = C_QuestSession.CanStop()
```

| Returns | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

### C_QuestSession.Exists

```lua
exists = C_QuestSession.Exists()
```

| Returns | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

### C_QuestSession.GetAvailableSessionCommand

```lua
command = C_QuestSession.GetAvailableSessionCommand()
```

| Returns | Type | Notes |
|---|---|---|
| `command` | [`QuestSessionCommand`](types.md#enumquestsessioncommand) |  |

### C_QuestSession.GetPendingCommand

```lua
command = C_QuestSession.GetPendingCommand()
```

| Returns | Type | Notes |
|---|---|---|
| `command` | [`QuestSessionCommand`](types.md#enumquestsessioncommand) |  |

### C_QuestSession.GetProposedMaxLevelForSession

```lua
proposedMaxLevel = C_QuestSession.GetProposedMaxLevelForSession()
```

| Returns | Type | Notes |
|---|---|---|
| `proposedMaxLevel` | `number` |  |

### C_QuestSession.GetSessionBeginDetails

```lua
details? = C_QuestSession.GetSessionBeginDetails()
```

| Returns | Type | Notes |
|---|---|---|
| `details` | [`QuestSessionPlayerDetails`](#questsessionplayerdetails) | nilable |

### C_QuestSession.GetSuperTrackedQuest

```lua
questID? = C_QuestSession.GetSuperTrackedQuest()
```

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |

### C_QuestSession.HasJoined

```lua
hasJoined = C_QuestSession.HasJoined()
```

| Returns | Type | Notes |
|---|---|---|
| `hasJoined` | `bool` |  |

### C_QuestSession.HasPendingCommand

```lua
hasPendingCommand = C_QuestSession.HasPendingCommand()
```

| Returns | Type | Notes |
|---|---|---|
| `hasPendingCommand` | `bool` |  |

### C_QuestSession.RequestSessionStart

```lua
C_QuestSession.RequestSessionStart()
```

### C_QuestSession.RequestSessionStop

```lua
C_QuestSession.RequestSessionStop()
```

### C_QuestSession.SendSessionBeginResponse

```lua
C_QuestSession.SendSessionBeginResponse(beginSession)
```

| Argument | Type | Notes |
|---|---|---|
| `beginSession` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestSession.SetQuestIsSuperTracked

```lua
C_QuestSession.SetQuestIsSuperTracked(questID, superTrack)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `superTrack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### QuestSessionPlayerDetails

Structure · from [QuestSession](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestSessionDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `guid` | `WOWGUID` |  |
