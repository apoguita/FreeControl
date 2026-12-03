# C_HousingBlueprint

[API index](README.md)

Namespace · 19 functions on WoW Forever, 19 documented by Blizzard

Blizzard system [HousingBlueprintUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingBlueprintUIDocumentation.lua)

**Functions:** [`CanExportRoom`](#c_housingblueprintcanexportroom) · [`CanExportTypeFromCurrentLocation`](#c_housingblueprintcanexporttypefromcurrentlocation) · [`CanImportTypeFromCurrentLocation`](#c_housingblueprintcanimporttypefromcurrentlocation) · [`DeleteBlueprint`](#c_housingblueprintdeleteblueprint) · [`ExportBlueprint`](#c_housingblueprintexportblueprint) · [`ExportRoomBlueprint`](#c_housingblueprintexportroomblueprint) · [`GetBlueprintHyperlink`](#c_housingblueprintgetblueprinthyperlink) · [`GetBlueprintTypeForCode`](#c_housingblueprintgetblueprinttypeforcode) · [`GetExportAvailability`](#c_housingblueprintgetexportavailability) · [`GetFeatureAvailability`](#c_housingblueprintgetfeatureavailability) · [`GetImportAvailability`](#c_housingblueprintgetimportavailability) · [`ImportBlueprint`](#c_housingblueprintimportblueprint) · [`IsShareCodeValid`](#c_housingblueprintissharecodevalid) · [`RenameBlueprint`](#c_housingblueprintrenameblueprint) · [`RequestBlueprintCollection`](#c_housingblueprintrequestblueprintcollection) · [`RequestBlueprintContents`](#c_housingblueprintrequestblueprintcontents) · [`RequestBlueprintContentsForContext`](#c_housingblueprintrequestblueprintcontentsforcontext) · [`StartImportRoomBlueprint`](#c_housingblueprintstartimportroomblueprint) · [`UpdateBlueprintStringFromInput`](#c_housingblueprintupdateblueprintstringfrominput)

**Events:** [`HOUSING_BLUEPRINTS_AVAILABILITY_CHANGED`](events-1.md#housing_blueprints_availability_changed) · [`HOUSING_BLUEPRINT_COLLECTION_FAILURE`](events-1.md#housing_blueprint_collection_failure) · [`HOUSING_BLUEPRINT_COLLECTION_RECEIVED`](events-1.md#housing_blueprint_collection_received) · [`HOUSING_BLUEPRINT_CONTENTS_FAILURE`](events-1.md#housing_blueprint_contents_failure) · [`HOUSING_BLUEPRINT_CONTENTS_RECEIVED`](events-1.md#housing_blueprint_contents_received) · [`HOUSING_BLUEPRINT_DELETE_FAILURE`](events-1.md#housing_blueprint_delete_failure) · [`HOUSING_BLUEPRINT_DELETE_SUCCESS`](events-1.md#housing_blueprint_delete_success) · [`HOUSING_BLUEPRINT_EXPORT_FAILURE`](events-1.md#housing_blueprint_export_failure) · [`HOUSING_BLUEPRINT_EXPORT_SUCCESS`](events-1.md#housing_blueprint_export_success) · [`HOUSING_BLUEPRINT_IMPORT_FAILURE`](events-1.md#housing_blueprint_import_failure) · [`HOUSING_BLUEPRINT_IMPORT_STARTED`](events-1.md#housing_blueprint_import_started) · [`HOUSING_BLUEPRINT_IMPORT_SUCCESS`](events-1.md#housing_blueprint_import_success) · [`HOUSING_BLUEPRINT_RENAME_FAILURE`](events-1.md#housing_blueprint_rename_failure) · [`HOUSING_BLUEPRINT_RENAME_SUCCESS`](events-1.md#housing_blueprint_rename_success)

## Functions

### C_HousingBlueprint.CanExportRoom

```lua
canExport = C_HousingBlueprint.CanExportRoom(roomGUID)
```

Returns true if the specific room is allowed to be exported

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `canExport` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.CanExportTypeFromCurrentLocation

```lua
locationValid = C_HousingBlueprint.CanExportTypeFromCurrentLocation(type)
```

Returns true if the player's current location is a valid place to attempt to export a specific kind of blueprint

| Argument | Type | Notes |
|---|---|---|
| `type` | [`HousingBlueprintType`](types.md#enumhousingblueprinttype) |  |

| Returns | Type | Notes |
|---|---|---|
| `locationValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.CanImportTypeFromCurrentLocation

```lua
locationValid = C_HousingBlueprint.CanImportTypeFromCurrentLocation(type)
```

Returns true if the player's current location is a valid place to attempt to import a specific kind of blueprint

| Argument | Type | Notes |
|---|---|---|
| `type` | [`HousingBlueprintType`](types.md#enumhousingblueprinttype) |  |

| Returns | Type | Notes |
|---|---|---|
| `locationValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.DeleteBlueprint

```lua
C_HousingBlueprint.DeleteBlueprint(blueprintID)
```

Delete the specified owned blueprint; Listen for HousingBlueprintDeleteSuccess and HousingBlueprintDeleteFailure for results

| Argument | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.ExportBlueprint

```lua
C_HousingBlueprint.ExportBlueprint(type, name)
```

Saves out a new Blueprint of the specified type, using the specified name, if available, based on where the player is currently standing (see GetExportAvailability); Listen for HousingBlueprintExportSuccess and HousingBlueprintExportFailure for results

| Argument | Type | Notes |
|---|---|---|
| `type` | [`HousingBlueprintType`](types.md#enumhousingblueprinttype) |  |
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.ExportRoomBlueprint

```lua
C_HousingBlueprint.ExportRoomBlueprint(name, roomGUID)
```

Saves out a new Blueprint of the specified room, using the specified name, if available (see GetExportAvailability); Listen for HousingBlueprintExportSuccess and HousingBlueprintExportFailure for results

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `roomGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.GetBlueprintHyperlink

```lua
hyperLink = C_HousingBlueprint.GetBlueprintHyperlink(blueprintShareCode)
```

| Argument | Type | Notes |
|---|---|---|
| `blueprintShareCode` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `hyperLink` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.GetBlueprintTypeForCode

```lua
type = C_HousingBlueprint.GetBlueprintTypeForCode(shareCode)
```

Returns what type of Blueprint the specified code is for; Will return HousingBlueprintType.None if code is invalid; Does NOT check whether the shareCode actually matches up to a real valid Blueprint

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `type` | [`HousingBlueprintType`](types.md#enumhousingblueprinttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.GetExportAvailability

```lua
availability = C_HousingBlueprint.GetExportAvailability()
```

Returns success if the player can currently export Blueprints, or a specific error type (ex: invalid location or permissions)

| Returns | Type | Notes |
|---|---|---|
| `availability` | [`HousingResult`](types.md#enumhousingresult) |  |

### C_HousingBlueprint.GetFeatureAvailability

```lua
blueprintsAvailability = C_HousingBlueprint.GetFeatureAvailability()
```

Returns success if Blueprints as a feature is currently enabled and available

| Returns | Type | Notes |
|---|---|---|
| `blueprintsAvailability` | [`HousingResult`](types.md#enumhousingresult) |  |

### C_HousingBlueprint.GetImportAvailability

```lua
availability = C_HousingBlueprint.GetImportAvailability()
```

Returns success if the player can currently import Blueprints, or a specific error type (ex: invalid location or permissions)

| Returns | Type | Notes |
|---|---|---|
| `availability` | [`HousingResult`](types.md#enumhousingresult) |  |

### C_HousingBlueprint.ImportBlueprint

```lua
C_HousingBlueprint.ImportBlueprint(shareCode)
```

Imports the specified blueprint, if available (see GetImportAvailability and CanImportTypeFromCurrentLocation); Listen for HousingBlueprintImportSuccess and HousingBlueprintImportFailure for results

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.IsShareCodeValid

```lua
isValid = C_HousingBlueprint.IsShareCodeValid(shareCode)
```

Returns true if the string matches the valid expected format for a Blueprint Share Code; Does NOT check whether the shareCode actually matches up to a real valid Blueprint

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.RenameBlueprint

```lua
C_HousingBlueprint.RenameBlueprint(blueprintID, newName)
```

Rename the specified owned blueprint to the specified name; Listen for HousingBlueprintRenameSuccess and HousingBlueprintRenameFailure for results

| Argument | Type | Notes |
|---|---|---|
| `blueprintID` | `BigUInteger` |  |
| `newName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.RequestBlueprintCollection

```lua
C_HousingBlueprint.RequestBlueprintCollection()
```

Request the full list of all of the player's Blueprints; This is async, either the HOUSING_BLUEPRINT_COLLECTION_RECEIVED or HOUSING_BLUEPRINT_COLLECTION_FAILURE event will eventually be fired as a result

### C_HousingBlueprint.RequestBlueprintContents

```lua
C_HousingBlueprint.RequestBlueprintContents(shareCode)
```

Request the full contents of a specific Blueprint, in context of the current owned plot or house (if any); This is async as content info includes dynamic data from the server, either the HOUSING_BLUEPRINT_CONTENTS_RECEIVED or HOUSING_BLUEPRINT_CONTENTS_FAILURE event will eventually be fired as a result; Calling this again before a prior request has finished will cancel the prior request

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.RequestBlueprintContentsForContext

```lua
C_HousingBlueprint.RequestBlueprintContentsForContext(shareCode, optionalHouseGUID?)
```

Request the full contents of a specific Blueprint, either in context of a specific owned House or plot, or explicitly outside of any specific context; Typically used to update missing requirement info from previously-retrieved contents; See RequestBlueprintContents for other notes

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |
| `optionalHouseGUID` | `WOWGUID` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.StartImportRoomBlueprint

```lua
C_HousingBlueprint.StartImportRoomBlueprint(shareCode)
```

Start the process of importing a Room Blueprint. This will lead to Layout Mode being opened, so the player can then select an available door to attach the room to

| Argument | Type | Notes |
|---|---|---|
| `shareCode` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBlueprint.UpdateBlueprintStringFromInput

```lua
updatedShareCode = C_HousingBlueprint.UpdateBlueprintStringFromInput(inputShareCode)
```

| Argument | Type | Notes |
|---|---|---|
| `inputShareCode` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `updatedShareCode` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`
