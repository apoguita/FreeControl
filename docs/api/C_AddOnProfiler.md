# C_AddOnProfiler

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [AddOnProfiler](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnProfilerDocumentation.lua)

**Functions:** [`AddMeasuredCallEvent`](#c_addonprofileraddmeasuredcallevent) · [`AddPerformanceMessageShown`](#c_addonprofileraddperformancemessageshown) · [`CheckForPerformanceMessage`](#c_addonprofilercheckforperformancemessage) · [`GetAddOnMetric`](#c_addonprofilergetaddonmetric) · [`GetApplicationMetric`](#c_addonprofilergetapplicationmetric) · [`GetOverallMetric`](#c_addonprofilergetoverallmetric) · [`GetTicksPerSecond`](#c_addonprofilergettickspersecond) · [`GetTopKAddOnsForMetric`](#c_addonprofilergettopkaddonsformetric) · [`IsEnabled`](#c_addonprofilerisenabled) · [`MeasureCall`](#c_addonprofilermeasurecall)

**Types:** [`AddOnPerformanceMessage`](#addonperformancemessage) · [`AddOnProfilerCallEvent`](#addonprofilercallevent) · [`AddOnProfilerCallResults`](#addonprofilercallresults) · [`AddOnProfilerResult`](#addonprofilerresult)

## Functions

### C_AddOnProfiler.AddMeasuredCallEvent

```lua
C_AddOnProfiler.AddMeasuredCallEvent(name)
```

Adds a measured event to any ongoing measured calls. If no such calls are currently taking place, this function does nothing.

| Argument | Type | Notes |
|---|---|---|
| `name` | `stringView` | User-defined string describing the measured event. This should be kept under 48 bytes to avoid memory allocations. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.AddPerformanceMessageShown

```lua
C_AddOnProfiler.AddPerformanceMessageShown(msg)
```

Internal API for telemetry.

| Argument | Type | Notes |
|---|---|---|
| `msg` | [`AddOnPerformanceMessage`](#addonperformancemessage) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.CheckForPerformanceMessage

```lua
msg = C_AddOnProfiler.CheckForPerformanceMessage()
```

Optimized check for determining if AddOns are severely impacting UI performance.

| Returns | Type | Notes |
|---|---|---|
| `msg` | [`AddOnPerformanceMessage`](#addonperformancemessage) |  |

Flags: `MayReturnNothing`

### C_AddOnProfiler.GetAddOnMetric

```lua
result = C_AddOnProfiler.GetAddOnMetric(name, metric)
```

Gets an AddOn profiler value - all times returned are in milliseconds.

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `metric` | [`AddOnProfilerMetric`](types.md#enumaddonprofilermetric) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.GetApplicationMetric

```lua
result = C_AddOnProfiler.GetApplicationMetric(metric)
```

Overall profiling data for the entire application (not just the UI)

| Argument | Type | Notes |
|---|---|---|
| `metric` | [`AddOnProfilerMetric`](types.md#enumaddonprofilermetric) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.GetOverallMetric

```lua
result = C_AddOnProfiler.GetOverallMetric(metric)
```

Overall profiling data for all addons

| Argument | Type | Notes |
|---|---|---|
| `metric` | [`AddOnProfilerMetric`](types.md#enumaddonprofilermetric) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.GetTicksPerSecond

```lua
frequency = C_AddOnProfiler.GetTicksPerSecond()
```

Returns the number of profiling clock ticks that occur within a single real-time second.

| Returns | Type | Notes |
|---|---|---|
| `frequency` | `BigInteger` |  |

### C_AddOnProfiler.GetTopKAddOnsForMetric

```lua
results = C_AddOnProfiler.GetTopKAddOnsForMetric(metric, k)
```

Gets top K AddOns for a given metric.

| Argument | Type | Notes |
|---|---|---|
| `metric` | [`AddOnProfilerMetric`](types.md#enumaddonprofilermetric) |  |
| `k` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `results` | `table`&lt;[`AddOnProfilerResult`](#addonprofilerresult)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.IsEnabled

```lua
enabled = C_AddOnProfiler.IsEnabled()
```

AddOn profiler will be enabled for all users, but this will return false if it ever isn't

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_AddOnProfiler.MeasureCall

```lua
results, returns, ... = C_AddOnProfiler.MeasureCall(func, arguments, ...)
```

Performs a profiled measurement of a single function call with any supplied arguments.

| Argument | Type | Notes |
|---|---|---|
| `func` | `LuaValueVariant` |  |
| `arguments` | `LuaValueVariant` | `NilableContents`; repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `results` | [`AddOnProfilerCallResults`](#addonprofilercallresults) |  |
| `returns` | `LuaValueVariant` | `NilableContents`; repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` `outstride=1`

## Types

### AddOnPerformanceMessage

Structure · from [AddOnProfiler](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnProfilerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | [`AddOnPerformanceMessageType`](types.md#enumaddonperformancemessagetype) |  |
| `metric` | [`AddOnProfilerMetric`](types.md#enumaddonprofilermetric) |  |
| `addOnName` | `string` | nilable |
| `metricValue` | `number` |  |
| `thresholdValue` | `number` |  |

### AddOnProfilerCallEvent

Structure · from [AddOnProfiler](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnProfilerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | User-defined string describing the measured event. |
| `allocatedBytes` | `BigUInteger` | Snapshot of the allocated byte count when this event was recorded. |
| `deallocatedBytes` | `BigUInteger` | Snapshot of the deallocated byte count when this event was recorded. |
| `elapsedMilliseconds` | `number` | Snapshot of the elapsed milliseconds when this event was recorded. |
| `elapsedTicks` | `BigInteger` | Snapshot of the elapsed tick count when this event was recorded. |

### AddOnProfilerCallResults

Structure · from [AddOnProfiler](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnProfilerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `elapsedMilliseconds` | `number` | Total number of milliseconds spent executing the function. |
| `elapsedTicks` | `BigInteger` | Total number of profiling clock ticks spent executing the function. |
| `allocatedBytes` | `BigUInteger` | Total number of bytes allocated during call execution. |
| `deallocatedBytes` | `BigUInteger` | Total number of bytes deallocated during call execution. |
| `events` | `table`&lt;[`AddOnProfilerCallEvent`](#addonprofilercallevent)&gt; | Events recorded by any AddMeasuredCallEvent calls that took place during function execution. |

### AddOnProfilerResult

Structure · from [AddOnProfiler](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AddOnProfilerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `addOnName` | `cstring` |  |
| `metricValue` | `number` |  |
