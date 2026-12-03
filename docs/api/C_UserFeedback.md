# C_UserFeedback

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [UserFeedback](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UserFeedbackDocumentation.lua)

**Functions:** [`SubmitBug`](#c_userfeedbacksubmitbug) · [`SubmitSuggestion`](#c_userfeedbacksubmitsuggestion)

## Functions

### C_UserFeedback.SubmitBug

```lua
success = C_UserFeedback.SubmitBug(bugInfo, suppressNotification)
```

| Argument | Type | Notes |
|---|---|---|
| `bugInfo` | `cstring` |  |
| `suppressNotification` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UserFeedback.SubmitSuggestion

```lua
success = C_UserFeedback.SubmitSuggestion(suggestion)
```

| Argument | Type | Notes |
|---|---|---|
| `suggestion` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
