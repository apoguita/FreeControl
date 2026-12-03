# C_HouseExterior

[API index](README.md)

Namespace · 23 functions on WoW Forever, 20 documented by Blizzard

Blizzard system [HouseExteriorUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HouseExteriorUIDocumentation.lua)

**Functions:** [`CancelActiveExteriorEditing`](#c_houseexteriorcancelactiveexteriorediting) · [`GetCoreFixtureOptionsInfo`](#c_houseexteriorgetcorefixtureoptionsinfo) · [`GetCurrentHouseExteriorSize`](#c_houseexteriorgetcurrenthouseexteriorsize) · [`GetCurrentHouseExteriorType`](#c_houseexteriorgetcurrenthouseexteriortype) · [`GetFixtureDebugInfoForGUID`](#c_houseexteriorgetfixturedebuginfoforguid) · [`GetHouseExteriorSizeOptions`](#c_houseexteriorgethouseexteriorsizeoptions) · [`GetHouseExteriorTypeOptions`](#c_houseexteriorgethouseexteriortypeoptions) · [`GetHoveredFixtureDebugInfo`](#c_houseexteriorgethoveredfixturedebuginfo) · [`GetSelectedFixtureDebugInfo`](#c_houseexteriorgetselectedfixturedebuginfo) · [`GetSelectedFixturePointInfo`](#c_houseexteriorgetselectedfixturepointinfo) · [`HasHoveredFixture`](#c_houseexteriorhashoveredfixture) · [`HasSelectedFixturePoint`](#c_houseexteriorhasselectedfixturepoint) · [`IsAnyDecorAttachedToCoreFixture`](#c_houseexteriorisanydecorattachedtocorefixture) · [`IsAnyDecorAttachedToDoor`](#c_houseexteriorisanydecorattachedtodoor) · [`IsAnyDecorAttachedToHouseExterior`](#c_houseexteriorisanydecorattachedtohouseexterior) · [`IsAnyDecorAttachedToSelectedFixturePoint`](#c_houseexteriorisanydecorattachedtoselectedfixturepoint) · [`IsExteriorDecorHidden`](#c_houseexteriorisexteriordecorhidden) · [`RemoveFixtureFromSelectedPoint`](#c_houseexteriorremovefixturefromselectedpoint) · [`SelectCoreFixtureOption`](#c_houseexteriorselectcorefixtureoption) · [`SelectFixtureOption`](#c_houseexteriorselectfixtureoption) · [`SetExteriorDecorHidden`](#c_houseexteriorsetexteriordecorhidden) · [`SetHouseExteriorSize`](#c_houseexteriorsethouseexteriorsize) · [`SetHouseExteriorType`](#c_houseexteriorsethouseexteriortype)

**Events:** [`HOUSE_EXTERIOR_DECOR_HIDDEN_CHANGED`](events-1.md#house_exterior_decor_hidden_changed) · [`HOUSE_EXTERIOR_TYPE_UNLOCKED`](events-1.md#house_exterior_type_unlocked) · [`HOUSING_CORE_FIXTURE_CHANGED`](events-1.md#housing_core_fixture_changed) · [`HOUSING_FIXTURE_HOVER_CHANGED`](events-1.md#housing_fixture_hover_changed) · [`HOUSING_FIXTURE_POINT_FRAMES_RELEASED`](events-1.md#housing_fixture_point_frames_released) · [`HOUSING_FIXTURE_POINT_FRAME_ADDED`](events-1.md#housing_fixture_point_frame_added) · [`HOUSING_FIXTURE_POINT_FRAME_RELEASED`](events-1.md#housing_fixture_point_frame_released) · [`HOUSING_FIXTURE_POINT_SELECTION_CHANGED`](events-1.md#housing_fixture_point_selection_changed) · [`HOUSING_FIXTURE_UNLOCKED`](events-1.md#housing_fixture_unlocked) · [`HOUSING_SET_EXTERIOR_HOUSE_SIZE_RESPONSE`](events-2.md#housing_set_exterior_house_size_response) · [`HOUSING_SET_EXTERIOR_HOUSE_TYPE_RESPONSE`](events-2.md#housing_set_exterior_house_type_response) · [`HOUSING_SET_FIXTURE_RESPONSE`](events-2.md#housing_set_fixture_response)

## Functions

### C_HouseExterior.CancelActiveExteriorEditing

```lua
C_HouseExterior.CancelActiveExteriorEditing()
```

Cancels all in-progress editing of house exterior fixtures, which will deselect any active targets

### C_HouseExterior.GetCoreFixtureOptionsInfo

```lua
coreFixtureOptionsInfo? = C_HouseExterior.GetCoreFixtureOptionsInfo(coreFixtureType)
```

| Argument | Type | Notes |
|---|---|---|
| `coreFixtureType` | [`HousingFixtureType`](types.md#enumhousingfixturetype) |  |

| Returns | Type | Notes |
|---|---|---|
| `coreFixtureOptionsInfo` | [`HousingCoreFixtureInfo`](types-2.md#housingcorefixtureinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.GetCurrentHouseExteriorSize

```lua
houseExteriorSize? = C_HouseExterior.GetCurrentHouseExteriorSize()
```

| Returns | Type | Notes |
|---|---|---|
| `houseExteriorSize` | [`HousingFixtureSize`](types.md#enumhousingfixturesize) | nilable |

### C_HouseExterior.GetCurrentHouseExteriorType

```lua
houseExteriorTypeID?, houseExteriorTypeName? = C_HouseExterior.GetCurrentHouseExteriorType()
```

| Returns | Type | Notes |
|---|---|---|
| `houseExteriorTypeID` | `number` | nilable |
| `houseExteriorTypeName` | `cstring` | nilable |

### C_HouseExterior.GetFixtureDebugInfoForGUID

```lua
C_HouseExterior.GetFixtureDebugInfoForGUID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_HouseExterior.GetHouseExteriorSizeOptions

```lua
options? = C_HouseExterior.GetHouseExteriorSizeOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `options` | [`HouseExteriorSizeOptionsInfo`](types-2.md#houseexteriorsizeoptionsinfo) | nilable |

### C_HouseExterior.GetHouseExteriorTypeOptions

```lua
options? = C_HouseExterior.GetHouseExteriorTypeOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `options` | [`HouseExteriorTypeOptionsInfo`](types-2.md#houseexteriortypeoptionsinfo) | nilable |

### C_HouseExterior.GetHoveredFixtureDebugInfo

```lua
C_HouseExterior.GetHoveredFixtureDebugInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_HouseExterior.GetSelectedFixtureDebugInfo

```lua
C_HouseExterior.GetSelectedFixtureDebugInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_HouseExterior.GetSelectedFixturePointInfo

```lua
fixturePointInfo? = C_HouseExterior.GetSelectedFixturePointInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `fixturePointInfo` | [`HousingFixturePointInfo`](types-2.md#housingfixturepointinfo) | nilable |

### C_HouseExterior.HasHoveredFixture

```lua
anyHoveredFixture = C_HouseExterior.HasHoveredFixture()
```

| Returns | Type | Notes |
|---|---|---|
| `anyHoveredFixture` | `bool` |  |

### C_HouseExterior.HasSelectedFixturePoint

```lua
anySelectedFixturePoint = C_HouseExterior.HasSelectedFixturePoint()
```

| Returns | Type | Notes |
|---|---|---|
| `anySelectedFixturePoint` | `bool` |  |

### C_HouseExterior.IsAnyDecorAttachedToCoreFixture

```lua
anyAttachedDecor = C_HouseExterior.IsAnyDecorAttachedToCoreFixture(coreFixtureType)
```

Returns true if any decor is attached to the specified core fixture type, OR any child fixtures attached to it; Will also return false if the type provided is not a core fixture type, or if not in Exterior Customization mode on an owned plot

| Argument | Type | Notes |
|---|---|---|
| `coreFixtureType` | [`HousingFixtureType`](types.md#enumhousingfixturetype) |  |

| Returns | Type | Notes |
|---|---|---|
| `anyAttachedDecor` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.IsAnyDecorAttachedToDoor

```lua
anyAttachedDecor = C_HouseExterior.IsAnyDecorAttachedToDoor()
```

Returns true if any decor is attached to the current House Exterior's door; Will also return false if not in Exterior Customization mode on an owned plot

| Returns | Type | Notes |
|---|---|---|
| `anyAttachedDecor` | `bool` |  |

### C_HouseExterior.IsAnyDecorAttachedToHouseExterior

```lua
anyAttachedDecor = C_HouseExterior.IsAnyDecorAttachedToHouseExterior()
```

Returns true if any decor is attached to any component of the current House Exterior; Will also return false if not in House Exterior Customization mode on an owned Plot

| Returns | Type | Notes |
|---|---|---|
| `anyAttachedDecor` | `bool` |  |

### C_HouseExterior.IsAnyDecorAttachedToSelectedFixturePoint

```lua
anyAttachedDecor = C_HouseExterior.IsAnyDecorAttachedToSelectedFixturePoint()
```

Returns true if any decor is attached to the Fixture occupying the currently selected fixture point; Will also return false if no point is currently selected, or if there is currently no Fixture there

| Returns | Type | Notes |
|---|---|---|
| `anyAttachedDecor` | `bool` |  |

### C_HouseExterior.IsExteriorDecorHidden

```lua
decorHidden = C_HouseExterior.IsExteriorDecorHidden()
```

| Returns | Type | Notes |
|---|---|---|
| `decorHidden` | `bool` |  |

### C_HouseExterior.RemoveFixtureFromSelectedPoint

```lua
C_HouseExterior.RemoveFixtureFromSelectedPoint(attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `attachedDecorAction` | [`HousingFixtureDecorAction`](types.md#enumhousingfixturedecoraction) | default `"Store"`; What to do with any decor currently attached to the fixture |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SelectCoreFixtureOption

```lua
C_HouseExterior.SelectCoreFixtureOption(fixtureID, attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |
| `attachedDecorAction` | [`HousingFixtureDecorAction`](types.md#enumhousingfixturedecoraction) | default `"Store"`; What to do with any decor attached to the old core fixture; If the fixture being swapped is a variant (ie recolor) of the existing one, attached decor will always be reparented directly to the new one |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SelectFixtureOption

```lua
C_HouseExterior.SelectFixtureOption(fixtureID, attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `fixtureID` | `number` |  |
| `attachedDecorAction` | [`HousingFixtureDecorAction`](types.md#enumhousingfixturedecoraction) | default `"Store"`; If this fixture choice is replacing an existing one that has decor attached, what to do with any decor attached to the old one |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SetExteriorDecorHidden

```lua
C_HouseExterior.SetExteriorDecorHidden(decorHidden)
```

| Argument | Type | Notes |
|---|---|---|
| `decorHidden` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SetHouseExteriorSize

```lua
C_HouseExterior.SetHouseExteriorSize(size, attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `size` | [`HousingFixtureSize`](types.md#enumhousingfixturesize) |  |
| `attachedDecorAction` | [`HousingFixtureDecorAction`](types.md#enumhousingfixturedecoraction) | default `"Store"`; What to do with decor attached to any of the house's existing exterior components |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseExterior.SetHouseExteriorType

```lua
C_HouseExterior.SetHouseExteriorType(houseExteriorTypeID, attachedDecorAction)
```

| Argument | Type | Notes |
|---|---|---|
| `houseExteriorTypeID` | `number` |  |
| `attachedDecorAction` | [`HousingFixtureDecorAction`](types.md#enumhousingfixturedecoraction) | default `"Store"`; What to do with decor attached to any of the house's existing exterior components |

Flags: `SecretArguments=AllowedWhenUntainted`
