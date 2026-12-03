# C_TTSSettings

[API index](README.md)

Namespace · 19 functions on WoW Forever, 19 documented by Blizzard

Blizzard system [TTSSettings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TTSSettingsDocumentation.lua)

**Functions:** [`GetChannelEnabled`](#c_ttssettingsgetchannelenabled) · [`GetCharacterSettingsSaved`](#c_ttssettingsgetcharactersettingssaved) · [`GetChatTypeEnabled`](#c_ttssettingsgetchattypeenabled) · [`GetSetting`](#c_ttssettingsgetsetting) · [`GetSpeechRate`](#c_ttssettingsgetspeechrate) · [`GetSpeechVolume`](#c_ttssettingsgetspeechvolume) · [`GetVoiceOptionID`](#c_ttssettingsgetvoiceoptionid) · [`GetVoiceOptionName`](#c_ttssettingsgetvoiceoptionname) · [`MarkCharacterSettingsSaved`](#c_ttssettingsmarkcharactersettingssaved) · [`SetChannelEnabled`](#c_ttssettingssetchannelenabled) · [`SetChannelKeyEnabled`](#c_ttssettingssetchannelkeyenabled) · [`SetChatTypeEnabled`](#c_ttssettingssetchattypeenabled) · [`SetDefaultSettings`](#c_ttssettingssetdefaultsettings) · [`SetSetting`](#c_ttssettingssetsetting) · [`SetSpeechRate`](#c_ttssettingssetspeechrate) · [`SetSpeechVolume`](#c_ttssettingssetspeechvolume) · [`SetVoiceOption`](#c_ttssettingssetvoiceoption) · [`SetVoiceOptionName`](#c_ttssettingssetvoiceoptionname) · [`ShouldOverrideMessage`](#c_ttssettingsshouldoverridemessage)

## Functions

### C_TTSSettings.GetChannelEnabled

```lua
enabled = C_TTSSettings.GetChannelEnabled(channelInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `channelInfo` | [`ChatChannelInfo`](types.md#chatchannelinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.GetCharacterSettingsSaved

```lua
settingsBeenSaved = C_TTSSettings.GetCharacterSettingsSaved()
```

| Returns | Type | Notes |
|---|---|---|
| `settingsBeenSaved` | `bool` |  |

### C_TTSSettings.GetChatTypeEnabled

```lua
enabled = C_TTSSettings.GetChatTypeEnabled(chatName)
```

| Argument | Type | Notes |
|---|---|---|
| `chatName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.GetSetting

```lua
enabled = C_TTSSettings.GetSetting(setting)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`TtsBoolSetting`](types-2.md#enumttsboolsetting) |  |

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.GetSpeechRate

```lua
rate = C_TTSSettings.GetSpeechRate()
```

| Returns | Type | Notes |
|---|---|---|
| `rate` | `number` |  |

### C_TTSSettings.GetSpeechVolume

```lua
volume = C_TTSSettings.GetSpeechVolume()
```

| Returns | Type | Notes |
|---|---|---|
| `volume` | `number` |  |

### C_TTSSettings.GetVoiceOptionID

```lua
voiceID = C_TTSSettings.GetVoiceOptionID(voiceType)
```

| Argument | Type | Notes |
|---|---|---|
| `voiceType` | [`TtsVoiceType`](types-2.md#enumttsvoicetype) |  |

| Returns | Type | Notes |
|---|---|---|
| `voiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.GetVoiceOptionName

```lua
voiceName = C_TTSSettings.GetVoiceOptionName(voiceType)
```

| Argument | Type | Notes |
|---|---|---|
| `voiceType` | [`TtsVoiceType`](types-2.md#enumttsvoicetype) |  |

| Returns | Type | Notes |
|---|---|---|
| `voiceName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.MarkCharacterSettingsSaved

```lua
C_TTSSettings.MarkCharacterSettingsSaved()
```

### C_TTSSettings.SetChannelEnabled

```lua
C_TTSSettings.SetChannelEnabled(channelInfo, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `channelInfo` | [`ChatChannelInfo`](types.md#chatchannelinfo) |  |
| `newVal` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetChannelKeyEnabled

```lua
C_TTSSettings.SetChannelKeyEnabled(channelKey, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `channelKey` | `string` |  |
| `newVal` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetChatTypeEnabled

```lua
C_TTSSettings.SetChatTypeEnabled(chatName, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `chatName` | `cstring` |  |
| `newVal` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetDefaultSettings

```lua
C_TTSSettings.SetDefaultSettings()
```

### C_TTSSettings.SetSetting

```lua
C_TTSSettings.SetSetting(setting, newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`TtsBoolSetting`](types-2.md#enumttsboolsetting) |  |
| `newVal` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetSpeechRate

```lua
C_TTSSettings.SetSpeechRate(newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `newVal` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetSpeechVolume

```lua
C_TTSSettings.SetSpeechVolume(newVal)
```

| Argument | Type | Notes |
|---|---|---|
| `newVal` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetVoiceOption

```lua
C_TTSSettings.SetVoiceOption(voiceType, voiceID)
```

| Argument | Type | Notes |
|---|---|---|
| `voiceType` | [`TtsVoiceType`](types-2.md#enumttsvoicetype) |  |
| `voiceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.SetVoiceOptionName

```lua
C_TTSSettings.SetVoiceOptionName(voiceType, voiceName)
```

| Argument | Type | Notes |
|---|---|---|
| `voiceType` | [`TtsVoiceType`](types-2.md#enumttsvoicetype) |  |
| `voiceName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TTSSettings.ShouldOverrideMessage

```lua
overrideMessage = C_TTSSettings.ShouldOverrideMessage(language, messageText)
```

| Argument | Type | Notes |
|---|---|---|
| `language` | `number` |  |
| `messageText` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `overrideMessage` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
