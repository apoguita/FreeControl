# C_UI

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [UI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIManagerDocumentation.lua)

**Functions:** [`DoesAnyDisplayHaveNotch`](#c_uidoesanydisplayhavenotch) · [`GetTopLeftNotchSafeRegion`](#c_uigettopleftnotchsaferegion) · [`GetTopRightNotchSafeRegion`](#c_uigettoprightnotchsaferegion) · [`GetUIParent`](#c_uigetuiparent) · [`GetWorldFrame`](#c_uigetworldframe) · [`Reload`](#c_uireload) · [`ShouldUIParentAvoidNotch`](#c_uishoulduiparentavoidnotch)

**Events:** [`NOTCHED_DISPLAY_MODE_CHANGED`](events-2.md#notched_display_mode_changed) · [`UI_SCALE_CHANGED`](events-2.md#ui_scale_changed)

## Functions

### C_UI.DoesAnyDisplayHaveNotch

```lua
notchPresent = C_UI.DoesAnyDisplayHaveNotch()
```

True if any display attached has a notch. This does not mean the current view intersects the notch.

| Returns | Type | Notes |
|---|---|---|
| `notchPresent` | `bool` |  |

### C_UI.GetTopLeftNotchSafeRegion

```lua
left, right, top, bottom = C_UI.GetTopLeftNotchSafeRegion()
```

Region of screen left of screen notch. Zeros if no notch.

| Returns | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `right` | `number` |  |
| `top` | `number` |  |
| `bottom` | `number` |  |

### C_UI.GetTopRightNotchSafeRegion

```lua
left, right, top, bottom = C_UI.GetTopRightNotchSafeRegion()
```

Region of screen right of screen notch. Zeros if no notch.

| Returns | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `right` | `number` |  |
| `top` | `number` |  |
| `bottom` | `number` |  |

### C_UI.GetUIParent

```lua
uiParent = C_UI.GetUIParent()
```

| Returns | Type | Notes |
|---|---|---|
| `uiParent` | `SimpleFrame` |  |

### C_UI.GetWorldFrame

```lua
worldFrame = C_UI.GetWorldFrame()
```

| Returns | Type | Notes |
|---|---|---|
| `worldFrame` | `SimpleFrame` |  |

### C_UI.Reload

```lua
C_UI.Reload()
```

### C_UI.ShouldUIParentAvoidNotch

```lua
willAvoidNotch = C_UI.ShouldUIParentAvoidNotch()
```

UIParent will shift down to avoid notch if true. This does not mean there is a notch.

| Returns | Type | Notes |
|---|---|---|
| `willAvoidNotch` | `bool` |  |
