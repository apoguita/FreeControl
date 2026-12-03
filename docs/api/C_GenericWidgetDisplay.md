# C_GenericWidgetDisplay

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [GenericWidgetDisplay](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIGenericWidgetDisplayDocumentation.lua)

**Functions:** [`Acknowledge`](#c_genericwidgetdisplayacknowledge) · [`Close`](#c_genericwidgetdisplayclose)

**Events:** [`GENERIC_WIDGET_DISPLAY_SHOW`](events-1.md#generic_widget_display_show)

**Types:** [`GenericWidgetDisplayFrameInfo`](#genericwidgetdisplayframeinfo)

## Functions

### C_GenericWidgetDisplay.Acknowledge

```lua
C_GenericWidgetDisplay.Acknowledge()
```

### C_GenericWidgetDisplay.Close

```lua
C_GenericWidgetDisplay.Close()
```

## Types

### GenericWidgetDisplayFrameInfo

Structure · from [GenericWidgetDisplay](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIGenericWidgetDisplayDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `uiWidgetSetID` | `number` | nilable |
| `uiTextureKit` | `textureKit` | nilable |
| `title` | `string` | nilable |
| `frameWidth` | `number` |  |
| `frameHeight` | `number` |  |
| `extraButtonText` | `string` | nilable |
| `closeButtonText` | `string` | nilable |
