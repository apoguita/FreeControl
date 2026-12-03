# C_LossOfControl

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [LossOfControl](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlDocumentation.lua)

**Functions:** [`GetActiveLossOfControlData`](#c_lossofcontrolgetactivelossofcontroldata) · [`GetActiveLossOfControlDataByUnit`](#c_lossofcontrolgetactivelossofcontroldatabyunit) · [`GetActiveLossOfControlDataCount`](#c_lossofcontrolgetactivelossofcontroldatacount) · [`GetActiveLossOfControlDataCountByUnit`](#c_lossofcontrolgetactivelossofcontroldatacountbyunit) · [`GetActiveLossOfControlDuration`](#c_lossofcontrolgetactivelossofcontrolduration)

**Events:** [`LOSS_OF_CONTROL_ADDED`](events-2.md#loss_of_control_added) · [`LOSS_OF_CONTROL_COMMENTATOR_ADDED`](events-2.md#loss_of_control_commentator_added) · [`LOSS_OF_CONTROL_COMMENTATOR_UPDATE`](events-2.md#loss_of_control_commentator_update) · [`LOSS_OF_CONTROL_UPDATE`](events-2.md#loss_of_control_update) · [`PLAYER_CONTROL_GAINED`](events-2.md#player_control_gained) · [`PLAYER_CONTROL_LOST`](events-2.md#player_control_lost)

**Types:** [`LossOfControlData`](#lossofcontroldata)

## Functions

### C_LossOfControl.GetActiveLossOfControlData

```lua
event? = C_LossOfControl.GetActiveLossOfControlData(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `event` | [`LossOfControlData`](#lossofcontroldata) | nilable |

Flags: `SecretWhenLossOfControlRestricted` `SecretArguments=AllowedWhenUntainted`

### C_LossOfControl.GetActiveLossOfControlDataByUnit

```lua
event? = C_LossOfControl.GetActiveLossOfControlDataByUnit(unitToken, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `event` | [`LossOfControlData`](#lossofcontroldata) | nilable |

Flags: `SecretWhenLossOfControlRestricted` `SecretArguments=AllowedWhenUntainted`

### C_LossOfControl.GetActiveLossOfControlDataCount

```lua
count = C_LossOfControl.GetActiveLossOfControlDataCount()
```

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### C_LossOfControl.GetActiveLossOfControlDataCountByUnit

```lua
count = C_LossOfControl.GetActiveLossOfControlDataCountByUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LossOfControl.GetActiveLossOfControlDuration

```lua
duration? = C_LossOfControl.GetActiveLossOfControlDuration(unitToken, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### LossOfControlData

Structure · from [LossOfControl](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LossOfControlDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `locType` | `cstring` |  |
| `spellID` | `number` |  |
| `displayText` | `cstring` |  |
| `iconTexture` | `number` |  |
| `startTime` | `number` | nilable |
| `timeRemaining` | `number` | nilable |
| `duration` | `number` | nilable |
| `lockoutSchool` | `number` |  |
| `priority` | `number` | `NeverSecret` |
| `displayType` | `number` | `NeverSecret` |
| `auraInstanceID` | `number` | nilable |
