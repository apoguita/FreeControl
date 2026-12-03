# C_PartyPose

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [PartyPose](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyPoseUIDocumentation.lua)

**Functions:** [`ExtraAction`](#c_partyposeextraaction) · [`GetPartyPoseInfoByID`](#c_partyposegetpartyposeinfobyid) · [`GetPartyPoseInfoByMapID`](#c_partyposegetpartyposeinfobymapid) · [`HasExtraAction`](#c_partyposehasextraaction)

**Events:** [`SHOW_PARTY_POSE_UI`](events-2.md#show_party_pose_ui)

**Types:** [`PartyPoseInfo`](#partyposeinfo)

## Functions

### C_PartyPose.ExtraAction

```lua
C_PartyPose.ExtraAction(partyPoseID)
```

| Argument | Type | Notes |
|---|---|---|
| `partyPoseID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyPose.GetPartyPoseInfoByID

```lua
info = C_PartyPose.GetPartyPoseInfoByID(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PartyPoseInfo`](#partyposeinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PartyPose.GetPartyPoseInfoByMapID

```lua
info = C_PartyPose.GetPartyPoseInfoByMapID(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PartyPoseInfo`](#partyposeinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PartyPose.HasExtraAction

```lua
hasExtraAction = C_PartyPose.HasExtraAction(partyPoseID)
```

| Argument | Type | Notes |
|---|---|---|
| `partyPoseID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasExtraAction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### PartyPoseInfo

Structure · from [PartyPose](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyPoseUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `partyPoseID` | `number` |  |
| `mapID` | `number` |  |
| `widgetSetID` | `number` | nilable |
| `victoryModelSceneID` | `number` |  |
| `defeatModelSceneID` | `number` |  |
| `victorySoundKitID` | `number` |  |
| `defeatSoundKitID` | `number` |  |
| `uiTextureKit` | `textureKit` | nilable |
| `titleText` | `string` | nilable |
| `extraButtonText` | `string` | nilable |
| `flags` | [`PartyPoseFlags`](types.md#enumpartyposeflags) |  |
