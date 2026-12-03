# C_WorldLootObject

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [WorldLootObject](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldLootObjectDocumentation.lua)

**Functions:** [`DoesSlotMatchInventoryType`](#c_worldlootobjectdoesslotmatchinventorytype) · [`GetWorldLootObjectDistanceSquared`](#c_worldlootobjectgetworldlootobjectdistancesquared) · [`GetWorldLootObjectInfo`](#c_worldlootobjectgetworldlootobjectinfo) · [`GetWorldLootObjectInfoByGUID`](#c_worldlootobjectgetworldlootobjectinfobyguid) · [`IsWorldLootObject`](#c_worldlootobjectisworldlootobject) · [`IsWorldLootObjectByGUID`](#c_worldlootobjectisworldlootobjectbyguid) · [`IsWorldLootObjectInRange`](#c_worldlootobjectisworldlootobjectinrange) · [`OnWorldLootObjectClick`](#c_worldlootobjectonworldlootobjectclick)

**Events:** [`WORLD_LOOT_OBJECT_INFO_UPDATED`](events-2.md#world_loot_object_info_updated)

**Types:** [`WorldLootObjectInfo`](#worldlootobjectinfo)

## Functions

### C_WorldLootObject.DoesSlotMatchInventoryType

```lua
matches = C_WorldLootObject.DoesSlotMatchInventoryType(slot, inventoryType)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `inventoryType` | [`InventoryType`](types.md#enuminventorytype) |  |

| Returns | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.GetWorldLootObjectDistanceSquared

```lua
distanceSquared? = C_WorldLootObject.GetWorldLootObjectDistanceSquared(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `distanceSquared` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.GetWorldLootObjectInfo

```lua
info = C_WorldLootObject.GetWorldLootObjectInfo(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`WorldLootObjectInfo`](#worldlootobjectinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.GetWorldLootObjectInfoByGUID

```lua
info = C_WorldLootObject.GetWorldLootObjectInfoByGUID(objectGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `objectGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`WorldLootObjectInfo`](#worldlootobjectinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.IsWorldLootObject

```lua
isWorldLootObject = C_WorldLootObject.IsWorldLootObject(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isWorldLootObject` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.IsWorldLootObjectByGUID

```lua
isWorldLootObject = C_WorldLootObject.IsWorldLootObjectByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isWorldLootObject` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.IsWorldLootObjectInRange

```lua
isWorldLootObjectInRange = C_WorldLootObject.IsWorldLootObjectInRange(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isWorldLootObjectInRange` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.OnWorldLootObjectClick

```lua
C_WorldLootObject.OnWorldLootObjectClick(unitToken, isLeftClick)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `isLeftClick` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### WorldLootObjectInfo

Structure · from [WorldLootObject](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WorldLootObjectDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `inventoryType` | [`InventoryType`](types.md#enuminventorytype) |  |
| `atMaxQuality` | `bool` |  |
| `isUpgrade` | `bool` |  |
