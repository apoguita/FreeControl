# C_ColorUtil

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [ColorUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ColorUtilDocumentation.lua)

**Functions:** [`ConvertHSLToHSV`](#c_colorutilconverthsltohsv) · [`ConvertHSVToHSL`](#c_colorutilconverthsvtohsl) · [`ConvertHSVToRGB`](#c_colorutilconverthsvtorgb) · [`ConvertRGBToHSV`](#c_colorutilconvertrgbtohsv) · [`GenerateTextColorCode`](#c_colorutilgeneratetextcolorcode) · [`WrapTextInColor`](#c_colorutilwraptextincolor) · [`WrapTextInColorCode`](#c_colorutilwraptextincolorcode)

## Functions

### C_ColorUtil.ConvertHSLToHSV

```lua
hsvH, hsvS, hsvV = C_ColorUtil.ConvertHSLToHSV(hslH, hslS, hslL)
```

Converts an unpacked HSL color to HSV.

| Argument | Type | Notes |
|---|---|---|
| `hslH` | `number` |  |
| `hslS` | `number` |  |
| `hslL` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hsvH` | `number` |  |
| `hsvS` | `number` |  |
| `hsvV` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorUtil.ConvertHSVToHSL

```lua
hslH, hslS, hslL = C_ColorUtil.ConvertHSVToHSL(hsvH, hsvS, hsvV)
```

Converts an unpacked HSV color to HSL.

| Argument | Type | Notes |
|---|---|---|
| `hsvH` | `number` |  |
| `hsvS` | `number` |  |
| `hsvV` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hslH` | `number` |  |
| `hslS` | `number` |  |
| `hslL` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorUtil.ConvertHSVToRGB

```lua
rgbR, rgbG, rgbB = C_ColorUtil.ConvertHSVToRGB(hsvH, hsvS, hsvV)
```

Converts an unpacked HSV color to RGB.

| Argument | Type | Notes |
|---|---|---|
| `hsvH` | `number` |  |
| `hsvS` | `number` |  |
| `hsvV` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rgbR` | `number` |  |
| `rgbG` | `number` |  |
| `rgbB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorUtil.ConvertRGBToHSV

```lua
hsvH, hsvS, hsvV = C_ColorUtil.ConvertRGBToHSV(rgbR, rgbG, rgbB)
```

Converts an unpacked RGB color to HSV. For achromatic inputs, the returned hue will be -1.

| Argument | Type | Notes |
|---|---|---|
| `rgbR` | `number` |  |
| `rgbG` | `number` |  |
| `rgbB` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hsvH` | `number` |  |
| `hsvS` | `number` |  |
| `hsvV` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorUtil.GenerateTextColorCode

```lua
textColorCode = C_ColorUtil.GenerateTextColorCode(color)
```

Generates a hex color code suitable for use in text color code markup.

| Argument | Type | Notes |
|---|---|---|
| `color` | `colorRGB` (`ColorMixin`) | Color to generate a hex color code from. |

| Returns | Type | Notes |
|---|---|---|
| `textColorCode` | `string` | Hex representation of the color formatted as an 8-byte ARGB string, with alpha forced to 255. |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ColorUtil.WrapTextInColor

```lua
coloredText = C_ColorUtil.WrapTextInColor(text, color)
```

Wraps a given string with color code markup.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | Text to be wrapped in color markup. |
| `color` | `colorRGB` (`ColorMixin`) | Color to apply to the text. |

| Returns | Type | Notes |
|---|---|---|
| `coloredText` | `string` | The input text wrapped in '\|c' and '\|r' quoted code sequences for the supplied color. |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ColorUtil.WrapTextInColorCode

```lua
coloredText = C_ColorUtil.WrapTextInColorCode(text, textColorCode)
```

Wraps a given string with color code markup.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | Text to be wrapped in color markup. |
| `textColorCode` | `cstring` | Color to apply to the text, formatted as an 8-byte ARGB string as returned by GenerateTextColorCode. |

| Returns | Type | Notes |
|---|---|---|
| `coloredText` | `string` | The input text wrapped in '\|c' and '\|r' quoted code sequences for the supplied color. |

Flags: `SecretArguments=AllowedWhenTainted`
