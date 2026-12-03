# C_Sound

[API index](README.md)

Namespace · 6 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [Sound](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoundDocumentation.lua)

**Functions:** [`GetSoundScaledVolume`](#c_soundgetsoundscaledvolume) · [`IsPlaying`](#c_soundisplaying) · [`PlayItemSound`](#c_soundplayitemsound) · [`PlaySound`](#c_soundplaysound) · [`PlaySoundWithOptions`](#c_soundplaysoundwithoptions) · [`PlayVocalErrorSound`](#c_soundplayvocalerrorsound)

**Events:** [`SOUNDKIT_FINISHED`](events-2.md#soundkit_finished) · [`SOUND_DEVICE_UPDATE`](events-2.md#sound_device_update)

**Types:** [`PlaySoundParams`](#playsoundparams) · [`PlaySoundResult`](#playsoundresult)

## Functions

### C_Sound.GetSoundScaledVolume

```lua
scaledVolume = C_Sound.GetSoundScaledVolume(soundHandle)
```

| Argument | Type | Notes |
|---|---|---|
| `soundHandle` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `scaledVolume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Sound.IsPlaying

```lua
isPlaying = C_Sound.IsPlaying(soundHandle)
```

| Argument | Type | Notes |
|---|---|---|
| `soundHandle` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPlaying` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Sound.PlayItemSound

```lua
C_Sound.PlayItemSound(soundType, itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `soundType` | `ItemSoundType` |  |
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Sound.PlaySound

```lua
success, soundHandle = C_Sound.PlaySound(soundKitID, uiSoundSubType, forceNoDuplicates, runFinishCallback, overridePriority?, volumeOverride?)
```

| Argument | Type | Notes |
|---|---|---|
| `soundKitID` | `number` |  |
| `uiSoundSubType` | `UISoundSubType` | default `"g_defaultSI3UISoundSubTypeForLua"` |
| `forceNoDuplicates` | `bool` | default `false` |
| `runFinishCallback` | `bool` | default `false` |
| `overridePriority` | `number` | optional |
| `volumeOverride` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `soundHandle` | `SoundHandle` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Sound.PlaySoundWithOptions

```lua
success, soundHandle = C_Sound.PlaySoundWithOptions(params)
```

| Argument | Type | Notes |
|---|---|---|
| `params` | [`PlaySoundParams`](#playsoundparams) |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `soundHandle` | `SoundHandle` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Sound.PlayVocalErrorSound

```lua
C_Sound.PlayVocalErrorSound(vocalErrorSoundID)
```

| Argument | Type | Notes |
|---|---|---|
| `vocalErrorSoundID` | `Vocalerrorsounds` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### PlaySoundParams

Structure · from [Sound](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoundDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `soundKitID` | `number` |  |
| `uiSoundSubType` | `UISoundSubType` | default `"g_defaultSI3UISoundSubTypeForLua"` |
| `forceNoDuplicates` | `bool` | default `false` |
| `runFinishCallback` | `bool` | default `false` |
| `overridePriority` | `number` | nilable |
| `volumeOverride` | `number` | nilable |

### PlaySoundResult

Structure · from [Sound](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SoundDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `soundHandle` | `SoundHandle` |  |
