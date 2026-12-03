# C_RemixArtifactUI

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [RemixArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RemixArtifactUIDocumentation.lua)

**Functions:** [`ClearRemixArtifactItem`](#c_remixartifactuiclearremixartifactitem) · [`GetAppearanceInfoByID`](#c_remixartifactuigetappearanceinfobyid) · [`GetArtifactArtInfo`](#c_remixartifactuigetartifactartinfo) · [`GetArtifactItemInfo`](#c_remixartifactuigetartifactiteminfo) · [`GetCurrArtifactItemID`](#c_remixartifactuigetcurrartifactitemid) · [`GetCurrItemSpecIndex`](#c_remixartifactuigetcurritemspecindex) · [`GetCurrTraitTreeID`](#c_remixartifactuigetcurrtraittreeid) · [`ItemInSlotIsRemixArtifact`](#c_remixartifactuiiteminslotisremixartifact)

**Events:** [`REMIX_ARTIFACT_ITEM_SPECS_LOADED`](events-2.md#remix_artifact_item_specs_loaded) · [`REMIX_ARTIFACT_UPDATE`](events-2.md#remix_artifact_update)

**Types:** [`RemixArtifactAppearanceInfo`](#remixartifactappearanceinfo) · [`RemixArtifactArtInfo`](#remixartifactartinfo) · [`RemixArtifactInfo`](#remixartifactinfo)

## Functions

### C_RemixArtifactUI.ClearRemixArtifactItem

```lua
C_RemixArtifactUI.ClearRemixArtifactItem()
```

### C_RemixArtifactUI.GetAppearanceInfoByID

```lua
uiCameraID, altHandUICameraID? = C_RemixArtifactUI.GetAppearanceInfoByID(artifactAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `uiCameraID` | `number` |  |
| `altHandUICameraID` | `number` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_RemixArtifactUI.GetArtifactArtInfo

```lua
artifactArtInfo = C_RemixArtifactUI.GetArtifactArtInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`RemixArtifactArtInfo`](#remixartifactartinfo) |  |

Flags: `MayReturnNothing`

### C_RemixArtifactUI.GetArtifactItemInfo

```lua
itemID, altItemID?, artifactAppearanceID, appearanceModID, itemAppearanceID?, altItemAppearanceID?, altOnTop = C_RemixArtifactUI.GetArtifactItemInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number` | nilable |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number` | nilable |
| `altItemAppearanceID` | `number` | nilable |
| `altOnTop` | `bool` |  |

Flags: `MayReturnNothing`

### C_RemixArtifactUI.GetCurrArtifactItemID

```lua
reqitemID? = C_RemixArtifactUI.GetCurrArtifactItemID()
```

| Returns | Type | Notes |
|---|---|---|
| `reqitemID` | `number` | nilable |

### C_RemixArtifactUI.GetCurrItemSpecIndex

```lua
specIndex? = C_RemixArtifactUI.GetCurrItemSpecIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` | nilable |

### C_RemixArtifactUI.GetCurrTraitTreeID

```lua
traitTreeID? = C_RemixArtifactUI.GetCurrTraitTreeID()
```

| Returns | Type | Notes |
|---|---|---|
| `traitTreeID` | `number` | nilable |

### C_RemixArtifactUI.ItemInSlotIsRemixArtifact

```lua
isRemixArtifact = C_RemixArtifactUI.ItemInSlotIsRemixArtifact(invSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `invSlot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isRemixArtifact` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### RemixArtifactAppearanceInfo

Structure · from [RemixArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RemixArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `uiCameraID` | `number` |  |
| `altHandUICameraID` | `number` | nilable |

### RemixArtifactArtInfo

Structure · from [RemixArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RemixArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `titleName` | `string` |  |
| `uiModelSceneID` | `number` |  |
| `spellVisualKitID` | `number` |  |

### RemixArtifactInfo

Structure · from [RemixArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RemixArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number` | nilable |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number` | nilable |
| `altItemAppearanceID` | `number` | nilable |
| `altOnTop` | `bool` |  |
