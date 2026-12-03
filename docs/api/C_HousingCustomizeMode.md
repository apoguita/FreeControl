# C_HousingCustomizeMode

[API index](README.md)

Namespace · 32 functions on WoW Forever, 32 documented by Blizzard

Blizzard system [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua)

**Functions:** [`ApplyDyeToSelectedDecor`](#c_housingcustomizemodeapplydyetoselecteddecor) · [`ApplyPetToSelectedDecor`](#c_housingcustomizemodeapplypettoselecteddecor) · [`ApplyThemeToRoom`](#c_housingcustomizemodeapplythemetoroom) · [`ApplyThemeToSelectedRoomComponent`](#c_housingcustomizemodeapplythemetoselectedroomcomponent) · [`ApplyWallpaperToAllWalls`](#c_housingcustomizemodeapplywallpapertoallwalls) · [`ApplyWallpaperToSelectedRoomComponent`](#c_housingcustomizemodeapplywallpapertoselectedroomcomponent) · [`CancelActiveEditing`](#c_housingcustomizemodecancelactiveediting) · [`ClearDyesForSelectedDecor`](#c_housingcustomizemodecleardyesforselecteddecor) · [`ClearTargetRoomComponent`](#c_housingcustomizemodecleartargetroomcomponent) · [`CommitDyesForSelectedDecor`](#c_housingcustomizemodecommitdyesforselecteddecor) · [`GetHoveredDecorInfo`](#c_housingcustomizemodegethovereddecorinfo) · [`GetHoveredRoomComponentInfo`](#c_housingcustomizemodegethoveredroomcomponentinfo) · [`GetNumDyesToRemoveOnSelectedDecor`](#c_housingcustomizemodegetnumdyestoremoveonselecteddecor) · [`GetNumDyesToSpendOnSelectedDecor`](#c_housingcustomizemodegetnumdyestospendonselecteddecor) · [`GetPreviewDyesOnSelectedDecor`](#c_housingcustomizemodegetpreviewdyesonselecteddecor) · [`GetRecentlyUsedDyes`](#c_housingcustomizemodegetrecentlyuseddyes) · [`GetRecentlyUsedThemeSets`](#c_housingcustomizemodegetrecentlyusedthemesets) · [`GetRecentlyUsedWallpapers`](#c_housingcustomizemodegetrecentlyusedwallpapers) · [`GetSelectedDecorInfo`](#c_housingcustomizemodegetselecteddecorinfo) · [`GetSelectedDecorPetInfo`](#c_housingcustomizemodegetselecteddecorpetinfo) · [`GetSelectedRoomComponentInfo`](#c_housingcustomizemodegetselectedroomcomponentinfo) · [`GetThemeSetInfo`](#c_housingcustomizemodegetthemesetinfo) · [`GetWallpapersForRoomComponentType`](#c_housingcustomizemodegetwallpapersforroomcomponenttype) · [`IsDecorSelected`](#c_housingcustomizemodeisdecorselected) · [`IsHouseExteriorDoorHovered`](#c_housingcustomizemodeishouseexteriordoorhovered) · [`IsHoveringDecor`](#c_housingcustomizemodeishoveringdecor) · [`IsHoveringRoomComponent`](#c_housingcustomizemodeishoveringroomcomponent) · [`IsRoomComponentSelected`](#c_housingcustomizemodeisroomcomponentselected) · [`RoomComponentSupportsVariant`](#c_housingcustomizemoderoomcomponentsupportsvariant) · [`RoomConnectionSupportsDoorType`](#c_housingcustomizemoderoomconnectionsupportsdoortype) · [`SetRoomComponentCeilingType`](#c_housingcustomizemodesetroomcomponentceilingtype) · [`SetRoomComponentDoorType`](#c_housingcustomizemodesetroomcomponentdoortype)

**Events:** [`HOUSING_CUSTOMIZE_MODE_HOVERED_TARGET_CHANGED`](events-1.md#housing_customize_mode_hovered_target_changed) · [`HOUSING_CUSTOMIZE_MODE_SELECTED_TARGET_CHANGED`](events-1.md#housing_customize_mode_selected_target_changed) · [`HOUSING_DECOR_CUSTOMIZATION_CHANGED`](events-1.md#housing_decor_customization_changed) · [`HOUSING_DECOR_DYE_FAILURE`](events-1.md#housing_decor_dye_failure) · [`HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGED`](events-2.md#housing_room_component_customization_changed) · [`HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGE_FAILED`](events-2.md#housing_room_component_customization_change_failed)

**Types:** [`Enum.HousingCustomizeModeTargetType`](#enumhousingcustomizemodetargettype) · [`HousingRoomComponentInstanceInfo`](#housingroomcomponentinstanceinfo) · [`PreviewDyeSlotInfo`](#previewdyeslotinfo) · [`RoomComponentWallpaper`](#roomcomponentwallpaper)

## Functions

### C_HousingCustomizeMode.ApplyDyeToSelectedDecor

```lua
C_HousingCustomizeMode.ApplyDyeToSelectedDecor(dyeSlotID, dyeColorID?)
```

If a dyeable decor is selected, applies a specific dye color in a specific slot as a preview; See CommitDyesForSelectedDecor to actually save applied dye changes

| Argument | Type | Notes |
|---|---|---|
| `dyeSlotID` | `number` |  |
| `dyeColorID` | `number` | optional; If not provided, clears the dye from the specified dye slot, returning that part of the decor asset to its default color |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyPetToSelectedDecor

```lua
C_HousingCustomizeMode.ApplyPetToSelectedDecor(petID?, petBehavior)
```

If a decor is selected that supports pets, applies a specific petID to be shown on that decor

| Argument | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` | optional |
| `petBehavior` | [`HousingPetBehaviorType`](types.md#enumhousingpetbehaviortype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyThemeToRoom

```lua
C_HousingCustomizeMode.ApplyThemeToRoom(themeSetID)
```

Attempt to apply a specific theme set (aka style) to all applicable room components in the current room

| Argument | Type | Notes |
|---|---|---|
| `themeSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyThemeToSelectedRoomComponent

```lua
C_HousingCustomizeMode.ApplyThemeToSelectedRoomComponent(themeSetID)
```

Attempt to apply a specific theme set (aka style) to the currently selected room component only

| Argument | Type | Notes |
|---|---|---|
| `themeSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyWallpaperToAllWalls

```lua
C_HousingCustomizeMode.ApplyWallpaperToAllWalls(roomComponentTextureRecID)
```

Attempt to apply a specific wallpaper (aka material/texture) to all applicable room components in the current room

| Argument | Type | Notes |
|---|---|---|
| `roomComponentTextureRecID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyWallpaperToSelectedRoomComponent

```lua
C_HousingCustomizeMode.ApplyWallpaperToSelectedRoomComponent(roomComponentTextureRecID)
```

Attempt to apply a specific wallpaper (aka material/texture) to the currently selected room component only

| Argument | Type | Notes |
|---|---|---|
| `roomComponentTextureRecID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.CancelActiveEditing

```lua
C_HousingCustomizeMode.CancelActiveEditing()
```

Cancels all in-progress editing of the selected target, which will reset any unapplied customization changes and deselect the active target

### C_HousingCustomizeMode.ClearDyesForSelectedDecor

```lua
C_HousingCustomizeMode.ClearDyesForSelectedDecor()
```

Clears all previewed dye changes on the selected decor; Does not clear any already saved dyes that were previously applied

### C_HousingCustomizeMode.ClearTargetRoomComponent

```lua
C_HousingCustomizeMode.ClearTargetRoomComponent()
```

Deselect the currently selected room component, if there is one

### C_HousingCustomizeMode.CommitDyesForSelectedDecor

```lua
hasChanges = C_HousingCustomizeMode.CommitDyesForSelectedDecor()
```

Attempt to save all previewed dye changes made to the selected decor

| Returns | Type | Notes |
|---|---|---|
| `hasChanges` | `bool` | True if there were any changes to save |

### C_HousingCustomizeMode.GetHoveredDecorInfo

```lua
info? = C_HousingCustomizeMode.GetHoveredDecorInfo()
```

Returns info for the placed decor instance currently being hovered, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingCustomizeMode.GetHoveredRoomComponentInfo

```lua
info? = C_HousingCustomizeMode.GetHoveredRoomComponentInfo()
```

Returns info for the room component currently being hovered, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingRoomComponentInstanceInfo`](#housingroomcomponentinstanceinfo) | nilable |

### C_HousingCustomizeMode.GetNumDyesToRemoveOnSelectedDecor

```lua
numDyesToRemove = C_HousingCustomizeMode.GetNumDyesToRemoveOnSelectedDecor()
```

If a dyeable decor instance is selected, returns how many dye slots would be cleared on applying all currently previewed dye changes

| Returns | Type | Notes |
|---|---|---|
| `numDyesToRemove` | `number` |  |

### C_HousingCustomizeMode.GetNumDyesToSpendOnSelectedDecor

```lua
numDyesToSpend = C_HousingCustomizeMode.GetNumDyesToSpendOnSelectedDecor()
```

If a dyeable decor instance is selected, returns how many dye items would be spent on applying all currently previewed dye changes

| Returns | Type | Notes |
|---|---|---|
| `numDyesToSpend` | `number` |  |

### C_HousingCustomizeMode.GetPreviewDyesOnSelectedDecor

```lua
previewDyes = C_HousingCustomizeMode.GetPreviewDyesOnSelectedDecor()
```

If a dyeable decor instance is selected, returns info structs for each new/changed dye currently being previewed

| Returns | Type | Notes |
|---|---|---|
| `previewDyes` | `table`&lt;[`PreviewDyeSlotInfo`](#previewdyeslotinfo)&gt; |  |

### C_HousingCustomizeMode.GetRecentlyUsedDyes

```lua
recentDyes = C_HousingCustomizeMode.GetRecentlyUsedDyes()
```

Returns a list of ids for the dyes most recently applied by the player, if any

| Returns | Type | Notes |
|---|---|---|
| `recentDyes` | `table`&lt;`number`&gt; |  |

### C_HousingCustomizeMode.GetRecentlyUsedThemeSets

```lua
recentThemeSets = C_HousingCustomizeMode.GetRecentlyUsedThemeSets()
```

Returns a list of ids for the theme sets (aka styles) most recently applied by the player, if any

| Returns | Type | Notes |
|---|---|---|
| `recentThemeSets` | `table`&lt;`number`&gt; |  |

### C_HousingCustomizeMode.GetRecentlyUsedWallpapers

```lua
recentWallpapers = C_HousingCustomizeMode.GetRecentlyUsedWallpapers()
```

Returns a list of ids for the wallpapers most recently applied by the player, if any

| Returns | Type | Notes |
|---|---|---|
| `recentWallpapers` | `table`&lt;`number`&gt; |  |

### C_HousingCustomizeMode.GetSelectedDecorInfo

```lua
info? = C_HousingCustomizeMode.GetSelectedDecorInfo()
```

Returns info for the decor instance that's currently selected, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo`](types-2.md#housingdecorinstanceinfo) | nilable |

### C_HousingCustomizeMode.GetSelectedDecorPetInfo

```lua
petID?, petBehavior = C_HousingCustomizeMode.GetSelectedDecorPetInfo()
```

If a decor is selected that supports pets, gets petID and behavior type from decor

| Returns | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` | nilable |
| `petBehavior` | [`HousingPetBehaviorType`](types.md#enumhousingpetbehaviortype) |  |

### C_HousingCustomizeMode.GetSelectedRoomComponentInfo

```lua
info? = C_HousingCustomizeMode.GetSelectedRoomComponentInfo()
```

Returns info for the currently selected room component, if there is one

| Returns | Type | Notes |
|---|---|---|
| `info` | [`HousingRoomComponentInstanceInfo`](#housingroomcomponentinstanceinfo) | nilable |

### C_HousingCustomizeMode.GetThemeSetInfo

```lua
name? = C_HousingCustomizeMode.GetThemeSetInfo(themeSetID)
```

Returns the name of the specified theme set (aka style) if it exists

| Argument | Type | Notes |
|---|---|---|
| `themeSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.GetWallpapersForRoomComponentType

```lua
availableWallpapers = C_HousingCustomizeMode.GetWallpapersForRoomComponentType(type)
```

Get all wallpapers (aka materials/textures) available for the selected room component type, if any

| Argument | Type | Notes |
|---|---|---|
| `type` | [`HousingRoomComponentType`](types.md#enumhousingroomcomponenttype) |  |

| Returns | Type | Notes |
|---|---|---|
| `availableWallpapers` | `table`&lt;[`RoomComponentWallpaper`](#roomcomponentwallpaper)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.IsDecorSelected

```lua
hasSelectedDecor = C_HousingCustomizeMode.IsDecorSelected()
```

Returns true if a decor instance is currently selected for customization

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedDecor` | `bool` |  |

### C_HousingCustomizeMode.IsHouseExteriorDoorHovered

```lua
isHouseExteriorDoorHovered = C_HousingCustomizeMode.IsHouseExteriorDoorHovered()
```

Returns true if the entry door of the house's exterior is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHouseExteriorDoorHovered` | `bool` |  |

### C_HousingCustomizeMode.IsHoveringDecor

```lua
isHoveringDecor = C_HousingCustomizeMode.IsHoveringDecor()
```

Returns true if a placed decor instance is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingCustomizeMode.IsHoveringRoomComponent

```lua
isHovering = C_HousingCustomizeMode.IsHoveringRoomComponent()
```

Returns true if a room component is currently being hovered

| Returns | Type | Notes |
|---|---|---|
| `isHovering` | `bool` |  |

### C_HousingCustomizeMode.IsRoomComponentSelected

```lua
hasSelectedComponent = C_HousingCustomizeMode.IsRoomComponentSelected()
```

Returns true if a room component is currently selected for customization

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedComponent` | `bool` |  |

### C_HousingCustomizeMode.RoomComponentSupportsVariant

```lua
variantSupported = C_HousingCustomizeMode.RoomComponentSupportsVariant(componentID, variant)
```

Check whether a specific room component supports a particular variant; What kind of id or enum 'variant' equates to is complicated, as it depends on the component type

| Argument | Type | Notes |
|---|---|---|
| `componentID` | `number` |  |
| `variant` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `variantSupported` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.RoomConnectionSupportsDoorType

```lua
doorTypeSupported = C_HousingCustomizeMode.RoomConnectionSupportsDoorType(roomGUID, componentID, newDoortype)
```

Check whether a specific room component, within a specific room, supports a particular doorType

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `newDoortype` | [`HousingRoomComponentDoorType`](types.md#enumhousingroomcomponentdoortype) |  |

| Returns | Type | Notes |
|---|---|---|
| `doorTypeSupported` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.SetRoomComponentCeilingType

```lua
C_HousingCustomizeMode.SetRoomComponentCeilingType(roomGUID, componentID, ceilingType)
```

Attempt to set a specific ceiling component, within a specific room, to a specific new ceiling type

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `ceilingType` | [`HousingRoomComponentCeilingType`](types.md#enumhousingroomcomponentceilingtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.SetRoomComponentDoorType

```lua
C_HousingCustomizeMode.SetRoomComponentDoorType(roomGUID, componentID, newDoortype)
```

Attempt to set a specific door component, within a specific room, to a specific new door type

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `newDoortype` | [`HousingRoomComponentDoorType`](types.md#enumhousingroomcomponentdoortype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.HousingCustomizeModeTargetType

Enumeration · from [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Decor` | `1` |  |
| `RoomComponent` | `2` |  |
| `ExteriorHouse` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### HousingRoomComponentInstanceInfo

Structure · from [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `type` | [`HousingRoomComponentType`](types.md#enumhousingroomcomponenttype) |  |
| `componentID` | `number` |  |
| `canBeCustomized` | `bool` |  |
| `currentThemeSet` | `number` | nilable |
| `availableThemeSets` | `table`&lt;`number`&gt; |  |
| `currentWallpaper` | `number` | nilable |
| `currentRoomComponentTextureRecID` | `number` | nilable |
| `ceilingType` | [`HousingRoomComponentCeilingType`](types.md#enumhousingroomcomponentceilingtype) |  |
| `doorType` | [`HousingRoomComponentDoorType`](types.md#enumhousingroomcomponentdoortype) |  |

### PreviewDyeSlotInfo

Structure · from [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `dyeColorID` | `number` |  |
| `dyeSlotID` | `number` |  |

### RoomComponentWallpaper

Structure · from [HousingCustomizeModeUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingCustomizeModeUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `roomComponentTextureRecID` | `number` |  |
