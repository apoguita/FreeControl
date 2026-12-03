# C_TaxiMap

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [TaxiMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TaxiMapDocumentation.lua)

**Functions:** [`GetAllTaxiNodes`](#c_taximapgetalltaxinodes) · [`GetTaxiNodesForMap`](#c_taximapgettaxinodesformap) · [`ShouldMapShowTaxiNodes`](#c_taximapshouldmapshowtaxinodes)

**Events:** [`TAXIMAP_CLOSED`](events-2.md#taximap_closed) · [`TAXIMAP_OPENED`](events-2.md#taximap_opened) · [`TAXI_NODE_STATUS_CHANGED`](events-2.md#taxi_node_status_changed)

**Types:** [`Enum.FlightPathFaction`](#enumflightpathfaction) · [`Enum.FlightPathState`](#enumflightpathstate) · [`MapTaxiNodeInfo`](#maptaxinodeinfo) · [`TaxiNodeInfo`](#taxinodeinfo)

## Functions

### C_TaxiMap.GetAllTaxiNodes

```lua
taxiNodes = C_TaxiMap.GetAllTaxiNodes(uiMapID)
```

Returns information on taxi nodes at the current flight master.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `taxiNodes` | `table`&lt;[`TaxiNodeInfo`](#taxinodeinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TaxiMap.GetTaxiNodesForMap

```lua
mapTaxiNodes = C_TaxiMap.GetTaxiNodesForMap(uiMapID)
```

Returns information on taxi nodes for a given map, without considering the current flight master.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `mapTaxiNodes` | `table`&lt;[`MapTaxiNodeInfo`](#maptaxinodeinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TaxiMap.ShouldMapShowTaxiNodes

```lua
shouldShowNodes = C_TaxiMap.ShouldMapShowTaxiNodes(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `shouldShowNodes` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.FlightPathFaction

Enumeration · from [TaxiMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TaxiMapDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Neutral` | `0` |  |
| `Horde` | `1` |  |
| `Alliance` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.FlightPathState

Enumeration · from [TaxiMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TaxiMapDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Current` | `0` |  |
| `Reachable` | `1` |  |
| `Unreachable` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### MapTaxiNodeInfo

Structure · from [TaxiMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TaxiMapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `atlasName` | `cstring` |  |
| `faction` | [`FlightPathFaction`](#enumflightpathfaction) |  |
| `textureKit` | `textureKit` |  |
| `isUndiscovered` | `bool` |  |

### TaxiNodeInfo

Structure · from [TaxiMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TaxiMapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `name` | `cstring` |  |
| `state` | [`FlightPathState`](#enumflightpathstate) |  |
| `slotIndex` | `luaIndex` |  |
| `textureKit` | `textureKit` |  |
| `useSpecialIcon` | `bool` |  |
| `specialIconCostString` | `string` | nilable |
| `isMapLayerTransition` | `bool` |  |
