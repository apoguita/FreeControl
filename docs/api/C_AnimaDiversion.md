# C_AnimaDiversion

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [AnimaDiversionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AnimaDiversionUIDocumentation.lua)

**Functions:** [`CloseUI`](#c_animadiversioncloseui) · [`GetAnimaDiversionNodes`](#c_animadiversiongetanimadiversionnodes) · [`GetOriginPosition`](#c_animadiversiongetoriginposition) · [`GetReinforceProgress`](#c_animadiversiongetreinforceprogress) · [`GetTextureKit`](#c_animadiversiongettexturekit) · [`OpenAnimaDiversionUI`](#c_animadiversionopenanimadiversionui) · [`SelectAnimaNode`](#c_animadiversionselectanimanode)

**Events:** [`ANIMA_DIVERSION_CLOSE`](events-1.md#anima_diversion_close) · [`ANIMA_DIVERSION_OPEN`](events-1.md#anima_diversion_open) · [`ANIMA_DIVERSION_TALENT_UPDATED`](events-1.md#anima_diversion_talent_updated)

**Types:** [`AnimaDiversionCostInfo`](#animadiversioncostinfo) · [`AnimaDiversionFrameInfo`](#animadiversionframeinfo) · [`AnimaDiversionNodeInfo`](#animadiversionnodeinfo) · [`Enum.AnimaDiversionNodeState`](#enumanimadiversionnodestate)

## Functions

### C_AnimaDiversion.CloseUI

```lua
C_AnimaDiversion.CloseUI()
```

### C_AnimaDiversion.GetAnimaDiversionNodes

```lua
animaNodes = C_AnimaDiversion.GetAnimaDiversionNodes()
```

| Returns | Type | Notes |
|---|---|---|
| `animaNodes` | `table`&lt;[`AnimaDiversionNodeInfo`](#animadiversionnodeinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_AnimaDiversion.GetOriginPosition

```lua
normalizedPosition? = C_AnimaDiversion.GetOriginPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `normalizedPosition` | `vector2` (`Vector2DMixin`) | nilable |

### C_AnimaDiversion.GetReinforceProgress

```lua
progress = C_AnimaDiversion.GetReinforceProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

### C_AnimaDiversion.GetTextureKit

```lua
textureKit = C_AnimaDiversion.GetTextureKit()
```

| Returns | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |

### C_AnimaDiversion.OpenAnimaDiversionUI

```lua
C_AnimaDiversion.OpenAnimaDiversionUI()
```

### C_AnimaDiversion.SelectAnimaNode

```lua
C_AnimaDiversion.SelectAnimaNode(talentID, temporary)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `temporary` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## Types

### AnimaDiversionCostInfo

Structure · from [AnimaDiversionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AnimaDiversionUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

### AnimaDiversionFrameInfo

Structure · from [AnimaDiversionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AnimaDiversionUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `title` | `string` |  |
| `mapID` | `number` |  |

### AnimaDiversionNodeInfo

Structure · from [AnimaDiversionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AnimaDiversionUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `name` | `string` |  |
| `description` | `string` |  |
| `costs` | `table`&lt;[`AnimaDiversionCostInfo`](#animadiversioncostinfo)&gt; |  |
| `currencyID` | `number` |  |
| `icon` | `number` |  |
| `normalizedPosition` | `vector2` (`Vector2DMixin`) |  |
| `state` | [`AnimaDiversionNodeState`](#enumanimadiversionnodestate) |  |

### Enum.AnimaDiversionNodeState

Enumeration · from [AnimaDiversionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AnimaDiversionUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unavailable` | `0` |  |
| `Available` | `1` |  |
| `SelectedTemporary` | `2` |  |
| `SelectedPermanent` | `3` |  |
| `Cooldown` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4
