# C_EventToastManager

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [UIEventToastManagerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIEventToastManagerDocumentation.lua)

**Functions:** [`GetLevelUpDisplayToastsFromLevel`](#c_eventtoastmanagergetlevelupdisplaytoastsfromlevel) · [`GetNextToastToDisplay`](#c_eventtoastmanagergetnexttoasttodisplay) · [`RemoveCurrentToast`](#c_eventtoastmanagerremovecurrenttoast)

**Events:** [`DISPLAY_EVENT_TOASTS`](events-1.md#display_event_toasts) · [`DISPLAY_EVENT_TOAST_LINK`](events-1.md#display_event_toast_link)

**Types:** [`EventToastInfo`](#eventtoastinfo)

## Functions

### C_EventToastManager.GetLevelUpDisplayToastsFromLevel

```lua
toastInfo = C_EventToastManager.GetLevelUpDisplayToastsFromLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `toastInfo` | `table`&lt;[`EventToastInfo`](#eventtoastinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EventToastManager.GetNextToastToDisplay

```lua
toastInfo = C_EventToastManager.GetNextToastToDisplay()
```

| Returns | Type | Notes |
|---|---|---|
| `toastInfo` | [`EventToastInfo`](#eventtoastinfo) |  |

Flags: `MayReturnNothing`

### C_EventToastManager.RemoveCurrentToast

```lua
C_EventToastManager.RemoveCurrentToast()
```

## Types

### EventToastInfo

Structure · from [UIEventToastManagerInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIEventToastManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `eventToastID` | `number` |  |
| `title` | `string` |  |
| `subtitle` | `string` |  |
| `instructionText` | `string` |  |
| `iconFileID` | `fileID` |  |
| `subIcon` | `textureAtlas` | nilable |
| `link` | `string` |  |
| `qualityString` | `string` | nilable |
| `quality` | `number` | nilable |
| `eventType` | [`EventToastEventType`](types.md#enumeventtoasteventtype) |  |
| `displayType` | [`EventToastDisplayType`](types.md#enumeventtoastdisplaytype) |  |
| `uiTextureKit` | `textureKit` |  |
| `sortOrder` | `number` |  |
| `time` | `number` | nilable |
| `uiWidgetSetID` | `number` | nilable |
| `extraUiWidgetSetID` | `number` | nilable |
| `titleTooltip` | `string` | nilable |
| `subtitleTooltip` | `string` | nilable |
| `titleTooltipUiWidgetSetID` | `number` | nilable |
| `subtitleTooltipUiWidgetSetID` | `number` | nilable |
| `showSoundKitID` | `number` | nilable |
| `hideSoundKitID` | `number` | nilable |
| `colorTint` | `colorRGB` (`ColorMixin`) | nilable |
| `flags` | `number` |  |
