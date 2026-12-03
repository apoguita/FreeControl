# C_AzeriteEssence

[API index](README.md)

Namespace · 21 functions on WoW Forever, 21 documented by Blizzard

Blizzard system [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua)

**Functions:** [`ActivateEssence`](#c_azeriteessenceactivateessence) · [`CanActivateEssence`](#c_azeriteessencecanactivateessence) · [`CanDeactivateEssence`](#c_azeriteessencecandeactivateessence) · [`CanOpenUI`](#c_azeriteessencecanopenui) · [`ClearPendingActivationEssence`](#c_azeriteessenceclearpendingactivationessence) · [`CloseForge`](#c_azeriteessencecloseforge) · [`GetEssenceHyperlink`](#c_azeriteessencegetessencehyperlink) · [`GetEssenceInfo`](#c_azeriteessencegetessenceinfo) · [`GetEssences`](#c_azeriteessencegetessences) · [`GetMilestoneEssence`](#c_azeriteessencegetmilestoneessence) · [`GetMilestoneInfo`](#c_azeriteessencegetmilestoneinfo) · [`GetMilestones`](#c_azeriteessencegetmilestones) · [`GetMilestoneSpell`](#c_azeriteessencegetmilestonespell) · [`GetNumUnlockedEssences`](#c_azeriteessencegetnumunlockedessences) · [`GetNumUsableEssences`](#c_azeriteessencegetnumusableessences) · [`GetPendingActivationEssence`](#c_azeriteessencegetpendingactivationessence) · [`HasNeverActivatedAnyEssences`](#c_azeriteessencehasneveractivatedanyessences) · [`HasPendingActivationEssence`](#c_azeriteessencehaspendingactivationessence) · [`IsAtForge`](#c_azeriteessenceisatforge) · [`SetPendingActivationEssence`](#c_azeriteessencesetpendingactivationessence) · [`UnlockMilestone`](#c_azeriteessenceunlockmilestone)

**Events:** [`AZERITE_ESSENCE_ACTIVATED`](events-1.md#azerite_essence_activated) · [`AZERITE_ESSENCE_ACTIVATION_FAILED`](events-1.md#azerite_essence_activation_failed) · [`AZERITE_ESSENCE_CHANGED`](events-1.md#azerite_essence_changed) · [`AZERITE_ESSENCE_FORGE_CLOSE`](events-1.md#azerite_essence_forge_close) · [`AZERITE_ESSENCE_FORGE_OPEN`](events-1.md#azerite_essence_forge_open) · [`AZERITE_ESSENCE_MILESTONE_UNLOCKED`](events-1.md#azerite_essence_milestone_unlocked) · [`AZERITE_ESSENCE_UPDATE`](events-1.md#azerite_essence_update) · [`PENDING_AZERITE_ESSENCE_CHANGED`](events-2.md#pending_azerite_essence_changed)

**Types:** [`AzeriteEssenceInfo`](#azeriteessenceinfo) · [`AzeriteMilestoneInfo`](#azeritemilestoneinfo)

## Functions

### C_AzeriteEssence.ActivateEssence

```lua
C_AzeriteEssence.ActivateEssence(essenceID, milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `milestoneID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.CanActivateEssence

```lua
canActivate = C_AzeriteEssence.CanActivateEssence(essenceID, milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `milestoneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canActivate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.CanDeactivateEssence

```lua
canDeactivate = C_AzeriteEssence.CanDeactivateEssence(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canDeactivate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.CanOpenUI

```lua
canOpen = C_AzeriteEssence.CanOpenUI()
```

| Returns | Type | Notes |
|---|---|---|
| `canOpen` | `bool` |  |

### C_AzeriteEssence.ClearPendingActivationEssence

```lua
C_AzeriteEssence.ClearPendingActivationEssence()
```

### C_AzeriteEssence.CloseForge

```lua
C_AzeriteEssence.CloseForge()
```

### C_AzeriteEssence.GetEssenceHyperlink

```lua
link = C_AzeriteEssence.GetEssenceHyperlink(essenceID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `rank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetEssenceInfo

```lua
info = C_AzeriteEssence.GetEssenceInfo(essenceID)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`AzeriteEssenceInfo`](#azeriteessenceinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetEssences

```lua
essences = C_AzeriteEssence.GetEssences()
```

| Returns | Type | Notes |
|---|---|---|
| `essences` | `table`&lt;[`AzeriteEssenceInfo`](#azeriteessenceinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_AzeriteEssence.GetMilestoneEssence

```lua
essenceID = C_AzeriteEssence.GetMilestoneEssence(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetMilestoneInfo

```lua
info = C_AzeriteEssence.GetMilestoneInfo(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`AzeriteMilestoneInfo`](#azeritemilestoneinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetMilestones

```lua
milestones = C_AzeriteEssence.GetMilestones()
```

| Returns | Type | Notes |
|---|---|---|
| `milestones` | `table`&lt;[`AzeriteMilestoneInfo`](#azeritemilestoneinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_AzeriteEssence.GetMilestoneSpell

```lua
spellID = C_AzeriteEssence.GetMilestoneSpell(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.GetNumUnlockedEssences

```lua
numUnlockedEssences = C_AzeriteEssence.GetNumUnlockedEssences()
```

| Returns | Type | Notes |
|---|---|---|
| `numUnlockedEssences` | `number` |  |

### C_AzeriteEssence.GetNumUsableEssences

```lua
numUsableEssences = C_AzeriteEssence.GetNumUsableEssences()
```

| Returns | Type | Notes |
|---|---|---|
| `numUsableEssences` | `number` |  |

### C_AzeriteEssence.GetPendingActivationEssence

```lua
essenceID = C_AzeriteEssence.GetPendingActivationEssence()
```

| Returns | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |

### C_AzeriteEssence.HasNeverActivatedAnyEssences

```lua
hasNeverActivatedAnyEssences = C_AzeriteEssence.HasNeverActivatedAnyEssences()
```

| Returns | Type | Notes |
|---|---|---|
| `hasNeverActivatedAnyEssences` | `bool` |  |

### C_AzeriteEssence.HasPendingActivationEssence

```lua
hasEssence = C_AzeriteEssence.HasPendingActivationEssence()
```

| Returns | Type | Notes |
|---|---|---|
| `hasEssence` | `bool` |  |

### C_AzeriteEssence.IsAtForge

```lua
isAtForge = C_AzeriteEssence.IsAtForge()
```

| Returns | Type | Notes |
|---|---|---|
| `isAtForge` | `bool` |  |

### C_AzeriteEssence.SetPendingActivationEssence

```lua
C_AzeriteEssence.SetPendingActivationEssence(essenceID)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEssence.UnlockMilestone

```lua
C_AzeriteEssence.UnlockMilestone(milestoneID)
```

| Argument | Type | Notes |
|---|---|---|
| `milestoneID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AzeriteEssenceInfo

Structure · from [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |
| `rank` | `number` |  |
| `unlocked` | `bool` |  |
| `valid` | `bool` |  |
| `icon` | `fileID` |  |

### AzeriteMilestoneInfo

Structure · from [AzeriteEssence](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AzeriteEssenceDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `requiredLevel` | `number` |  |
| `canUnlock` | `bool` |  |
| `unlocked` | `bool` |  |
| `rank` | `number` | nilable |
| `slot` | [`AzeriteEssenceSlot`](types.md#enumazeriteessenceslot) | nilable |
