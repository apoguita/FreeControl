# C_NamePlate

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [NamePlate](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/NamePlateDocumentation.lua)

**Functions:** [`GetNamePlateForUnit`](#c_nameplategetnameplateforunit) · [`GetNamePlates`](#c_nameplategetnameplates) · [`GetNamePlateSize`](#c_nameplategetnameplatesize) · [`SetNamePlateSize`](#c_nameplatesetnameplatesize)

## Functions

### C_NamePlate.GetNamePlateForUnit

```lua
nameplate = C_NamePlate.GetNamePlateForUnit(unitToken, includeForbidden)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenNamePlate` |  |
| `includeForbidden` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `nameplate` | `NamePlateFrame` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NamePlate.GetNamePlates

```lua
nameplates = C_NamePlate.GetNamePlates()
```

| Returns | Type | Notes |
|---|---|---|
| `nameplates` | `table`&lt;`NamePlateFrame`&gt; |  |

### C_NamePlate.GetNamePlateSize

```lua
width, height = C_NamePlate.GetNamePlateSize()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

### C_NamePlate.SetNamePlateSize

```lua
C_NamePlate.SetNamePlateSize(width, height)
```

| Argument | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |
| `height` | `uiUnit` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`
