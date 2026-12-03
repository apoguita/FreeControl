# C_SuperTrack

[API index](README.md)

Namespace · 20 functions on WoW Forever, 20 documented by Blizzard

Blizzard system [SuperTrackManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SuperTrackManagerDocumentation.lua)

**Functions:** [`ClearAllSuperTracked`](#c_supertrackclearallsupertracked) · [`ClearSuperTrackedContent`](#c_supertrackclearsupertrackedcontent) · [`ClearSuperTrackedMapPin`](#c_supertrackclearsupertrackedmappin) · [`GetHighestPrioritySuperTrackingType`](#c_supertrackgethighestprioritysupertrackingtype) · [`GetSuperTrackedContent`](#c_supertrackgetsupertrackedcontent) · [`GetSuperTrackedItemName`](#c_supertrackgetsupertrackeditemname) · [`GetSuperTrackedMapPin`](#c_supertrackgetsupertrackedmappin) · [`GetSuperTrackedQuestID`](#c_supertrackgetsupertrackedquestid) · [`GetSuperTrackedVignette`](#c_supertrackgetsupertrackedvignette) · [`IsSuperTrackingAnything`](#c_supertrackissupertrackinganything) · [`IsSuperTrackingContent`](#c_supertrackissupertrackingcontent) · [`IsSuperTrackingCorpse`](#c_supertrackissupertrackingcorpse) · [`IsSuperTrackingMapPin`](#c_supertrackissupertrackingmappin) · [`IsSuperTrackingQuest`](#c_supertrackissupertrackingquest) · [`IsSuperTrackingUserWaypoint`](#c_supertrackissupertrackinguserwaypoint) · [`SetSuperTrackedContent`](#c_supertracksetsupertrackedcontent) · [`SetSuperTrackedMapPin`](#c_supertracksetsupertrackedmappin) · [`SetSuperTrackedQuestID`](#c_supertracksetsupertrackedquestid) · [`SetSuperTrackedUserWaypoint`](#c_supertracksetsupertrackeduserwaypoint) · [`SetSuperTrackedVignette`](#c_supertracksetsupertrackedvignette)

**Events:** [`SUPER_TRACKING_CHANGED`](events-2.md#super_tracking_changed) · [`SUPER_TRACKING_PATH_UPDATED`](events-2.md#super_tracking_path_updated)

## Functions

### C_SuperTrack.ClearAllSuperTracked

```lua
C_SuperTrack.ClearAllSuperTracked()
```

### C_SuperTrack.ClearSuperTrackedContent

```lua
C_SuperTrack.ClearSuperTrackedContent()
```

### C_SuperTrack.ClearSuperTrackedMapPin

```lua
C_SuperTrack.ClearSuperTrackedMapPin()
```

### C_SuperTrack.GetHighestPrioritySuperTrackingType

```lua
type? = C_SuperTrack.GetHighestPrioritySuperTrackingType()
```

| Returns | Type | Notes |
|---|---|---|
| `type` | [`SuperTrackingType`](types-2.md#enumsupertrackingtype) | nilable |

### C_SuperTrack.GetSuperTrackedContent

```lua
trackableType, trackableID = C_SuperTrack.GetSuperTrackedContent()
```

| Returns | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `trackableID` | `number` |  |

Flags: `MayReturnNothing`

### C_SuperTrack.GetSuperTrackedItemName

```lua
name, description = C_SuperTrack.GetSuperTrackedItemName()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |

Flags: `MayReturnNothing`

### C_SuperTrack.GetSuperTrackedMapPin

```lua
type, typeID = C_SuperTrack.GetSuperTrackedMapPin()
```

| Returns | Type | Notes |
|---|---|---|
| `type` | [`SuperTrackingMapPinType`](types-2.md#enumsupertrackingmappintype) |  |
| `typeID` | `number` |  |

Flags: `MayReturnNothing`

### C_SuperTrack.GetSuperTrackedQuestID

```lua
questID? = C_SuperTrack.GetSuperTrackedQuestID()
```

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` | nilable |

### C_SuperTrack.GetSuperTrackedVignette

```lua
vignetteGUID? = C_SuperTrack.GetSuperTrackedVignette()
```

| Returns | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` | nilable |

### C_SuperTrack.IsSuperTrackingAnything

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingAnything()
```

| Returns | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingContent

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingContent()
```

| Returns | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingCorpse

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingCorpse()
```

| Returns | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingMapPin

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingMapPin()
```

| Returns | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingQuest

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingQuest()
```

| Returns | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingUserWaypoint

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingUserWaypoint()
```

| Returns | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.SetSuperTrackedContent

```lua
C_SuperTrack.SetSuperTrackedContent(trackableType, trackableID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](types.md#enumcontenttrackingtype) |  |
| `trackableID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SuperTrack.SetSuperTrackedMapPin

```lua
C_SuperTrack.SetSuperTrackedMapPin(type, typeID)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`SuperTrackingMapPinType`](types-2.md#enumsupertrackingmappintype) |  |
| `typeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SuperTrack.SetSuperTrackedQuestID

```lua
C_SuperTrack.SetSuperTrackedQuestID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SuperTrack.SetSuperTrackedUserWaypoint

```lua
C_SuperTrack.SetSuperTrackedUserWaypoint(superTracked)
```

| Argument | Type | Notes |
|---|---|---|
| `superTracked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SuperTrack.SetSuperTrackedVignette

```lua
C_SuperTrack.SetSuperTrackedVignette(vignetteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
