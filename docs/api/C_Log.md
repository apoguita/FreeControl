# C_Log

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [Log](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LogDocumentation.lua)

**Functions:** [`LogErrorMessage`](#c_loglogerrormessage) · [`LogMessage`](#c_loglogmessage) · [`LogMessageWithPriority`](#c_loglogmessagewithpriority) · [`LogWarningMessage`](#c_loglogwarningmessage)

## Functions

### C_Log.LogErrorMessage

```lua
C_Log.LogErrorMessage(message)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Log.LogMessage

```lua
C_Log.LogMessage(message)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Log.LogMessageWithPriority

```lua
C_Log.LogMessageWithPriority(priority, message)
```

| Argument | Type | Notes |
|---|---|---|
| `priority` | [`LogPriority`](types.md#enumlogpriority) |  |
| `message` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Log.LogWarningMessage

```lua
C_Log.LogWarningMessage(message)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
