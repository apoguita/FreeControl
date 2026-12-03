# C_HousingNeighborhood

[API index](README.md)

Namespace · 30 functions on WoW Forever, 30 documented by Blizzard

Blizzard system [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua)

**Functions:** [`CancelInviteToNeighborhood`](#c_housingneighborhoodcancelinvitetoneighborhood) · [`CanReturnAfterVisitingHouse`](#c_housingneighborhoodcanreturnaftervisitinghouse) · [`DemoteToResident`](#c_housingneighborhooddemotetoresident) · [`GetCornerstoneHouseInfo`](#c_housingneighborhoodgetcornerstonehouseinfo) · [`GetCornerstoneNeighborhoodInfo`](#c_housingneighborhoodgetcornerstoneneighborhoodinfo) · [`GetCornerstonePurchaseMode`](#c_housingneighborhoodgetcornerstonepurchasemode) · [`GetCurrentNeighborhoodTextureSuffix`](#c_housingneighborhoodgetcurrentneighborhoodtexturesuffix) · [`GetDiscountedMovePrice`](#c_housingneighborhoodgetdiscountedmoveprice) · [`GetMoveCooldownTime`](#c_housingneighborhoodgetmovecooldowntime) · [`GetNeighborhoodMapData`](#c_housingneighborhoodgetneighborhoodmapdata) · [`GetNeighborhoodName`](#c_housingneighborhoodgetneighborhoodname) · [`GetNeighborhoodPlotName`](#c_housingneighborhoodgetneighborhoodplotname) · [`GetPreviousHouseIdentifier`](#c_housingneighborhoodgetprevioushouseidentifier) · [`HasPermissionToPurchase`](#c_housingneighborhoodhaspermissiontopurchase) · [`InvitePlayerToNeighborhood`](#c_housingneighborhoodinviteplayertoneighborhood) · [`IsNeighborhoodManager`](#c_housingneighborhoodisneighborhoodmanager) · [`IsNeighborhoodOwner`](#c_housingneighborhoodisneighborhoodowner) · [`IsPlayerInOtherPlayersPlot`](#c_housingneighborhoodisplayerinotherplayersplot) · [`IsPlotAvailableForPurchase`](#c_housingneighborhoodisplotavailableforpurchase) · [`IsPlotOwnedByPlayer`](#c_housingneighborhoodisplotownedbyplayer) · [`OnBulletinBoardClosed`](#c_housingneighborhoodonbulletinboardclosed) · [`OnCornerstoneClosed`](#c_housingneighborhoodoncornerstoneclosed) · [`PromoteToManager`](#c_housingneighborhoodpromotetomanager) · [`RequestNeighborhoodInfo`](#c_housingneighborhoodrequestneighborhoodinfo) · [`RequestNeighborhoodRoster`](#c_housingneighborhoodrequestneighborhoodroster) · [`RequestPendingNeighborhoodInvites`](#c_housingneighborhoodrequestpendingneighborhoodinvites) · [`TransferNeighborhoodOwnership`](#c_housingneighborhoodtransferneighborhoodownership) · [`TryEvictPlayer`](#c_housingneighborhoodtryevictplayer) · [`TryMoveHouse`](#c_housingneighborhoodtrymovehouse) · [`TryPurchasePlot`](#c_housingneighborhoodtrypurchaseplot)

**Events:** [`CANCEL_NEIGHBORHOOD_INVITE_RESPONSE`](events-1.md#cancel_neighborhood_invite_response) · [`CLOSE_PLOT_CORNERSTONE`](events-1.md#close_plot_cornerstone) · [`NEIGHBORHOOD_INFO_UPDATED`](events-2.md#neighborhood_info_updated) · [`NEIGHBORHOOD_INVITE_RESPONSE`](events-2.md#neighborhood_invite_response) · [`NEIGHBORHOOD_MAP_DATA_UPDATED`](events-2.md#neighborhood_map_data_updated) · [`NEIGHBORHOOD_NAME_UPDATED`](events-2.md#neighborhood_name_updated) · [`OPEN_PLOT_CORNERSTONE`](events-2.md#open_plot_cornerstone) · [`PENDING_NEIGHBORHOOD_INVITES_RECIEVED`](events-2.md#pending_neighborhood_invites_recieved) · [`PURCHASE_PLOT_RESULT`](events-2.md#purchase_plot_result) · [`SHOW_PLAYER_EVICTED_DIALOG`](events-2.md#show_player_evicted_dialog) · [`UPDATE_BULLETIN_BOARD_MEMBER_TYPE`](events-2.md#update_bulletin_board_member_type) · [`UPDATE_BULLETIN_BOARD_ROSTER`](events-2.md#update_bulletin_board_roster) · [`UPDATE_BULLETIN_BOARD_ROSTER_STATUSES`](events-2.md#update_bulletin_board_roster_statuses)

**Types:** [`Enum.CornerstonePurchaseMode`](#enumcornerstonepurchasemode)

## Functions

### C_HousingNeighborhood.CancelInviteToNeighborhood

```lua
C_HousingNeighborhood.CancelInviteToNeighborhood(playerName)
```

Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.CanReturnAfterVisitingHouse

```lua
canReturn = C_HousingNeighborhood.CanReturnAfterVisitingHouse()
```

| Returns | Type | Notes |
|---|---|---|
| `canReturn` | `bool` |  |

### C_HousingNeighborhood.DemoteToResident

```lua
C_HousingNeighborhood.DemoteToResident(playerGUID)
```

Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.GetCornerstoneHouseInfo

```lua
houseInfo = C_HousingNeighborhood.GetCornerstoneHouseInfo()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `houseInfo` | [`HouseInfo`](types-2.md#houseinfo) |  |

### C_HousingNeighborhood.GetCornerstoneNeighborhoodInfo

```lua
neighborhoodInfo = C_HousingNeighborhood.GetCornerstoneNeighborhoodInfo()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](types-2.md#neighborhoodinfo) |  |

### C_HousingNeighborhood.GetCornerstonePurchaseMode

```lua
purchaseMode = C_HousingNeighborhood.GetCornerstonePurchaseMode()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `purchaseMode` | [`CornerstonePurchaseMode`](#enumcornerstonepurchasemode) |  |

### C_HousingNeighborhood.GetCurrentNeighborhoodTextureSuffix

```lua
neighborhoodTextureSuffix = C_HousingNeighborhood.GetCurrentNeighborhoodTextureSuffix()
```

| Returns | Type | Notes |
|---|---|---|
| `neighborhoodTextureSuffix` | `cstring` |  |

### C_HousingNeighborhood.GetDiscountedMovePrice

```lua
movePrice = C_HousingNeighborhood.GetDiscountedMovePrice()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `movePrice` | `number` | Can be negative if the refund from moving is more than the cost of the new house |

### C_HousingNeighborhood.GetMoveCooldownTime

```lua
movecooldownTime = C_HousingNeighborhood.GetMoveCooldownTime()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `movecooldownTime` | `number` |  |

### C_HousingNeighborhood.GetNeighborhoodMapData

```lua
neighborhoodPlots = C_HousingNeighborhood.GetNeighborhoodMapData()
```

| Returns | Type | Notes |
|---|---|---|
| `neighborhoodPlots` | `table`&lt;[`NeighborhoodPlotMapInfo`](types-2.md#neighborhoodplotmapinfo)&gt; |  |

### C_HousingNeighborhood.GetNeighborhoodName

```lua
neighborhoodName = C_HousingNeighborhood.GetNeighborhoodName()
```

| Returns | Type | Notes |
|---|---|---|
| `neighborhoodName` | `string` |  |

### C_HousingNeighborhood.GetNeighborhoodPlotName

```lua
neighborhoodName = C_HousingNeighborhood.GetNeighborhoodPlotName(plotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `plotIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `neighborhoodName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.GetPreviousHouseIdentifier

```lua
previousHouseIdentifier = C_HousingNeighborhood.GetPreviousHouseIdentifier()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `previousHouseIdentifier` | `string` |  |

### C_HousingNeighborhood.HasPermissionToPurchase

```lua
cantPurchaseReason = C_HousingNeighborhood.HasPermissionToPurchase()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `cantPurchaseReason` | `PurchaseHouseDisabledReason` |  |

### C_HousingNeighborhood.InvitePlayerToNeighborhood

```lua
C_HousingNeighborhood.InvitePlayerToNeighborhood(playerName)
```

Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.IsNeighborhoodManager

```lua
isManager = C_HousingNeighborhood.IsNeighborhoodManager()
```

| Returns | Type | Notes |
|---|---|---|
| `isManager` | `bool` |  |

### C_HousingNeighborhood.IsNeighborhoodOwner

```lua
isOwner = C_HousingNeighborhood.IsNeighborhoodOwner()
```

| Returns | Type | Notes |
|---|---|---|
| `isOwner` | `bool` |  |

### C_HousingNeighborhood.IsPlayerInOtherPlayersPlot

```lua
isInUnownedPlot = C_HousingNeighborhood.IsPlayerInOtherPlayersPlot()
```

This returns true if the player is in a plot that is owned by another player

| Returns | Type | Notes |
|---|---|---|
| `isInUnownedPlot` | `bool` |  |

### C_HousingNeighborhood.IsPlotAvailableForPurchase

```lua
isAvailable = C_HousingNeighborhood.IsPlotAvailableForPurchase()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_HousingNeighborhood.IsPlotOwnedByPlayer

```lua
isPlayerOwned = C_HousingNeighborhood.IsPlotOwnedByPlayer()
```

Only available when interacting with a cornerstone game object

| Returns | Type | Notes |
|---|---|---|
| `isPlayerOwned` | `bool` |  |

### C_HousingNeighborhood.OnBulletinBoardClosed

```lua
C_HousingNeighborhood.OnBulletinBoardClosed()
```

### C_HousingNeighborhood.OnCornerstoneClosed

```lua
C_HousingNeighborhood.OnCornerstoneClosed()
```

### C_HousingNeighborhood.PromoteToManager

```lua
C_HousingNeighborhood.PromoteToManager(playerGUID)
```

Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.RequestNeighborhoodInfo

```lua
C_HousingNeighborhood.RequestNeighborhoodInfo()
```

### C_HousingNeighborhood.RequestNeighborhoodRoster

```lua
C_HousingNeighborhood.RequestNeighborhoodRoster()
```

Only available when interacting with a bulletin board game object

### C_HousingNeighborhood.RequestPendingNeighborhoodInvites

```lua
C_HousingNeighborhood.RequestPendingNeighborhoodInvites()
```

Only available when interacting with a bulletin board game object

### C_HousingNeighborhood.TransferNeighborhoodOwnership

```lua
C_HousingNeighborhood.TransferNeighborhoodOwnership(playerGUID)
```

Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.TryEvictPlayer

```lua
C_HousingNeighborhood.TryEvictPlayer(plotID)
```

Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `plotID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.TryMoveHouse

```lua
C_HousingNeighborhood.TryMoveHouse()
```

Only available when interacting with a cornerstone game object

### C_HousingNeighborhood.TryPurchasePlot

```lua
C_HousingNeighborhood.TryPurchasePlot()
```

Only available when interacting with a cornerstone game object

## Types

### Enum.CornerstonePurchaseMode

Enumeration · from [HousingNeighborhoodUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingNeighborhoodUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Basic` | `0` |  |
| `Import` | `1` |  |
| `Move` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2
