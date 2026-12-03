# C_PetInfo

[API index](README.md)

Namespace · 14 functions on WoW Forever, 14 documented by Blizzard

Blizzard system [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua)

**Functions:** [`CanPetEatItem`](#c_petinfocanpeteatitem) · [`GetPetFoodTypes`](#c_petinfogetpetfoodtypes) · [`GetPetHappiness`](#c_petinfogetpethappiness) · [`GetPetLoyalty`](#c_petinfogetpetloyalty) · [`GetPetTalentTree`](#c_petinfogetpettalenttree) · [`GetPetTamersForMap`](#c_petinfogetpettamersformap) · [`GetPetTrainingPoints`](#c_petinfogetpettrainingpoints) · [`GetPetUIModelSceneID`](#c_petinfogetpetuimodelsceneid) · [`GetSpellForPetAction`](#c_petinfogetspellforpetaction) · [`IsPetActionPassive`](#c_petinfoispetactionpassive) · [`IsPetOrderMoveToPending`](#c_petinfoispetordermovetopending) · [`PetAbandon`](#c_petinfopetabandon) · [`PetAssistMode`](#c_petinfopetassistmode) · [`PetRename`](#c_petinfopetrename)

**Events:** [`PET_ATTACK_START`](events-2.md#pet_attack_start) · [`PET_ATTACK_STOP`](events-2.md#pet_attack_stop) · [`PET_BAR_HIDEGRID`](events-2.md#pet_bar_hidegrid) · [`PET_BAR_SHOWGRID`](events-2.md#pet_bar_showgrid) · [`PET_BAR_UPDATE_COOLDOWN`](events-2.md#pet_bar_update_cooldown) · [`PET_DISMISS_START`](events-2.md#pet_dismiss_start) · [`PET_FORCE_NAME_DECLENSION`](events-2.md#pet_force_name_declension) · [`PET_ORDER_MOVE_TO_PENDING_CHANGED`](events-2.md#pet_order_move_to_pending_changed) · [`PET_UI_CLOSE`](events-2.md#pet_ui_close) · [`RAISED_AS_GHOUL`](events-2.md#raised_as_ghoul) · [`UPDATE_POSSESS_BAR`](events-2.md#update_possess_bar) · [`UPDATE_VEHICLE_ACTIONBAR`](events-2.md#update_vehicle_actionbar)

**Types:** [`PetTamerMapInfo`](#pettamermapinfo)

## Functions

### C_PetInfo.CanPetEatItem

```lua
canEat = C_PetInfo.CanPetEatItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canEat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.GetPetFoodTypes

```lua
foodTypes = C_PetInfo.GetPetFoodTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `foodTypes` | `table`&lt;`string`&gt; |  |

### C_PetInfo.GetPetHappiness

```lua
happiness, damagePercentage, loyaltyRate = C_PetInfo.GetPetHappiness()
```

| Returns | Type | Notes |
|---|---|---|
| `happiness` | `number` |  |
| `damagePercentage` | `number` |  |
| `loyaltyRate` | `number` |  |

Flags: `MayReturnNothing`

### C_PetInfo.GetPetLoyalty

```lua
loyaltyName = C_PetInfo.GetPetLoyalty()
```

| Returns | Type | Notes |
|---|---|---|
| `loyaltyName` | `string` |  |

Flags: `MayReturnNothing`

### C_PetInfo.GetPetTalentTree

```lua
talentTreeName = C_PetInfo.GetPetTalentTree()
```

| Returns | Type | Notes |
|---|---|---|
| `talentTreeName` | `stringView` |  |

Flags: `MayReturnNothing`

### C_PetInfo.GetPetTamersForMap

```lua
petTamers = C_PetInfo.GetPetTamersForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `petTamers` | `table`&lt;[`PetTamerMapInfo`](#pettamermapinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.GetPetTrainingPoints

```lua
totalPoints, usedPoints = C_PetInfo.GetPetTrainingPoints()
```

| Returns | Type | Notes |
|---|---|---|
| `totalPoints` | `number` |  |
| `usedPoints` | `number` |  |

### C_PetInfo.GetPetUIModelSceneID

```lua
modelSceneID = C_PetInfo.GetPetUIModelSceneID()
```

| Returns | Type | Notes |
|---|---|---|
| `modelSceneID` | `number` |  |

### C_PetInfo.GetSpellForPetAction

```lua
spellID? = C_PetInfo.GetSpellForPetAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.IsPetActionPassive

```lua
isPassive = C_PetInfo.IsPetActionPassive(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPassive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.IsPetOrderMoveToPending

```lua
isPetOrderMoveToPending = C_PetInfo.IsPetOrderMoveToPending()
```

| Returns | Type | Notes |
|---|---|---|
| `isPetOrderMoveToPending` | `bool` |  |

### C_PetInfo.PetAbandon

```lua
C_PetInfo.PetAbandon(petNumber?)
```

| Argument | Type | Notes |
|---|---|---|
| `petNumber` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetInfo.PetAssistMode

```lua
C_PetInfo.PetAssistMode()
```

### C_PetInfo.PetRename

```lua
C_PetInfo.PetRename(name, petNumber?, declensions?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `petNumber` | `number` | optional |
| `declensions` | `table`&lt;`cstring`&gt; | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### PetTamerMapInfo

Structure · from [PetInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `atlasName` | `string` | nilable |
| `textureIndex` | `number` | nilable |
