# C_DurationUtil

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [DurationUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DurationUtilDocumentation.lua)

**Functions:** [`CreateDuration`](#c_durationutilcreateduration) · [`CreateDurationTextBinding`](#c_durationutilcreatedurationtextbinding) · [`CreateManualClock`](#c_durationutilcreatemanualclock)

## Functions

### C_DurationUtil.CreateDuration

```lua
duration = C_DurationUtil.CreateDuration()
```

Creates a zero duration container that can represent a time span.

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

### C_DurationUtil.CreateDurationTextBinding

```lua
binding = C_DurationUtil.CreateDurationTextBinding()
```

Creates a duration text binding, which automatically updates a font string with formatted text derived from a duration object.

| Returns | Type | Notes |
|---|---|---|
| `binding` | `DurationTextBinding` |  |

### C_DurationUtil.CreateManualClock

```lua
clock = C_DurationUtil.CreateManualClock()
```

Creates a manually driven time source for use with duration objects.

| Returns | Type | Notes |
|---|---|---|
| `clock` | `LuaDurationManualClock` |  |
