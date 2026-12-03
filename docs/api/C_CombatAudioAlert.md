# C_CombatAudioAlert

[API index](README.md)

Namespace · 16 functions on WoW Forever, 16 documented by Blizzard

Blizzard system [CombatAudioAlert](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatAudioAlertDocumentation.lua)

**Functions:** [`AddToKnownTargetingList`](#c_combataudioalertaddtoknowntargetinglist) · [`GetCategoryVoice`](#c_combataudioalertgetcategoryvoice) · [`GetCategoryVolume`](#c_combataudioalertgetcategoryvolume) · [`GetFormatSetting`](#c_combataudioalertgetformatsetting) · [`GetSpeakerSpeed`](#c_combataudioalertgetspeakerspeed) · [`GetSpecSetting`](#c_combataudioalertgetspecsetting) · [`GetThrottle`](#c_combataudioalertgetthrottle) · [`IsEnabled`](#c_combataudioalertisenabled) · [`RemoveFromKnownTargetingList`](#c_combataudioalertremovefromknowntargetinglist) · [`SetCategoryVoice`](#c_combataudioalertsetcategoryvoice) · [`SetCategoryVolume`](#c_combataudioalertsetcategoryvolume) · [`SetFormatSetting`](#c_combataudioalertsetformatsetting) · [`SetSpeakerSpeed`](#c_combataudioalertsetspeakerspeed) · [`SetSpecSetting`](#c_combataudioalertsetspecsetting) · [`SetThrottle`](#c_combataudioalertsetthrottle) · [`SpeakText`](#c_combataudioalertspeaktext)

## Functions

### C_CombatAudioAlert.AddToKnownTargetingList

```lua
added = C_CombatAudioAlert.AddToKnownTargetingList(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `added` | `bool` | `SecretValue` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetCategoryVoice

```lua
voice = C_CombatAudioAlert.GetCategoryVoice(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CombatAudioAlertCategory`](types.md#enumcombataudioalertcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `voice` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetCategoryVolume

```lua
volume = C_CombatAudioAlert.GetCategoryVolume(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CombatAudioAlertCategory`](types.md#enumcombataudioalertcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `volume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetFormatSetting

```lua
formatVal = C_CombatAudioAlert.GetFormatSetting(unit, alertType)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | [`CombatAudioAlertUnit`](types.md#enumcombataudioalertunit) |  |
| `alertType` | [`CombatAudioAlertType`](types.md#enumcombataudioalerttype) |  |

| Returns | Type | Notes |
|---|---|---|
| `formatVal` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetSpeakerSpeed

```lua
speed = C_CombatAudioAlert.GetSpeakerSpeed()
```

| Returns | Type | Notes |
|---|---|---|
| `speed` | `number` |  |

### C_CombatAudioAlert.GetSpecSetting

```lua
value = C_CombatAudioAlert.GetSpecSetting(setting)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`CombatAudioAlertSpecSetting`](types.md#enumcombataudioalertspecsetting) |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.GetThrottle

```lua
throttle = C_CombatAudioAlert.GetThrottle(throttleType)
```

| Argument | Type | Notes |
|---|---|---|
| `throttleType` | [`CombatAudioAlertThrottle`](types.md#enumcombataudioalertthrottle) |  |

| Returns | Type | Notes |
|---|---|---|
| `throttle` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.IsEnabled

```lua
isEnabled = C_CombatAudioAlert.IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_CombatAudioAlert.RemoveFromKnownTargetingList

```lua
removed = C_CombatAudioAlert.RemoveFromKnownTargetingList(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `removed` | `bool` | `SecretValue` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetCategoryVoice

```lua
success = C_CombatAudioAlert.SetCategoryVoice(category, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CombatAudioAlertCategory`](types.md#enumcombataudioalertcategory) |  |
| `newVal` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetCategoryVolume

```lua
success = C_CombatAudioAlert.SetCategoryVolume(category, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CombatAudioAlertCategory`](types.md#enumcombataudioalertcategory) |  |
| `newVal` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetFormatSetting

```lua
success = C_CombatAudioAlert.SetFormatSetting(unit, alertType, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | [`CombatAudioAlertUnit`](types.md#enumcombataudioalertunit) |  |
| `alertType` | [`CombatAudioAlertType`](types.md#enumcombataudioalerttype) |  |
| `newVal` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetSpeakerSpeed

```lua
success = C_CombatAudioAlert.SetSpeakerSpeed(newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `newVal` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetSpecSetting

```lua
success = C_CombatAudioAlert.SetSpecSetting(setting, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`CombatAudioAlertSpecSetting`](types.md#enumcombataudioalertspecsetting) |  |
| `newVal` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SetThrottle

```lua
success = C_CombatAudioAlert.SetThrottle(throttleType, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `throttleType` | [`CombatAudioAlertThrottle`](types.md#enumcombataudioalertthrottle) |  |
| `newVal` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatAudioAlert.SpeakText

```lua
utteranceID = C_CombatAudioAlert.SpeakText(text, category, allowOverlap)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `category` | [`CombatAudioAlertCategory`](types.md#enumcombataudioalertcategory) |  |
| `allowOverlap` | `bool` | default `true` |

| Returns | Type | Notes |
|---|---|---|
| `utteranceID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`
