# C_RaidLocks

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [RaidLocks](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidLocksDocumentation.lua)

**Functions:** [`GetRedirectedDifficultyID`](#c_raidlocksgetredirecteddifficultyid) · [`IsEncounterComplete`](#c_raidlocksisencountercomplete) · [`IsRaidLockExtendFeatureEnabled`](#c_raidlocksisraidlockextendfeatureenabled) · [`IsRaidLockExtendFeatureSupported`](#c_raidlocksisraidlockextendfeaturesupported)

## Functions

### C_RaidLocks.GetRedirectedDifficultyID

```lua
redirectedDifficultyID = C_RaidLocks.GetRedirectedDifficultyID(mapID, difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `difficultyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `redirectedDifficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RaidLocks.IsEncounterComplete

```lua
encounterIsComplete = C_RaidLocks.IsEncounterComplete(mapID, encounterID, difficultyID?)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `encounterID` | `number` |  |
| `difficultyID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `encounterIsComplete` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RaidLocks.IsRaidLockExtendFeatureEnabled

```lua
raidLockExtendFeatureEnabled = C_RaidLocks.IsRaidLockExtendFeatureEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `raidLockExtendFeatureEnabled` | `bool` |  |

### C_RaidLocks.IsRaidLockExtendFeatureSupported

```lua
raidLockExtendFeatureSupported = C_RaidLocks.IsRaidLockExtendFeatureSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `raidLockExtendFeatureSupported` | `bool` |  |
