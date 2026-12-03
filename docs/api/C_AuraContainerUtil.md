# C_AuraContainerUtil

[API index](README.md)

Namespace · 10 functions on WoW Forever, 10 documented by Blizzard

Blizzard system [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

**Functions:** [`ProcessAuraTooltipBackdropOptions`](#c_auracontainerutilprocessauratooltipbackdropoptions) · [`ProcessAuraTooltipNineSliceOptions`](#c_auracontainerutilprocessauratooltipninesliceoptions) · [`ProcessAuraTooltipTextureSliceOptions`](#c_auracontainerutilprocessauratooltiptexturesliceoptions) · [`ProcessCustomAuraButtonApplicationBarOptions`](#c_auracontainerutilprocesscustomaurabuttonapplicationbaroptions) · [`ProcessCustomAuraButtonApplicationCountOptions`](#c_auracontainerutilprocesscustomaurabuttonapplicationcountoptions) · [`ProcessCustomAuraButtonCasterNameOptions`](#c_auracontainerutilprocesscustomaurabuttoncasternameoptions) · [`ProcessCustomAuraButtonDispelTypeTextOptions`](#c_auracontainerutilprocesscustomaurabuttondispeltypetextoptions) · [`ProcessCustomAuraButtonDispelTypeTextureOptions`](#c_auracontainerutilprocesscustomaurabuttondispeltypetextureoptions) · [`ProcessCustomAuraButtonDurationBarOptions`](#c_auracontainerutilprocesscustomaurabuttondurationbaroptions) · [`ProcessCustomAuraButtonDurationTextOptions`](#c_auracontainerutilprocesscustomaurabuttondurationtextoptions)

**Types:** [`AuraContainerTooltipAnchorOffsets`](#auracontainertooltipanchoroffsets) · [`AuraContainerTooltipBackdropInfo`](#auracontainertooltipbackdropinfo) · [`AuraContainerTooltipBackdropInsets`](#auracontainertooltipbackdropinsets) · [`AuraContainerTooltipBackdropOptions`](#auracontainertooltipbackdropoptions) · [`AuraContainerTooltipNineSliceOptions`](#auracontainertooltipninesliceoptions) · [`AuraContainerTooltipTextureSliceOptions`](#auracontainertooltiptexturesliceoptions) · [`CustomAuraButtonApplicationBarOptions`](#customaurabuttonapplicationbaroptions) · [`CustomAuraButtonApplicationCountOptions`](#customaurabuttonapplicationcountoptions) · [`CustomAuraButtonCasterNameOptions`](#customaurabuttoncasternameoptions) · [`CustomAuraButtonDispelTypeTextOptions`](#customaurabuttondispeltypetextoptions) · [`CustomAuraButtonDispelTypeTextureAsset`](#customaurabuttondispeltypetextureasset) · [`CustomAuraButtonDispelTypeTextureOptions`](#customaurabuttondispeltypetextureoptions) · [`CustomAuraButtonDispelTypeTextureTexCoords`](#customaurabuttondispeltypetexturetexcoords) · [`CustomAuraButtonDurationBarOptions`](#customaurabuttondurationbaroptions) · [`CustomAuraButtonDurationTextOptions`](#customaurabuttondurationtextoptions)

## Functions

### C_AuraContainerUtil.ProcessAuraTooltipBackdropOptions

```lua
result = C_AuraContainerUtil.ProcessAuraTooltipBackdropOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`AuraContainerTooltipBackdropOptions`](#auracontainertooltipbackdropoptions) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`AuraContainerTooltipBackdropOptions`](#auracontainertooltipbackdropoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessAuraTooltipNineSliceOptions

```lua
result = C_AuraContainerUtil.ProcessAuraTooltipNineSliceOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`AuraContainerTooltipNineSliceOptions`](#auracontainertooltipninesliceoptions) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`AuraContainerTooltipNineSliceOptions`](#auracontainertooltipninesliceoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessAuraTooltipTextureSliceOptions

```lua
result = C_AuraContainerUtil.ProcessAuraTooltipTextureSliceOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`AuraContainerTooltipTextureSliceOptions`](#auracontainertooltiptexturesliceoptions) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`AuraContainerTooltipTextureSliceOptions`](#auracontainertooltiptexturesliceoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonApplicationBarOptions

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonApplicationBarOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonApplicationBarOptions`](#customaurabuttonapplicationbaroptions) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonApplicationBarOptions`](#customaurabuttonapplicationbaroptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonApplicationCountOptions

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonApplicationCountOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonApplicationCountOptions`](#customaurabuttonapplicationcountoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonApplicationCountOptions`](#customaurabuttonapplicationcountoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonCasterNameOptions

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonCasterNameOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonCasterNameOptions`](#customaurabuttoncasternameoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonCasterNameOptions`](#customaurabuttoncasternameoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextOptions

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonDispelTypeTextOptions`](#customaurabuttondispeltypetextoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonDispelTypeTextOptions`](#customaurabuttondispeltypetextoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextureOptions

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextureOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonDispelTypeTextureOptions`](#customaurabuttondispeltypetextureoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonDispelTypeTextureOptions`](#customaurabuttondispeltypetextureoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonDurationBarOptions

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonDurationBarOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonDurationBarOptions`](#customaurabuttondurationbaroptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonDurationBarOptions`](#customaurabuttondurationbaroptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonDurationTextOptions

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonDurationTextOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonDurationTextOptions`](#customaurabuttondurationtextoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonDurationTextOptions`](#customaurabuttondurationtextoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AuraContainerTooltipAnchorOffsets

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `left` | `number` | default `0` |
| `right` | `number` | default `0` |
| `top` | `number` | default `0` |
| `bottom` | `number` | default `0` |

### AuraContainerTooltipBackdropInfo

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `bgFile` | `TextureAssetDisk` | nilable; Optional background texture asset. |
| `edgeFile` | `TextureAssetDisk` | nilable; Optional edge texture asset. |
| `edgeSize` | `number` | nilable; Optional edge size. |
| `insets` | [`AuraContainerTooltipBackdropInsets`](#auracontainertooltipbackdropinsets) | nilable; Optional backdrop insets. |
| `tile` | `bool` | nilable; If true, tiles the background texture. |
| `tileEdge` | `bool` | nilable; If true, tiles the edge texture. |
| `tileSize` | `number` | nilable; Optional tile size used when tiling the background texture. |

### AuraContainerTooltipBackdropInsets

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `left` | `number` | default `0` |
| `right` | `number` | default `0` |
| `top` | `number` | default `0` |
| `bottom` | `number` | default `0` |

### AuraContainerTooltipBackdropOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `backdropInfo` | [`AuraContainerTooltipBackdropInfo`](#auracontainertooltipbackdropinfo) | Backdrop information used to construct the tooltip backdrop. |
| `borderColor` | `colorRGBA` (`ColorMixin`) | nilable; Optional color applied to the backdrop border. |
| `centerColor` | `colorRGBA` (`ColorMixin`) | nilable; Optional color applied to the backdrop background. |
| `anchorOffsets` | [`AuraContainerTooltipAnchorOffsets`](#auracontainertooltipanchoroffsets) | nilable; Optional offsets applied to the backdrop's TOPLEFT and BOTTOMRIGHT anchor points. |

### AuraContainerTooltipNineSliceOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `layoutName` | `cstring` | Name of the NineSlice layout template to apply, such as 'TooltipDefaultLayout'. |
| `borderColor` | `colorRGBA` (`ColorMixin`) | nilable; Optional color applied to the NineSlice border. |
| `centerColor` | `colorRGBA` (`ColorMixin`) | nilable; Optional color applied to the NineSlice center region. |
| `anchorOffsets` | [`AuraContainerTooltipAnchorOffsets`](#auracontainertooltipanchoroffsets) | nilable; Optional offsets applied to the NineSlice's TOPLEFT and BOTTOMRIGHT anchor points. |

### AuraContainerTooltipTextureSliceOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `asset` | `TextureAssetDisk` | Texture asset (file path or atlas name) displayed by the slice. |
| `sliceMargins` | [`UITextureSliceMargins`](types-2.md#uitextureslicemargins) | nilable; Optional texture slice margins. See Texture:SetTextureSliceMargins. |
| `sliceMode` | [`UITextureSliceMode`](types-2.md#enumuitextureslicemode) | nilable; Optional texture slice mode. See Texture:SetTextureSliceMode. |
| `color` | `colorRGBA` (`ColorMixin`) | nilable; Optional vertex color applied to the texture. |
| `anchorOffsets` | [`AuraContainerTooltipAnchorOffsets`](#auracontainertooltipanchoroffsets) | nilable; Optional offsets applied to the slice's TOPLEFT and BOTTOMRIGHT anchor points. |
| `drawLayer` | `DrawLayer` | nilable; Draw layer used when displaying the texture. |
| `drawLayerSublevel` | `number` | default `0`; Draw layer sublevel used when displaying the texture. |

### CustomAuraButtonApplicationBarOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `maxApplications` | `number` | The maximum number of aura applications represented by the bar. |
| `minApplications` | `number` | default `0`; The minimum number of aura applications represented by the bar. |
| `interpolation` | [`StatusBarInterpolation`](types-2.md#enumstatusbarinterpolation) | nilable; Optional interpolation method used when updating the bar value. |

### CustomAuraButtonApplicationCountOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter` | nilable; Optional formatter used to display aura application counts. |

### CustomAuraButtonCasterNameOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `showRealmName` | `bool` | default `false`; If true, append realm names to the displayed string. |
| `useClassColors` | `bool` | default `false`; If true, apply class coloring to the text. |

### CustomAuraButtonDispelTypeTextOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `showWhenHarmful` | `bool` | default `true`; Shows the dispel type text for harmful auras. |
| `showWhenHelpful` | `bool` | default `false`; Shows the dispel type text for helpful auras. |
| `showWithoutDispelType` | `bool` | default `false`; Shows the dispel type text for auras that do not have a dispel type. |
| `customDispelTextMap` | `table`&lt;`string`, `stringView`&gt; | nilable; Optional map of dispel type names to custom texts. An empty key can be used for auras without a dispel type. |

### CustomAuraButtonDispelTypeTextureAsset

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `asset` | `TextureAssetDisk` | The texture file or atlas to use. |
| `useAtlasSize` | `bool` | default `false`; Resizes the texture to the atlas dimensions. Ignored when asset does not name an atlas. |
| `texCoords` | [`CustomAuraButtonDispelTypeTextureTexCoords`](#customaurabuttondispeltypetexturetexcoords) | nilable; Optional texture coordinates used when asset does not name an atlas. |

### CustomAuraButtonDispelTypeTextureOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `showAlways` | `bool` | default `false`; Shows the dispel type texture always, ignoring all other criteria. |
| `showWhenHarmful` | `bool` | default `true`; Shows the dispel type texture for harmful auras. |
| `showWhenHelpful` | `bool` | default `false`; Shows the dispel type texture for helpful auras. |
| `showWithoutDispelType` | `bool` | default `false`; Shows the dispel type texture for auras that do not have a dispel type. |
| `stealableFilter` | [`CustomAuraButtonDispelTypeStealableFilter`](types.md#enumcustomaurabuttondispeltypestealablefilter) | nilable; Restricts display of the dispel type texture to either stealable or non-stealable auras. If omitted, the dispel type texture may be shown for both. |
| `style` | [`CustomAuraButtonDispelTypeTextureStyle`](types.md#enumcustomaurabuttondispeltypetexturestyle) | default `"BorderWithIcon"`; The texture style to use. |
| `customDispelAssetMap` | `table`&lt;`string`, [`CustomAuraButtonDispelTypeTextureAsset`](#customaurabuttondispeltypetextureasset)&gt; | nilable; Optional map of dispel type names to custom texture assets. The "None" key represents auras without a dispel type. Only applies when using the CustomAsset style. |
| `customDispelColorMap` | `table`&lt;`string`, `colorRGB`&gt; | nilable; Optional map of dispel type names to custom vertex colors. The "None" key represents auras without a dispel type. |
| `customDispelColorCurve` | `LuaColorCurveObject` | nilable; Optional curve used to determine vertex colors from the aura's dispel type. |

### CustomAuraButtonDispelTypeTextureTexCoords

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `left` | `number` | default `0` |
| `right` | `number` | default `1` |
| `top` | `number` | default `0` |
| `bottom` | `number` | default `1` |

### CustomAuraButtonDurationBarOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `interpolation` | [`StatusBarInterpolation`](types-2.md#enumstatusbarinterpolation) | nilable; The interpolation method used when updating the duration bar. |
| `direction` | [`StatusBarTimerDirection`](types-2.md#enumstatusbartimerdirection) | nilable; The direction in which the duration bar progresses. |

### CustomAuraButtonDurationTextOptions

Structure · from [AuraContainerUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AuraContainerUtilDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `binding` | `DurationTextBinding` | nilable; Optional duration text binding to use. The binding is copied before being associated with the aura button. |
| `textFormatter` | `NumericFormatter` | nilable; Optional formatter used to display remaining duration values. Ignored if textFormat is specified. |
| `textFormat` | [`DurationTextBindingFormatOptions`](types.md#durationtextbindingformatoptions) | nilable; Optional text format configuration applied to the duration text binding. Overrides textFormatter when specified. |
| `textColor` | [`DurationTextBindingColorOptions`](types.md#durationtextbindingcoloroptions) | nilable; Optional text color configuration applied to the duration text binding. |
