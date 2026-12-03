# C_CovenantSanctumUI

[API index](README.md)

Namespace · 16 functions on WoW Forever, 16 documented by Blizzard

Blizzard system [CovenantSanctumUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantSanctumDocumentation.lua)

**Functions:** [`CanAccessReservoir`](#c_covenantsanctumuicanaccessreservoir) · [`CanDepositAnima`](#c_covenantsanctumuicandepositanima) · [`DepositAnima`](#c_covenantsanctumuidepositanima) · [`EndInteraction`](#c_covenantsanctumuiendinteraction) · [`GetAnimaInfo`](#c_covenantsanctumuigetanimainfo) · [`GetCurrentTalentTreeID`](#c_covenantsanctumuigetcurrenttalenttreeid) · [`GetFeatures`](#c_covenantsanctumuigetfeatures) · [`GetRenownLevel`](#c_covenantsanctumuigetrenownlevel) · [`GetRenownLevels`](#c_covenantsanctumuigetrenownlevels) · [`GetRenownRewardsForLevel`](#c_covenantsanctumuigetrenownrewardsforlevel) · [`GetSanctumType`](#c_covenantsanctumuigetsanctumtype) · [`GetSoulCurrencies`](#c_covenantsanctumuigetsoulcurrencies) · [`HasMaximumRenown`](#c_covenantsanctumuihasmaximumrenown) · [`IsPlayerInRenownCatchUpMode`](#c_covenantsanctumuiisplayerinrenowncatchupmode) · [`IsWeeklyRenownCapped`](#c_covenantsanctumuiisweeklyrenowncapped) · [`RequestCatchUpState`](#c_covenantsanctumuirequestcatchupstate)

**Events:** [`COVENANT_RENOWN_CATCH_UP_STATE_UPDATE`](events-1.md#covenant_renown_catch_up_state_update) · [`COVENANT_SANCTUM_RENOWN_LEVEL_CHANGED`](events-1.md#covenant_sanctum_renown_level_changed)

**Types:** [`CovenantSanctumFeatureInfo`](#covenantsanctumfeatureinfo) · [`CovenantSanctumRenownLevelInfo`](#covenantsanctumrenownlevelinfo) · [`CovenantSanctumRenownRewardInfo`](#covenantsanctumrenownrewardinfo)

## Functions

### C_CovenantSanctumUI.CanAccessReservoir

```lua
canAccess = C_CovenantSanctumUI.CanAccessReservoir()
```

| Returns | Type | Notes |
|---|---|---|
| `canAccess` | `bool` |  |

### C_CovenantSanctumUI.CanDepositAnima

```lua
canDeposit = C_CovenantSanctumUI.CanDepositAnima()
```

| Returns | Type | Notes |
|---|---|---|
| `canDeposit` | `bool` |  |

### C_CovenantSanctumUI.DepositAnima

```lua
C_CovenantSanctumUI.DepositAnima()
```

### C_CovenantSanctumUI.EndInteraction

```lua
C_CovenantSanctumUI.EndInteraction()
```

### C_CovenantSanctumUI.GetAnimaInfo

```lua
currencyID, maxDisplayableValue = C_CovenantSanctumUI.GetAnimaInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `maxDisplayableValue` | `number` |  |

### C_CovenantSanctumUI.GetCurrentTalentTreeID

```lua
currentTalentTreeID? = C_CovenantSanctumUI.GetCurrentTalentTreeID()
```

| Returns | Type | Notes |
|---|---|---|
| `currentTalentTreeID` | `number` | nilable |

### C_CovenantSanctumUI.GetFeatures

```lua
features = C_CovenantSanctumUI.GetFeatures()
```

| Returns | Type | Notes |
|---|---|---|
| `features` | `table`&lt;[`CovenantSanctumFeatureInfo`](#covenantsanctumfeatureinfo)&gt; |  |

### C_CovenantSanctumUI.GetRenownLevel

```lua
level = C_CovenantSanctumUI.GetRenownLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_CovenantSanctumUI.GetRenownLevels

```lua
levels = C_CovenantSanctumUI.GetRenownLevels(covenantID)
```

| Argument | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `levels` | `table`&lt;[`CovenantSanctumRenownLevelInfo`](#covenantsanctumrenownlevelinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CovenantSanctumUI.GetRenownRewardsForLevel

```lua
rewards = C_CovenantSanctumUI.GetRenownRewardsForLevel(covenantID, renownLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |
| `renownLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rewards` | `table`&lt;[`CovenantSanctumRenownRewardInfo`](#covenantsanctumrenownrewardinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CovenantSanctumUI.GetSanctumType

```lua
sanctumType? = C_CovenantSanctumUI.GetSanctumType()
```

| Returns | Type | Notes |
|---|---|---|
| `sanctumType` | [`GarrTalentFeatureSubtype`](types.md#enumgarrtalentfeaturesubtype) | nilable |

### C_CovenantSanctumUI.GetSoulCurrencies

```lua
currencyIDs = C_CovenantSanctumUI.GetSoulCurrencies()
```

| Returns | Type | Notes |
|---|---|---|
| `currencyIDs` | `table`&lt;`number`&gt; |  |

### C_CovenantSanctumUI.HasMaximumRenown

```lua
hasMaxRenown = C_CovenantSanctumUI.HasMaximumRenown()
```

| Returns | Type | Notes |
|---|---|---|
| `hasMaxRenown` | `bool` |  |

### C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode

```lua
isInCatchUpMode = C_CovenantSanctumUI.IsPlayerInRenownCatchUpMode()
```

| Returns | Type | Notes |
|---|---|---|
| `isInCatchUpMode` | `bool` |  |

### C_CovenantSanctumUI.IsWeeklyRenownCapped

```lua
isWeeklyCapped = C_CovenantSanctumUI.IsWeeklyRenownCapped()
```

| Returns | Type | Notes |
|---|---|---|
| `isWeeklyCapped` | `bool` |  |

### C_CovenantSanctumUI.RequestCatchUpState

```lua
C_CovenantSanctumUI.RequestCatchUpState()
```

## Types

### CovenantSanctumFeatureInfo

Structure · from [CovenantSanctumUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantSanctumDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |
| `featureType` | `number` |  |
| `uiOrder` | `number` |  |

### CovenantSanctumRenownLevelInfo

Structure · from [CovenantSanctumUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantSanctumDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `locked` | `bool` |  |
| `isMilestone` | `bool` |  |
| `isCapstone` | `bool` |  |

### CovenantSanctumRenownRewardInfo

Structure · from [CovenantSanctumUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantSanctumDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `uiOrder` | `number` |  |
| `itemID` | `number` | nilable |
| `spellID` | `number` | nilable |
| `mountID` | `number` | nilable |
| `transmogID` | `number` | nilable |
| `transmogSetID` | `number` | nilable |
| `titleMaskID` | `number` | nilable |
| `garrFollowerID` | `number` | nilable |
| `transmogIllusionSourceID` | `number` | nilable |
| `icon` | `fileID` | nilable |
| `name` | `cstring` | nilable |
| `description` | `cstring` | nilable |
| `toastDescription` | `cstring` | nilable |
