# C_ModifiedInstance

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [UIModifiedInstance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModifiedInstanceDocumentation.lua)

**Functions:** [`GetModifiedInstanceInfoFromMapID`](#c_modifiedinstancegetmodifiedinstanceinfofrommapid)

**Types:** [`ModifiedInstanceInfo`](#modifiedinstanceinfo)

## Functions

### C_ModifiedInstance.GetModifiedInstanceInfoFromMapID

```lua
info = C_ModifiedInstance.GetModifiedInstanceInfoFromMapID(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ModifiedInstanceInfo`](#modifiedinstanceinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

## Types

### ModifiedInstanceInfo

Structure · from [UIModifiedInstance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIModifiedInstanceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `lfrItemLevel` | `number` | nilable |
| `normalItemLevel` | `number` | nilable |
| `heroicItemLevel` | `number` | nilable |
| `mythicItemLevel` | `number` | nilable |
| `uiTextureKit` | `textureKit` |  |
| `description` | `string` |  |
