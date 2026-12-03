# C_Timer

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [UITimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UITimerDocumentation.lua)

**Functions:** [`After`](#c_timerafter) · [`NewTicker`](#c_timernewticker) · [`NewTimedSignalMap`](#c_timernewtimedsignalmap) · [`NewTimer`](#c_timernewtimer)

**Types:** [`TickerCallback`](#tickercallback) · [`TimerCallback`](#timercallback)

## Functions

### C_Timer.After

```lua
C_Timer.After(seconds, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |
| `callback` | [`TimerCallback`](#timercallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Timer.NewTicker

```lua
cbObject = C_Timer.NewTicker(seconds, callback, iterations?)
```

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |
| `callback` | [`TickerCallback`](#tickercallback) |  |
| `iterations` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `cbObject` | [`TickerCallback`](#tickercallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Timer.NewTimedSignalMap

```lua
signalMap = C_Timer.NewTimedSignalMap(callback)
```

Creates a new timed signal map that invokes the supplied callback with each key as it becomes due.

| Argument | Type | Notes |
|---|---|---|
| `callback` | [`TimedSignalMapCallback`](types-2.md#timedsignalmapcallback) | Callback to execute when each entry becomes due. |

| Returns | Type | Notes |
|---|---|---|
| `signalMap` | `TimedSignalMap` | The newly created timed signal map. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Timer.NewTimer

```lua
cbObject = C_Timer.NewTimer(seconds, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |
| `callback` | [`TickerCallback`](#tickercallback) |  |

| Returns | Type | Notes |
|---|---|---|
| `cbObject` | [`TickerCallback`](#tickercallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### TickerCallback

CallbackType · from [UITimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UITimerDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`TimerCallback`](#timercallback) |  |

### TimerCallback

CallbackType · from [UITimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UITimerDocumentation.lua)
