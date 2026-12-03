# C_EncounterWarnings

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [EncounterWarnings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterWarningsDocumentation.lua)

**Functions:** [`GetColorForSeverity`](#c_encounterwarningsgetcolorforseverity) · [`GetEditModeWarningInfo`](#c_encounterwarningsgeteditmodewarninginfo) · [`GetPlayCustomSoundsWhenHidden`](#c_encounterwarningsgetplaycustomsoundswhenhidden) · [`GetSoundKitForSeverity`](#c_encounterwarningsgetsoundkitforseverity) · [`GetWarningsShown`](#c_encounterwarningsgetwarningsshown) · [`IsFeatureAvailable`](#c_encounterwarningsisfeatureavailable) · [`IsFeatureEnabled`](#c_encounterwarningsisfeatureenabled) · [`PlaySound`](#c_encounterwarningsplaysound) · [`SetPlayCustomSoundsWhenHidden`](#c_encounterwarningssetplaycustomsoundswhenhidden) · [`SetWarningsShown`](#c_encounterwarningssetwarningsshown)

**Events:** [`ENCOUNTER_WARNING`](events-1.md#encounter_warning)

**Types:** [`EncounterWarningInfo`](#encounterwarninginfo)

## Functions

### C_EncounterWarnings.GetColorForSeverity

```lua
color = C_EncounterWarnings.GetColorForSeverity(severity)
```

| Argument | Type | Notes |
|---|---|---|
| `severity` | [`EncounterEventSeverity`](types.md#enumencountereventseverity) |  |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterWarnings.GetEditModeWarningInfo

```lua
warningInfo = C_EncounterWarnings.GetEditModeWarningInfo(severity)
```

| Argument | Type | Notes |
|---|---|---|
| `severity` | [`EncounterEventSeverity`](types.md#enumencountereventseverity) |  |

| Returns | Type | Notes |
|---|---|---|
| `warningInfo` | [`EncounterWarningInfo`](#encounterwarninginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterWarnings.GetPlayCustomSoundsWhenHidden

```lua
play = C_EncounterWarnings.GetPlayCustomSoundsWhenHidden()
```

Returns true if custom sound alerts are allowed to play for hidden warning messages.

| Returns | Type | Notes |
|---|---|---|
| `play` | `bool` |  |

### C_EncounterWarnings.GetSoundKitForSeverity

```lua
soundKitID = C_EncounterWarnings.GetSoundKitForSeverity(severity)
```

| Argument | Type | Notes |
|---|---|---|
| `severity` | [`EncounterEventSeverity`](types.md#enumencountereventseverity) |  |

| Returns | Type | Notes |
|---|---|---|
| `soundKitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterWarnings.GetWarningsShown

```lua
shown = C_EncounterWarnings.GetWarningsShown()
```

Returns true if text messages for encounter events are allowed to be shown.

| Returns | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_EncounterWarnings.IsFeatureAvailable

```lua
isAvailable = C_EncounterWarnings.IsFeatureAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_EncounterWarnings.IsFeatureEnabled

```lua
isAvailableAndEnabled = C_EncounterWarnings.IsFeatureEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailableAndEnabled` | `bool` |  |

### C_EncounterWarnings.PlaySound

```lua
soundHandle = C_EncounterWarnings.PlaySound(severity)
```

| Argument | Type | Notes |
|---|---|---|
| `severity` | [`EncounterEventSeverity`](types.md#enumencountereventseverity) |  |

| Returns | Type | Notes |
|---|---|---|
| `soundHandle` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncounterWarnings.SetPlayCustomSoundsWhenHidden

```lua
C_EncounterWarnings.SetPlayCustomSoundsWhenHidden(play)
```

Controls whether custom sound alerts for encounter events are allowed to play for warning messages that are hidden.

| Argument | Type | Notes |
|---|---|---|
| `play` | `bool` | If true, allow playing custom sound alerts. Note that sound alerts will not be played if the encounter warnings feature has been disabled. |

Flags: `SecretArguments=NotAllowed`

### C_EncounterWarnings.SetWarningsShown

```lua
C_EncounterWarnings.SetWarningsShown(shown)
```

Controls whether text messages for encounter events are allowed to be shown.

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` | If false, hides all warning messages in the default UI. |

Flags: `SecretArguments=NotAllowed`

## Types

### EncounterWarningInfo

Structure · from [EncounterWarnings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterWarningsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `text` | `cstring` | `SecretValue` |
| `casterGUID` | `WOWGUID` | `SecretValue` |
| `casterName` | `cstring` | `SecretValue` |
| `targetGUID` | `WOWGUID` | `SecretValue` |
| `targetName` | `cstring` | `SecretValue` |
| `iconFileID` | `number` | `SecretValue` |
| `tooltipSpellID` | `number` | `SecretValue` |
| `isDeadly` | `bool` | `SecretValue` |
| `color` | `colorRGBA` (`ColorMixin`) | `SecretValue` |
| `duration` | `Seconds` |  |
| `severity` | [`EncounterEventSeverity`](types.md#enumencountereventseverity) |  |
| `shouldPlaySound` | `bool` |  |
| `shouldShowChatMessage` | `bool` |  |
| `shouldShowWarning` | `bool` |  |
