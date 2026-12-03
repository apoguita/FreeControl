# C_EquipmentSet

[API index](README.md)

Namespace · 23 functions on WoW Forever, 23 documented by Blizzard

Blizzard system [EquipmentSet](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EquipmentManagerDocumentation.lua)

**Functions:** [`AssignSpecToEquipmentSet`](#c_equipmentsetassignspectoequipmentset) · [`CanUseEquipmentSets`](#c_equipmentsetcanuseequipmentsets) · [`ClearIgnoredSlotsForSave`](#c_equipmentsetclearignoredslotsforsave) · [`CreateEquipmentSet`](#c_equipmentsetcreateequipmentset) · [`DeleteEquipmentSet`](#c_equipmentsetdeleteequipmentset) · [`EquipmentSetContainsLockedItems`](#c_equipmentsetequipmentsetcontainslockeditems) · [`GetEquipmentSetAssignedSpec`](#c_equipmentsetgetequipmentsetassignedspec) · [`GetEquipmentSetForSpec`](#c_equipmentsetgetequipmentsetforspec) · [`GetEquipmentSetID`](#c_equipmentsetgetequipmentsetid) · [`GetEquipmentSetIDs`](#c_equipmentsetgetequipmentsetids) · [`GetEquipmentSetInfo`](#c_equipmentsetgetequipmentsetinfo) · [`GetIgnoredSlots`](#c_equipmentsetgetignoredslots) · [`GetItemIDs`](#c_equipmentsetgetitemids) · [`GetItemLocations`](#c_equipmentsetgetitemlocations) · [`GetNumEquipmentSets`](#c_equipmentsetgetnumequipmentsets) · [`IgnoreSlotForSave`](#c_equipmentsetignoreslotforsave) · [`IsSlotIgnoredForSave`](#c_equipmentsetisslotignoredforsave) · [`ModifyEquipmentSet`](#c_equipmentsetmodifyequipmentset) · [`PickupEquipmentSet`](#c_equipmentsetpickupequipmentset) · [`SaveEquipmentSet`](#c_equipmentsetsaveequipmentset) · [`UnassignEquipmentSetSpec`](#c_equipmentsetunassignequipmentsetspec) · [`UnignoreSlotForSave`](#c_equipmentsetunignoreslotforsave) · [`UseEquipmentSet`](#c_equipmentsetuseequipmentset)

**Events:** [`EQUIPMENT_SETS_CHANGED`](events-1.md#equipment_sets_changed) · [`EQUIPMENT_SWAP_FINISHED`](events-1.md#equipment_swap_finished) · [`EQUIPMENT_SWAP_PENDING`](events-1.md#equipment_swap_pending) · [`TRANSMOG_CUSTOM_SETS_CHANGED`](events-2.md#transmog_custom_sets_changed)

## Functions

### C_EquipmentSet.AssignSpecToEquipmentSet

```lua
C_EquipmentSet.AssignSpecToEquipmentSet(equipmentSetID, specIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |
| `specIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.CanUseEquipmentSets

```lua
canUseEquipmentSets = C_EquipmentSet.CanUseEquipmentSets()
```

| Returns | Type | Notes |
|---|---|---|
| `canUseEquipmentSets` | `bool` |  |

### C_EquipmentSet.ClearIgnoredSlotsForSave

```lua
C_EquipmentSet.ClearIgnoredSlotsForSave()
```

### C_EquipmentSet.CreateEquipmentSet

```lua
C_EquipmentSet.CreateEquipmentSet(equipmentSetName, icon?)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetName` | `cstring` |  |
| `icon` | `cstring` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.DeleteEquipmentSet

```lua
C_EquipmentSet.DeleteEquipmentSet(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.EquipmentSetContainsLockedItems

```lua
hasLockedItems = C_EquipmentSet.EquipmentSetContainsLockedItems(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasLockedItems` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetEquipmentSetAssignedSpec

```lua
specIndex = C_EquipmentSet.GetEquipmentSetAssignedSpec(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetEquipmentSetForSpec

```lua
equipmentSetID = C_EquipmentSet.GetEquipmentSetForSpec(specIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetEquipmentSetID

```lua
equipmentSetID = C_EquipmentSet.GetEquipmentSetID(equipmentSetName)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetEquipmentSetIDs

```lua
equipmentSetIDs = C_EquipmentSet.GetEquipmentSetIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `equipmentSetIDs` | `table`&lt;`number`&gt; |  |

### C_EquipmentSet.GetEquipmentSetInfo

```lua
name, iconFileID, setID, isEquipped, numItems, numEquipped, numInInventory, numLost, numIgnored = C_EquipmentSet.GetEquipmentSetInfo(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `iconFileID` | `number` |  |
| `setID` | `number` |  |
| `isEquipped` | `bool` |  |
| `numItems` | `number` |  |
| `numEquipped` | `number` |  |
| `numInInventory` | `number` |  |
| `numLost` | `number` |  |
| `numIgnored` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetIgnoredSlots

```lua
slotIgnored = C_EquipmentSet.GetIgnoredSlots(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `slotIgnored` | `table`&lt;`bool`&gt; | `NilableContents` |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetItemIDs

```lua
itemIDs = C_EquipmentSet.GetItemIDs(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemIDs` | `table`&lt;`number`&gt; | `NilableContents` |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetItemLocations

```lua
locations = C_EquipmentSet.GetItemLocations(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `locations` | `table`&lt;`number`&gt; | `NilableContents` |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetNumEquipmentSets

```lua
numEquipmentSets = C_EquipmentSet.GetNumEquipmentSets()
```

| Returns | Type | Notes |
|---|---|---|
| `numEquipmentSets` | `number` |  |

### C_EquipmentSet.IgnoreSlotForSave

```lua
C_EquipmentSet.IgnoreSlotForSave(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.IsSlotIgnoredForSave

```lua
isSlotIgnored = C_EquipmentSet.IsSlotIgnoredForSave(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSlotIgnored` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.ModifyEquipmentSet

```lua
C_EquipmentSet.ModifyEquipmentSet(equipmentSetID, newName, newIcon?)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |
| `newName` | `cstring` |  |
| `newIcon` | `cstring` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.PickupEquipmentSet

```lua
C_EquipmentSet.PickupEquipmentSet(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.SaveEquipmentSet

```lua
C_EquipmentSet.SaveEquipmentSet(equipmentSetID, icon?)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |
| `icon` | `cstring` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.UnassignEquipmentSetSpec

```lua
C_EquipmentSet.UnassignEquipmentSetSpec(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.UnignoreSlotForSave

```lua
C_EquipmentSet.UnignoreSlotForSave(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.UseEquipmentSet

```lua
setWasEquipped = C_EquipmentSet.UseEquipmentSet(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `setWasEquipped` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
