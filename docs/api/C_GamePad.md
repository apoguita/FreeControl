# C_GamePad

[API index](README.md)

Namespace · 25 functions on WoW Forever, 25 documented by Blizzard

Blizzard system [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

**Functions:** [`AddSDLMapping`](#c_gamepadaddsdlmapping) · [`ApplyConfigs`](#c_gamepadapplyconfigs) · [`AxisIndexToConfigName`](#c_gamepadaxisindextoconfigname) · [`ButtonBindingToIndex`](#c_gamepadbuttonbindingtoindex) · [`ButtonIndexToBinding`](#c_gamepadbuttonindextobinding) · [`ButtonIndexToConfigName`](#c_gamepadbuttonindextoconfigname) · [`ClearLedColor`](#c_gamepadclearledcolor) · [`DeleteConfig`](#c_gamepaddeleteconfig) · [`GetActiveDeviceID`](#c_gamepadgetactivedeviceid) · [`GetAllConfigIDs`](#c_gamepadgetallconfigids) · [`GetAllDeviceIDs`](#c_gamepadgetalldeviceids) · [`GetAllowHoverEventsWithFreeLook`](#c_gamepadgetallowhovereventswithfreelook) · [`GetCombinedDeviceID`](#c_gamepadgetcombineddeviceid) · [`GetConfig`](#c_gamepadgetconfig) · [`GetDeviceMappedState`](#c_gamepadgetdevicemappedstate) · [`GetDeviceRawState`](#c_gamepadgetdevicerawstate) · [`GetLedColor`](#c_gamepadgetledcolor) · [`GetPowerLevel`](#c_gamepadgetpowerlevel) · [`IsEnabled`](#c_gamepadisenabled) · [`SetAllowHoverEventsWithFreeLook`](#c_gamepadsetallowhovereventswithfreelook) · [`SetConfig`](#c_gamepadsetconfig) · [`SetLedColor`](#c_gamepadsetledcolor) · [`SetVibration`](#c_gamepadsetvibration) · [`StickIndexToConfigName`](#c_gamepadstickindextoconfigname) · [`StopVibration`](#c_gamepadstopvibration)

**Events:** [`GAME_PAD_ACTIVE_CHANGED`](events-1.md#game_pad_active_changed) · [`GAME_PAD_ALLOW_HOVER_EVENTS_WITH_FREE_LOOK_CHANGED`](events-1.md#game_pad_allow_hover_events_with_free_look_changed) · [`GAME_PAD_CONFIGS_CHANGED`](events-1.md#game_pad_configs_changed) · [`GAME_PAD_CONNECTED`](events-1.md#game_pad_connected) · [`GAME_PAD_DISCONNECTED`](events-1.md#game_pad_disconnected) · [`GAME_PAD_POWER_CHANGED`](events-1.md#game_pad_power_changed)

**Types:** [`GamePadAxisConfig`](#gamepadaxisconfig) · [`GamePadConfig`](#gamepadconfig) · [`GamePadConfigID`](#gamepadconfigid) · [`GamePadMappedState`](#gamepadmappedstate) · [`GamePadRawAxisMapping`](#gamepadrawaxismapping) · [`GamePadRawButtonMapping`](#gamepadrawbuttonmapping) · [`GamePadRawState`](#gamepadrawstate) · [`GamePadStick`](#gamepadstick) · [`GamePadStickConfig`](#gamepadstickconfig)

## Functions

### C_GamePad.AddSDLMapping

```lua
success = C_GamePad.AddSDLMapping(platform, mapping)
```

| Argument | Type | Notes |
|---|---|---|
| `platform` | [`ClientPlatformType`](types.md#enumclientplatformtype) |  |
| `mapping` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ApplyConfigs

```lua
C_GamePad.ApplyConfigs()
```

Flags: `HasRestrictions`

### C_GamePad.AxisIndexToConfigName

```lua
configName? = C_GamePad.AxisIndexToConfigName(axisIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `axisIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `configName` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ButtonBindingToIndex

```lua
buttonIndex? = C_GamePad.ButtonBindingToIndex(bindingName)
```

| Argument | Type | Notes |
|---|---|---|
| `bindingName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `buttonIndex` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ButtonIndexToBinding

```lua
bindingName? = C_GamePad.ButtonIndexToBinding(buttonIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `buttonIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `bindingName` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ButtonIndexToConfigName

```lua
configName? = C_GamePad.ButtonIndexToConfigName(buttonIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `buttonIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `configName` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.ClearLedColor

```lua
C_GamePad.ClearLedColor()
```

### C_GamePad.DeleteConfig

```lua
C_GamePad.DeleteConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | [`GamePadConfigID`](#gamepadconfigid) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GamePad.GetActiveDeviceID

```lua
deviceID = C_GamePad.GetActiveDeviceID()
```

| Returns | Type | Notes |
|---|---|---|
| `deviceID` | `number` |  |

### C_GamePad.GetAllConfigIDs

```lua
configIDs = C_GamePad.GetAllConfigIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `configIDs` | `table`&lt;[`GamePadConfigID`](#gamepadconfigid)&gt; |  |

### C_GamePad.GetAllDeviceIDs

```lua
deviceIDs = C_GamePad.GetAllDeviceIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `deviceIDs` | `table`&lt;`number`&gt; |  |

### C_GamePad.GetAllowHoverEventsWithFreeLook

```lua
enabled = C_GamePad.GetAllowHoverEventsWithFreeLook()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GamePad.GetCombinedDeviceID

```lua
deviceID = C_GamePad.GetCombinedDeviceID()
```

| Returns | Type | Notes |
|---|---|---|
| `deviceID` | `number` |  |

### C_GamePad.GetConfig

```lua
config? = C_GamePad.GetConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | [`GamePadConfigID`](#gamepadconfigid) |  |

| Returns | Type | Notes |
|---|---|---|
| `config` | [`GamePadConfig`](#gamepadconfig) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.GetDeviceMappedState

```lua
state? = C_GamePad.GetDeviceMappedState(deviceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `state` | [`GamePadMappedState`](#gamepadmappedstate) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.GetDeviceRawState

```lua
rawState? = C_GamePad.GetDeviceRawState(deviceID)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rawState` | [`GamePadRawState`](#gamepadrawstate) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.GetLedColor

```lua
color = C_GamePad.GetLedColor()
```

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGB` (`ColorMixin`) |  |

### C_GamePad.GetPowerLevel

```lua
powerLevel = C_GamePad.GetPowerLevel(deviceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `powerLevel` | [`GamePadPowerLevel`](types.md#enumgamepadpowerlevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.IsEnabled

```lua
enabled = C_GamePad.IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_GamePad.SetAllowHoverEventsWithFreeLook

```lua
C_GamePad.SetAllowHoverEventsWithFreeLook(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.SetConfig

```lua
C_GamePad.SetConfig(config)
```

| Argument | Type | Notes |
|---|---|---|
| `config` | [`GamePadConfig`](#gamepadconfig) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_GamePad.SetLedColor

```lua
C_GamePad.SetLedColor(color)
```

| Argument | Type | Notes |
|---|---|---|
| `color` | `colorRGB` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.SetVibration

```lua
C_GamePad.SetVibration(vibrationType, intensity)
```

| Argument | Type | Notes |
|---|---|---|
| `vibrationType` | `cstring` |  |
| `intensity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.StickIndexToConfigName

```lua
configName? = C_GamePad.StickIndexToConfigName(stickIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `stickIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `configName` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamePad.StopVibration

```lua
C_GamePad.StopVibration()
```

## Types

### GamePadAxisConfig

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `axis` | `string` |  |
| `shift` | `number` | nilable |
| `scale` | `number` | nilable |
| `deadzone` | `number` | nilable |
| `buttonThreshold` | `number` | nilable |
| `buttonPos` | `string` | nilable |
| `buttonNeg` | `string` | nilable |
| `comment` | `string` | nilable |

### GamePadConfig

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `comment` | `string` | nilable |
| `name` | `string` | nilable |
| `configID` | [`GamePadConfigID`](#gamepadconfigid) |  |
| `labelStyle` | `string` | nilable |
| `rawButtonMappings` | `table`&lt;[`GamePadRawButtonMapping`](#gamepadrawbuttonmapping)&gt; |  |
| `rawAxisMappings` | `table`&lt;[`GamePadRawAxisMapping`](#gamepadrawaxismapping)&gt; |  |
| `axisConfigs` | `table`&lt;[`GamePadAxisConfig`](#gamepadaxisconfig)&gt; |  |
| `stickConfigs` | `table`&lt;[`GamePadStickConfig`](#gamepadstickconfig)&gt; |  |

### GamePadConfigID

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `vendorID` | `number` | nilable |
| `productID` | `number` | nilable |

### GamePadMappedState

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `labelStyle` | `string` |  |
| `buttonCount` | `number` |  |
| `axisCount` | `number` |  |
| `stickCount` | `number` |  |
| `buttons` | `table`&lt;`bool`&gt; |  |
| `axes` | `table`&lt;`number`&gt; |  |
| `sticks` | `table`&lt;[`GamePadStick`](#gamepadstick)&gt; |  |

### GamePadRawAxisMapping

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `rawIndex` | `number` |  |
| `axis` | `string` | nilable |
| `comment` | `string` | nilable |

### GamePadRawButtonMapping

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `rawIndex` | `number` |  |
| `button` | `string` | nilable |
| `axis` | `string` | nilable |
| `axisValue` | `number` | nilable |
| `comment` | `string` | nilable |

### GamePadRawState

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `vendorID` | `number` |  |
| `productID` | `number` |  |
| `rawButtonCount` | `number` |  |
| `rawAxisCount` | `number` |  |
| `rawButtons` | `table`&lt;`bool`&gt; |  |
| `rawAxes` | `table`&lt;`number`&gt; |  |

### GamePadStick

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `len` | `number` |  |

### GamePadStickConfig

Structure · from [GamePad](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamePadDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `stick` | `string` |  |
| `axisX` | `string` | nilable |
| `axisY` | `string` | nilable |
| `deadzone` | `number` | nilable |
| `deadzoneX` | `number` | nilable |
| `deadzoneY` | `number` | nilable |
| `comment` | `string` | nilable |
