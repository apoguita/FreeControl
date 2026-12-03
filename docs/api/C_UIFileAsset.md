# C_UIFileAsset

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [UIFileAssetAPI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIFileAssetAPIDocumentation.lua)

**Functions:** [`GetFileID`](#c_uifileassetgetfileid) · [`IsKnownFile`](#c_uifileassetisknownfile) · [`IsLooseFile`](#c_uifileassetisloosefile)

## Functions

### C_UIFileAsset.GetFileID

```lua
assetFileID? = C_UIFileAsset.GetFileID(asset)
```

Returns the numeric file ID associated with a file asset.

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

| Returns | Type | Notes |
|---|---|---|
| `assetFileID` | `fileID` | nilable; The file ID corresponding to the given asset. If the asset is already a file ID, it is returned unchanged; otherwise returns nil if the file path is not known to the client. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIFileAsset.IsKnownFile

```lua
isValid = C_UIFileAsset.IsKnownFile(asset)
```

Determines whether a file asset is known to the client, either as a shipped asset or a locally existing loose file.

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` | True if the asset is shipped with the client or refers to a known loose file. Existence or openability of loose files is not verified. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIFileAsset.IsLooseFile

```lua
isLooseFile = C_UIFileAsset.IsLooseFile(asset)
```

Determines whether a file asset refers to a known loose (local) file.

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

| Returns | Type | Notes |
|---|---|---|
| `isLooseFile` | `bool` | True if the asset refers to a loose file known to the client. |

Flags: `SecretArguments=AllowedWhenUntainted`
