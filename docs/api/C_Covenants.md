# C_Covenants

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [Covenant](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantsDocumentation.lua)

**Functions:** [`GetActiveCovenantID`](#c_covenantsgetactivecovenantid) · [`GetCovenantData`](#c_covenantsgetcovenantdata) · [`GetCovenantIDs`](#c_covenantsgetcovenantids)

**Events:** [`COVENANT_CHOSEN`](events-1.md#covenant_chosen)

**Types:** [`CovenantData`](#covenantdata)

## Functions

### C_Covenants.GetActiveCovenantID

```lua
covenantID = C_Covenants.GetActiveCovenantID()
```

| Returns | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |

### C_Covenants.GetCovenantData

```lua
data? = C_Covenants.GetCovenantData(covenantID)
```

| Argument | Type | Notes |
|---|---|---|
| `covenantID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `data` | [`CovenantData`](#covenantdata) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Covenants.GetCovenantIDs

```lua
covenantID = C_Covenants.GetCovenantIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `covenantID` | `table`&lt;`number`&gt; |  |

## Types

### CovenantData

Structure · from [Covenant](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CovenantsDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `textureKit` | `textureKit` |  |
| `celebrationSoundKit` | `number` |  |
| `animaChannelSelectSoundKit` | `number` |  |
| `animaChannelActiveSoundKit` | `number` |  |
| `animaGemsFullSoundKit` | `number` |  |
| `animaNewGemSoundKit` | `number` |  |
| `animaReinforceSelectSoundKit` | `number` |  |
| `upgradeTabSelectSoundKitID` | `number` |  |
| `reservoirFullSoundKitID` | `number` |  |
| `beginResearchSoundKitID` | `number` |  |
| `renownFanfareSoundKitID` | `number` |  |
| `factionID` | `number` |  |
| `name` | `cstring` |  |
| `soulbindIDs` | `table`&lt;`number`&gt; |  |
