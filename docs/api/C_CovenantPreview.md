# C_CovenantPreview

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [CovenantPreview](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantPreviewDocumentation.lua)

**Functions:** [`CloseFromUI`](#c_covenantpreviewclosefromui) · [`GetCovenantInfoForPlayerChoiceResponseID`](#c_covenantpreviewgetcovenantinfoforplayerchoiceresponseid)

**Events:** [`COVENANT_PREVIEW_CLOSE`](events-1.md#covenant_preview_close) · [`COVENANT_PREVIEW_OPEN`](events-1.md#covenant_preview_open)

**Types:** [`CovenantAbilityInfo`](#covenantabilityinfo) · [`CovenantFeatureInfo`](#covenantfeatureinfo) · [`CovenantPreviewInfo`](#covenantpreviewinfo) · [`CovenantSoulbindInfo`](#covenantsoulbindinfo)

## Functions

### C_CovenantPreview.CloseFromUI

```lua
C_CovenantPreview.CloseFromUI()
```

### C_CovenantPreview.GetCovenantInfoForPlayerChoiceResponseID

```lua
previewInfo = C_CovenantPreview.GetCovenantInfoForPlayerChoiceResponseID(playerChoiceResponseID)
```

| Argument | Type | Notes |
|---|---|---|
| `playerChoiceResponseID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `previewInfo` | [`CovenantPreviewInfo`](#covenantpreviewinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

## Types

### CovenantAbilityInfo

Structure · from [CovenantPreview](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantPreviewDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `type` | [`CovenantAbilityType`](types.md#enumcovenantabilitytype) |  |

### CovenantFeatureInfo

Structure · from [CovenantPreview](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantPreviewDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `texture` | `number` |  |

### CovenantPreviewInfo

Structure · from [CovenantPreview](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantPreviewDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `transmogSetID` | `number` |  |
| `mountID` | `number` |  |
| `covenantName` | `string` |  |
| `covenantZone` | `string` |  |
| `description` | `string` |  |
| `covenantCrest` | `textureAtlas` |  |
| `covenantAbilities` | `table`&lt;[`CovenantAbilityInfo`](#covenantabilityinfo)&gt; |  |
| `fromPlayerChoice` | `bool` |  |
| `covenantSoulbinds` | `table`&lt;[`CovenantSoulbindInfo`](#covenantsoulbindinfo)&gt; |  |
| `featureInfo` | [`CovenantFeatureInfo`](#covenantfeatureinfo) |  |

### CovenantSoulbindInfo

Structure · from [CovenantPreview](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantPreviewDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `uiTextureKit` | `textureKit` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `sortOrder` | `number` |  |
