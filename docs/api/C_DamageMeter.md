# C_DamageMeter

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua)

**Functions:** [`GetAvailableCombatSessions`](#c_damagemetergetavailablecombatsessions) · [`GetCombatSessionFromID`](#c_damagemetergetcombatsessionfromid) · [`GetCombatSessionFromType`](#c_damagemetergetcombatsessionfromtype) · [`GetCombatSessionSourceFromID`](#c_damagemetergetcombatsessionsourcefromid) · [`GetCombatSessionSourceFromType`](#c_damagemetergetcombatsessionsourcefromtype) · [`GetSessionDurationSeconds`](#c_damagemetergetsessiondurationseconds) · [`IsDamageMeterAvailable`](#c_damagemeterisdamagemeteravailable) · [`ResetAllCombatSessions`](#c_damagemeterresetallcombatsessions)

**Events:** [`DAMAGE_METER_COMBAT_SESSION_UPDATED`](events-1.md#damage_meter_combat_session_updated) · [`DAMAGE_METER_CURRENT_SESSION_UPDATED`](events-1.md#damage_meter_current_session_updated) · [`DAMAGE_METER_RESET`](events-1.md#damage_meter_reset)

**Types:** [`DamageMeterAvailableCombatSession`](#damagemeteravailablecombatsession) · [`DamageMeterCombatSession`](#damagemetercombatsession) · [`DamageMeterCombatSessionSource`](#damagemetercombatsessionsource) · [`DamageMeterCombatSource`](#damagemetercombatsource) · [`DamageMeterCombatSpell`](#damagemetercombatspell) · [`DamageMeterCombatSpellUnitDetails`](#damagemetercombatspellunitdetails)

## Functions

### C_DamageMeter.GetAvailableCombatSessions

```lua
availableSessions = C_DamageMeter.GetAvailableCombatSessions()
```

Returns a list of combat sessions currently being tracked.

| Returns | Type | Notes |
|---|---|---|
| `availableSessions` | `table`&lt;[`DamageMeterAvailableCombatSession`](#damagemeteravailablecombatsession)&gt; |  |

### C_DamageMeter.GetCombatSessionFromID

```lua
session = C_DamageMeter.GetCombatSessionFromID(sessionID, type)
```

Returns the data for the player's combat session with the specified ID.

| Argument | Type | Notes |
|---|---|---|
| `sessionID` | `number` |  |
| `type` | [`DamageMeterType`](types.md#enumdamagemetertype) |  |

| Returns | Type | Notes |
|---|---|---|
| `session` | [`DamageMeterCombatSession`](#damagemetercombatsession) |  |

Flags: `SecretWhenInCombat` `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.GetCombatSessionFromType

```lua
session = C_DamageMeter.GetCombatSessionFromType(sessionType, type)
```

Returns the data for the player's current combat session.

| Argument | Type | Notes |
|---|---|---|
| `sessionType` | [`DamageMeterSessionType`](types.md#enumdamagemetersessiontype) |  |
| `type` | [`DamageMeterType`](types.md#enumdamagemetertype) |  |

| Returns | Type | Notes |
|---|---|---|
| `session` | [`DamageMeterCombatSession`](#damagemetercombatsession) |  |

Flags: `SecretWhenInCombat` `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.GetCombatSessionSourceFromID

```lua
sessionSource = C_DamageMeter.GetCombatSessionSourceFromID(sessionID, type, sourceGUID?, sourceCreatureID?)
```

Returns the data for a single source (unit) in the player's current combat session with the specified ID.

| Argument | Type | Notes |
|---|---|---|
| `sessionID` | `number` |  |
| `type` | [`DamageMeterType`](types.md#enumdamagemetertype) |  |
| `sourceGUID` | `WOWGUID` | optional |
| `sourceCreatureID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `sessionSource` | [`DamageMeterCombatSessionSource`](#damagemetercombatsessionsource) |  |

Flags: `SecretWhenInCombat` `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.GetCombatSessionSourceFromType

```lua
sessionSource = C_DamageMeter.GetCombatSessionSourceFromType(sessionType, type, sourceGUID?, sourceCreatureID?)
```

Returns the data for a single source (unit) in the player's current combat session.

| Argument | Type | Notes |
|---|---|---|
| `sessionType` | [`DamageMeterSessionType`](types.md#enumdamagemetersessiontype) |  |
| `type` | [`DamageMeterType`](types.md#enumdamagemetertype) |  |
| `sourceGUID` | `WOWGUID` | optional |
| `sourceCreatureID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `sessionSource` | [`DamageMeterCombatSessionSource`](#damagemetercombatsessionsource) |  |

Flags: `SecretWhenInCombat` `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.GetSessionDurationSeconds

```lua
durationSeconds? = C_DamageMeter.GetSessionDurationSeconds(sessionType)
```

Returns the amount of time a combat session has lasted

| Argument | Type | Notes |
|---|---|---|
| `sessionType` | [`DamageMeterSessionType`](types.md#enumdamagemetersessiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `durationSeconds` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.IsDamageMeterAvailable

```lua
isAvailable, failureReason = C_DamageMeter.IsDamageMeterAvailable()
```

Returns whether the player can enable and use the Damage Meter.

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |
| `failureReason` | `string` |  |

### C_DamageMeter.ResetAllCombatSessions

```lua
C_DamageMeter.ResetAllCombatSessions()
```

Clears the data for all the player's combat sessions.

## Types

### DamageMeterAvailableCombatSession

Structure · from [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua)

Data for a combat session currently being tracked.

| Field | Type | Notes |
|---|---|---|
| `sessionID` | `number` |  |
| `name` | `cstring` |  |
| `durationSeconds` | `number` | nilable |

### DamageMeterCombatSession

Structure · from [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua)

Aggregated data for all sources (units) in a damage meter combat session.

| Field | Type | Notes |
|---|---|---|
| `combatSources` | `table`&lt;[`DamageMeterCombatSource`](#damagemetercombatsource)&gt; |  |
| `maxAmount` | `number` | default `0` |
| `totalAmount` | `number` | default `0` |
| `durationSeconds` | `number` | nilable |

### DamageMeterCombatSessionSource

Structure · from [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua)

Data for a single source (unit) in a combat session.

| Field | Type | Notes |
|---|---|---|
| `combatSpells` | `table`&lt;[`DamageMeterCombatSpell`](#damagemetercombatspell)&gt; |  |
| `maxAmount` | `number` | default `0` |
| `totalAmount` | `number` | default `0` |

### DamageMeterCombatSource

Structure · from [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua)

Aggregated data for a single source (unit) in a damage meter combat session.

| Field | Type | Notes |
|---|---|---|
| `sourceGUID` | `WOWGUID` | nilable; `ConditionalSecret` |
| `sourceCreatureID` | `number` | nilable |
| `name` | `cstring` | `ConditionalSecret` |
| `classFilename` | `cstring` | `NeverSecret` |
| `specIconID` | `fileID` | `SecretValue` |
| `totalAmount` | `number` |  |
| `amountPerSecond` | `number` |  |
| `isLocalPlayer` | `bool` | `NeverSecret` |
| `deathRecapID` | `number` | `NeverSecret` |
| `deathTimeSeconds` | `number` |  |
| `classification` | `cstring` | `NeverSecret` |
| `sourceDisplayType` | [`DamageMeterSourceDisplayType`](types.md#enumdamagemetersourcedisplaytype) |  |
| `factionGroup` | `cstring` | nilable |

### DamageMeterCombatSpell

Structure · from [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua)

Aggregated data for all spells of the same ID cast by a single source (unit) in a combat session.

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `totalAmount` | `number` |  |
| `amountPerSecond` | `number` |  |
| `creatureName` | `cstring` |  |
| `overkillAmount` | `number` |  |
| `isAvoidable` | `bool` |  |
| `isDeadly` | `bool` |  |
| `combatSpellDetails` | [`DamageMeterCombatSpellUnitDetails`](#damagemetercombatspellunitdetails) |  |

### DamageMeterCombatSpellUnitDetails

Structure · from [DamageMeter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DamageMeterDocumentation.lua)

Amount for a single target for all casts of the same spellID by a single source (unit) in a combat session.

| Field | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |
| `unitClassFilename` | `cstring` | `NeverSecret` |
| `classification` | `cstring` | `NeverSecret` |
| `isPet` | `bool` |  |
| `isMob` | `bool` |  |
| `amount` | `number` |  |
| `specIconID` | `fileID` | `SecretValue` |
