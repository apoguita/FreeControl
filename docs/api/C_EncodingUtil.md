# C_EncodingUtil

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [EncodingUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncodingUtilDocumentation.lua)

**Functions:** [`CompressString`](#c_encodingutilcompressstring) · [`DecodeBase64`](#c_encodingutildecodebase64) · [`DecodeHex`](#c_encodingutildecodehex) · [`DecompressString`](#c_encodingutildecompressstring) · [`DeserializeCBOR`](#c_encodingutildeserializecbor) · [`DeserializeJSON`](#c_encodingutildeserializejson) · [`EncodeBase64`](#c_encodingutilencodebase64) · [`EncodeHex`](#c_encodingutilencodehex) · [`SerializeCBOR`](#c_encodingutilserializecbor) · [`SerializeJSON`](#c_encodingutilserializejson)

**Types:** [`CBORSerializationOptions`](#cborserializationoptions) · [`Enum.Base64Variant`](#enumbase64variant) · [`Enum.CompressionLevel`](#enumcompressionlevel) · [`Enum.CompressionMethod`](#enumcompressionmethod) · [`JSONSerializationOptions`](#jsonserializationoptions)

## Functions

### C_EncodingUtil.CompressString

```lua
output = C_EncodingUtil.CompressString(source, method, level)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |
| `method` | [`CompressionMethod`](#enumcompressionmethod) | default `"Deflate"` |
| `level` | [`CompressionLevel`](#enumcompressionlevel) | default `"Default"` |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DecodeBase64

```lua
output = C_EncodingUtil.DecodeBase64(source, variant)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |
| `variant` | [`Base64Variant`](#enumbase64variant) | default `"Standard"` |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DecodeHex

```lua
output = C_EncodingUtil.DecodeHex(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DecompressString

```lua
output = C_EncodingUtil.DecompressString(source, method)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |
| `method` | [`CompressionMethod`](#enumcompressionmethod) | default `"Deflate"` |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DeserializeCBOR

```lua
value? = C_EncodingUtil.DeserializeCBOR(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `LuaValueVariant` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.DeserializeJSON

```lua
value? = C_EncodingUtil.DeserializeJSON(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `LuaValueVariant` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.EncodeBase64

```lua
output = C_EncodingUtil.EncodeBase64(source, variant)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |
| `variant` | [`Base64Variant`](#enumbase64variant) | default `"Standard"` |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.EncodeHex

```lua
output = C_EncodingUtil.EncodeHex(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.SerializeCBOR

```lua
output = C_EncodingUtil.SerializeCBOR(value?, options?)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueVariant` | optional |
| `options` | [`CBORSerializationOptions`](#cborserializationoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncodingUtil.SerializeJSON

```lua
output = C_EncodingUtil.SerializeJSON(value?, options?)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueVariant` | optional |
| `options` | [`JSONSerializationOptions`](#jsonserializationoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `output` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### CBORSerializationOptions

Structure · from [EncodingUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncodingUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ignoreSerializationErrors` | `bool` | default `false`; If true, attempt to ignore errors from unsupported values and instead replace them where applicable with 'undefined' CBOR items. |

### Enum.Base64Variant

Enumeration · from [EncodingUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncodingUtilDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Standard` | `0` | Encodes with the alphabet defined in RFC 4648 (with potential padding bytes) |
| `StandardUrlSafe` | `1` | Encodes with the 'URL and Filename Safe' alphabet from RFC 4648 (with potential padding bytes) |

NumValues 2, MinValue 0, MaxValue 1

### Enum.CompressionLevel

Enumeration · from [EncodingUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncodingUtilDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `OptimizeForSpeed` | `1` |  |
| `OptimizeForSize` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.CompressionMethod

Enumeration · from [EncodingUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncodingUtilDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Deflate` | `0` |  |
| `Zlib` | `1` |  |
| `Gzip` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### JSONSerializationOptions

Structure · from [EncodingUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncodingUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ignoreSerializationErrors` | `bool` | default `false`; If true, attempt to ignore errors from unsupported values and instead replace them where applicable with 'null' JSON values. |
