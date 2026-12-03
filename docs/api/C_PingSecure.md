# C_PingSecure

[API index](README.md)

Namespace · 23 functions on WoW Forever, 19 documented by Blizzard

Blizzard system [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua) · Environment `SecureOnly`

**Functions:** [`ClearHitTestPingInfo`](#c_pingsecureclearhittestpinginfo) · [`ClearPendingPingInfo`](#c_pingsecureclearpendingpinginfo) · [`CreateFrame`](#c_pingsecurecreateframe) · [`DisplayError`](#c_pingsecuredisplayerror) · [`GetTargetPingReceiver`](#c_pingsecuregettargetpingreceiver) · [`GetTargetWorldPing`](#c_pingsecuregettargetworldping) · [`GetTargetWorldPingAndSend`](#c_pingsecuregettargetworldpingandsend) · [`SendHitTestPing`](#c_pingsecuresendhittestping) · [`SendPing`](#c_pingsecuresendping) · [`SendPlayerItemPing`](#c_pingsecuresendplayeritemping) · [`SendPlayerSpellCategoryPing`](#c_pingsecuresendplayerspellcategoryping) · [`SendPlayerSpellPing`](#c_pingsecuresendplayerspellping) · [`SendUnitPing`](#c_pingsecuresendunitping) · [`SetHitTestPingTarget`](#c_pingsecuresethittestpingtarget) · [`SetHitTestTargetAndSendPing`](#c_pingsecuresethittesttargetandsendping) · [`SetPendingPingOffScreenCallback`](#c_pingsecuresetpendingpingoffscreencallback) · [`SetPingCooldownStartedCallback`](#c_pingsecuresetpingcooldownstartedcallback) · [`SetPingPinFrameAddedCallback`](#c_pingsecuresetpingpinframeaddedcallback) · [`SetPingPinFrameRemovedCallback`](#c_pingsecuresetpingpinframeremovedcallback) · [`SetPingPinFrameScreenClampStateUpdatedCallback`](#c_pingsecuresetpingpinframescreenclampstateupdatedcallback) · [`SetPingRadialWheelCreatedCallback`](#c_pingsecuresetpingradialwheelcreatedcallback) · [`SetSendMacroPingCallback`](#c_pingsecuresetsendmacropingcallback) · [`SetTogglePingListenerCallback`](#c_pingsecuresettogglepinglistenercallback)

**Events:** [`UNIT_PING_PIN_ADDED`](events-2.md#unit_ping_pin_added) · [`UNIT_PING_PIN_REMOVED`](events-2.md#unit_ping_pin_removed)

**Types:** [`PendingPingOffScreenCallback`](#pendingpingoffscreencallback) · [`PingActionCooldownUIInfo`](#pingactioncooldownuiinfo) · [`PingActionUIInfo`](#pingactionuiinfo) · [`PingCooldownStartedCallback`](#pingcooldownstartedcallback) · [`PingPinFrameAddedCallback`](#pingpinframeaddedcallback) · [`PingPinFrameRemovedCallback`](#pingpinframeremovedcallback) · [`PingPinFrameScreenClampStateUpdatedCallback`](#pingpinframescreenclampstateupdatedcallback) · [`PingRadialWheelCreatedCallback`](#pingradialwheelcreatedcallback) · [`SendMacroPingCallback`](#sendmacropingcallback) · [`SendPingResult`](#sendpingresult) · [`TogglePingListenerCallback`](#togglepinglistenercallback)

## Functions

### C_PingSecure.ClearHitTestPingInfo

```lua
C_PingSecure.ClearHitTestPingInfo()
```

Flags: `HasRestrictions` · Forever (wowless): `secureonly`

### C_PingSecure.ClearPendingPingInfo

```lua
C_PingSecure.ClearPendingPingInfo()
```

**Not in Blizzard's docs** · Forever (wowless): `secureonly`

### C_PingSecure.CreateFrame

```lua
C_PingSecure.CreateFrame()
```

Flags: `HasRestrictions` · Forever (wowless): `secureonly`

### C_PingSecure.DisplayError

```lua
C_PingSecure.DisplayError(error)
```

| Argument | Type | Notes |
|---|---|---|
| `error` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.GetTargetPingReceiver

```lua
frame = C_PingSecure.GetTargetPingReceiver(mousePosX, mousePosY)
```

| Argument | Type | Notes |
|---|---|---|
| `mousePosX` | `number` |  |
| `mousePosY` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `frame` | `ScriptRegion` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.GetTargetWorldPing

```lua
foundTarget = C_PingSecure.GetTargetWorldPing(mousePosX, mousePosY)
```

| Argument | Type | Notes |
|---|---|---|
| `mousePosX` | `number` |  |
| `mousePosY` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `foundTarget` | `boolean` |  |

**Not in Blizzard's docs** · Forever (wowless): `secureonly`

### C_PingSecure.GetTargetWorldPingAndSend

```lua
result = C_PingSecure.GetTargetWorldPingAndSend()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `ContextualWorldPingResult` |  |

**Not in Blizzard's docs** · Forever (wowless): `secureonly`

### C_PingSecure.SendHitTestPing

```lua
result = C_PingSecure.SendHitTestPing(type?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PingSubjectType`](types.md#enumpingsubjecttype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SendPing

```lua
result = C_PingSecure.SendPing(type, target?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`Enum.PingSubjectType`](types.md#enumpingsubjecttype) |  |
| `target` | `string` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`Enum.PingResult`](types.md#enumpingresult) |  |

**Not in Blizzard's docs** · Forever (wowless): `secureonly`

### C_PingSecure.SendPlayerItemPing

```lua
result = C_PingSecure.SendPlayerItemPing(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SendPlayerSpellCategoryPing

```lua
result = C_PingSecure.SendPlayerSpellCategoryPing(spellCategoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellCategoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SendPlayerSpellPing

```lua
result = C_PingSecure.SendPlayerSpellPing(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SendUnitPing

```lua
result = C_PingSecure.SendUnitPing(target, type?, isPlayerResource?)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `WOWGUID` |  |
| `type` | [`PingSubjectType`](types.md#enumpingsubjecttype) | optional |
| `isPlayerResource` | `bool` | optional; Player unit frame contextual pings have the optional ability to call out the player's health and in some cases mana. This field does nothing for non player pings. |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetHitTestPingTarget

```lua
state = C_PingSecure.SetHitTestPingTarget(mousePosX, mousePosY, forcePointPing?)
```

| Argument | Type | Notes |
|---|---|---|
| `mousePosX` | `number` |  |
| `mousePosY` | `number` |  |
| `forcePointPing` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `state` | [`PingSetTargetState`](types.md#enumpingsettargetstate) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetHitTestTargetAndSendPing

```lua
result = C_PingSecure.SetHitTestTargetAndSendPing()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions` · Forever (wowless): `secureonly`

### C_PingSecure.SetPendingPingOffScreenCallback

```lua
C_PingSecure.SetPendingPingOffScreenCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PendingPingOffScreenCallback`](#pendingpingoffscreencallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetPingCooldownStartedCallback

```lua
C_PingSecure.SetPingCooldownStartedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingCooldownStartedCallback`](#pingcooldownstartedcallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetPingPinFrameAddedCallback

```lua
C_PingSecure.SetPingPinFrameAddedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingPinFrameAddedCallback`](#pingpinframeaddedcallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetPingPinFrameRemovedCallback

```lua
C_PingSecure.SetPingPinFrameRemovedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingPinFrameRemovedCallback`](#pingpinframeremovedcallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetPingPinFrameScreenClampStateUpdatedCallback

```lua
C_PingSecure.SetPingPinFrameScreenClampStateUpdatedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingPinFrameScreenClampStateUpdatedCallback`](#pingpinframescreenclampstateupdatedcallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetPingRadialWheelCreatedCallback

```lua
C_PingSecure.SetPingRadialWheelCreatedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingRadialWheelCreatedCallback`](#pingradialwheelcreatedcallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetSendMacroPingCallback

```lua
C_PingSecure.SetSendMacroPingCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`SendMacroPingCallback`](#sendmacropingcallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_PingSecure.SetTogglePingListenerCallback

```lua
C_PingSecure.SetTogglePingListenerCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`TogglePingListenerCallback`](#togglepinglistenercallback) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

## Types

### PendingPingOffScreenCallback

CallbackType · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

### PingActionCooldownUIInfo

Structure · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `durationMs` | `number` | default `0` |
| `remainingMs` | `number` | default `0` |

### PingActionUIInfo

Structure · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` | default `0` |
| `itemID` | `number` | default `0` |
| `textureFileDataID` | `number` | default `0` |
| `cooldownInfo` | [`PingActionCooldownUIInfo`](#pingactioncooldownuiinfo) | nilable |
| `spellCategoryID` | `number` | default `0` |

### PingCooldownStartedCallback

CallbackType · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `info` | [`PingCooldownInfo`](types-2.md#pingcooldowninfo) |  |

### PingPinFrameAddedCallback

CallbackType · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |
| `uiTextureKit` | `textureKit` |  |
| `isWorldPoint` | `bool` |  |
| `actionInfo` | [`PingActionUIInfo`](#pingactionuiinfo) | optional |

### PingPinFrameRemovedCallback

CallbackType · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |

### PingPinFrameScreenClampStateUpdatedCallback

CallbackType · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |
| `state` | `bool` |  |

### PingRadialWheelCreatedCallback

CallbackType · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |

### SendMacroPingCallback

CallbackType · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `macroInfo` | [`PingMacroInfo`](types-2.md#pingmacroinfo) |  |

### SendPingResult

Structure · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | [`PingSubjectType`](types.md#enumpingsubjecttype) | nilable |
| `result` | [`PingResult`](types.md#enumpingresult) |  |

### TogglePingListenerCallback

CallbackType · from [PingManagerSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PingManagerSecureDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `down` | `bool` |  |
