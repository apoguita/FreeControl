# C_Secrets

[API index](README.md)

Namespace · 27 functions on WoW Forever, 27 documented by Blizzard

Blizzard system [SecretUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecretPredicateAPIDocumentation.lua): 'How is it a secret if we can C it?'

**Functions:** [`CanCompareUnitTokens`](#c_secretscancompareunittokens) · [`GetPowerTypeSecrecy`](#c_secretsgetpowertypesecrecy) · [`GetSpellAuraSecrecy`](#c_secretsgetspellaurasecrecy) · [`GetSpellCastSecrecy`](#c_secretsgetspellcastsecrecy) · [`GetSpellCooldownSecrecy`](#c_secretsgetspellcooldownsecrecy) · [`HasSecretRestrictions`](#c_secretshassecretrestrictions) · [`ShouldActionCooldownBeSecret`](#c_secretsshouldactioncooldownbesecret) · [`ShouldAurasBeSecret`](#c_secretsshouldaurasbesecret) · [`ShouldCooldownsBeSecret`](#c_secretsshouldcooldownsbesecret) · [`ShouldSpellAuraBeSecret`](#c_secretsshouldspellaurabesecret) · [`ShouldSpellBookItemCooldownBeSecret`](#c_secretsshouldspellbookitemcooldownbesecret) · [`ShouldSpellCooldownBeSecret`](#c_secretsshouldspellcooldownbesecret) · [`ShouldTotemSlotBeSecret`](#c_secretsshouldtotemslotbesecret) · [`ShouldTotemSpellBeSecret`](#c_secretsshouldtotemspellbesecret) · [`ShouldUnitAuraIndexBeSecret`](#c_secretsshouldunitauraindexbesecret) · [`ShouldUnitAuraInstanceBeSecret`](#c_secretsshouldunitaurainstancebesecret) · [`ShouldUnitAuraSlotBeSecret`](#c_secretsshouldunitauraslotbesecret) · [`ShouldUnitComparisonBeSecret`](#c_secretsshouldunitcomparisonbesecret) · [`ShouldUnitHealthMaxBeSecret`](#c_secretsshouldunithealthmaxbesecret) · [`ShouldUnitIdentityBeSecret`](#c_secretsshouldunitidentitybesecret) · [`ShouldUnitPowerBeSecret`](#c_secretsshouldunitpowerbesecret) · [`ShouldUnitPowerMaxBeSecret`](#c_secretsshouldunitpowermaxbesecret) · [`ShouldUnitSpellCastBeSecret`](#c_secretsshouldunitspellcastbesecret) · [`ShouldUnitSpellCastingBeSecret`](#c_secretsshouldunitspellcastingbesecret) · [`ShouldUnitStatsBeSecret`](#c_secretsshouldunitstatsbesecret) · [`ShouldUnitThreatStateBeSecret`](#c_secretsshouldunitthreatstatebesecret) · [`ShouldUnitThreatValuesBeSecret`](#c_secretsshouldunitthreatvaluesbesecret)

## Functions

### C_Secrets.CanCompareUnitTokens

```lua
isUnitComparisonPermitted = C_Secrets.CanCompareUnitTokens(unit1, unit2)
```

Returns true if queries to compare two input unit tokens are permitted. If this returns false, APIs guarded by the RequiresComparableUnitTokens predicate will fail.

| Argument | Type | Notes |
|---|---|---|
| `unit1` | `UnitToken` |  |
| `unit2` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUnitComparisonPermitted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.GetPowerTypeSecrecy

```lua
secrecy = C_Secrets.GetPowerTypeSecrecy(powerType)
```

Queries the base secrecy for a power type.

| Argument | Type | Notes |
|---|---|---|
| `powerType` | [`PowerType`](types.md#enumpowertype) |  |

| Returns | Type | Notes |
|---|---|---|
| `secrecy` | [`SecrecyLevel`](types-2.md#enumsecrecylevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.GetSpellAuraSecrecy

```lua
secrecy = C_Secrets.GetSpellAuraSecrecy(spellIdentifier)
```

Queries the base secrecy for a spell if queried as an aura.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `secrecy` | [`SecrecyLevel`](types-2.md#enumsecrecylevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.GetSpellCastSecrecy

```lua
secrecy = C_Secrets.GetSpellCastSecrecy(spellIdentifier)
```

Queries the base secrecy for a spell if queried as a cast.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `secrecy` | [`SecrecyLevel`](types-2.md#enumsecrecylevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.GetSpellCooldownSecrecy

```lua
secrecy = C_Secrets.GetSpellCooldownSecrecy(spellIdentifier)
```

Queries the base secrecy for a spell if queried as a cooldown.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `secrecy` | [`SecrecyLevel`](types-2.md#enumsecrecylevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.HasSecretRestrictions

```lua
hasSecretRestrictions = C_Secrets.HasSecretRestrictions()
```

Returns true if this client build has secret value restrictions enabled. If false, all APIs that are tagged as potentially returning secrets will never do so.

| Returns | Type | Notes |
|---|---|---|
| `hasSecretRestrictions` | `bool` |  |

### C_Secrets.ShouldActionCooldownBeSecret

```lua
isCooldownSecret = C_Secrets.ShouldActionCooldownBeSecret(actionID)
```

Returns true if a given action bar slot ID will produce secret values for cooldowns if queried.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCooldownSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldAurasBeSecret

```lua
hasSecretAuras = C_Secrets.ShouldAurasBeSecret()
```

Returns true if queries for aura data will generally produce secret values.

| Returns | Type | Notes |
|---|---|---|
| `hasSecretAuras` | `bool` |  |

### C_Secrets.ShouldCooldownsBeSecret

```lua
hasSecretCooldowns = C_Secrets.ShouldCooldownsBeSecret()
```

Returns true if queries for cooldown data will generally produce secret values.

| Returns | Type | Notes |
|---|---|---|
| `hasSecretCooldowns` | `bool` |  |

### C_Secrets.ShouldSpellAuraBeSecret

```lua
isAuraSecret = C_Secrets.ShouldSpellAuraBeSecret(spellIdentifier)
```

Returns true if a given spell identifier would, if applied as an aura, produce secret values when queried.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAuraSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldSpellBookItemCooldownBeSecret

```lua
isCooldownSecret = C_Secrets.ShouldSpellBookItemCooldownBeSecret(spellBookItemSlotIndex, spellBookItemSpellBank)
```

Returns true if a given spellbook item will produce secret values for cooldowns if queried.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](types-2.md#enumspellbookspellbank) |  |

| Returns | Type | Notes |
|---|---|---|
| `isCooldownSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldSpellCooldownBeSecret

```lua
isCooldownSecret = C_Secrets.ShouldSpellCooldownBeSecret(spellIdentifier)
```

Returns true if a given spell identifier will produce secret values for cooldowns if queried.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isCooldownSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldTotemSlotBeSecret

```lua
isTotemSecret = C_Secrets.ShouldTotemSlotBeSecret(slot)
```

Returns true if information about a totem slot will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTotemSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldTotemSpellBeSecret

```lua
isTotemSecret = C_Secrets.ShouldTotemSpellBeSecret(spellID)
```

Returns true if information about a spell when associated with a totem slot will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTotemSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitAuraIndexBeSecret

```lua
isAuraSecret = C_Secrets.ShouldUnitAuraIndexBeSecret(unit, index, filter?)
```

Returns true if a given aura index will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters` | optional |

| Returns | Type | Notes |
|---|---|---|
| `isAuraSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitAuraInstanceBeSecret

```lua
isAuraSecret = C_Secrets.ShouldUnitAuraInstanceBeSecret(unit, auraInstanceID)
```

Returns true if a given aura instance ID will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAuraSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitAuraSlotBeSecret

```lua
isAuraSecret = C_Secrets.ShouldUnitAuraSlotBeSecret(unit, slot)
```

Returns true if a given aura slot ID will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `slot` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAuraSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitComparisonBeSecret

```lua
isUnitComparisonSecret = C_Secrets.ShouldUnitComparisonBeSecret(unit1, unit2)
```

Returns true if queries that compare units will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit1` | `UnitToken` |  |
| `unit2` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUnitComparisonSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitHealthMaxBeSecret

```lua
isUnitHealthMaxSecret = C_Secrets.ShouldUnitHealthMaxBeSecret(unit)
```

Returns true if queries for maximum unit health will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUnitHealthMaxSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitIdentityBeSecret

```lua
isUnitIdentitySecret = C_Secrets.ShouldUnitIdentityBeSecret(unit)
```

Returns true if queries for unit identity (such as name or GUID) will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUnitIdentitySecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitPowerBeSecret

```lua
isUnitPowerSecret = C_Secrets.ShouldUnitPowerBeSecret(unit, powerType?)
```

Returns true if queries for unit power will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `powerType` | [`PowerType`](types.md#enumpowertype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `isUnitPowerSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitPowerMaxBeSecret

```lua
isUnitPowerMaxSecret = C_Secrets.ShouldUnitPowerMaxBeSecret(unit, powerType?)
```

Returns true if queries for maximum unit power will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `powerType` | [`PowerType`](types.md#enumpowertype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `isUnitPowerMaxSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitSpellCastBeSecret

```lua
isSpellCastSecret = C_Secrets.ShouldUnitSpellCastBeSecret(unit, spellIdentifier)
```

Returns true if queries for spell casting information for a unit would produce secret values when queried.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `spellIdentifier` | `SpellIdentifier` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSpellCastSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitSpellCastingBeSecret

```lua
isSpellCastingSecret = C_Secrets.ShouldUnitSpellCastingBeSecret(unit)
```

Returns true if queries for spell casting information for a specific unit will generally produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSpellCastingSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitStatsBeSecret

```lua
hasSecretStats = C_Secrets.ShouldUnitStatsBeSecret()
```

Returns true if queries for unit statistics will produce secret values.

| Returns | Type | Notes |
|---|---|---|
| `hasSecretStats` | `bool` |  |

### C_Secrets.ShouldUnitThreatStateBeSecret

```lua
isUnitThreatSecret = C_Secrets.ShouldUnitThreatStateBeSecret(unit, mobUnit?)
```

Returns true if queries for unit threat status will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `mobUnit` | `UnitToken` | optional |

| Returns | Type | Notes |
|---|---|---|
| `isUnitThreatSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitThreatValuesBeSecret

```lua
isUnitThreatSecret = C_Secrets.ShouldUnitThreatValuesBeSecret(unit, mobUnit)
```

Returns true if queries for unit threat values will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `mobUnit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isUnitThreatSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
