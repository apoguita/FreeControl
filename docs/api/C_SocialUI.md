# C_SocialUI

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [SocialUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialUIDocumentation.lua)

**Functions:** [`IsSystemEnabled`](#c_socialuiissystemenabled)

**Events:** [`SOCIAL_UI_SYSTEM_STATUS_UPDATED`](events-2.md#social_ui_system_status_updated)

**Types:** [`Enum.SocialSystemType`](#enumsocialsystemtype) · [`Enum.SocialUIBlockType`](#enumsocialuiblocktype) · [`Enum.SocialUIPresenceType`](#enumsocialuipresencetype)

## Functions

### C_SocialUI.IsSystemEnabled

```lua
isSocialUISystemEnabled = C_SocialUI.IsSystemEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isSocialUISystemEnabled` | `bool` |  |

## Types

### Enum.SocialSystemType

Enumeration · from [SocialUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Friends` | `0` |  |
| `QuickJoin` | `1` |  |
| `RaidList` | `2` |  |
| `RecruitAFriend` | `3` |  |
| `RecentAllies` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.SocialUIBlockType

Enumeration · from [SocialUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Ignore` | `1` |  |
| `BattleNetInviteBlock` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.SocialUIPresenceType

Enumeration · from [SocialUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SocialUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unknown` | `0` |  |
| `Online` | `1` |  |
| `Offline` | `2` |  |
| `Away` | `3` |  |
| `Busy` | `4` |  |
| `AppearOffline` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5
