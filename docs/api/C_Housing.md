# C_Housing

[API index](README.md)

Namespace · 62 functions on WoW Forever, 62 documented by Blizzard

Blizzard system [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua)

**Functions:** [`AcceptNeighborhoodOwnership`](#c_housingacceptneighborhoodownership) · [`CanEditCharter`](#c_housingcaneditcharter) · [`CanTakeReportScreenshot`](#c_housingcantakereportscreenshot) · [`CreateGuildNeighborhood`](#c_housingcreateguildneighborhood) · [`CreateNeighborhoodCharter`](#c_housingcreateneighborhoodcharter) · [`DeclineNeighborhoodOwnership`](#c_housingdeclineneighborhoodownership) · [`DoesFactionMatchNeighborhood`](#c_housingdoesfactionmatchneighborhood) · [`EditNeighborhoodCharter`](#c_housingeditneighborhoodcharter) · [`GetCurrentHouseInfo`](#c_housinggetcurrenthouseinfo) · [`GetCurrentHouseLevelFavor`](#c_housinggetcurrenthouselevelfavor) · [`GetCurrentHouseRefundAmount`](#c_housinggetcurrenthouserefundamount) · [`GetCurrentNeighborhoodGUID`](#c_housinggetcurrentneighborhoodguid) · [`GetHouseLevelFavorForLevel`](#c_housinggethouselevelfavorforlevel) · [`GetHouseLevelRewardsForLevel`](#c_housinggethouselevelrewardsforlevel) · [`GetHousingAccessFlags`](#c_housinggethousingaccessflags) · [`GetMaxHouseLevel`](#c_housinggetmaxhouselevel) · [`GetNeighborhoodTextureSuffix`](#c_housinggetneighborhoodtexturesuffix) · [`GetOthersOwnedHouses`](#c_housinggetothersownedhouses) · [`GetPlayerOwnedHouses`](#c_housinggetplayerownedhouses) · [`GetTrackedHouseGuid`](#c_housinggettrackedhouseguid) · [`GetUIMapIDForNeighborhood`](#c_housinggetuimapidforneighborhood) · [`GetVisitCooldownInfo`](#c_housinggetvisitcooldowninfo) · [`HasHousingExpansionAccess`](#c_housinghashousingexpansionaccess) · [`HouseFinderDeclineNeighborhoodInvitation`](#c_housinghousefinderdeclineneighborhoodinvitation) · [`HouseFinderIgnoreNeighborhood`](#c_housinghousefinderignoreneighborhood) · [`HouseFinderRequestNeighborhoods`](#c_housinghousefinderrequestneighborhoods) · [`HouseFinderRequestReservationAndPort`](#c_housinghousefinderrequestreservationandport) · [`IsHousingMarketCartFullRemoveEnabled`](#c_housingishousingmarketcartfullremoveenabled) · [`IsHousingMarketEnabled`](#c_housingishousingmarketenabled) · [`IsHousingMarketShopEnabled`](#c_housingishousingmarketshopenabled) · [`IsHousingServiceEnabled`](#c_housingishousingserviceenabled) · [`IsInsideHouse`](#c_housingisinsidehouse) · [`IsInsideHouseOrPlot`](#c_housingisinsidehouseorplot) · [`IsInsideOwnedHouse`](#c_housingisinsideownedhouse) · [`IsInsideOwnedHouseOrPlot`](#c_housingisinsideownedhouseorplot) · [`IsInsideOwnedPlot`](#c_housingisinsideownedplot) · [`IsInsidePlot`](#c_housingisinsideplot) · [`IsOnNeighborhoodMap`](#c_housingisonneighborhoodmap) · [`LeaveHouse`](#c_housingleavehouse) · [`OnCharterConfirmationAccepted`](#c_housingoncharterconfirmationaccepted) · [`OnCharterConfirmationClosed`](#c_housingoncharterconfirmationclosed) · [`OnCreateCharterNeighborhoodClosed`](#c_housingoncreatecharterneighborhoodclosed) · [`OnCreateGuildNeighborhoodClosed`](#c_housingoncreateguildneighborhoodclosed) · [`OnHouseFinderClickPlot`](#c_housingonhousefinderclickplot) · [`OnRequestSignatureClicked`](#c_housingonrequestsignatureclicked) · [`OnSignCharterClicked`](#c_housingonsigncharterclicked) · [`RelinquishHouse`](#c_housingrelinquishhouse) · [`RequestCurrentHouseInfo`](#c_housingrequestcurrenthouseinfo) · [`RequestHouseFinderNeighborhoodData`](#c_housingrequesthousefinderneighborhooddata) · [`RequestPlayerCharacterList`](#c_housingrequestplayercharacterlist) · [`ResetHouse`](#c_housingresethouse) · [`ReturnAfterVisitingHouse`](#c_housingreturnaftervisitinghouse) · [`SaveHouseSettings`](#c_housingsavehousesettings) · [`SearchBNetFriendNeighborhoods`](#c_housingsearchbnetfriendneighborhoods) · [`SearchBNetFriendNeighborhoodsByID`](#c_housingsearchbnetfriendneighborhoodsbyid) · [`SetTrackedHouseGuid`](#c_housingsettrackedhouseguid) · [`StartTutorial`](#c_housingstarttutorial) · [`TeleportHome`](#c_housingteleporthome) · [`TryRenameNeighborhood`](#c_housingtryrenameneighborhood) · [`ValidateCreateGuildNeighborhoodSize`](#c_housingvalidatecreateguildneighborhoodsize) · [`ValidateNeighborhoodName`](#c_housingvalidateneighborhoodname) · [`VisitHouse`](#c_housingvisithouse)

**Events:** [`ADD_NEIGHBORHOOD_CHARTER_SIGNATURE`](events-1.md#add_neighborhood_charter_signature) · [`B_NET_NEIGHBORHOOD_LIST_UPDATED`](events-1.md#b_net_neighborhood_list_updated) · [`CLOSE_CHARTER_CONFIRMATION_UI`](events-1.md#close_charter_confirmation_ui) · [`CLOSE_CREATE_CHARTER_NEIGHBORHOOD_UI`](events-1.md#close_create_charter_neighborhood_ui) · [`CLOSE_CREATE_GUILD_NEIGHBORHOOD_UI`](events-1.md#close_create_guild_neighborhood_ui) · [`CREATE_NEIGHBORHOOD_RESULT`](events-1.md#create_neighborhood_result) · [`CURRENT_HOUSE_INFO_RECIEVED`](events-1.md#current_house_info_recieved) · [`CURRENT_HOUSE_INFO_UPDATED`](events-1.md#current_house_info_updated) · [`DECLINE_NEIGHBORHOOD_INVITATION_RESPONSE`](events-1.md#decline_neighborhood_invitation_response) · [`FORCE_REFRESH_HOUSE_FINDER`](events-1.md#force_refresh_house_finder) · [`HOUSE_FINDER_NEIGHBORHOOD_DATA_RECIEVED`](events-1.md#house_finder_neighborhood_data_recieved) · [`HOUSE_INFO_UPDATED`](events-1.md#house_info_updated) · [`HOUSE_LEVEL_CHANGED`](events-1.md#house_level_changed) · [`HOUSE_LEVEL_FAVOR_UPDATED`](events-1.md#house_level_favor_updated) · [`HOUSE_PLOT_ENTERED`](events-1.md#house_plot_entered) · [`HOUSE_PLOT_EXITED`](events-1.md#house_plot_exited) · [`HOUSE_RESERVATION_RESPONSE_RECIEVED`](events-1.md#house_reservation_response_recieved) · [`HOUSE_RESET_COMPLETED`](events-1.md#house_reset_completed) · [`HOUSE_RESET_FAILED`](events-1.md#house_reset_failed) · [`HOUSING_MARKET_AVAILABILITY_UPDATED`](events-1.md#housing_market_availability_updated) · [`HOUSING_SERVICES_AVAILABILITY_UPDATED`](events-2.md#housing_services_availability_updated) · [`IGNORE_NEIGHBORHOOD_RESPONSE`](events-2.md#ignore_neighborhood_response) · [`MOVE_OUT_RESERVATION_UPDATED`](events-2.md#move_out_reservation_updated) · [`NEIGHBORHOOD_GUILD_SIZE_VALIDATED`](events-2.md#neighborhood_guild_size_validated) · [`NEIGHBORHOOD_LIST_UPDATED`](events-2.md#neighborhood_list_updated) · [`NEIGHBORHOOD_NAME_VALIDATED`](events-2.md#neighborhood_name_validated) · [`NEW_HOUSING_ITEM_ACQUIRED`](events-2.md#new_housing_item_acquired) · [`OPEN_CHARTER_CONFIRMATION_UI`](events-2.md#open_charter_confirmation_ui) · [`OPEN_CREATE_CHARTER_NEIGHBORHOOD_UI`](events-2.md#open_create_charter_neighborhood_ui) · [`OPEN_CREATE_GUILD_NEIGHBORHOOD_UI`](events-2.md#open_create_guild_neighborhood_ui) · [`OPEN_NEIGHBORHOOD_CHARTER`](events-2.md#open_neighborhood_charter) · [`OPEN_NEIGHBORHOOD_CHARTER_SIGNATURE_REQUEST`](events-2.md#open_neighborhood_charter_signature_request) · [`PLAYER_CHARACTER_LIST_UPDATED`](events-2.md#player_character_list_updated) · [`PLAYER_HOUSE_LIST_UPDATED`](events-2.md#player_house_list_updated) · [`RECEIVED_HOUSE_LEVEL_REWARDS`](events-2.md#received_house_level_rewards) · [`REMOVE_NEIGHBORHOOD_CHARTER_SIGNATURE`](events-2.md#remove_neighborhood_charter_signature) · [`SHOW_NEIGHBORHOOD_OWNERSHIP_TRANSFER_DIALOG`](events-2.md#show_neighborhood_ownership_transfer_dialog) · [`TRACKED_HOUSE_CHANGED`](events-2.md#tracked_house_changed) · [`VIEW_HOUSES_LIST_RECIEVED`](events-2.md#view_houses_list_recieved)

**Types:** [`Enum.CreateNeighborhoodErrorType`](#enumcreateneighborhooderrortype) · [`Enum.HousingItemToastType`](#enumhousingitemtoasttype)

## Functions

### C_Housing.AcceptNeighborhoodOwnership

```lua
C_Housing.AcceptNeighborhoodOwnership()
```

### C_Housing.CanEditCharter

```lua
canEditCharter = C_Housing.CanEditCharter()
```

| Returns | Type | Notes |
|---|---|---|
| `canEditCharter` | `bool` |  |

### C_Housing.CanTakeReportScreenshot

```lua
reason = C_Housing.CanTakeReportScreenshot(plotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `plotIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `reason` | `InvalidPlotScreenshotReason` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.CreateGuildNeighborhood

```lua
C_Housing.CreateGuildNeighborhood(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.CreateNeighborhoodCharter

```lua
C_Housing.CreateNeighborhoodCharter(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.DeclineNeighborhoodOwnership

```lua
C_Housing.DeclineNeighborhoodOwnership()
```

### C_Housing.DoesFactionMatchNeighborhood

```lua
factionMatches = C_Housing.DoesFactionMatchNeighborhood(neighborhoodGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `factionMatches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.EditNeighborhoodCharter

```lua
C_Housing.EditNeighborhoodCharter(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetCurrentHouseInfo

```lua
houseInfo? = C_Housing.GetCurrentHouseInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `houseInfo` | [`HouseInfo`](types-2.md#houseinfo) | nilable |

### C_Housing.GetCurrentHouseLevelFavor

```lua
C_Housing.GetCurrentHouseLevelFavor(houseGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `houseGuid` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetCurrentHouseRefundAmount

```lua
refundAmount = C_Housing.GetCurrentHouseRefundAmount()
```

| Returns | Type | Notes |
|---|---|---|
| `refundAmount` | `number` |  |

### C_Housing.GetCurrentNeighborhoodGUID

```lua
neighborhoodGUID? = C_Housing.GetCurrentNeighborhoodGUID()
```

| Returns | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` | nilable |

### C_Housing.GetHouseLevelFavorForLevel

```lua
houseFavor = C_Housing.GetHouseLevelFavorForLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `houseFavor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetHouseLevelRewardsForLevel

```lua
C_Housing.GetHouseLevelRewardsForLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetHousingAccessFlags

```lua
accessFlags = C_Housing.GetHousingAccessFlags()
```

| Returns | Type | Notes |
|---|---|---|
| `accessFlags` | `HouseSettingFlags` |  |

### C_Housing.GetMaxHouseLevel

```lua
level = C_Housing.GetMaxHouseLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_Housing.GetNeighborhoodTextureSuffix

```lua
neighborhoodTextureSuffix = C_Housing.GetNeighborhoodTextureSuffix(neighborhoodGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `neighborhoodTextureSuffix` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetOthersOwnedHouses

```lua
C_Housing.GetOthersOwnedHouses(playerGUID?, bnetID?, isInPlayersGuild)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` | optional |
| `bnetID` | `number` | optional |
| `isInPlayersGuild` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetPlayerOwnedHouses

```lua
C_Housing.GetPlayerOwnedHouses()
```

### C_Housing.GetTrackedHouseGuid

```lua
trackedHouse? = C_Housing.GetTrackedHouseGuid()
```

| Returns | Type | Notes |
|---|---|---|
| `trackedHouse` | `WOWGUID` | nilable |

### C_Housing.GetUIMapIDForNeighborhood

```lua
uiMapID? = C_Housing.GetUIMapIDForNeighborhood(neighborhoodGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiMapID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetVisitCooldownInfo

```lua
spellCooldownInfo = C_Housing.GetVisitCooldownInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `spellCooldownInfo` | [`SpellCooldownInfo`](types-2.md#spellcooldowninfo) |  |

Flags: `MayReturnNothing`

### C_Housing.HasHousingExpansionAccess

```lua
hasAccess = C_Housing.HasHousingExpansionAccess()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAccess` | `bool` |  |

### C_Housing.HouseFinderDeclineNeighborhoodInvitation

```lua
C_Housing.HouseFinderDeclineNeighborhoodInvitation()
```

### C_Housing.HouseFinderIgnoreNeighborhood

```lua
C_Housing.HouseFinderIgnoreNeighborhood(neighborhoodGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.HouseFinderRequestNeighborhoods

```lua
C_Housing.HouseFinderRequestNeighborhoods()
```

### C_Housing.HouseFinderRequestReservationAndPort

```lua
C_Housing.HouseFinderRequestReservationAndPort(neighborhoodGuid, plotID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |
| `plotID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.IsHousingMarketCartFullRemoveEnabled

```lua
isHousingMarketCartFullRemoveEnabled = C_Housing.IsHousingMarketCartFullRemoveEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isHousingMarketCartFullRemoveEnabled` | `bool` |  |

### C_Housing.IsHousingMarketEnabled

```lua
isHousingMarketEnabled = C_Housing.IsHousingMarketEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isHousingMarketEnabled` | `bool` |  |

### C_Housing.IsHousingMarketShopEnabled

```lua
isHousingMarketShopEnabled = C_Housing.IsHousingMarketShopEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isHousingMarketShopEnabled` | `bool` |  |

### C_Housing.IsHousingServiceEnabled

```lua
isAvailable = C_Housing.IsHousingServiceEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_Housing.IsInsideHouse

```lua
isInside = C_Housing.IsInsideHouse()
```

| Returns | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

### C_Housing.IsInsideHouseOrPlot

```lua
isInside = C_Housing.IsInsideHouseOrPlot()
```

| Returns | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

### C_Housing.IsInsideOwnedHouse

```lua
isInsideOwnedHouse = C_Housing.IsInsideOwnedHouse()
```

| Returns | Type | Notes |
|---|---|---|
| `isInsideOwnedHouse` | `bool` |  |

### C_Housing.IsInsideOwnedHouseOrPlot

```lua
isInsideOwnedHouseOrPlot = C_Housing.IsInsideOwnedHouseOrPlot()
```

| Returns | Type | Notes |
|---|---|---|
| `isInsideOwnedHouseOrPlot` | `bool` |  |

### C_Housing.IsInsideOwnedPlot

```lua
isInside = C_Housing.IsInsideOwnedPlot()
```

| Returns | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

### C_Housing.IsInsidePlot

```lua
isInside = C_Housing.IsInsidePlot()
```

| Returns | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

### C_Housing.IsOnNeighborhoodMap

```lua
isOnNeighborhoodMap = C_Housing.IsOnNeighborhoodMap()
```

| Returns | Type | Notes |
|---|---|---|
| `isOnNeighborhoodMap` | `bool` |  |

### C_Housing.LeaveHouse

```lua
C_Housing.LeaveHouse()
```

### C_Housing.OnCharterConfirmationAccepted

```lua
C_Housing.OnCharterConfirmationAccepted()
```

### C_Housing.OnCharterConfirmationClosed

```lua
C_Housing.OnCharterConfirmationClosed()
```

### C_Housing.OnCreateCharterNeighborhoodClosed

```lua
C_Housing.OnCreateCharterNeighborhoodClosed()
```

### C_Housing.OnCreateGuildNeighborhoodClosed

```lua
C_Housing.OnCreateGuildNeighborhoodClosed()
```

### C_Housing.OnHouseFinderClickPlot

```lua
C_Housing.OnHouseFinderClickPlot(plotID)
```

| Argument | Type | Notes |
|---|---|---|
| `plotID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.OnRequestSignatureClicked

```lua
C_Housing.OnRequestSignatureClicked()
```

### C_Housing.OnSignCharterClicked

```lua
C_Housing.OnSignCharterClicked(charterOwnerGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `charterOwnerGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.RelinquishHouse

```lua
C_Housing.RelinquishHouse(houseGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `houseGuid` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.RequestCurrentHouseInfo

```lua
C_Housing.RequestCurrentHouseInfo()
```

### C_Housing.RequestHouseFinderNeighborhoodData

```lua
C_Housing.RequestHouseFinderNeighborhoodData(neighborhoodGuid, neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.RequestPlayerCharacterList

```lua
C_Housing.RequestPlayerCharacterList()
```

### C_Housing.ResetHouse

```lua
C_Housing.ResetHouse(resetScope)
```

Resets all contents of the house, based on the provided scope; API restricted to ensure this can't be triggered without the player getting ample notice and confirmation

| Argument | Type | Notes |
|---|---|---|
| `resetScope` | [`HousingHouseScope`](types.md#enumhousinghousescope) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Housing.ReturnAfterVisitingHouse

```lua
C_Housing.ReturnAfterVisitingHouse()
```

Flags: `HasRestrictions`

### C_Housing.SaveHouseSettings

```lua
C_Housing.SaveHouseSettings(playerGUID, accessFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |
| `accessFlags` | `HouseSettingFlags` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.SearchBNetFriendNeighborhoods

```lua
isValidBnetFriend = C_Housing.SearchBNetFriendNeighborhoods(bnetName)
```

| Argument | Type | Notes |
|---|---|---|
| `bnetName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValidBnetFriend` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.SearchBNetFriendNeighborhoodsByID

```lua
isValidBnetFriend = C_Housing.SearchBNetFriendNeighborhoodsByID(bnetID)
```

| Argument | Type | Notes |
|---|---|---|
| `bnetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValidBnetFriend` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.SetTrackedHouseGuid

```lua
C_Housing.SetTrackedHouseGuid(trackedHouse?)
```

| Argument | Type | Notes |
|---|---|---|
| `trackedHouse` | `WOWGUID` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.StartTutorial

```lua
C_Housing.StartTutorial()
```

### C_Housing.TeleportHome

```lua
C_Housing.TeleportHome(neighborhoodGUID, houseGUID, plotID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |
| `houseGUID` | `WOWGUID` |  |
| `plotID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_Housing.TryRenameNeighborhood

```lua
C_Housing.TryRenameNeighborhood(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.ValidateCreateGuildNeighborhoodSize

```lua
C_Housing.ValidateCreateGuildNeighborhoodSize()
```

### C_Housing.ValidateNeighborhoodName

```lua
C_Housing.ValidateNeighborhoodName(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.VisitHouse

```lua
C_Housing.VisitHouse(neighborhoodGUID, houseGUID, plotID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |
| `houseGUID` | `WOWGUID` |  |
| `plotID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.CreateNeighborhoodErrorType

Enumeration · from [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Profanity` | `1` |  |
| `UndersizedGuild` | `2` |  |
| `OversizedGuild` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.HousingItemToastType

Enumeration · from [HousingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Room` | `0` |  |
| `Fixture` | `1` |  |
| `Customization` | `2` |  |
| `Decor` | `3` |  |
| `HouseType` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4
