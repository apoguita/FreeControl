# C_FrameManager

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [UIFrameManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIFrameManagerDocumentation.lua)

**Functions:** [`GetFrameVisibilityState`](#c_framemanagergetframevisibilitystate)

**Events:** [`FRAME_MANAGER_UPDATE_ALL`](events-1.md#frame_manager_update_all) · [`FRAME_MANAGER_UPDATE_FRAME`](events-1.md#frame_manager_update_frame)

**Types:** [`Enum.UIFrameType`](#enumuiframetype)

## Functions

### C_FrameManager.GetFrameVisibilityState

```lua
shouldShow = C_FrameManager.GetFrameVisibilityState(frameType)
```

| Argument | Type | Notes |
|---|---|---|
| `frameType` | [`UIFrameType`](#enumuiframetype) |  |

| Returns | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.UIFrameType

Enumeration · from [UIFrameManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIFrameManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `JailersTowerBuffs` | `0` |  |
| `InterruptTutorial` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1
