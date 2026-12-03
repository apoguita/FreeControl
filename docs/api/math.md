# math

[API index](README.md)

Lua standard library (as exposed by the client) · 38 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [LuaMathExtensions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LuaMathExtensionsDocumentation.lua)

**Functions:** [`abs`](#mathabs) · [`acos`](#mathacos) · [`asin`](#mathasin) · [`atan`](#mathatan) · [`atan2`](#mathatan2) · [`ceil`](#mathceil) · [`clamp`](#mathclamp) · [`cos`](#mathcos) · [`cosh`](#mathcosh) · [`deg`](#mathdeg) · [`exp`](#mathexp) · [`floor`](#mathfloor) · [`fmod`](#mathfmod) · [`frexp`](#mathfrexp) · [`isfinite`](#mathisfinite) · [`isinf`](#mathisinf) · [`isnan`](#mathisnan) · [`ldexp`](#mathldexp) · [`lerp`](#mathlerp) · [`log`](#mathlog) · [`log10`](#mathlog10) · [`max`](#mathmax) · [`min`](#mathmin) · [`modf`](#mathmodf) · [`normalize`](#mathnormalize) · [`pow`](#mathpow) · [`rad`](#mathrad) · [`random`](#mathrandom) · [`remap`](#mathremap) · [`round`](#mathround) · [`saturate`](#mathsaturate) · [`sign`](#mathsign) · [`sin`](#mathsin) · [`sinh`](#mathsinh) · [`sqrt`](#mathsqrt) · [`tan`](#mathtan) · [`tanh`](#mathtanh) · [`wrap`](#mathwrap)

## Functions

### math.abs

```lua
math.abs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.acos

```lua
math.acos(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.asin

```lua
math.asin(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.atan

```lua
math.atan(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.atan2

```lua
math.atan2(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.ceil

```lua
math.ceil(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.clamp

```lua
clampedValue = math.clamp(value, minimum, maximum)
```

Clamps a value to the inclusive range defined by the minimum and maximum values.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to clamp. |
| `minimum` | `number` | The inclusive lower bound. |
| `maximum` | `number` | The inclusive upper bound. |

| Returns | Type | Notes |
|---|---|---|
| `clampedValue` | `number` | The clamped value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.cos

```lua
math.cos(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.cosh

```lua
math.cosh(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.deg

```lua
math.deg(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.exp

```lua
math.exp(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.floor

```lua
math.floor(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.fmod

```lua
math.fmod(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.frexp

```lua
math.frexp(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.isfinite

```lua
finite = math.isfinite(value)
```

Returns whether a value is finite.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to inspect. |

| Returns | Type | Notes |
|---|---|---|
| `finite` | `bool` | True if the value is neither infinite nor NaN; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.isinf

```lua
infinite = math.isinf(value)
```

Returns whether a value is positive or negative infinity.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to inspect. |

| Returns | Type | Notes |
|---|---|---|
| `infinite` | `bool` | True if the value is positive or negative infinity; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.isnan

```lua
nan = math.isnan(value)
```

Returns whether a value is NaN.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to inspect. |

| Returns | Type | Notes |
|---|---|---|
| `nan` | `bool` | True if the value is NaN; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.ldexp

```lua
math.ldexp(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.lerp

```lua
interpolatedValue = math.lerp(startValue, endValue, amount)
```

Linearly interpolates between two values.

| Argument | Type | Notes |
|---|---|---|
| `startValue` | `number` | The value returned when the interpolation amount is 0. |
| `endValue` | `number` | The value returned when the interpolation amount is 1. |
| `amount` | `number` | The interpolation amount. Values outside [0, 1] extrapolate beyond the two values. |

| Returns | Type | Notes |
|---|---|---|
| `interpolatedValue` | `number` | The interpolated value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.log

```lua
math.log(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.log10

```lua
math.log10(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.max

```lua
math.max(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.min

```lua
math.min(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.modf

```lua
math.modf(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.normalize

```lua
normalizedValue = math.normalize(value, minimum, maximum)
```

Returns the relative position of a value within a range, where the minimum maps to 0 and the maximum maps to 1.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to normalize. |
| `minimum` | `number` | The value that maps to 0. |
| `maximum` | `number` | The value that maps to 1. |

| Returns | Type | Notes |
|---|---|---|
| `normalizedValue` | `number` | The normalized value. Values outside the input range produce results outside [0, 1]. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.pow

```lua
math.pow(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.rad

```lua
math.rad(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.random

```lua
math.random(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.remap

```lua
remappedValue = math.remap(value, sourceMinimum, sourceMaximum, destinationMinimum, destinationMaximum)
```

Maps a value from one range to the corresponding position in another range.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to map. |
| `sourceMinimum` | `number` | The lower endpoint of the source range. |
| `sourceMaximum` | `number` | The upper endpoint of the source range. |
| `destinationMinimum` | `number` | The lower endpoint of the destination range. |
| `destinationMaximum` | `number` | The upper endpoint of the destination range. |

| Returns | Type | Notes |
|---|---|---|
| `remappedValue` | `number` | The mapped value. Values outside the source range are extrapolated beyond the destination range. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.round

```lua
roundedValue = math.round(value, decimalPlaces)
```

Rounds a value to the specified number of decimal places, with halfway values rounded away from zero.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to round. |
| `decimalPlaces` | `number` | default `0`; The number of decimal places to preserve. Negative values round to positions left of the decimal point. |

| Returns | Type | Notes |
|---|---|---|
| `roundedValue` | `number` | The rounded value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.saturate

```lua
saturatedValue = math.saturate(value)
```

Clamps a value to the inclusive range [0, 1].

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to clamp. |

| Returns | Type | Notes |
|---|---|---|
| `saturatedValue` | `number` | The value clamped to the inclusive range [0, 1]. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.sign

```lua
sign = math.sign(value)
```

Returns -1 for negative values, 0 for zero, and 1 for positive values.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value whose sign will be returned. |

| Returns | Type | Notes |
|---|---|---|
| `sign` | `number` | The sign of the value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.sin

```lua
math.sin(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.sinh

```lua
math.sinh(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.sqrt

```lua
math.sqrt(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.tan

```lua
math.tan(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.tanh

```lua
math.tanh(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### math.wrap

```lua
wrapped = math.wrap(value, minimum, maximum)
```

Wraps a value into the half-open range [minimum, maximum).

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to wrap. |
| `minimum` | `number` | The inclusive lower bound of the range. |
| `maximum` | `number` | The exclusive upper bound of the range. |

| Returns | Type | Notes |
|---|---|---|
| `wrapped` | `number` | The wrapped value, greater than or equal to minimum and less than maximum. If minimum equals maximum, returns minimum. |

Flags: `SecretArguments=AllowedWhenUntainted`
