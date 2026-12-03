# C_CreatureInfo

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [CreatureInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CreatureInfoDocumentation.lua)

**Functions:** [`GetClassInfo`](#c_creatureinfogetclassinfo) · [`GetCreatureFamilyIDs`](#c_creatureinfogetcreaturefamilyids) · [`GetCreatureFamilyInfo`](#c_creatureinfogetcreaturefamilyinfo) · [`GetCreatureID`](#c_creatureinfogetcreatureid) · [`GetCreatureTypeIDs`](#c_creatureinfogetcreaturetypeids) · [`GetCreatureTypeInfo`](#c_creatureinfogetcreaturetypeinfo) · [`GetFactionInfo`](#c_creatureinfogetfactioninfo) · [`GetRaceInfo`](#c_creatureinfogetraceinfo)

**Types:** [`ClassInfo`](#classinfo) · [`CreatureFamilyInfo`](#creaturefamilyinfo) · [`CreatureTypeInfo`](#creaturetypeinfo) · [`FactionInfo`](#factioninfo) · [`RaceInfo`](#raceinfo)

## Functions

### C_CreatureInfo.GetClassInfo

```lua
classInfo? = C_CreatureInfo.GetClassInfo(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `classInfo` | [`ClassInfo`](#classinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetCreatureFamilyIDs

```lua
creatureFamilyIDs = C_CreatureInfo.GetCreatureFamilyIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `creatureFamilyIDs` | `table`&lt;`number`&gt; |  |

### C_CreatureInfo.GetCreatureFamilyInfo

```lua
creatureFamilyInfo? = C_CreatureInfo.GetCreatureFamilyInfo(creatureFamilyID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureFamilyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `creatureFamilyInfo` | [`CreatureFamilyInfo`](#creaturefamilyinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetCreatureID

```lua
creatureID? = C_CreatureInfo.GetCreatureID(creatureGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `creatureID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetCreatureTypeIDs

```lua
creatureTypeIDs = C_CreatureInfo.GetCreatureTypeIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `creatureTypeIDs` | `table`&lt;`number`&gt; |  |

### C_CreatureInfo.GetCreatureTypeInfo

```lua
creatureTypeInfo? = C_CreatureInfo.GetCreatureTypeInfo(creatureTypeID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureTypeID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `creatureTypeInfo` | [`CreatureTypeInfo`](#creaturetypeinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetFactionInfo

```lua
factionInfo? = C_CreatureInfo.GetFactionInfo(raceID)
```

| Argument | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `factionInfo` | [`FactionInfo`](#factioninfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CreatureInfo.GetRaceInfo

```lua
raceInfo? = C_CreatureInfo.GetRaceInfo(raceID)
```

| Argument | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `raceInfo` | [`RaceInfo`](#raceinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ClassInfo

Structure · from [CreatureInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CreatureInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `className` | `string` |  |
| `classFile` | `string` |  |
| `classID` | `number` |  |

### CreatureFamilyInfo

Structure · from [CreatureInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CreatureInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `iconFile` | `fileID` | nilable |

### CreatureTypeInfo

Structure · from [CreatureInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CreatureInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |

### FactionInfo

Structure · from [CreatureInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CreatureInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `groupTag` | `cstring` |  |

### RaceInfo

Structure · from [CreatureInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CreatureInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `raceName` | `string` |  |
| `clientFileString` | `string` |  |
| `raceID` | `number` |  |
