# C_Texture

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [TextureUtils](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TextureUtilsDocumentation.lua)

**Functions:** [`ClearTitleIconTexture`](#c_texturecleartitleicontexture) · [`GetAtlasElementID`](#c_texturegetatlaselementid) · [`GetAtlasElements`](#c_texturegetatlaselements) · [`GetAtlasExists`](#c_texturegetatlasexists) · [`GetAtlasID`](#c_texturegetatlasid) · [`GetAtlasInfo`](#c_texturegetatlasinfo) · [`GetFilenameFromFileDataID`](#c_texturegetfilenamefromfiledataid) · [`GetTitleIconTexture`](#c_texturegettitleicontexture) · [`IsTitleIconTextureReady`](#c_textureistitleicontextureready) · [`SetTitleIconTexture`](#c_texturesettitleicontexture) · [`SetURLTexture`](#c_textureseturltexture)

**Events:** [`URL_TEXTURE_REQUEST_RESULT`](events-2.md#url_texture_request_result)

**Types:** [`AtlasInfo`](#atlasinfo) · [`Enum.TitleIconVersion`](#enumtitleiconversion) · [`Enum.UrlTextureResult`](#enumurltextureresult) · [`GetTitleIconTextureCallback`](#gettitleicontexturecallback)

## Functions

### C_Texture.ClearTitleIconTexture

```lua
C_Texture.ClearTitleIconTexture(texture)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetAtlasElementID

```lua
elementID = C_Texture.GetAtlasElementID(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

| Returns | Type | Notes |
|---|---|---|
| `elementID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetAtlasElements

```lua
atlases = C_Texture.GetAtlasElements()
```

| Returns | Type | Notes |
|---|---|---|
| `atlases` | `table`&lt;`textureAtlas`&gt; |  |

### C_Texture.GetAtlasExists

```lua
atlasExists = C_Texture.GetAtlasExists(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

| Returns | Type | Notes |
|---|---|---|
| `atlasExists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetAtlasID

```lua
atlasID = C_Texture.GetAtlasID(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

| Returns | Type | Notes |
|---|---|---|
| `atlasID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetAtlasInfo

```lua
info = C_Texture.GetAtlasInfo(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`AtlasInfo`](#atlasinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetFilenameFromFileDataID

```lua
filename = C_Texture.GetFilenameFromFileDataID(fileDataID)
```

| Argument | Type | Notes |
|---|---|---|
| `fileDataID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `filename` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.GetTitleIconTexture

```lua
C_Texture.GetTitleIconTexture(titleID, version, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#enumtitleiconversion) |  |
| `callback` | [`GetTitleIconTextureCallback`](#gettitleicontexturecallback) |  |

> Forever's argument list per wowless differs: `(titleID, version, callback, subIcon)`

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.IsTitleIconTextureReady

```lua
ready = C_Texture.IsTitleIconTextureReady(titleID, version)
```

| Argument | Type | Notes |
|---|---|---|
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#enumtitleiconversion) |  |

| Returns | Type | Notes |
|---|---|---|
| `ready` | `bool` |  |

> Forever's argument list per wowless differs: `(titleID, version, subIcon)`

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.SetTitleIconTexture

```lua
C_Texture.SetTitleIconTexture(texture, titleID, version)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `titleID` | `string` |  |
| `version` | [`TitleIconVersion`](#enumtitleiconversion) |  |

> Forever's argument list per wowless differs: `(texture, titleID, version, subIcon)`

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Texture.SetURLTexture

```lua
C_Texture.SetURLTexture(texture, url)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `url` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## Types

### AtlasInfo

Structure · from [TextureUtils](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TextureUtilsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `elementName` | `cstring` |  |
| `width` | `number` |  |
| `height` | `number` |  |
| `rawSize` | `vector2` (`Vector2DMixin`) |  |
| `leftTexCoord` | `number` |  |
| `rightTexCoord` | `number` |  |
| `topTexCoord` | `number` |  |
| `bottomTexCoord` | `number` |  |
| `tilesHorizontally` | `bool` |  |
| `tilesVertically` | `bool` |  |
| `file` | `fileID` | nilable |
| `filename` | `string` | nilable |
| `sliceData` | [`UITextureSliceData`](types-2.md#uitextureslicedata) | nilable |

### Enum.TitleIconVersion

Enumeration · from [TextureUtils](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TextureUtilsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Small` | `0` |  |
| `Medium` | `1` |  |
| `Large` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.UrlTextureResult

Enumeration · from [TextureUtils](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TextureUtilsDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Found` | `1` |  |
| `NotFound` | `2` |  |
| `Requested` | `3` |  |
| `NotAllowed` | `4` |  |

NumValues 4, MinValue 1, MaxValue 4

### GetTitleIconTextureCallback

CallbackType · from [TextureUtils](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TextureUtilsDocumentation.lua)

| Argument | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `texture` | `fileID` |  |
