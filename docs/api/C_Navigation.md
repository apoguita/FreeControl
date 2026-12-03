# C_Navigation

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [InGameNavigation](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InGameNavigationDocumentation.lua)

**Functions:** [`GetDistance`](#c_navigationgetdistance) · [`GetFrame`](#c_navigationgetframe) · [`GetNearestPartyMemberToken`](#c_navigationgetnearestpartymembertoken) · [`GetNextWaypointForMap`](#c_navigationgetnextwaypointformap) · [`GetTargetState`](#c_navigationgettargetstate) · [`HasValidScreenPosition`](#c_navigationhasvalidscreenposition) · [`WasClampedToScreen`](#c_navigationwasclampedtoscreen)

**Events:** [`NAVIGATION_DESTINATION_REACHED`](events-2.md#navigation_destination_reached) · [`NAVIGATION_FRAME_CREATED`](events-2.md#navigation_frame_created) · [`NAVIGATION_FRAME_DESTROYED`](events-2.md#navigation_frame_destroyed)

**Types:** [`Enum.NavigationState`](#enumnavigationstate)

## Functions

### C_Navigation.GetDistance

```lua
distance = C_Navigation.GetDistance()
```

| Returns | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

### C_Navigation.GetFrame

```lua
frame? = C_Navigation.GetFrame()
```

| Returns | Type | Notes |
|---|---|---|
| `frame` | `ScriptRegion` | nilable |

### C_Navigation.GetNearestPartyMemberToken

```lua
unitToken = C_Navigation.GetNearestPartyMemberToken()
```

| Returns | Type | Notes |
|---|---|---|
| `unitToken` | `cstring` |  |

Flags: `HasRestrictions`

### C_Navigation.GetNextWaypointForMap

```lua
x, y, waypointDescription = C_Navigation.GetNextWaypointForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `waypointDescription` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Navigation.GetTargetState

```lua
state = C_Navigation.GetTargetState()
```

| Returns | Type | Notes |
|---|---|---|
| `state` | [`NavigationState`](#enumnavigationstate) |  |

### C_Navigation.HasValidScreenPosition

```lua
hasValidScreenPosition = C_Navigation.HasValidScreenPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `hasValidScreenPosition` | `bool` |  |

### C_Navigation.WasClampedToScreen

```lua
wasClamped = C_Navigation.WasClampedToScreen()
```

| Returns | Type | Notes |
|---|---|---|
| `wasClamped` | `bool` |  |

## Types

### Enum.NavigationState

Enumeration · from [InGameNavigation](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InGameNavigationDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Invalid` | `0` |  |
| `Occluded` | `1` |  |
| `InRange` | `2` |  |
| `Disabled` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3
