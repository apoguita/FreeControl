# C_ScriptedAnimations

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [ScriptedAnimations](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScriptedAnimationsDocumentation.lua)

**Functions:** [`GetAllScriptedAnimationEffects`](#c_scriptedanimationsgetallscriptedanimationeffects)

**Events:** [`SCRIPTED_ANIMATIONS_UPDATE`](events-2.md#scripted_animations_update)

**Types:** [`Enum.ScriptedAnimationBehavior`](#enumscriptedanimationbehavior) · [`Enum.ScriptedAnimationFlags`](#enumscriptedanimationflags) · [`Enum.ScriptedAnimationTrajectory`](#enumscriptedanimationtrajectory) · [`ScriptedAnimationEffect`](#scriptedanimationeffect)

## Functions

### C_ScriptedAnimations.GetAllScriptedAnimationEffects

```lua
scriptedAnimationEffects = C_ScriptedAnimations.GetAllScriptedAnimationEffects()
```

| Returns | Type | Notes |
|---|---|---|
| `scriptedAnimationEffects` | `table`&lt;[`ScriptedAnimationEffect`](#scriptedanimationeffect)&gt; |  |

## Types

### Enum.ScriptedAnimationBehavior

Enumeration · from [ScriptedAnimations](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScriptedAnimationsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `TargetShake` | `1` |  |
| `TargetKnockBack` | `2` |  |
| `SourceRecoil` | `3` |  |
| `SourceCollideWithTarget` | `4` |  |
| `UIParentShake` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.ScriptedAnimationFlags

Enumeration · from [ScriptedAnimations](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScriptedAnimationsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `UseTargetAsSource` | `1` |  |

NumValues 1, MinValue 1, MaxValue 1

### Enum.ScriptedAnimationTrajectory

Enumeration · from [ScriptedAnimations](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScriptedAnimationsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `AtSource` | `0` |  |
| `AtTarget` | `1` |  |
| `Straight` | `2` |  |
| `CurveLeft` | `3` |  |
| `CurveRight` | `4` |  |
| `CurveRandom` | `5` |  |
| `HalfwayBetween` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### ScriptedAnimationEffect

Structure · from [ScriptedAnimations](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScriptedAnimationsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `visual` | `fileID` |  |
| `visualScale` | `number` |  |
| `duration` | `number` |  |
| `trajectory` | [`ScriptedAnimationTrajectory`](#enumscriptedanimationtrajectory) |  |
| `yawRadians` | `number` |  |
| `pitchRadians` | `number` |  |
| `rollRadians` | `number` |  |
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |
| `offsetZ` | `number` |  |
| `animation` | `number` |  |
| `animationSpeed` | `number` |  |
| `alpha` | `number` |  |
| `useTargetAsSource` | `bool` |  |
| `startBehavior` | [`ScriptedAnimationBehavior`](#enumscriptedanimationbehavior) | nilable |
| `startSoundKitID` | `number` | nilable |
| `finishEffectID` | `number` | nilable |
| `finishBehavior` | [`ScriptedAnimationBehavior`](#enumscriptedanimationbehavior) | nilable |
| `finishSoundKitID` | `number` | nilable |
| `startAlphaFade` | `number` | nilable |
| `startAlphaFadeDuration` | `number` | nilable |
| `endAlphaFade` | `number` | nilable |
| `endAlphaFadeDuration` | `number` | nilable |
| `animationStartOffset` | `number` | nilable |
| `loopingSoundKitID` | `number` | nilable |
| `particleOverrideScale` | `number` | nilable |
