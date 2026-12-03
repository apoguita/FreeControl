# C_ItemSocketInfo

[API index](README.md)

Namespace · 16 functions on WoW Forever, 16 documented by Blizzard

Blizzard system [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua)

**Functions:** [`AcceptSockets`](#c_itemsocketinfoacceptsockets) · [`ClickSocketButton`](#c_itemsocketinfoclicksocketbutton) · [`CloseSocketInfo`](#c_itemsocketinfoclosesocketinfo) · [`CompleteSocketing`](#c_itemsocketinfocompletesocketing) · [`GetCurrUIType`](#c_itemsocketinfogetcurruitype) · [`GetExistingSocketInfo`](#c_itemsocketinfogetexistingsocketinfo) · [`GetExistingSocketLink`](#c_itemsocketinfogetexistingsocketlink) · [`GetNewSocketInfo`](#c_itemsocketinfogetnewsocketinfo) · [`GetNewSocketLink`](#c_itemsocketinfogetnewsocketlink) · [`GetNumSockets`](#c_itemsocketinfogetnumsockets) · [`GetSocketItemBoundTradeable`](#c_itemsocketinfogetsocketitemboundtradeable) · [`GetSocketItemInfo`](#c_itemsocketinfogetsocketiteminfo) · [`GetSocketItemRefundable`](#c_itemsocketinfogetsocketitemrefundable) · [`GetSocketTypes`](#c_itemsocketinfogetsockettypes) · [`HasBoundGemProposed`](#c_itemsocketinfohasboundgemproposed) · [`IsArtifactRelicItem`](#c_itemsocketinfoisartifactrelicitem)

**Events:** [`SOCKET_INFO_ACCEPT`](events-2.md#socket_info_accept) · [`SOCKET_INFO_BIND_CONFIRM`](events-2.md#socket_info_bind_confirm) · [`SOCKET_INFO_CLOSE`](events-2.md#socket_info_close) · [`SOCKET_INFO_FAILURE`](events-2.md#socket_info_failure) · [`SOCKET_INFO_REFUNDABLE_CONFIRM`](events-2.md#socket_info_refundable_confirm) · [`SOCKET_INFO_SUCCESS`](events-2.md#socket_info_success) · [`SOCKET_INFO_UI_EVENT_REGISTRATION_UPDATE`](events-2.md#socket_info_ui_event_registration_update) · [`SOCKET_INFO_UPDATE`](events-2.md#socket_info_update)

**Types:** [`Enum.ItemSocketInfoUIType`](#enumitemsocketinfouitype) · [`SocketInfo`](#socketinfo) · [`SocketItemInfo`](#socketiteminfo)

## Functions

### C_ItemSocketInfo.AcceptSockets

```lua
C_ItemSocketInfo.AcceptSockets()
```

### C_ItemSocketInfo.ClickSocketButton

```lua
C_ItemSocketInfo.ClickSocketButton(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.CloseSocketInfo

```lua
C_ItemSocketInfo.CloseSocketInfo()
```

### C_ItemSocketInfo.CompleteSocketing

```lua
C_ItemSocketInfo.CompleteSocketing()
```

### C_ItemSocketInfo.GetCurrUIType

```lua
uiType = C_ItemSocketInfo.GetCurrUIType()
```

| Returns | Type | Notes |
|---|---|---|
| `uiType` | [`ItemSocketInfoUIType`](#enumitemsocketinfouitype) |  |

### C_ItemSocketInfo.GetExistingSocketInfo

```lua
name?, icon?, gemMatchesSocket = C_ItemSocketInfo.GetExistingSocketInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `icon` | `fileID` | nilable |
| `gemMatchesSocket` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.GetExistingSocketLink

```lua
existingSocketLink? = C_ItemSocketInfo.GetExistingSocketLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `existingSocketLink` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.GetNewSocketInfo

```lua
name?, icon?, gemMatchesSocket = C_ItemSocketInfo.GetNewSocketInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `icon` | `fileID` | nilable |
| `gemMatchesSocket` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.GetNewSocketLink

```lua
newSocketLink? = C_ItemSocketInfo.GetNewSocketLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `newSocketLink` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.GetNumSockets

```lua
numSockets = C_ItemSocketInfo.GetNumSockets()
```

| Returns | Type | Notes |
|---|---|---|
| `numSockets` | `number` |  |

### C_ItemSocketInfo.GetSocketItemBoundTradeable

```lua
socketItemTradeable = C_ItemSocketInfo.GetSocketItemBoundTradeable()
```

| Returns | Type | Notes |
|---|---|---|
| `socketItemTradeable` | `bool` |  |

### C_ItemSocketInfo.GetSocketItemInfo

```lua
name?, icon?, quality = C_ItemSocketInfo.GetSocketItemInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `icon` | `fileID` | nilable |
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |

### C_ItemSocketInfo.GetSocketItemRefundable

```lua
socketItemRefundable = C_ItemSocketInfo.GetSocketItemRefundable()
```

| Returns | Type | Notes |
|---|---|---|
| `socketItemRefundable` | `bool` |  |

### C_ItemSocketInfo.GetSocketTypes

```lua
socketType? = C_ItemSocketInfo.GetSocketTypes(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `socketType` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.HasBoundGemProposed

```lua
hasBoundGemProposed = C_ItemSocketInfo.HasBoundGemProposed()
```

| Returns | Type | Notes |
|---|---|---|
| `hasBoundGemProposed` | `bool` |  |

### C_ItemSocketInfo.IsArtifactRelicItem

```lua
isArtifactRelicItem = C_ItemSocketInfo.IsArtifactRelicItem(info)
```

| Argument | Type | Notes |
|---|---|---|
| `info` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `isArtifactRelicItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.ItemSocketInfoUIType

Enumeration · from [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |

NumValues 1, MinValue 0, MaxValue 0

### SocketInfo

Structure · from [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `icon` | `fileID` | nilable |
| `gemMatchesSocket` | `bool` |  |

### SocketItemInfo

Structure · from [ItemSocketInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ItemSocketInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `icon` | `fileID` | nilable |
| `quality` | [`ItemQuality`](types.md#enumitemquality) |  |
