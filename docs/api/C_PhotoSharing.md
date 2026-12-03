# C_PhotoSharing

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [PhotoSharingUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PhotoSharingUIDocumentation.lua)

**Functions:** [`BeginAuthorizationFlow`](#c_photosharingbeginauthorizationflow) · [`ClearAuthorization`](#c_photosharingclearauthorization) · [`CompleteAuthorizationFlow`](#c_photosharingcompleteauthorizationflow) · [`GetCropRatio`](#c_photosharinggetcropratio) · [`GetPhotoSharingAuthURL`](#c_photosharinggetphotosharingauthurl) · [`GetStatus`](#c_photosharinggetstatus) · [`IsAuthorized`](#c_photosharingisauthorized) · [`IsEnabled`](#c_photosharingisenabled) · [`SetScreenshotPreviewTexture`](#c_photosharingsetscreenshotpreviewtexture) · [`TakePhoto`](#c_photosharingtakephoto) · [`UploadPhotoToService`](#c_photosharinguploadphototoservice)

**Events:** [`PHOTO_SHARING_AUTHORIZATION_NEEDED`](events-2.md#photo_sharing_authorization_needed) · [`PHOTO_SHARING_AUTHORIZATION_UPDATED`](events-2.md#photo_sharing_authorization_updated) · [`PHOTO_SHARING_PHOTO_UPLOAD_STATUS`](events-2.md#photo_sharing_photo_upload_status) · [`PHOTO_SHARING_SCREENSHOT_READY`](events-2.md#photo_sharing_screenshot_ready) · [`PHOTO_SHARING_THIRD_PARTY_AUTHORIZATION_NEEDED`](events-2.md#photo_sharing_third_party_authorization_needed)

## Functions

### C_PhotoSharing.BeginAuthorizationFlow

```lua
C_PhotoSharing.BeginAuthorizationFlow()
```

### C_PhotoSharing.ClearAuthorization

```lua
C_PhotoSharing.ClearAuthorization()
```

### C_PhotoSharing.CompleteAuthorizationFlow

```lua
C_PhotoSharing.CompleteAuthorizationFlow(callbackURL)
```

| Argument | Type | Notes |
|---|---|---|
| `callbackURL` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PhotoSharing.GetCropRatio

```lua
cropRatio = C_PhotoSharing.GetCropRatio()
```

| Returns | Type | Notes |
|---|---|---|
| `cropRatio` | `number` |  |

### C_PhotoSharing.GetPhotoSharingAuthURL

```lua
authUrl = C_PhotoSharing.GetPhotoSharingAuthURL()
```

| Returns | Type | Notes |
|---|---|---|
| `authUrl` | `cstring` |  |

### C_PhotoSharing.GetStatus

```lua
status = C_PhotoSharing.GetStatus()
```

| Returns | Type | Notes |
|---|---|---|
| `status` | [`PhotoSharingStatus`](types.md#enumphotosharingstatus) |  |

### C_PhotoSharing.IsAuthorized

```lua
authorized = C_PhotoSharing.IsAuthorized()
```

| Returns | Type | Notes |
|---|---|---|
| `authorized` | `bool` |  |

### C_PhotoSharing.IsEnabled

```lua
enabled = C_PhotoSharing.IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_PhotoSharing.SetScreenshotPreviewTexture

```lua
C_PhotoSharing.SetScreenshotPreviewTexture(textureObject)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PhotoSharing.TakePhoto

```lua
C_PhotoSharing.TakePhoto()
```

### C_PhotoSharing.UploadPhotoToService

```lua
C_PhotoSharing.UploadPhotoToService(optionalTitle, optionalDescription)
```

| Argument | Type | Notes |
|---|---|---|
| `optionalTitle` | `cstring` | default `""` |
| `optionalDescription` | `cstring` | default `""` |

Flags: `SecretArguments=AllowedWhenUntainted`
