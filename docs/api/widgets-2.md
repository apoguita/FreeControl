# Widget and object methods (Blizzard docs, unverified on Forever) (part 2 of 2)

[API index](README.md) · Parts: [1](widgets.md) · **2**

### UnitHealPredictionCalculatorAPI:GetMissingHealthPercent

```lua
missingHealthPercent = UnitHealPredictionCalculatorAPI:GetMissingHealthPercent()
```

Returns the percentage of missing unit health.

| Returns | Type | Notes |
|---|---|---|
| `missingHealthPercent` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetPredictedValues

```lua
predictedValues = UnitHealPredictionCalculatorAPI:GetPredictedValues()
```

Returns the raw total figures used for data calculations.

| Returns | Type | Notes |
|---|---|---|
| `predictedValues` | [`UnitHealPredictionValues`](types-2.md#unithealpredictionvalues) |  |

### UnitHealPredictionCalculatorAPI:GetTotalDamageAbsorbs

```lua
totalDamageAbsorbs = UnitHealPredictionCalculatorAPI:GetTotalDamageAbsorbs()
```

Returns the base total amount of all applied damage absorb shields.

| Returns | Type | Notes |
|---|---|---|
| `totalDamageAbsorbs` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetTotalHealAbsorbs

```lua
totalHealAbsorbs = UnitHealPredictionCalculatorAPI:GetTotalHealAbsorbs()
```

Returns the base total amount of all applied heal absorption effects.

| Returns | Type | Notes |
|---|---|---|
| `totalHealAbsorbs` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetTotalIncomingHeals

```lua
totalIncomingHeals = UnitHealPredictionCalculatorAPI:GetTotalIncomingHeals()
```

Returns the base total amount of all incoming heals.

| Returns | Type | Notes |
|---|---|---|
| `totalIncomingHeals` | `number` |  |

### UnitHealPredictionCalculatorAPI:GetTotalIncomingHealsFromHealer

```lua
totalIncomingHealsFromHealer = UnitHealPredictionCalculatorAPI:GetTotalIncomingHealsFromHealer()
```

Returns the base total amount of all incoming heals from the healer unit, if any.

| Returns | Type | Notes |
|---|---|---|
| `totalIncomingHealsFromHealer` | `number` |  |

### UnitHealPredictionCalculatorAPI:HasSecretValues

```lua
hasSecretValues = UnitHealPredictionCalculatorAPI:HasSecretValues()
```

Returns true if the object has been configured with any secret values.

| Returns | Type | Notes |
|---|---|---|
| `hasSecretValues` | `bool` |  |

Flags: `ReturnsNeverSecret`

### UnitHealPredictionCalculatorAPI:Reset

```lua
UnitHealPredictionCalculatorAPI:Reset()
```

Resets all stored state on the object.

### UnitHealPredictionCalculatorAPI:ResetPredictedValues

```lua
UnitHealPredictionCalculatorAPI:ResetPredictedValues()
```

Resets all stored healing values used for calculations.

### UnitHealPredictionCalculatorAPI:SetDamageAbsorbClampMode

```lua
UnitHealPredictionCalculatorAPI:SetDamageAbsorbClampMode(damageAbsorbClampMode)
```

Changes the clamping mode used when calculating damage absorb amounts.

| Argument | Type | Notes |
|---|---|---|
| `damageAbsorbClampMode` | [`UnitDamageAbsorbClampMode`](types-2.md#enumunitdamageabsorbclampmode) |  |

Flags: `SecretArguments=NotAllowed`

### UnitHealPredictionCalculatorAPI:SetHealAbsorbClampMode

```lua
UnitHealPredictionCalculatorAPI:SetHealAbsorbClampMode(healAbsorbClampMode)
```

Changes the clamping mode used when calculating heal absorb amounts.

| Argument | Type | Notes |
|---|---|---|
| `healAbsorbClampMode` | [`UnitHealAbsorbClampMode`](types-2.md#enumunithealabsorbclampmode) |  |

Flags: `SecretArguments=NotAllowed`

### UnitHealPredictionCalculatorAPI:SetHealAbsorbMode

```lua
UnitHealPredictionCalculatorAPI:SetHealAbsorbMode(healAbsorbMode)
```

Changes the processing mode used when calculating both heal absorb and incoming heal amounts.

| Argument | Type | Notes |
|---|---|---|
| `healAbsorbMode` | [`UnitHealAbsorbMode`](types-2.md#enumunithealabsorbmode) |  |

Flags: `SecretArguments=NotAllowed`

### UnitHealPredictionCalculatorAPI:SetIncomingHealClampMode

```lua
UnitHealPredictionCalculatorAPI:SetIncomingHealClampMode(incomingHealClampMode)
```

Changes the clamping mode used when calculating incoming heal amounts.

| Argument | Type | Notes |
|---|---|---|
| `incomingHealClampMode` | [`UnitIncomingHealClampMode`](types-2.md#enumunitincominghealclampmode) |  |

Flags: `SecretArguments=NotAllowed`

### UnitHealPredictionCalculatorAPI:SetIncomingHealOverflowPercent

```lua
UnitHealPredictionCalculatorAPI:SetIncomingHealOverflowPercent(incomingHealOverflowPercent)
```

Changes the maximum overflow percentage for incoming heals. Increasing this to a value over 1.0 will mean that incoming heals can extend beyond maximum health.

| Argument | Type | Notes |
|---|---|---|
| `incomingHealOverflowPercent` | `number` |  |

Flags: `SecretArguments=NotAllowed`

### UnitHealPredictionCalculatorAPI:SetMaximumHealthMode

```lua
UnitHealPredictionCalculatorAPI:SetMaximumHealthMode(maximumHealthMode)
```

Changes the calculation mode for maximum health values used for clamping.

| Argument | Type | Notes |
|---|---|---|
| `maximumHealthMode` | [`UnitMaximumHealthMode`](types-2.md#enumunitmaximumhealthmode) |  |

Flags: `SecretArguments=NotAllowed`

### UnitHealPredictionCalculatorAPI:SetPredictedValues

```lua
UnitHealPredictionCalculatorAPI:SetPredictedValues(predictedValues)
```

Sets the healing values used for all calculations.

| Argument | Type | Notes |
|---|---|---|
| `predictedValues` | [`UnitHealPredictionValues`](types-2.md#unithealpredictionvalues) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UnitHealPredictionCalculatorAPI:SetToDefaults

```lua
UnitHealPredictionCalculatorAPI:SetToDefaults()
```

Resets all state on the object, and clears the secret values flag.
