# C_VideoOptions

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua)

**Functions:** [`AreHighResTexturesAvailable`](#c_videooptionsarehighrestexturesavailable) · [`GetCurrentGameWindowSize`](#c_videooptionsgetcurrentgamewindowsize) · [`GetDefaultGameWindowSize`](#c_videooptionsgetdefaultgamewindowsize) · [`GetGameWindowSizes`](#c_videooptionsgetgamewindowsizes) · [`GetGxAdapterInfo`](#c_videooptionsgetgxadapterinfo) · [`IsLinearEnabledOnStart`](#c_videooptionsislinearenabledonstart) · [`IsOutlineModeSupported`](#c_videooptionsisoutlinemodesupported) · [`IsPBRWaterSupported`](#c_videooptionsispbrwatersupported) · [`IsSecondaryLightingSupported`](#c_videooptionsissecondarylightingsupported) · [`IsSpellVisualDensitySystemSupported`](#c_videooptionsisspellvisualdensitysystemsupported) · [`SetGameWindowSize`](#c_videooptionssetgamewindowsize)

**Events:** [`ADAPTER_LIST_CHANGED`](events-1.md#adapter_list_changed) · [`DISPLAY_SIZE_CHANGED`](events-1.md#display_size_changed) · [`GLUE_SCREENSHOT_FAILED`](events-1.md#glue_screenshot_failed) · [`GLUE_SCREENSHOT_STARTED`](events-1.md#glue_screenshot_started) · [`GLUE_SCREENSHOT_SUCCEEDED`](events-1.md#glue_screenshot_succeeded) · [`GX_RESTARTED`](events-1.md#gx_restarted) · [`SCREENSHOT_FAILED`](events-2.md#screenshot_failed) · [`SCREENSHOT_STARTED`](events-2.md#screenshot_started) · [`SCREENSHOT_SUCCEEDED`](events-2.md#screenshot_succeeded)

**Types:** [`Enum.GraphicsValidationResult`](#enumgraphicsvalidationresult) · [`GxAdapterInfoDetails`](#gxadapterinfodetails)

## Functions

### C_VideoOptions.AreHighResTexturesAvailable

```lua
areAvailable = C_VideoOptions.AreHighResTexturesAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `areAvailable` | `bool` |  |

### C_VideoOptions.GetCurrentGameWindowSize

```lua
size = C_VideoOptions.GetCurrentGameWindowSize()
```

| Returns | Type | Notes |
|---|---|---|
| `size` | `vector2` (`Vector2DMixin`) |  |

### C_VideoOptions.GetDefaultGameWindowSize

```lua
size = C_VideoOptions.GetDefaultGameWindowSize(monitor)
```

| Argument | Type | Notes |
|---|---|---|
| `monitor` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `size` | `vector2` (`Vector2DMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VideoOptions.GetGameWindowSizes

```lua
sizes = C_VideoOptions.GetGameWindowSizes(monitor, fullscreen)
```

| Argument | Type | Notes |
|---|---|---|
| `monitor` | `number` |  |
| `fullscreen` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `sizes` | `table`&lt;`vector2`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VideoOptions.GetGxAdapterInfo

```lua
adapters = C_VideoOptions.GetGxAdapterInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `adapters` | `table`&lt;[`GxAdapterInfoDetails`](#gxadapterinfodetails)&gt; |  |

### C_VideoOptions.IsLinearEnabledOnStart

```lua
isEnabled = C_VideoOptions.IsLinearEnabledOnStart()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_VideoOptions.IsOutlineModeSupported

```lua
isSupported = C_VideoOptions.IsOutlineModeSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isSupported` | `bool` |  |

### C_VideoOptions.IsPBRWaterSupported

```lua
isSupported = C_VideoOptions.IsPBRWaterSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isSupported` | `bool` |  |

### C_VideoOptions.IsSecondaryLightingSupported

```lua
isSupported = C_VideoOptions.IsSecondaryLightingSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isSupported` | `bool` |  |

### C_VideoOptions.IsSpellVisualDensitySystemSupported

```lua
isSupported = C_VideoOptions.IsSpellVisualDensitySystemSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isSupported` | `bool` |  |

### C_VideoOptions.SetGameWindowSize

```lua
C_VideoOptions.SetGameWindowSize(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.GraphicsValidationResult

Enumeration · from [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Supported` | `0` |  |
| `Illegal` | `1` |  |
| `Unsupported` | `2` |  |
| `Graphics` | `3` |  |
| `DualCore` | `4` |  |
| `QuadCore` | `5` |  |
| `CpuMem_2` | `6` |  |
| `CpuMem_4` | `7` |  |
| `CpuMem_8` | `8` |  |
| `Needs_5_0` | `9` |  |
| `Needs_6_0` | `10` |  |
| `NeedsRt` | `11` |  |
| `NeedsDx12` | `12` |  |
| `NeedsDx12Vrs2` | `13` |  |
| `NeedsAppleGpu` | `14` |  |
| `NeedsAmdGpu` | `15` |  |
| `NeedsIntelGpu` | `16` |  |
| `NeedsNvidiaGpu` | `17` |  |
| `NeedsQualcommGpu` | `18` |  |
| `NeedsMacOs_10_13` | `19` |  |
| `NeedsMacOs_10_14` | `20` |  |
| `NeedsMacOs_10_15` | `21` |  |
| `NeedsMacOs_11_0` | `22` |  |
| `NeedsMacOs_12_0` | `23` |  |
| `NeedsMacOs_13_0` | `24` |  |
| `NeedsWindows_10` | `25` |  |
| `NeedsWindows_11` | `26` |  |
| `MacOsUnsupported` | `27` |  |
| `WindowsUnsupported` | `28` |  |
| `LegacyUnsupported` | `29` |  |
| `Dx11Unsupported` | `30` |  |
| `Dx12Win7Unsupported` | `31` |  |
| `RemoteDesktopUnsupported` | `32` |  |
| `WineUnsupported` | `33` |  |
| `NvapiWineUnsupported` | `34` |  |
| `AppleGpuUnsupported` | `35` |  |
| `AmdGpuUnsupported` | `36` |  |
| `IntelGpuUnsupported` | `37` |  |
| `NvidiaGpuUnsupported` | `38` |  |
| `QualcommGpuUnsupported` | `39` |  |
| `GpuDriver` | `40` |  |
| `CompatMode` | `41` |  |
| `Unknown` | `42` |  |

NumValues 43, MinValue 0, MaxValue 42

### GxAdapterInfoDetails

Structure · from [Video](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VideoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `isLowPower` | `bool` |  |
| `isExternal` | `bool` |  |
