# C_LevelSquish

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [LevelSquish](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LevelSquishDocumentation.lua)

**Functions:** [`ConvertFollowerLevel`](#c_levelsquishconvertfollowerlevel) · [`ConvertPlayerLevel`](#c_levelsquishconvertplayerlevel)

## Functions

### C_LevelSquish.ConvertFollowerLevel

```lua
squishedLevel = C_LevelSquish.ConvertFollowerLevel(level, maxFollowerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `maxFollowerLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `squishedLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LevelSquish.ConvertPlayerLevel

```lua
squishedLevel = C_LevelSquish.ConvertPlayerLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `squishedLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
