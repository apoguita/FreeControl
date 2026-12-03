# C_PlayerInteractionManager

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [PlayerInteractionManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerInteractionManagerDocumentation.lua)

**Functions:** [`ClearInteraction`](#c_playerinteractionmanagerclearinteraction) · [`ConfirmationInteraction`](#c_playerinteractionmanagerconfirmationinteraction) · [`InteractUnit`](#c_playerinteractionmanagerinteractunit) · [`IsInteractingWithNpcOfType`](#c_playerinteractionmanagerisinteractingwithnpcoftype) · [`IsReplacingUnit`](#c_playerinteractionmanagerisreplacingunit) · [`IsValidNPCInteraction`](#c_playerinteractionmanagerisvalidnpcinteraction) · [`ReopenInteraction`](#c_playerinteractionmanagerreopeninteraction) · [`ShardTransferConfirm`](#c_playerinteractionmanagershardtransferconfirm)

**Events:** [`PLAYER_INTERACTION_MANAGER_FRAME_HIDE`](events-2.md#player_interaction_manager_frame_hide) · [`PLAYER_INTERACTION_MANAGER_FRAME_SHOW`](events-2.md#player_interaction_manager_frame_show)

## Functions

### C_PlayerInteractionManager.ClearInteraction

```lua
C_PlayerInteractionManager.ClearInteraction(type?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](types.md#enumplayerinteractiontype) | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.ConfirmationInteraction

```lua
C_PlayerInteractionManager.ConfirmationInteraction(type?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](types.md#enumplayerinteractiontype) | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.InteractUnit

```lua
success = C_PlayerInteractionManager.InteractUnit(unit, exactMatch, looseTargeting)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `string` |  |
| `exactMatch` | `bool` | default `false` |
| `looseTargeting` | `bool` | default `true` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.IsInteractingWithNpcOfType

```lua
interacting = C_PlayerInteractionManager.IsInteractingWithNpcOfType(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](types.md#enumplayerinteractiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `interacting` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.IsReplacingUnit

```lua
replacing = C_PlayerInteractionManager.IsReplacingUnit()
```

| Returns | Type | Notes |
|---|---|---|
| `replacing` | `bool` |  |

### C_PlayerInteractionManager.IsValidNPCInteraction

```lua
isValidInteraction = C_PlayerInteractionManager.IsValidNPCInteraction(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PlayerInteractionType`](types.md#enumplayerinteractiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `isValidInteraction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInteractionManager.ReopenInteraction

```lua
C_PlayerInteractionManager.ReopenInteraction()
```

Flags: `HasRestrictions`

### C_PlayerInteractionManager.ShardTransferConfirm

```lua
C_PlayerInteractionManager.ShardTransferConfirm()
```
