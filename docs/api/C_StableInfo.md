# C_StableInfo

[API index](README.md)

Namespace · 17 functions on WoW Forever, 17 documented by Blizzard

Blizzard system [StableInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StableInfoDocumentation.lua)

**Functions:** [`BuyStableSlot`](#c_stableinfobuystableslot) · [`ClosePetStables`](#c_stableinfoclosepetstables) · [`GetActivePetList`](#c_stableinfogetactivepetlist) · [`GetAvailablePetSpecInfos`](#c_stableinfogetavailablepetspecinfos) · [`GetNextStableSlotCost`](#c_stableinfogetnextstableslotcost) · [`GetNumActivePets`](#c_stableinfogetnumactivepets) · [`GetNumStablePets`](#c_stableinfogetnumstablepets) · [`GetNumStableSlots`](#c_stableinfogetnumstableslots) · [`GetStabledPetList`](#c_stableinfogetstabledpetlist) · [`GetStablePetFoodTypes`](#c_stableinfogetstablepetfoodtypes) · [`GetStablePetInfo`](#c_stableinfogetstablepetinfo) · [`IsAtStableMaster`](#c_stableinfoisatstablemaster) · [`IsBonusPetSlotAvailable`](#c_stableinfoisbonuspetslotavailable) · [`IsPetFavorite`](#c_stableinfoispetfavorite) · [`PickupStablePet`](#c_stableinfopickupstablepet) · [`SetPetFavorite`](#c_stableinfosetpetfavorite) · [`SetPetSlot`](#c_stableinfosetpetslot)

**Events:** [`PET_INFO_UPDATE`](events-2.md#pet_info_update) · [`PET_STABLE_CLOSED`](events-2.md#pet_stable_closed) · [`PET_STABLE_FAVORITES_UPDATED`](events-2.md#pet_stable_favorites_updated) · [`PET_STABLE_SHOW`](events-2.md#pet_stable_show) · [`PET_STABLE_UPDATE`](events-2.md#pet_stable_update)

**Types:** [`PetInfo`](#petinfo) · [`PetSpecInfo`](#petspecinfo)

## Functions

### C_StableInfo.BuyStableSlot

```lua
C_StableInfo.BuyStableSlot()
```

### C_StableInfo.ClosePetStables

```lua
C_StableInfo.ClosePetStables()
```

### C_StableInfo.GetActivePetList

```lua
activePets = C_StableInfo.GetActivePetList()
```

| Returns | Type | Notes |
|---|---|---|
| `activePets` | `table`&lt;[`PetInfo`](#petinfo)&gt; |  |

### C_StableInfo.GetAvailablePetSpecInfos

```lua
petSpecInfos = C_StableInfo.GetAvailablePetSpecInfos()
```

| Returns | Type | Notes |
|---|---|---|
| `petSpecInfos` | `table`&lt;[`PetSpecInfo`](#petspecinfo)&gt; |  |

### C_StableInfo.GetNextStableSlotCost

```lua
cost = C_StableInfo.GetNextStableSlotCost()
```

| Returns | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_StableInfo.GetNumActivePets

```lua
numActivePets = C_StableInfo.GetNumActivePets()
```

| Returns | Type | Notes |
|---|---|---|
| `numActivePets` | `number` |  |

### C_StableInfo.GetNumStablePets

```lua
numStablePets = C_StableInfo.GetNumStablePets()
```

| Returns | Type | Notes |
|---|---|---|
| `numStablePets` | `number` |  |

### C_StableInfo.GetNumStableSlots

```lua
numSlots = C_StableInfo.GetNumStableSlots()
```

| Returns | Type | Notes |
|---|---|---|
| `numSlots` | `number` |  |

### C_StableInfo.GetStabledPetList

```lua
stabledPets = C_StableInfo.GetStabledPetList()
```

| Returns | Type | Notes |
|---|---|---|
| `stabledPets` | `table`&lt;[`PetInfo`](#petinfo)&gt; |  |

### C_StableInfo.GetStablePetFoodTypes

```lua
foodTypes = C_StableInfo.GetStablePetFoodTypes(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `foodTypes` | `table`&lt;`string`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.GetStablePetInfo

```lua
petInfo? = C_StableInfo.GetStablePetInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `petInfo` | [`PetInfo`](#petinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.IsAtStableMaster

```lua
isAtStableMaster = C_StableInfo.IsAtStableMaster()
```

| Returns | Type | Notes |
|---|---|---|
| `isAtStableMaster` | `bool` |  |

### C_StableInfo.IsBonusPetSlotAvailable

```lua
isAvailable = C_StableInfo.IsBonusPetSlotAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_StableInfo.IsPetFavorite

```lua
isFavorite = C_StableInfo.IsPetFavorite(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.PickupStablePet

```lua
C_StableInfo.PickupStablePet(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.SetPetFavorite

```lua
C_StableInfo.SetPetFavorite(slot, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.SetPetSlot

```lua
C_StableInfo.SetPetSlot(index, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### PetInfo

Structure · from [StableInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StableInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `slotID` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `string` |  |
| `level` | `number` |  |
| `familyName` | `string` |  |
| `specialization` | `string` |  |
| `type` | `string` |  |
| `petAbilities` | `table`&lt;`number`&gt; |  |
| `specAbilities` | `table`&lt;`number`&gt; |  |
| `displayID` | `number` |  |
| `isFavorite` | `bool` |  |
| `isExotic` | `bool` |  |
| `uiModelSceneID` | `number` | default `718` |
| `petNumber` | `number` |  |
| `creatureID` | `number` |  |
| `specID` | `number` |  |
| `loyaltyLevel` | `number` |  |
| `loyaltyName` | `string` |  |
| `happinessLevel` | `number` |  |
| `experience` | `number` |  |
| `experienceNeeded` | `number` |  |

### PetSpecInfo

Structure · from [StableInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StableInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `specIndex` | `luaIndex` |  |
| `specializationName` | `string` |  |
