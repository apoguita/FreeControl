# C_LevelLink

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [LevelLink](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LevelLinkDocumentation.lua)

**Functions:** [`IsActionLocked`](#c_levellinkisactionlocked) · [`IsSpellLocked`](#c_levellinkisspelllocked)

## Functions

### C_LevelLink.IsActionLocked

```lua
isLocked = C_LevelLink.IsActionLocked(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LevelLink.IsSpellLocked

```lua
isLocked = C_LevelLink.IsSpellLocked(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
