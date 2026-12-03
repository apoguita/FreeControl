# C_LFGInfo

[API index](README.md)

Namespace · 23 functions on WoW Forever, 23 documented by Blizzard

Blizzard system [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua)

**Functions:** [`AreCrossFactionGroupQueuesAllowed`](#c_lfginfoarecrossfactiongroupqueuesallowed) · [`CanPlayerUseGroupFinder`](#c_lfginfocanplayerusegroupfinder) · [`CanPlayerUseLFD`](#c_lfginfocanplayeruselfd) · [`CanPlayerUseLFR`](#c_lfginfocanplayeruselfr) · [`CanPlayerUsePremadeGroup`](#c_lfginfocanplayerusepremadegroup) · [`CanPlayerUsePVP`](#c_lfginfocanplayerusepvp) · [`CanPlayerUseScenarioFinder`](#c_lfginfocanplayerusescenariofinder) · [`ConfirmLfgExpandSearch`](#c_lfginfoconfirmlfgexpandsearch) · [`DoesActivePartyMeetPremadeLaunchCount`](#c_lfginfodoesactivepartymeetpremadelaunchcount) · [`DoesCrossFactionQueueRequireFullPremade`](#c_lfginfodoescrossfactionqueuerequirefullpremade) · [`GetActiveLFGDungeonName`](#c_lfginfogetactivelfgdungeonname) · [`GetAllEntriesForCategory`](#c_lfginfogetallentriesforcategory) · [`GetDungeonInfo`](#c_lfginfogetdungeoninfo) · [`GetLevelUpInstances`](#c_lfginfogetlevelupinstances) · [`GetLFDLockStates`](#c_lfginfogetlfdlockstates) · [`GetRoleCheckDifficultyDetails`](#c_lfginfogetrolecheckdifficultydetails) · [`HideNameFromUI`](#c_lfginfohidenamefromui) · [`IsGroupFinderEnabled`](#c_lfginfoisgroupfinderenabled) · [`IsInLFGFollowerDungeon`](#c_lfginfoisinlfgfollowerdungeon) · [`IsInMatchmadeRaidWithoutRoleRequirements`](#c_lfginfoisinmatchmaderaidwithoutrolerequirements) · [`IsLFDEnabled`](#c_lfginfoislfdenabled) · [`IsLFGFollowerDungeon`](#c_lfginfoislfgfollowerdungeon) · [`IsLFREnabled`](#c_lfginfoislfrenabled)

**Events:** [`ISLAND_COMPLETED`](events-2.md#island_completed) · [`LFG_BOOT_PROPOSAL_UPDATE`](events-2.md#lfg_boot_proposal_update) · [`LFG_COMPLETION_REWARD`](events-2.md#lfg_completion_reward) · [`LFG_COOLDOWNS_UPDATED`](events-2.md#lfg_cooldowns_updated) · [`LFG_ENABLED_STATE_CHANGED`](events-2.md#lfg_enabled_state_changed) · [`LFG_INVALID_ERROR_MESSAGE`](events-2.md#lfg_invalid_error_message) · [`LFG_LOCK_INFO_RECEIVED`](events-2.md#lfg_lock_info_received) · [`LFG_OFFER_CONTINUE`](events-2.md#lfg_offer_continue) · [`LFG_OPEN_FROM_GOSSIP`](events-2.md#lfg_open_from_gossip) · [`LFG_PROPOSAL_DONE`](events-2.md#lfg_proposal_done) · [`LFG_PROPOSAL_FAILED`](events-2.md#lfg_proposal_failed) · [`LFG_PROPOSAL_SHOW`](events-2.md#lfg_proposal_show) · [`LFG_PROPOSAL_SUCCEEDED`](events-2.md#lfg_proposal_succeeded) · [`LFG_PROPOSAL_UPDATE`](events-2.md#lfg_proposal_update) · [`LFG_QUEUE_STATUS_UPDATE`](events-2.md#lfg_queue_status_update) · [`LFG_READY_CHECK_DECLINED`](events-2.md#lfg_ready_check_declined) · [`LFG_READY_CHECK_HIDE`](events-2.md#lfg_ready_check_hide) · [`LFG_READY_CHECK_PLAYER_IS_READY`](events-2.md#lfg_ready_check_player_is_ready) · [`LFG_READY_CHECK_SHOW`](events-2.md#lfg_ready_check_show) · [`LFG_READY_CHECK_UPDATE`](events-2.md#lfg_ready_check_update) · [`LFG_ROLE_CHECK_DECLINED`](events-2.md#lfg_role_check_declined) · [`LFG_ROLE_CHECK_HIDE`](events-2.md#lfg_role_check_hide) · [`LFG_ROLE_CHECK_ROLE_CHOSEN`](events-2.md#lfg_role_check_role_chosen) · [`LFG_ROLE_CHECK_SHOW`](events-2.md#lfg_role_check_show) · [`LFG_ROLE_CHECK_UPDATE`](events-2.md#lfg_role_check_update) · [`LFG_ROLE_UPDATE`](events-2.md#lfg_role_update) · [`LFG_UPDATE`](events-2.md#lfg_update) · [`LFG_UPDATE_RANDOM_INFO`](events-2.md#lfg_update_random_info) · [`SHOW_LFG_EXPAND_SEARCH_PROMPT`](events-2.md#show_lfg_expand_search_prompt) · [`UPDATE_LFG_LIST`](events-2.md#update_lfg_list) · [`WARFRONT_COMPLETED`](events-2.md#warfront_completed)

**Types:** [`LFGDungeonInfo`](#lfgdungeoninfo) · [`LFGLockInfo`](#lfglockinfo)

## Functions

### C_LFGInfo.AreCrossFactionGroupQueuesAllowed

```lua
areCrossFactionGroupQueuesAllowed = C_LFGInfo.AreCrossFactionGroupQueuesAllowed(lfgDungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `areCrossFactionGroupQueuesAllowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.CanPlayerUseGroupFinder

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUseGroupFinder()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUseLFD

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUseLFD()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUseLFR

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUseLFR()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUsePremadeGroup

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUsePremadeGroup()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUsePVP

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUsePVP()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUseScenarioFinder

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUseScenarioFinder()
```

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.ConfirmLfgExpandSearch

```lua
C_LFGInfo.ConfirmLfgExpandSearch()
```

### C_LFGInfo.DoesActivePartyMeetPremadeLaunchCount

```lua
doesActivePartyMeetPremadeLaunchCount = C_LFGInfo.DoesActivePartyMeetPremadeLaunchCount(lfgDungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `doesActivePartyMeetPremadeLaunchCount` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.DoesCrossFactionQueueRequireFullPremade

```lua
doesCrossFactionQueueRequireFullPremade = C_LFGInfo.DoesCrossFactionQueueRequireFullPremade(lfgDungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `doesCrossFactionQueueRequireFullPremade` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.GetActiveLFGDungeonName

```lua
name = C_LFGInfo.GetActiveLFGDungeonName()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

### C_LFGInfo.GetAllEntriesForCategory

```lua
lfgDungeonIDs = C_LFGInfo.GetAllEntriesForCategory(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `lfgDungeonIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.GetDungeonInfo

```lua
dungeonInfo = C_LFGInfo.GetDungeonInfo(lfgDungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `dungeonInfo` | [`LFGDungeonInfo`](#lfgdungeoninfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.GetLevelUpInstances

```lua
instances = C_LFGInfo.GetLevelUpInstances(currPlayerLevel, isRaid)
```

| Argument | Type | Notes |
|---|---|---|
| `currPlayerLevel` | `number` |  |
| `isRaid` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `instances` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.GetLFDLockStates

```lua
lockInfo = C_LFGInfo.GetLFDLockStates()
```

| Returns | Type | Notes |
|---|---|---|
| `lockInfo` | `table`&lt;[`LFGLockInfo`](#lfglockinfo)&gt; |  |

### C_LFGInfo.GetRoleCheckDifficultyDetails

```lua
maxLevel?, isLevelReduced = C_LFGInfo.GetRoleCheckDifficultyDetails()
```

| Returns | Type | Notes |
|---|---|---|
| `maxLevel` | `number` | nilable |
| `isLevelReduced` | `bool` |  |

### C_LFGInfo.HideNameFromUI

```lua
shouldHide = C_LFGInfo.HideNameFromUI(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `shouldHide` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.IsGroupFinderEnabled

```lua
enabled = C_LFGInfo.IsGroupFinderEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_LFGInfo.IsInLFGFollowerDungeon

```lua
result = C_LFGInfo.IsInLFGFollowerDungeon()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_LFGInfo.IsInMatchmadeRaidWithoutRoleRequirements

```lua
result = C_LFGInfo.IsInMatchmadeRaidWithoutRoleRequirements()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_LFGInfo.IsLFDEnabled

```lua
enabled = C_LFGInfo.IsLFDEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_LFGInfo.IsLFGFollowerDungeon

```lua
result = C_LFGInfo.IsLFGFollowerDungeon(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.IsLFREnabled

```lua
enabled = C_LFGInfo.IsLFREnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

## Types

### LFGDungeonInfo

Structure · from [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `iconID` | `fileID` |  |
| `link` | `string` | nilable |

### LFGLockInfo

Structure · from [LFGInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `lfgID` | `number` |  |
| `reason` | `number` |  |
| `hideEntry` | `bool` |  |
