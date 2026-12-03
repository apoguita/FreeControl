# C_ClientScene

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [ClientScene](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientSceneDocumentation.lua)

**Functions:** [`IsSceneTypeActive`](#c_clientsceneisscenetypeactive)

**Events:** [`CLIENT_SCENE_CLOSED`](events-1.md#client_scene_closed) · [`CLIENT_SCENE_OPENED`](events-1.md#client_scene_opened)

**Types:** [`Enum.ClientSceneType`](#enumclientscenetype)

## Functions

### C_ClientScene.IsSceneTypeActive

```lua
isPlaying = C_ClientScene.IsSceneTypeActive(desiredSceneType?)
```

| Argument | Type | Notes |
|---|---|---|
| `desiredSceneType` | [`ClientSceneType`](#enumclientscenetype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `isPlaying` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.ClientSceneType

Enumeration · from [ClientScene](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientSceneDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DefaultSceneType` | `0` |  |
| `MinigameSceneType` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1
