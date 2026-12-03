# C_ArdenwealdGardening

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [ArdenwealdGardening](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArdenwealdGardeningDocumentation.lua)

**Functions:** [`GetGardenData`](#c_ardenwealdgardeninggetgardendata) · [`IsGardenAccessible`](#c_ardenwealdgardeningisgardenaccessible)

**Types:** [`ArdenwealdGardenData`](#ardenwealdgardendata)

## Functions

### C_ArdenwealdGardening.GetGardenData

```lua
data = C_ArdenwealdGardening.GetGardenData()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | [`ArdenwealdGardenData`](#ardenwealdgardendata) |  |

### C_ArdenwealdGardening.IsGardenAccessible

```lua
accessible = C_ArdenwealdGardening.IsGardenAccessible()
```

| Returns | Type | Notes |
|---|---|---|
| `accessible` | `bool` |  |

## Types

### ArdenwealdGardenData

Structure · from [ArdenwealdGardening](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArdenwealdGardeningDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `active` | `number` |  |
| `ready` | `number` |  |
| `remainingSeconds` | `time_t` |  |
