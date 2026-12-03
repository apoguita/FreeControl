# C_MacOptions

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [MacOptions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MacOptionsDocumentation.lua)

**Functions:** [`AreOSShortcutsDisabled`](#c_macoptionsareosshortcutsdisabled) · [`GetGameBundleName`](#c_macoptionsgetgamebundlename) · [`HasNewStyleInputMonitoring`](#c_macoptionshasnewstyleinputmonitoring) · [`IsInputMonitoringEnabled`](#c_macoptionsisinputmonitoringenabled) · [`IsMicrophoneEnabled`](#c_macoptionsismicrophoneenabled) · [`IsUniversalAccessEnabled`](#c_macoptionsisuniversalaccessenabled) · [`OpenInputMonitoring`](#c_macoptionsopeninputmonitoring) · [`OpenMicrophoneRequestDialogue`](#c_macoptionsopenmicrophonerequestdialogue) · [`OpenUniversalAccess`](#c_macoptionsopenuniversalaccess) · [`SetOSShortcutsDisabled`](#c_macoptionssetosshortcutsdisabled)

## Functions

### C_MacOptions.AreOSShortcutsDisabled

```lua
osShortcutsDisabledCVar?, osShortcutsDisabled = C_MacOptions.AreOSShortcutsDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `osShortcutsDisabledCVar` | `bool` | nilable |
| `osShortcutsDisabled` | `bool` |  |

Forever (wowless): `platform=mac`

### C_MacOptions.GetGameBundleName

```lua
result = C_MacOptions.GetGameBundleName()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Forever (wowless): `platform=mac`

### C_MacOptions.HasNewStyleInputMonitoring

```lua
result = C_MacOptions.HasNewStyleInputMonitoring()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Forever (wowless): `platform=mac`

### C_MacOptions.IsInputMonitoringEnabled

```lua
result = C_MacOptions.IsInputMonitoringEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Forever (wowless): `platform=mac`

### C_MacOptions.IsMicrophoneEnabled

```lua
result = C_MacOptions.IsMicrophoneEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Forever (wowless): `platform=mac`

### C_MacOptions.IsUniversalAccessEnabled

```lua
result = C_MacOptions.IsUniversalAccessEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Forever (wowless): `platform=mac`

### C_MacOptions.OpenInputMonitoring

```lua
C_MacOptions.OpenInputMonitoring()
```

Forever (wowless): `platform=mac`

### C_MacOptions.OpenMicrophoneRequestDialogue

```lua
C_MacOptions.OpenMicrophoneRequestDialogue()
```

Forever (wowless): `platform=mac`

### C_MacOptions.OpenUniversalAccess

```lua
C_MacOptions.OpenUniversalAccess()
```

Forever (wowless): `platform=mac`

### C_MacOptions.SetOSShortcutsDisabled

```lua
C_MacOptions.SetOSShortcutsDisabled(disable)
```

| Argument | Type | Notes |
|---|---|---|
| `disable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `platform=mac`
