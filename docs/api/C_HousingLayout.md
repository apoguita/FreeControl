# C_HousingLayout

[API index](README.md)

Namespace · 41 functions on WoW Forever, 41 documented by Blizzard

Blizzard system [HousingLayoutUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/HousingLayoutUIDocumentation.lua)

**Functions:** [`AnyRoomsOnFloor`](#c_housinglayoutanyroomsonfloor) · [`CancelActiveLayoutEditing`](#c_housinglayoutcancelactivelayoutediting) · [`CanSetViewedFloor`](#c_housinglayoutcansetviewedfloor) · [`ConfirmStairChoice`](#c_housinglayoutconfirmstairchoice) · [`DeselectFloorplan`](#c_housinglayoutdeselectfloorplan) · [`DeselectRoomOrDoor`](#c_housinglayoutdeselectroomordoor) · [`GetBaseRoomFloor`](#c_housinglayoutgetbaseroomfloor) · [`GetHighestOccupiedFloorIndex`](#c_housinglayoutgethighestoccupiedfloorindex) · [`GetLowestOccupiedFloorIndex`](#c_housinglayoutgetlowestoccupiedfloorindex) · [`GetNumActiveRooms`](#c_housinglayoutgetnumactiverooms) · [`GetRoomPlacementBudget`](#c_housinglayoutgetroomplacementbudget) · [`GetRoomPlayerIsIn`](#c_housinglayoutgetroomplayerisin) · [`GetSelectedBlueprintFloorplan`](#c_housinglayoutgetselectedblueprintfloorplan) · [`GetSelectedDoor`](#c_housinglayoutgetselecteddoor) · [`GetSelectedFloorplan`](#c_housinglayoutgetselectedfloorplan) · [`GetSelectedRoom`](#c_housinglayoutgetselectedroom) · [`GetSelectedStairwellRoomCount`](#c_housinglayoutgetselectedstairwellroomcount) · [`GetSpentPlacementBudget`](#c_housinglayoutgetspentplacementbudget) · [`GetViewedFloor`](#c_housinglayoutgetviewedfloor) · [`HasAnySelections`](#c_housinglayouthasanyselections) · [`HasRoomPlacementBudget`](#c_housinglayouthasroomplacementbudget) · [`HasSelectedBlueprintFloorplan`](#c_housinglayouthasselectedblueprintfloorplan) · [`HasSelectedDoor`](#c_housinglayouthasselecteddoor) · [`HasSelectedFloorplan`](#c_housinglayouthasselectedfloorplan) · [`HasSelectedRoom`](#c_housinglayouthasselectedroom) · [`HasStairs`](#c_housinglayouthasstairs) · [`HasValidConnection`](#c_housinglayouthasvalidconnection) · [`IsBaseRoom`](#c_housinglayoutisbaseroom) · [`IsDraggingRoom`](#c_housinglayoutisdraggingroom) · [`MoveDraggedRoom`](#c_housinglayoutmovedraggedroom) · [`MoveLayoutCamera`](#c_housinglayoutmovelayoutcamera) · [`RemoveRoom`](#c_housinglayoutremoveroom) · [`RoomHasStairs`](#c_housinglayoutroomhasstairs) · [`RotateFocusedRoom`](#c_housinglayoutrotatefocusedroom) · [`RotateRoom`](#c_housinglayoutrotateroom) · [`SelectFloorplan`](#c_housinglayoutselectfloorplan) · [`SetViewedFloor`](#c_housinglayoutsetviewedfloor) · [`StartDrag`](#c_housinglayoutstartdrag) · [`StopDrag`](#c_housinglayoutstopdrag) · [`StopDraggingRoom`](#c_housinglayoutstopdraggingroom) · [`ZoomLayoutCamera`](#c_housinglayoutzoomlayoutcamera)

**Events:** [`HOUSING_LAYOUT_DOOR_SELECTED`](events-1.md#housing_layout_door_selected) · [`HOUSING_LAYOUT_DOOR_SELECTION_CHANGED`](events-1.md#housing_layout_door_selection_changed) · [`HOUSING_LAYOUT_DRAG_TARGET_CHANGED`](events-1.md#housing_layout_drag_target_changed) · [`HOUSING_LAYOUT_FLOORPLAN_SELECTION_CHANGED`](events-1.md#housing_layout_floorplan_selection_changed) · [`HOUSING_LAYOUT_OCCUPIED_FLOOR_RANGE_CHANGED`](events-1.md#housing_layout_occupied_floor_range_changed) · [`HOUSING_LAYOUT_PIN_FRAMES_RELEASED`](events-1.md#housing_layout_pin_frames_released) · [`HOUSING_LAYOUT_PIN_FRAME_ADDED`](events-1.md#housing_layout_pin_frame_added) · [`HOUSING_LAYOUT_PIN_FRAME_RELEASED`](events-1.md#housing_layout_pin_frame_released) · [`HOUSING_LAYOUT_ROOM_COMPONENT_THEME_SET_CHANGED`](events-1.md#housing_layout_room_component_theme_set_changed) · [`HOUSING_LAYOUT_ROOM_MOVED`](events-1.md#housing_layout_room_moved) · [`HOUSING_LAYOUT_ROOM_MOVE_INVALID`](events-1.md#housing_layout_room_move_invalid) · [`HOUSING_LAYOUT_ROOM_RECEIVED`](events-1.md#housing_layout_room_received) · [`HOUSING_LAYOUT_ROOM_REMOVED`](events-1.md#housing_layout_room_removed) · [`HOUSING_LAYOUT_ROOM_RETURNED`](events-1.md#housing_layout_room_returned) · [`HOUSING_LAYOUT_ROOM_SELECTION_CHANGED`](events-1.md#housing_layout_room_selection_changed) · [`HOUSING_LAYOUT_ROOM_SNAPPED`](events-1.md#housing_layout_room_snapped) · [`HOUSING_LAYOUT_VIEWED_FLOOR_CHANGED`](events-1.md#housing_layout_viewed_floor_changed) · [`SHOW_STAIR_DIRECTION_CONFIRMATION`](events-2.md#show_stair_direction_confirmation)

## Functions

### C_HousingLayout.AnyRoomsOnFloor

```lua
anyRooms = C_HousingLayout.AnyRoomsOnFloor(floor)
```

| Argument | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `anyRooms` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.CancelActiveLayoutEditing

```lua
C_HousingLayout.CancelActiveLayoutEditing()
```

### C_HousingLayout.CanSetViewedFloor

```lua
canSet = C_HousingLayout.CanSetViewedFloor(floor)
```

| Argument | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.ConfirmStairChoice

```lua
C_HousingLayout.ConfirmStairChoice(choice?)
```

| Argument | Type | Notes |
|---|---|---|
| `choice` | [`HousingLayoutStairDirection`](types.md#enumhousinglayoutstairdirection) | optional; If not set, the pending stair operation will be cancelled |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.DeselectFloorplan

```lua
C_HousingLayout.DeselectFloorplan()
```

### C_HousingLayout.DeselectRoomOrDoor

```lua
C_HousingLayout.DeselectRoomOrDoor()
```

### C_HousingLayout.GetBaseRoomFloor

```lua
floor = C_HousingLayout.GetBaseRoomFloor()
```

| Returns | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

### C_HousingLayout.GetHighestOccupiedFloorIndex

```lua
highestFloorIndex = C_HousingLayout.GetHighestOccupiedFloorIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `highestFloorIndex` | `number` |  |

### C_HousingLayout.GetLowestOccupiedFloorIndex

```lua
lowestFloorIndex = C_HousingLayout.GetLowestOccupiedFloorIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `lowestFloorIndex` | `number` |  |

### C_HousingLayout.GetNumActiveRooms

```lua
numRooms = C_HousingLayout.GetNumActiveRooms()
```

| Returns | Type | Notes |
|---|---|---|
| `numRooms` | `number` |  |

### C_HousingLayout.GetRoomPlacementBudget

```lua
placementBudget? = C_HousingLayout.GetRoomPlacementBudget()
```

Returns the max room placement budget for the current owned house's interior; Can be increased via house level

| Returns | Type | Notes |
|---|---|---|
| `placementBudget` | `number` | nilable; Will be nil if not in an owned House or Plot |

### C_HousingLayout.GetRoomPlayerIsIn

```lua
roomGUID = C_HousingLayout.GetRoomPlayerIsIn()
```

Returns the guid of the interior room the player is standing in, or nil if not currently standing in one

| Returns | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

Flags: `MayReturnNothing`

### C_HousingLayout.GetSelectedBlueprintFloorplan

```lua
roomID, shareCode = C_HousingLayout.GetSelectedBlueprintFloorplan()
```

| Returns | Type | Notes |
|---|---|---|
| `roomID` | `number` |  |
| `shareCode` | `cstring` |  |

Flags: `MayReturnNothing`

### C_HousingLayout.GetSelectedDoor

```lua
selectedDoorComponentID, roomGUID = C_HousingLayout.GetSelectedDoor()
```

If a door is selected, returns its component id and the guid of the room it belongs to; Otherwise returns nothing

| Returns | Type | Notes |
|---|---|---|
| `selectedDoorComponentID` | `number` |  |
| `roomGUID` | `WOWGUID` |  |

Flags: `MayReturnNothing`

### C_HousingLayout.GetSelectedFloorplan

```lua
roomID? = C_HousingLayout.GetSelectedFloorplan()
```

| Returns | Type | Notes |
|---|---|---|
| `roomID` | `number` | nilable |

### C_HousingLayout.GetSelectedRoom

```lua
roomGUID = C_HousingLayout.GetSelectedRoom()
```

If a Room is selected, returns the room's guid; Otherwise returns nothing

| Returns | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

Flags: `MayReturnNothing`

### C_HousingLayout.GetSelectedStairwellRoomCount

```lua
stairwellRoomCount = C_HousingLayout.GetSelectedStairwellRoomCount()
```

| Returns | Type | Notes |
|---|---|---|
| `stairwellRoomCount` | `number` |  |

### C_HousingLayout.GetSpentPlacementBudget

```lua
spentPlacementBudget? = C_HousingLayout.GetSpentPlacementBudget()
```

Returns how much of the current owned house's room placement budget has been spent; Different kinds of rooms take up different budget amounts, so this value isn't an individual room count, see GetNumActiveRooms for that

| Returns | Type | Notes |
|---|---|---|
| `spentPlacementBudget` | `number` | nilable; Will be nil if not in an owned House |

### C_HousingLayout.GetViewedFloor

```lua
floor = C_HousingLayout.GetViewedFloor()
```

| Returns | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

### C_HousingLayout.HasAnySelections

```lua
hasAnySelections = C_HousingLayout.HasAnySelections()
```

Returns true if any room, door, or floorplan is currently selected or being dragged

| Returns | Type | Notes |
|---|---|---|
| `hasAnySelections` | `bool` |  |

### C_HousingLayout.HasRoomPlacementBudget

```lua
hasBudget = C_HousingLayout.HasRoomPlacementBudget()
```

Returns whether there's a max room placement budget available and active for the current player, in the current house's interior

| Returns | Type | Notes |
|---|---|---|
| `hasBudget` | `bool` |  |

### C_HousingLayout.HasSelectedBlueprintFloorplan

```lua
hasSelectedBlueprintFloorplan = C_HousingLayout.HasSelectedBlueprintFloorplan()
```

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedBlueprintFloorplan` | `bool` |  |

### C_HousingLayout.HasSelectedDoor

```lua
hasSelectedDoor = C_HousingLayout.HasSelectedDoor()
```

Returns true if a door component is currently selected

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedDoor` | `bool` |  |

### C_HousingLayout.HasSelectedFloorplan

```lua
hasSelectedFloorplan = C_HousingLayout.HasSelectedFloorplan()
```

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedFloorplan` | `bool` |  |

### C_HousingLayout.HasSelectedRoom

```lua
hasSelectedRoom = C_HousingLayout.HasSelectedRoom()
```

Returns true if a room is selected, will NOT return true if a door is selected

| Returns | Type | Notes |
|---|---|---|
| `hasSelectedRoom` | `bool` |  |

### C_HousingLayout.HasStairs

```lua
hasStairs = C_HousingLayout.HasStairs(roomRecordID)
```

| Argument | Type | Notes |
|---|---|---|
| `roomRecordID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasStairs` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.HasValidConnection

```lua
canPlace = C_HousingLayout.HasValidConnection(roomGUID, componentID, roomId)
```

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `roomId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canPlace` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.IsBaseRoom

```lua
isBaseRoom = C_HousingLayout.IsBaseRoom(roomGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isBaseRoom` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.IsDraggingRoom

```lua
isDragging, isAccessibleDrag = C_HousingLayout.IsDraggingRoom()
```

| Returns | Type | Notes |
|---|---|---|
| `isDragging` | `bool` |  |
| `isAccessibleDrag` | `bool` |  |

### C_HousingLayout.MoveDraggedRoom

```lua
C_HousingLayout.MoveDraggedRoom(sourceDoorIndex, destRoom, destDoorIndex)
```

Attempt to move the room currently being dragged to a specific connection point on a specific other room

| Argument | Type | Notes |
|---|---|---|
| `sourceDoorIndex` | `number` |  |
| `destRoom` | `WOWGUID` |  |
| `destDoorIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.MoveLayoutCamera

```lua
C_HousingLayout.MoveLayoutCamera(direction, isPressed)
```

| Argument | Type | Notes |
|---|---|---|
| `direction` | [`HousingLayoutCameraDirection`](types.md#enumhousinglayoutcameradirection) |  |
| `isPressed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.RemoveRoom

```lua
C_HousingLayout.RemoveRoom(roomGUID)
```

Attempt to return a previously placed room to the House Chest

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.RoomHasStairs

```lua
hasStairs = C_HousingLayout.RoomHasStairs(roomGUID)
```

Returns true of the provided roomGUID is a stairwell. Returns false if roomGUID is invalid

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasStairs` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.RotateFocusedRoom

```lua
C_HousingLayout.RotateFocusedRoom(isLeft)
```

Rotates either the currently dragged or currently selected room, if either exist

| Argument | Type | Notes |
|---|---|---|
| `isLeft` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.RotateRoom

```lua
C_HousingLayout.RotateRoom(roomGUID, isLeft)
```

Attempt to rotate an already placed room

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `isLeft` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.SelectFloorplan

```lua
C_HousingLayout.SelectFloorplan(roomID)
```

| Argument | Type | Notes |
|---|---|---|
| `roomID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.SetViewedFloor

```lua
C_HousingLayout.SetViewedFloor(floor)
```

| Argument | Type | Notes |
|---|---|---|
| `floor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingLayout.StartDrag

```lua
C_HousingLayout.StartDrag()
```

### C_HousingLayout.StopDrag

```lua
C_HousingLayout.StopDrag()
```

### C_HousingLayout.StopDraggingRoom

```lua
C_HousingLayout.StopDraggingRoom()
```

### C_HousingLayout.ZoomLayoutCamera

```lua
zoomChanged = C_HousingLayout.ZoomLayoutCamera(zoomIn)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomIn` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `zoomChanged` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
