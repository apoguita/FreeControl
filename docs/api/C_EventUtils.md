# C_EventUtils

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [EventUtils](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EventUtilsDocumentation.lua)

**Functions:** [`IsCallbackEvent`](#c_eventutilsiscallbackevent) · [`IsEventValid`](#c_eventutilsiseventvalid)

## Functions

### C_EventUtils.IsCallbackEvent

```lua
isCallbackEvent = C_EventUtils.IsCallbackEvent(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCallbackEvent` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EventUtils.IsEventValid

```lua
valid = C_EventUtils.IsEventValid(eventName)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
