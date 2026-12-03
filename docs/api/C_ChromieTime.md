# C_ChromieTime

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [ChromieTimeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChromieTimeUIDocumentation.lua)

**Functions:** [`CloseUI`](#c_chromietimecloseui) · [`GetChromieTimeExpansionOption`](#c_chromietimegetchromietimeexpansionoption) · [`GetChromieTimeExpansionOptions`](#c_chromietimegetchromietimeexpansionoptions) · [`SelectChromieTimeOption`](#c_chromietimeselectchromietimeoption)

**Types:** [`ChromieTimeExpansionInfo`](#chromietimeexpansioninfo)

## Functions

### C_ChromieTime.CloseUI

```lua
C_ChromieTime.CloseUI()
```

### C_ChromieTime.GetChromieTimeExpansionOption

```lua
info? = C_ChromieTime.GetChromieTimeExpansionOption(expansionRecID)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionRecID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ChromieTimeExpansionInfo`](#chromietimeexpansioninfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChromieTime.GetChromieTimeExpansionOptions

```lua
expansionOptions = C_ChromieTime.GetChromieTimeExpansionOptions()
```

| Returns | Type | Notes |
|---|---|---|
| `expansionOptions` | `table`&lt;[`ChromieTimeExpansionInfo`](#chromietimeexpansioninfo)&gt; |  |

### C_ChromieTime.SelectChromieTimeOption

```lua
C_ChromieTime.SelectChromieTimeOption(chromieTimeExpansionInfoId)
```

| Argument | Type | Notes |
|---|---|---|
| `chromieTimeExpansionInfoId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ChromieTimeExpansionInfo

Structure · from [ChromieTimeInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ChromieTimeUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `mapAtlas` | `textureAtlas` |  |
| `previewAtlas` | `textureAtlas` |  |
| `completed` | `bool` |  |
| `alreadyOn` | `bool` |  |
| `recommended` | `bool` |  |
| `sortPriority` | `number` |  |
