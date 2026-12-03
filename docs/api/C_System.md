# C_System

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [SystemInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemDocumentation.lua)

**Functions:** [`GetFrameStack`](#c_systemgetframestack)

**Events:** [`CAPTUREFRAMES_FAILED`](events-1.md#captureframes_failed) · [`CAPTUREFRAMES_SUCCEEDED`](events-1.md#captureframes_succeeded) · [`DISABLE_TAXI_BENCHMARK`](events-1.md#disable_taxi_benchmark) · [`ENABLE_TAXI_BENCHMARK`](events-1.md#enable_taxi_benchmark) · [`FIRST_FRAME_RENDERED`](events-1.md#first_frame_rendered) · [`GENERIC_ERROR`](events-1.md#generic_error) · [`GLOBAL_MOUSE_DOWN`](events-1.md#global_mouse_down) · [`GLOBAL_MOUSE_UP`](events-1.md#global_mouse_up) · [`GLOBAL_REGION_MOUSE_DOWN`](events-1.md#global_region_mouse_down) · [`GLOBAL_REGION_MOUSE_UP`](events-1.md#global_region_mouse_up) · [`INITIAL_HOTFIXES_APPLIED`](events-2.md#initial_hotfixes_applied) · [`LOC_RESULT`](events-2.md#loc_result) · [`LOGOUT_CANCEL`](events-2.md#logout_cancel) · [`PLAYER_CAMPING`](events-2.md#player_camping) · [`PLAYER_ENTERING_WORLD`](events-2.md#player_entering_world) · [`PLAYER_LEAVING_WORLD`](events-2.md#player_leaving_world) · [`PLAYER_LOGIN`](events-2.md#player_login) · [`PLAYER_LOGOUT`](events-2.md#player_logout) · [`PLAYER_QUITING`](events-2.md#player_quiting) · [`SEARCH_DB_LOADED`](events-2.md#search_db_loaded) · [`SHARD_TRANSFER`](events-2.md#shard_transfer) · [`SHARD_TRANSFER_CANCELLED`](events-2.md#shard_transfer_cancelled) · [`SHARD_TRANSFER_IMMINENT`](events-2.md#shard_transfer_imminent) · [`STREAMING_ICON`](events-2.md#streaming_icon) · [`SYSMSG`](events-2.md#sysmsg) · [`TIME_PLAYED_MSG`](events-2.md#time_played_msg) · [`UI_ERROR_MESSAGE`](events-2.md#ui_error_message) · [`UI_ERROR_POPUP`](events-2.md#ui_error_popup) · [`UI_INFO_MESSAGE`](events-2.md#ui_info_message) · [`VARIABLES_LOADED`](events-2.md#variables_loaded) · [`WOW_MOUSE_NOT_FOUND`](events-2.md#wow_mouse_not_found)

## Functions

### C_System.GetFrameStack

```lua
objects = C_System.GetFrameStack()
```

| Returns | Type | Notes |
|---|---|---|
| `objects` | `table`&lt;`ScriptRegion`&gt; |  |
