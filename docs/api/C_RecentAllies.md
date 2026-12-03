# C_RecentAllies

[API index](README.md)

Namespace · 15 functions on WoW Forever, 15 documented by Blizzard

Blizzard system [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua)

**Functions:** [`CanSetRecentAllyNote`](#c_recentalliescansetrecentallynote) · [`GetRecentAllies`](#c_recentalliesgetrecentallies) · [`GetRecentAllyByFullName`](#c_recentalliesgetrecentallybyfullname) · [`GetRecentAllyByGUID`](#c_recentalliesgetrecentallybyguid) · [`IsInteractionCategoryFilterSupportedForCurrentGameType`](#c_recentalliesisinteractioncategoryfiltersupportedforcurrentgametype) · [`IsRecentAllyByFullName`](#c_recentalliesisrecentallybyfullname) · [`IsRecentAllyByGUID`](#c_recentalliesisrecentallybyguid) · [`IsRecentAllyDataReady`](#c_recentalliesisrecentallydataready) · [`IsRecentAllyPinned`](#c_recentalliesisrecentallypinned) · [`IsSystemEnabled`](#c_recentalliesissystemenabled) · [`IsSystemSupported`](#c_recentalliesissystemsupported) · [`SearchRecentAllies`](#c_recentalliessearchrecentallies) · [`SetRecentAllyNote`](#c_recentalliessetrecentallynote) · [`SetRecentAllyPinned`](#c_recentalliessetrecentallypinned) · [`TryRequestRecentAlliesData`](#c_recentalliestryrequestrecentalliesdata)

**Events:** [`LET_RECENT_ALLIES_SEE_LOCATION_SETTING_UPDATED`](events-2.md#let_recent_allies_see_location_setting_updated) · [`RECENT_ALLIES_CACHE_UPDATE`](events-2.md#recent_allies_cache_update) · [`RECENT_ALLIES_DATA_READY`](events-2.md#recent_allies_data_ready) · [`RECENT_ALLIES_SYSTEM_STATUS_UPDATED`](events-2.md#recent_allies_system_status_updated) · [`RECENT_ALLY_DATA_UPDATED`](events-2.md#recent_ally_data_updated)

**Types:** [`RecentAlliesSearchInfo`](#recentalliessearchinfo) · [`RecentAllyCharacterData`](#recentallycharacterdata) · [`RecentAllyData`](#recentallydata) · [`RecentAllyInteraction`](#recentallyinteraction) · [`RecentAllyInteractionContextData`](#recentallyinteractioncontextdata) · [`RecentAllyInteractionData`](#recentallyinteractiondata) · [`RecentAllyStateData`](#recentallystatedata)

## Functions

### C_RecentAllies.CanSetRecentAllyNote

```lua
canSetNote = C_RecentAllies.CanSetRecentAllyNote(characterGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `canSetNote` | `bool` |  |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.GetRecentAllies

```lua
recentAlliesData = C_RecentAllies.GetRecentAllies()
```

| Returns | Type | Notes |
|---|---|---|
| `recentAlliesData` | `table`&lt;[`RecentAllyData`](#recentallydata)&gt; |  |

Flags: `RequiresRecentAllies`

### C_RecentAllies.GetRecentAllyByFullName

```lua
recentAllyData? = C_RecentAllies.GetRecentAllyByFullName(fullCharacterName)
```

| Argument | Type | Notes |
|---|---|---|
| `fullCharacterName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `recentAllyData` | [`RecentAllyData`](#recentallydata) | nilable |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.GetRecentAllyByGUID

```lua
recentAllyData? = C_RecentAllies.GetRecentAllyByGUID(characterGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `recentAllyData` | [`RecentAllyData`](#recentallydata) | nilable |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsInteractionCategoryFilterSupportedForCurrentGameType

```lua
isInteractionCategoryFilterSupportedForCurrentGameType = C_RecentAllies.IsInteractionCategoryFilterSupportedForCurrentGameType(interactionCategoryFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `interactionCategoryFilter` | [`RecentAlliesInteractionCategoryFilter`](types.md#enumrecentalliesinteractioncategoryfilter) |  |

| Returns | Type | Notes |
|---|---|---|
| `isInteractionCategoryFilterSupportedForCurrentGameType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsRecentAllyByFullName

```lua
isRecentAlly = C_RecentAllies.IsRecentAllyByFullName(fullCharacterName)
```

| Argument | Type | Notes |
|---|---|---|
| `fullCharacterName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRecentAlly` | `bool` |  |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsRecentAllyByGUID

```lua
isRecentAlly = C_RecentAllies.IsRecentAllyByGUID(characterGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRecentAlly` | `bool` |  |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsRecentAllyDataReady

```lua
isReady = C_RecentAllies.IsRecentAllyDataReady()
```

| Returns | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

Flags: `RequiresRecentAllies`

### C_RecentAllies.IsRecentAllyPinned

```lua
isPinned = C_RecentAllies.IsRecentAllyPinned(characterGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPinned` | `bool` |  |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.IsSystemEnabled

```lua
isRecentAllySystemEnabled = C_RecentAllies.IsSystemEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isRecentAllySystemEnabled` | `bool` |  |

### C_RecentAllies.IsSystemSupported

```lua
isRecentAllySystemSupported = C_RecentAllies.IsSystemSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isRecentAllySystemSupported` | `bool` |  |

### C_RecentAllies.SearchRecentAllies

```lua
recentAlliesData = C_RecentAllies.SearchRecentAllies(searchInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `searchInfo` | [`RecentAlliesSearchInfo`](#recentalliessearchinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `recentAlliesData` | `table`&lt;[`RecentAllyData`](#recentallydata)&gt; |  |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.SetRecentAllyNote

```lua
C_RecentAllies.SetRecentAllyNote(characterGUID, note)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |
| `note` | `cstring` |  |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.SetRecentAllyPinned

```lua
C_RecentAllies.SetRecentAllyPinned(characterGUID, isPinned)
```

| Argument | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |
| `isPinned` | `bool` |  |

Flags: `RequiresRecentAllies` `SecretArguments=AllowedWhenUntainted`

### C_RecentAllies.TryRequestRecentAlliesData

```lua
C_RecentAllies.TryRequestRecentAlliesData()
```

Flags: `RequiresRecentAllies` `HasRestrictions`

## Types

### RecentAlliesSearchInfo

Structure · from [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `searchText` | `string` |  |
| `isOnline` | `bool` |  |
| `isDND` | `bool` |  |
| `isAFK` | `bool` |  |
| `isOffline` | `bool` |  |
| `interactionCategoryFilters` | `table`&lt;[`RecentAlliesInteractionCategoryFilter`](types.md#enumrecentalliesinteractioncategoryfilter)&gt; |  |

### RecentAllyCharacterData

Structure · from [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `name` | `string` |  |
| `fullName` | `string` |  |
| `realmName` | `string` |  |
| `level` | `number` |  |
| `classID` | `number` |  |
| `raceID` | `number` |  |
| `sex` | [`UnitSex`](types-2.md#enumunitsex) |  |

### RecentAllyData

Structure · from [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `stateData` | [`RecentAllyStateData`](#recentallystatedata) |  |
| `characterData` | [`RecentAllyCharacterData`](#recentallycharacterdata) |  |
| `interactionData` | [`RecentAllyInteractionData`](#recentallyinteractiondata) |  |

### RecentAllyInteraction

Structure · from [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | [`RolodexType`](types-2.md#enumrolodextype) |  |
| `description` | `cstring` |  |
| `timestamp` | `time_t` |  |
| `contextData` | [`RecentAllyInteractionContextData`](#recentallyinteractioncontextdata) |  |

### RecentAllyInteractionContextData

Structure · from [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` | nilable |
| `locationName` | `cstring` | nilable |
| `activityDifficultyID` | `number` | nilable |
| `activityDifficultyLevel` | `number` | nilable |

### RecentAllyInteractionData

Structure · from [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `interactions` | `table`&lt;[`RecentAllyInteraction`](#recentallyinteraction)&gt; |  |
| `note` | `string` | nilable |

### RecentAllyStateData

Structure · from [RecentAllies](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RecentAlliesDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isOnline` | `bool` |  |
| `isDND` | `bool` |  |
| `isAFK` | `bool` |  |
| `isConvertedLegacyFriend` | `bool` |  |
| `pinExpirationDate` | `time_t` | nilable |
| `friendRequestSentThisSession` | `bool` |  |
| `currentLocation` | `string` | nilable |
