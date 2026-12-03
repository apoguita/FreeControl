# C_ModelInfo

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [ModelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModelInfoDocumentation.lua)

**Functions:** [`AddActiveModelScene`](#c_modelinfoaddactivemodelscene) · [`AddActiveModelSceneActor`](#c_modelinfoaddactivemodelsceneactor) · [`ClearActiveModelScene`](#c_modelinfoclearactivemodelscene) · [`ClearActiveModelSceneActor`](#c_modelinfoclearactivemodelsceneactor) · [`GetModelSceneActorDisplayInfoByID`](#c_modelinfogetmodelsceneactordisplayinfobyid) · [`GetModelSceneActorInfoByID`](#c_modelinfogetmodelsceneactorinfobyid) · [`GetModelSceneCameraInfoByID`](#c_modelinfogetmodelscenecamerainfobyid) · [`GetModelSceneInfoByID`](#c_modelinfogetmodelsceneinfobyid)

**Events:** [`UI_MODEL_SCENE_INFO_UPDATED`](events-2.md#ui_model_scene_info_updated)

**Types:** [`UIModelSceneActorDisplayInfo`](#uimodelsceneactordisplayinfo) · [`UIModelSceneActorInfo`](#uimodelsceneactorinfo) · [`UIModelSceneCameraInfo`](#uimodelscenecamerainfo)

## Functions

### C_ModelInfo.AddActiveModelScene

```lua
C_ModelInfo.AddActiveModelScene(modelSceneFrame, modelSceneID)
```

This function does nothing in public clients

| Argument | Type | Notes |
|---|---|---|
| `modelSceneFrame` | `ModelSceneFrame` |  |
| `modelSceneID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.AddActiveModelSceneActor

```lua
C_ModelInfo.AddActiveModelSceneActor(modelSceneFrameActor, modelSceneActorID)
```

This function does nothing in public clients

| Argument | Type | Notes |
|---|---|---|
| `modelSceneFrameActor` | `ModelSceneFrameActor` |  |
| `modelSceneActorID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.ClearActiveModelScene

```lua
C_ModelInfo.ClearActiveModelScene(modelSceneFrame)
```

This function does nothing in public clients

| Argument | Type | Notes |
|---|---|---|
| `modelSceneFrame` | `ModelSceneFrame` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.ClearActiveModelSceneActor

```lua
C_ModelInfo.ClearActiveModelSceneActor(modelSceneFrameActor)
```

This function does nothing in public clients

| Argument | Type | Notes |
|---|---|---|
| `modelSceneFrameActor` | `ModelSceneFrameActor` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.GetModelSceneActorDisplayInfoByID

```lua
actorDisplayInfo = C_ModelInfo.GetModelSceneActorDisplayInfoByID(modelActorDisplayID)
```

| Argument | Type | Notes |
|---|---|---|
| `modelActorDisplayID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `actorDisplayInfo` | [`UIModelSceneActorDisplayInfo`](#uimodelsceneactordisplayinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.GetModelSceneActorInfoByID

```lua
actorInfo = C_ModelInfo.GetModelSceneActorInfoByID(modelActorID)
```

| Argument | Type | Notes |
|---|---|---|
| `modelActorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `actorInfo` | [`UIModelSceneActorInfo`](#uimodelsceneactorinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.GetModelSceneCameraInfoByID

```lua
modelSceneCameraInfo = C_ModelInfo.GetModelSceneCameraInfoByID(modelSceneCameraID)
```

| Argument | Type | Notes |
|---|---|---|
| `modelSceneCameraID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `modelSceneCameraInfo` | [`UIModelSceneCameraInfo`](#uimodelscenecamerainfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ModelInfo.GetModelSceneInfoByID

```lua
modelSceneType, modelCameraIDs, modelActorsIDs, flags = C_ModelInfo.GetModelSceneInfoByID(modelSceneID)
```

| Argument | Type | Notes |
|---|---|---|
| `modelSceneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `modelSceneType` | [`ModelSceneType`](types.md#enummodelscenetype) |  |
| `modelCameraIDs` | `table`&lt;`number`&gt; |  |
| `modelActorsIDs` | `table`&lt;`number`&gt; |  |
| `flags` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

## Types

### UIModelSceneActorDisplayInfo

Structure · from [ModelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModelInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `animation` | `number` |  |
| `animationVariation` | `number` |  |
| `animSpeed` | `number` |  |
| `animationKitID` | `number` | nilable |
| `spellVisualKitID` | `number` | nilable |
| `alpha` | `number` |  |
| `scale` | `number` |  |

### UIModelSceneActorInfo

Structure · from [ModelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModelInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `modelActorID` | `number` |  |
| `scriptTag` | `cstring` |  |
| `position` | `vector3` (`Vector3DMixin`) |  |
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |
| `normalizeScaleAggressiveness` | `number` | nilable |
| `useCenterForOriginX` | `bool` |  |
| `useCenterForOriginY` | `bool` |  |
| `useCenterForOriginZ` | `bool` |  |
| `modelActorDisplayID` | `number` | nilable |

### UIModelSceneCameraInfo

Structure · from [ModelInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModelInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `modelSceneCameraID` | `number` |  |
| `scriptTag` | `cstring` |  |
| `cameraType` | `cstring` |  |
| `target` | `vector3` (`Vector3DMixin`) |  |
| `yaw` | `number` |  |
| `pitch` | `number` |  |
| `roll` | `number` |  |
| `zoomDistance` | `number` |  |
| `minZoomDistance` | `number` |  |
| `maxZoomDistance` | `number` |  |
| `zoomedTargetOffset` | `vector3` (`Vector3DMixin`) |  |
| `zoomedYawOffset` | `number` |  |
| `zoomedPitchOffset` | `number` |  |
| `zoomedRollOffset` | `number` |  |
| `flags` | [`ModelSceneSetting`](types.md#enummodelscenesetting) |  |
