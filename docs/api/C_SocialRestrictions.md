# C_SocialRestrictions

[API index](README.md)

Namespace · 12 functions on WoW Forever, 12 documented by Blizzard

Blizzard system [SocialRestrictions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialRestrictionsDocumentation.lua)

**Functions:** [`AcknowledgeAgeVerificationRestriction`](#c_socialrestrictionsacknowledgeageverificationrestriction) · [`AcknowledgeRegionalChatDisabled`](#c_socialrestrictionsacknowledgeregionalchatdisabled) · [`CanReceiveChat`](#c_socialrestrictionscanreceivechat) · [`CanSendChat`](#c_socialrestrictionscansendchat) · [`IsAgeVerificationRestricted`](#c_socialrestrictionsisageverificationrestricted) · [`IsAgeVerificationRestrictedMinor`](#c_socialrestrictionsisageverificationrestrictedminor) · [`IsChatDisabled`](#c_socialrestrictionsischatdisabled) · [`IsFriendsDisabled`](#c_socialrestrictionsisfriendsdisabled) · [`IsMuted`](#c_socialrestrictionsismuted) · [`IsSilenced`](#c_socialrestrictionsissilenced) · [`IsSquelched`](#c_socialrestrictionsissquelched) · [`SetChatDisabled`](#c_socialrestrictionssetchatdisabled)

**Events:** [`ALERT_AGE_VERIFICATION_RESTRICTED`](events-1.md#alert_age_verification_restricted) · [`ALERT_REGIONAL_CHAT_DISABLED`](events-1.md#alert_regional_chat_disabled) · [`CHAT_DISABLED_CHANGED`](events-1.md#chat_disabled_changed) · [`CHAT_DISABLED_CHANGE_FAILED`](events-1.md#chat_disabled_change_failed)

## Functions

### C_SocialRestrictions.AcknowledgeAgeVerificationRestriction

```lua
C_SocialRestrictions.AcknowledgeAgeVerificationRestriction()
```

### C_SocialRestrictions.AcknowledgeRegionalChatDisabled

```lua
C_SocialRestrictions.AcknowledgeRegionalChatDisabled()
```

### C_SocialRestrictions.CanReceiveChat

```lua
canReceiveChat = C_SocialRestrictions.CanReceiveChat()
```

Returns true if the player meets all conditions that allow them to receive chat messages.

| Returns | Type | Notes |
|---|---|---|
| `canReceiveChat` | `bool` |  |

### C_SocialRestrictions.CanSendChat

```lua
canSendChat = C_SocialRestrictions.CanSendChat()
```

Returns true if the player meets all conditions that allow them to send chat messages.

| Returns | Type | Notes |
|---|---|---|
| `canSendChat` | `bool` |  |

### C_SocialRestrictions.IsAgeVerificationRestricted

```lua
restricted = C_SocialRestrictions.IsAgeVerificationRestricted()
```

Returns true if the account is restricted by the Age Verification feature.

| Returns | Type | Notes |
|---|---|---|
| `restricted` | `bool` |  |

### C_SocialRestrictions.IsAgeVerificationRestrictedMinor

```lua
isMinor = C_SocialRestrictions.IsAgeVerificationRestrictedMinor()
```

Returns true if the Age Verification restriction is because the account belongs to a minor, as opposed to an adult who has not yet verified their age.

| Returns | Type | Notes |
|---|---|---|
| `isMinor` | `bool` |  |

Flags: `HasRestrictions`

### C_SocialRestrictions.IsChatDisabled

```lua
disabled = C_SocialRestrictions.IsChatDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

### C_SocialRestrictions.IsFriendsDisabled

```lua
disabled = C_SocialRestrictions.IsFriendsDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

### C_SocialRestrictions.IsMuted

```lua
isMuted = C_SocialRestrictions.IsMuted()
```

| Returns | Type | Notes |
|---|---|---|
| `isMuted` | `bool` |  |

### C_SocialRestrictions.IsSilenced

```lua
isSilenced = C_SocialRestrictions.IsSilenced()
```

| Returns | Type | Notes |
|---|---|---|
| `isSilenced` | `bool` |  |

### C_SocialRestrictions.IsSquelched

```lua
isSquelched = C_SocialRestrictions.IsSquelched()
```

| Returns | Type | Notes |
|---|---|---|
| `isSquelched` | `bool` |  |

### C_SocialRestrictions.SetChatDisabled

```lua
C_SocialRestrictions.SetChatDisabled(disabled)
```

| Argument | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
