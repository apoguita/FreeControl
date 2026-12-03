# C_WarbandScene

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [WarbandSceneInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarbandSceneInfoDocumentation.lua)

**Functions:** [`GetRandomEntryID`](#c_warbandscenegetrandomentryid) · [`GetWarbandSceneEntry`](#c_warbandscenegetwarbandsceneentry) · [`HasWarbandScene`](#c_warbandscenehaswarbandscene) · [`IsFavorite`](#c_warbandsceneisfavorite) · [`SearchWarbandSceneEntries`](#c_warbandscenesearchwarbandsceneentries) · [`SetFavorite`](#c_warbandscenesetfavorite) · [`WarbandScenesAvailable`](#c_warbandscenewarbandscenesavailable)

**Events:** [`NEW_WARBAND_SCENE_ADDED`](events-2.md#new_warband_scene_added) · [`WARBAND_SCENE_FAVORITES_UPDATED`](events-2.md#warband_scene_favorites_updated)

**Types:** [`WarbandSceneEntry`](#warbandsceneentry) · [`WarbandSceneSearchInfo`](#warbandscenesearchinfo)

## Functions

### C_WarbandScene.GetRandomEntryID

```lua
warbandSceneID = C_WarbandScene.GetRandomEntryID()
```

| Returns | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |

### C_WarbandScene.GetWarbandSceneEntry

```lua
warbandSceneEntry = C_WarbandScene.GetWarbandSceneEntry(warbandSceneID)
```

| Argument | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `warbandSceneEntry` | [`WarbandSceneEntry`](#warbandsceneentry) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.HasWarbandScene

```lua
owned = C_WarbandScene.HasWarbandScene(warbandSceneID)
```

| Argument | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `owned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.IsFavorite

```lua
favorite = C_WarbandScene.IsFavorite(warbandSceneID)
```

| Argument | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `favorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.SearchWarbandSceneEntries

```lua
matchingEntryIDs = C_WarbandScene.SearchWarbandSceneEntries(searchParams)
```

| Argument | Type | Notes |
|---|---|---|
| `searchParams` | [`WarbandSceneSearchInfo`](#warbandscenesearchinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `matchingEntryIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.SetFavorite

```lua
C_WarbandScene.SetFavorite(warbandSceneID, favorite)
```

| Argument | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |
| `favorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.WarbandScenesAvailable

```lua
areWarbandScenesAvailable = C_WarbandScene.WarbandScenesAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `areWarbandScenesAvailable` | `bool` |  |

## Types

### WarbandSceneEntry

Structure · from [WarbandSceneInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarbandSceneInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` | default `0` |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `quality` | `number` |  |
| `textureKit` | `textureKit` |  |
| `isFavorite` | `bool` | default `false` |
| `hasFanfare` | `bool` | default `false` |
| `sourceType` | `number` | default `0` |

### WarbandSceneSearchInfo

Structure · from [WarbandSceneInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WarbandSceneInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ownedOnly` | `bool` | default `false` |
| `favoritesOnly` | `bool` | default `false` |
