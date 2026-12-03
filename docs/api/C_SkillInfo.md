# C_SkillInfo

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [SkillInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SkillInfoDocumentation.lua)

**Functions:** [`AbandonSkill`](#c_skillinfoabandonskill) · [`CollapseSkillHeader`](#c_skillinfocollapseskillheader) · [`ExpandSkillHeader`](#c_skillinfoexpandskillheader) · [`GetNumSkillLines`](#c_skillinfogetnumskilllines) · [`GetSelectedSkill`](#c_skillinfogetselectedskill) · [`GetSkillLineInfo`](#c_skillinfogetskilllineinfo) · [`GetSkillLineInfoByID`](#c_skillinfogetskilllineinfobyid) · [`SetSelectedSkill`](#c_skillinfosetselectedskill)

**Events:** [`SKILL_LINES_CHANGED`](events-2.md#skill_lines_changed)

**Types:** [`SkillLineAttributes`](#skilllineattributes)

## Functions

### C_SkillInfo.AbandonSkill

```lua
C_SkillInfo.AbandonSkill(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.CollapseSkillHeader

```lua
C_SkillInfo.CollapseSkillHeader(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.ExpandSkillHeader

```lua
C_SkillInfo.ExpandSkillHeader(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.GetNumSkillLines

```lua
numSkillLines = C_SkillInfo.GetNumSkillLines()
```

| Returns | Type | Notes |
|---|---|---|
| `numSkillLines` | `number` |  |

### C_SkillInfo.GetSelectedSkill

```lua
index = C_SkillInfo.GetSelectedSkill()
```

| Returns | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

### C_SkillInfo.GetSkillLineInfo

```lua
skillLineAttributes? = C_SkillInfo.GetSkillLineInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `skillLineAttributes` | [`SkillLineAttributes`](#skilllineattributes) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.GetSkillLineInfoByID

```lua
skillLineAttributes? = C_SkillInfo.GetSkillLineInfoByID(ID)
```

| Argument | Type | Notes |
|---|---|---|
| `ID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `skillLineAttributes` | [`SkillLineAttributes`](#skilllineattributes) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SkillInfo.SetSelectedSkill

```lua
C_SkillInfo.SetSelectedSkill(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### SkillLineAttributes

Structure · from [SkillInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SkillInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `skillID` | `number` |  |
| `name` | `cstring` |  |
| `isHeader` | `bool` |  |
| `isCollapsed` | `bool` |  |
| `rank` | `number` |  |
| `tempPoints` | `number` |  |
| `modifier` | `number` |  |
| `maxRank` | `number` |  |
| `isAbandonable` | `bool` |  |
| `stepCost` | `number` |  |
| `rankCost` | `number` |  |
| `minLevel` | `number` |  |
| `costType` | `number` |  |
| `parentSkillLineID` | `number` |  |
| `skillLineCategoryID` | `number` |  |
| `description` | `cstring` |  |
