# C_CurveUtil

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [CurveUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CurveUtilDocumentation.lua)

**Functions:** [`CreateColorCurve`](#c_curveutilcreatecolorcurve) · [`CreateCurve`](#c_curveutilcreatecurve) · [`EvaluateColorFromBoolean`](#c_curveutilevaluatecolorfromboolean) · [`EvaluateColorValueFromBoolean`](#c_curveutilevaluatecolorvaluefromboolean) · [`EvaluateGameCurve`](#c_curveutilevaluategamecurve)

## Functions

### C_CurveUtil.CreateColorCurve

```lua
curve = C_CurveUtil.CreateColorCurve()
```

Returns a new color curve object with no assigned points.

| Returns | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |

### C_CurveUtil.CreateCurve

```lua
curve = C_CurveUtil.CreateCurve()
```

Returns a new curve object with no assigned points.

| Returns | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

### C_CurveUtil.EvaluateColorFromBoolean

```lua
value = C_CurveUtil.EvaluateColorFromBoolean(boolean, valueIfTrue, valueIfFalse)
```

Evaluates a potentially-secret boolean value and returns a color.

| Argument | Type | Notes |
|---|---|---|
| `boolean` | `bool` |  |
| `valueIfTrue` | `colorRGBA` (`ColorMixin`) |  |
| `valueIfFalse` | `colorRGBA` (`ColorMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `colorRGBA` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_CurveUtil.EvaluateColorValueFromBoolean

```lua
value = C_CurveUtil.EvaluateColorValueFromBoolean(boolean, valueIfTrue, valueIfFalse)
```

Evaluates a potentially-secret boolean value and returns a single color component (eg. alpha).

| Argument | Type | Notes |
|---|---|---|
| `boolean` | `bool` |  |
| `valueIfTrue` | `SingleColorValue` |  |
| `valueIfFalse` | `SingleColorValue` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `SingleColorValue` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_CurveUtil.EvaluateGameCurve

```lua
y = C_CurveUtil.EvaluateGameCurve(curveID, x)
```

| Argument | Type | Notes |
|---|---|---|
| `curveID` | `number` |  |
| `x` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `y` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
