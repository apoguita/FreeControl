# C_SummonInfo

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [SummonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SummonInfoDocumentation.lua)

**Functions:** [`CancelSummon`](#c_summoninfocancelsummon) · [`ConfirmSummon`](#c_summoninfoconfirmsummon) · [`GetSummonConfirmAreaName`](#c_summoninfogetsummonconfirmareaname) · [`GetSummonConfirmSummoner`](#c_summoninfogetsummonconfirmsummoner) · [`GetSummonConfirmTimeLeft`](#c_summoninfogetsummonconfirmtimeleft) · [`GetSummonReason`](#c_summoninfogetsummonreason) · [`IsSummonSkippingStartExperience`](#c_summoninfoissummonskippingstartexperience)

## Functions

### C_SummonInfo.CancelSummon

```lua
C_SummonInfo.CancelSummon()
```

### C_SummonInfo.ConfirmSummon

```lua
C_SummonInfo.ConfirmSummon()
```

### C_SummonInfo.GetSummonConfirmAreaName

```lua
areaName = C_SummonInfo.GetSummonConfirmAreaName()
```

| Returns | Type | Notes |
|---|---|---|
| `areaName` | `string` |  |

### C_SummonInfo.GetSummonConfirmSummoner

```lua
summoner? = C_SummonInfo.GetSummonConfirmSummoner()
```

| Returns | Type | Notes |
|---|---|---|
| `summoner` | `string` | nilable |

### C_SummonInfo.GetSummonConfirmTimeLeft

```lua
timeLeft = C_SummonInfo.GetSummonConfirmTimeLeft()
```

| Returns | Type | Notes |
|---|---|---|
| `timeLeft` | `number` |  |

### C_SummonInfo.GetSummonReason

```lua
summonReason = C_SummonInfo.GetSummonReason()
```

| Returns | Type | Notes |
|---|---|---|
| `summonReason` | `number` |  |

### C_SummonInfo.IsSummonSkippingStartExperience

```lua
isSummonSkippingStartExperience = C_SummonInfo.IsSummonSkippingStartExperience()
```

| Returns | Type | Notes |
|---|---|---|
| `isSummonSkippingStartExperience` | `bool` |  |
