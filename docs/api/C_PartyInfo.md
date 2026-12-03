# C_PartyInfo

[API index](README.md)

Namespace · 55 functions on WoW Forever, 55 documented by Blizzard

Blizzard system [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua)

Blizzard system [PartyInfoSystemStatus](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoSystemStatusDocumentation.lua)

**Functions:** [`AllowedToDoPartyConversion`](#c_partyinfoallowedtodopartyconversion) · [`CanFormCrossFactionParties`](#c_partyinfocanformcrossfactionparties) · [`CanInvite`](#c_partyinfocaninvite) · [`CanStartInstanceAbandonVote`](#c_partyinfocanstartinstanceabandonvote) · [`ChallengeModeRestrictionsActive`](#c_partyinfochallengemoderestrictionsactive) · [`ConfirmConvertToRaid`](#c_partyinfoconfirmconverttoraid) · [`ConfirmInviteTravelPass`](#c_partyinfoconfirminvitetravelpass) · [`ConfirmInviteUnit`](#c_partyinfoconfirminviteunit) · [`ConfirmLeaveParty`](#c_partyinfoconfirmleaveparty) · [`ConfirmReadyCheck`](#c_partyinfoconfirmreadycheck) · [`ConfirmRequestInviteFromUnit`](#c_partyinfoconfirmrequestinvitefromunit) · [`ConvertToParty`](#c_partyinfoconverttoparty) · [`ConvertToRaid`](#c_partyinfoconverttoraid) · [`DelveTeleportOut`](#c_partyinfodelveteleportout) · [`DemoteAssistant`](#c_partyinfodemoteassistant) · [`DoCountdown`](#c_partyinfodocountdown) · [`DoReadyCheck`](#c_partyinfodoreadycheck) · [`GetActiveCategories`](#c_partyinfogetactivecategories) · [`GetAvailableLootMethods`](#c_partyinfogetavailablelootmethods) · [`GetInstanceAbandonShutdownTime`](#c_partyinfogetinstanceabandonshutdowntime) · [`GetInstanceAbandonVoteCooldownTime`](#c_partyinfogetinstanceabandonvotecooldowntime) · [`GetInstanceAbandonVoteRequirements`](#c_partyinfogetinstanceabandonvoterequirements) · [`GetInstanceAbandonVoteResponse`](#c_partyinfogetinstanceabandonvoteresponse) · [`GetInstanceAbandonVoteTime`](#c_partyinfogetinstanceabandonvotetime) · [`GetInviteConfirmationInvalidQueues`](#c_partyinfogetinviteconfirmationinvalidqueues) · [`GetInviteReferralInfo`](#c_partyinfogetinvitereferralinfo) · [`GetLootMethod`](#c_partyinfogetlootmethod) · [`GetLootMethodStyle`](#c_partyinfogetlootmethodstyle) · [`GetMinItemLevel`](#c_partyinfogetminitemlevel) · [`GetMinLevel`](#c_partyinfogetminlevel) · [`GetNumInstanceAbandonGroupVoteResponses`](#c_partyinfogetnuminstanceabandongroupvoteresponses) · [`GetRestrictPings`](#c_partyinfogetrestrictpings) · [`InviteUnit`](#c_partyinfoinviteunit) · [`IsChallengeModeActive`](#c_partyinfoischallengemodeactive) · [`IsChallengeModeKeystoneOwner`](#c_partyinfoischallengemodekeystoneowner) · [`IsCrossFactionParty`](#c_partyinfoiscrossfactionparty) · [`IsDelveComplete`](#c_partyinfoisdelvecomplete) · [`IsDelveInProgress`](#c_partyinfoisdelveinprogress) · [`IsGUIDInGroup`](#c_partyinfoisguidingroup) · [`IsLootMethodAvailable`](#c_partyinfoislootmethodavailable) · [`IsPartyFull`](#c_partyinfoispartyfull) · [`IsPartyInJailersTower`](#c_partyinfoispartyinjailerstower) · [`IsPartyWalkIn`](#c_partyinfoispartywalkin) · [`IsRaidListEnabled`](#c_partyinfoisraidlistenabled) · [`IsRaidListSupported`](#c_partyinfoisraidlistsupported) · [`LeaveParty`](#c_partyinfoleaveparty) · [`PromoteToAssistant`](#c_partyinfopromotetoassistant) · [`PromoteToLeader`](#c_partyinfopromotetoleader) · [`RequestInviteFromUnit`](#c_partyinforequestinvitefromunit) · [`SetEveryoneIsAssistant`](#c_partyinfoseteveryoneisassistant) · [`SetInstanceAbandonVoteResponse`](#c_partyinfosetinstanceabandonvoteresponse) · [`SetLootMethod`](#c_partyinfosetlootmethod) · [`SetRestrictPings`](#c_partyinfosetrestrictpings) · [`StartInstanceAbandonVote`](#c_partyinfostartinstanceabandonvote) · [`UninviteUnit`](#c_partyinfouninviteunit)

**Events:** [`BNET_REQUEST_INVITE_CONFIRMATION`](events-1.md#bnet_request_invite_confirmation) · [`CONVERT_TO_RAID_CONFIRMATION`](events-1.md#convert_to_raid_confirmation) · [`ENTERED_DIFFERENT_INSTANCE_FROM_PARTY`](events-1.md#entered_different_instance_from_party) · [`GROUP_FORMED`](events-1.md#group_formed) · [`GROUP_INVITE_CONFIRMATION`](events-1.md#group_invite_confirmation) · [`GROUP_JOINED`](events-1.md#group_joined) · [`GROUP_LEFT`](events-1.md#group_left) · [`GROUP_ROSTER_UPDATE`](events-1.md#group_roster_update) · [`INSTANCE_ABANDON_VOTE_FINISHED`](events-2.md#instance_abandon_vote_finished) · [`INSTANCE_ABANDON_VOTE_STARTED`](events-2.md#instance_abandon_vote_started) · [`INSTANCE_ABANDON_VOTE_UPDATED`](events-2.md#instance_abandon_vote_updated) · [`INSTANCE_BOOT_START`](events-2.md#instance_boot_start) · [`INSTANCE_BOOT_STOP`](events-2.md#instance_boot_stop) · [`INSTANCE_GROUP_SIZE_CHANGED`](events-2.md#instance_group_size_changed) · [`INVITE_TO_PARTY_CONFIRMATION`](events-2.md#invite_to_party_confirmation) · [`INVITE_TRAVEL_PASS_CONFIRMATION`](events-2.md#invite_travel_pass_confirmation) · [`LEAVE_PARTY_CONFIRMATION`](events-2.md#leave_party_confirmation) · [`PARTY_INVITE_CANCEL`](events-2.md#party_invite_cancel) · [`PARTY_INVITE_REQUEST`](events-2.md#party_invite_request) · [`PARTY_LEADER_CHANGED`](events-2.md#party_leader_changed) · [`PARTY_LFG_RESTRICTED`](events-2.md#party_lfg_restricted) · [`PARTY_LOOT_METHOD_CHANGED`](events-2.md#party_loot_method_changed) · [`PARTY_MEMBER_DISABLE`](events-2.md#party_member_disable) · [`PARTY_MEMBER_ENABLE`](events-2.md#party_member_enable) · [`PLAYER_DIFFICULTY_CHANGED`](events-2.md#player_difficulty_changed) · [`PLAYER_ROLES_ASSIGNED`](events-2.md#player_roles_assigned) · [`RAID_ROSTER_UPDATE`](events-2.md#raid_roster_update) · [`READY_CHECK`](events-2.md#ready_check) · [`READY_CHECK_CONFIRM`](events-2.md#ready_check_confirm) · [`READY_CHECK_FINISHED`](events-2.md#ready_check_finished) · [`REQUEST_INVITE_CONFIRMATION`](events-2.md#request_invite_confirmation) · [`SOCIAL_UI_RAID_LIST_SYSTEM_STATUS_UPDATED`](events-2.md#social_ui_raid_list_system_status_updated) · [`VOTE_KICK_REASON_NEEDED`](events-2.md#vote_kick_reason_needed)

**Types:** [`Enum.LeavePartyConfirmReason`](#enumleavepartyconfirmreason)

## Functions

### C_PartyInfo.AllowedToDoPartyConversion

```lua
allowed = C_PartyInfo.AllowedToDoPartyConversion(toRaid)
```

| Argument | Type | Notes |
|---|---|---|
| `toRaid` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.CanFormCrossFactionParties

```lua
canFormCrossFactionParties = C_PartyInfo.CanFormCrossFactionParties()
```

| Returns | Type | Notes |
|---|---|---|
| `canFormCrossFactionParties` | `bool` |  |

### C_PartyInfo.CanInvite

```lua
allowedToInvite = C_PartyInfo.CanInvite()
```

| Returns | Type | Notes |
|---|---|---|
| `allowedToInvite` | `bool` |  |

### C_PartyInfo.CanStartInstanceAbandonVote

```lua
canStart = C_PartyInfo.CanStartInstanceAbandonVote()
```

Returns whether it's possible to start a vote at this time

| Returns | Type | Notes |
|---|---|---|
| `canStart` | `bool` |  |

### C_PartyInfo.ChallengeModeRestrictionsActive

```lua
restrictionsActive = C_PartyInfo.ChallengeModeRestrictionsActive()
```

| Returns | Type | Notes |
|---|---|---|
| `restrictionsActive` | `bool` |  |

### C_PartyInfo.ConfirmConvertToRaid

```lua
C_PartyInfo.ConfirmConvertToRaid()
```

Immediately convert to raid with no regard for potentially destructive actions.

Flags: `HasRestrictions`

### C_PartyInfo.ConfirmInviteTravelPass

```lua
C_PartyInfo.ConfirmInviteTravelPass(targetName, targetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `targetGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConfirmInviteUnit

```lua
C_PartyInfo.ConfirmInviteUnit(targetName)
```

Immediately invites the named unit to a party, with no regard for potentially destructive actions.

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |

Flags: `RequiresValidInviteTarget` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConfirmLeaveParty

```lua
C_PartyInfo.ConfirmLeaveParty(category?)
```

Immediately leave the party with no regard for potentially destructive actions

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConfirmReadyCheck

```lua
C_PartyInfo.ConfirmReadyCheck(isReady)
```

| Argument | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConfirmRequestInviteFromUnit

```lua
C_PartyInfo.ConfirmRequestInviteFromUnit(targetName, tank?, healer?, dps?)
```

Immediately request an invite into the target party, this is the confirmation function to call after RequestInviteFromUnit, or if you would like to skip the confirmation process.

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `tank` | `bool` | optional |
| `healer` | `bool` | optional |
| `dps` | `bool` | optional |

Flags: `RequiresValidInviteTarget` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.ConvertToParty

```lua
C_PartyInfo.ConvertToParty()
```

Flags: `HasRestrictions`

### C_PartyInfo.ConvertToRaid

```lua
C_PartyInfo.ConvertToRaid()
```

Usually this will convert to raid immediately. In some cases (e.g. PartySync) the user will be prompted to confirm converting to raid, because it's potentially destructive.

Flags: `HasRestrictions`

### C_PartyInfo.DelveTeleportOut

```lua
C_PartyInfo.DelveTeleportOut()
```

### C_PartyInfo.DemoteAssistant

```lua
C_PartyInfo.DemoteAssistant(name, exactNameMatch?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `exactNameMatch` | `bool` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.DoCountdown

```lua
success = C_PartyInfo.DoCountdown(seconds)
```

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.DoReadyCheck

```lua
C_PartyInfo.DoReadyCheck()
```

Flags: `HasRestrictions`

### C_PartyInfo.GetActiveCategories

```lua
categories = C_PartyInfo.GetActiveCategories()
```

| Returns | Type | Notes |
|---|---|---|
| `categories` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing`

### C_PartyInfo.GetAvailableLootMethods

```lua
methods = C_PartyInfo.GetAvailableLootMethods()
```

| Returns | Type | Notes |
|---|---|---|
| `methods` | `table`&lt;[`LootMethod`](types.md#enumlootmethod)&gt; |  |

### C_PartyInfo.GetInstanceAbandonShutdownTime

```lua
durationSeconds, timeLeftSeconds = C_PartyInfo.GetInstanceAbandonShutdownTime()
```

Returns the total duration of the shutdown time after a vote passes and how much time is left before it ends

| Returns | Type | Notes |
|---|---|---|
| `durationSeconds` | `number` | default `0` |
| `timeLeftSeconds` | `number` | default `0` |

### C_PartyInfo.GetInstanceAbandonVoteCooldownTime

```lua
durationSeconds, timeLeftSeconds = C_PartyInfo.GetInstanceAbandonVoteCooldownTime()
```

Returns the total duration of the abandon vote cooldown and how much time is left before it ends

| Returns | Type | Notes |
|---|---|---|
| `durationSeconds` | `number` | default `0` |
| `timeLeftSeconds` | `number` | default `0` |

Flags: `MayReturnNothing`

### C_PartyInfo.GetInstanceAbandonVoteRequirements

```lua
votesRequired, keystoneOwnerVoteWeight = C_PartyInfo.GetInstanceAbandonVoteRequirements()
```

Returns values controlling the vote

| Returns | Type | Notes |
|---|---|---|
| `votesRequired` | `number` | default `0` |
| `keystoneOwnerVoteWeight` | `number` | default `0` |

### C_PartyInfo.GetInstanceAbandonVoteResponse

```lua
response? = C_PartyInfo.GetInstanceAbandonVoteResponse()
```

Returns how the player voted, nil for not yet

| Returns | Type | Notes |
|---|---|---|
| `response` | `bool` | nilable |

### C_PartyInfo.GetInstanceAbandonVoteTime

```lua
durationSeconds, timeLeftSeconds = C_PartyInfo.GetInstanceAbandonVoteTime()
```

Returns the total duration of the vote and how much time is left before it ends

| Returns | Type | Notes |
|---|---|---|
| `durationSeconds` | `number` | default `0` |
| `timeLeftSeconds` | `number` | default `0` |

### C_PartyInfo.GetInviteConfirmationInvalidQueues

```lua
invalidQueues = C_PartyInfo.GetInviteConfirmationInvalidQueues(inviteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `invalidQueues` | `table`&lt;[`QueueSpecificInfo`](types-2.md#queuespecificinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.GetInviteReferralInfo

```lua
outReferredByGuid, outReferredByName, outRelationType, outIsQuickJoin, outClubId = C_PartyInfo.GetInviteReferralInfo(inviteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `outReferredByGuid` | `WOWGUID` |  |
| `outReferredByName` | `cstring` |  |
| `outRelationType` | [`PartyRequestJoinRelation`](types.md#enumpartyrequestjoinrelation) |  |
| `outIsQuickJoin` | `bool` |  |
| `outClubId` | `ClubId` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.GetLootMethod

```lua
method, masterLootPartyID?, masterLooterRaidID? = C_PartyInfo.GetLootMethod()
```

| Returns | Type | Notes |
|---|---|---|
| `method` | [`LootMethod`](types.md#enumlootmethod) |  |
| `masterLootPartyID` | `number` | nilable |
| `masterLooterRaidID` | `number` | nilable |

### C_PartyInfo.GetLootMethodStyle

```lua
methodStyle = C_PartyInfo.GetLootMethodStyle()
```

| Returns | Type | Notes |
|---|---|---|
| `methodStyle` | [`LootMethodStyles`](types.md#enumlootmethodstyles) |  |

### C_PartyInfo.GetMinItemLevel

```lua
minItemLevel, playerNameWithLowestItemLevel = C_PartyInfo.GetMinItemLevel(avgItemLevelCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `avgItemLevelCategory` | [`AvgItemLevelCategories`](types.md#enumavgitemlevelcategories) | The active party is always used |

| Returns | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` |  |
| `playerNameWithLowestItemLevel` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.GetMinLevel

```lua
minLevel = C_PartyInfo.GetMinLevel(category?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex` | optional; If not provided, the active party is used |

| Returns | Type | Notes |
|---|---|---|
| `minLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.GetNumInstanceAbandonGroupVoteResponses

```lua
count = C_PartyInfo.GetNumInstanceAbandonGroupVoteResponses()
```

Returns how many players have voted either way

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### C_PartyInfo.GetRestrictPings

```lua
restrictTo = C_PartyInfo.GetRestrictPings()
```

| Returns | Type | Notes |
|---|---|---|
| `restrictTo` | [`RestrictPingsTo`](types-2.md#enumrestrictpingsto) |  |

### C_PartyInfo.InviteUnit

```lua
C_PartyInfo.InviteUnit(targetName)
```

Attempt to invite the named unit to a party, requires confirmation in some cases (e.g. the party will convert to a raid, or if there is a party sync in progress).

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |

Flags: `RequiresValidInviteTarget` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsChallengeModeActive

```lua
active = C_PartyInfo.IsChallengeModeActive()
```

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_PartyInfo.IsChallengeModeKeystoneOwner

```lua
isKeystoneOwner = C_PartyInfo.IsChallengeModeKeystoneOwner()
```

| Returns | Type | Notes |
|---|---|---|
| `isKeystoneOwner` | `bool` |  |

### C_PartyInfo.IsCrossFactionParty

```lua
isCrossFactionParty = C_PartyInfo.IsCrossFactionParty(category?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex` | optional; If not provided, the active party is used |

| Returns | Type | Notes |
|---|---|---|
| `isCrossFactionParty` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsDelveComplete

```lua
isDelveComplete = C_PartyInfo.IsDelveComplete()
```

| Returns | Type | Notes |
|---|---|---|
| `isDelveComplete` | `bool` |  |

### C_PartyInfo.IsDelveInProgress

```lua
isDelveComplete = C_PartyInfo.IsDelveInProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `isDelveComplete` | `bool` |  |

### C_PartyInfo.IsGUIDInGroup

```lua
isInGroup = C_PartyInfo.IsGUIDInGroup(guid, category?)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `category` | `luaIndex` | optional; If not provided, the active party is used |

| Returns | Type | Notes |
|---|---|---|
| `isInGroup` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsLootMethodAvailable

```lua
available = C_PartyInfo.IsLootMethodAvailable(method)
```

| Argument | Type | Notes |
|---|---|---|
| `method` | [`LootMethod`](types.md#enumlootmethod) |  |

| Returns | Type | Notes |
|---|---|---|
| `available` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsPartyFull

```lua
isFull = C_PartyInfo.IsPartyFull(category?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex` | optional; If not provided, the active party is used |

| Returns | Type | Notes |
|---|---|---|
| `isFull` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.IsPartyInJailersTower

```lua
isPartyInJailersTower = C_PartyInfo.IsPartyInJailersTower()
```

| Returns | Type | Notes |
|---|---|---|
| `isPartyInJailersTower` | `bool` |  |

### C_PartyInfo.IsPartyWalkIn

```lua
isPartyWalkIn = C_PartyInfo.IsPartyWalkIn()
```

| Returns | Type | Notes |
|---|---|---|
| `isPartyWalkIn` | `bool` |  |

### C_PartyInfo.IsRaidListEnabled

```lua
isRaidListEnabled = C_PartyInfo.IsRaidListEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isRaidListEnabled` | `bool` |  |

### C_PartyInfo.IsRaidListSupported

```lua
isRaidListSupported = C_PartyInfo.IsRaidListSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isRaidListSupported` | `bool` |  |

### C_PartyInfo.LeaveParty

```lua
C_PartyInfo.LeaveParty(category?)
```

Usually this will leave the party immediately. In some cases (e.g. PartySync) the user will be prompted to confirm leaving the party, because it's potentially destructive

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.PromoteToAssistant

```lua
C_PartyInfo.PromoteToAssistant(name, exactNameMatch?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `exactNameMatch` | `bool` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.PromoteToLeader

```lua
C_PartyInfo.PromoteToLeader(name, exactNameMatch?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `exactNameMatch` | `bool` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.RequestInviteFromUnit

```lua
C_PartyInfo.RequestInviteFromUnit(targetName, tank?, healer?, dps?)
```

Attempt to request an invite into the target party, requires confirmation in some cases (e.g. there is a party sync in progress).

| Argument | Type | Notes |
|---|---|---|
| `targetName` | `cstring` |  |
| `tank` | `bool` | optional |
| `healer` | `bool` | optional |
| `dps` | `bool` | optional |

Flags: `RequiresValidInviteTarget` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.SetEveryoneIsAssistant

```lua
updated = C_PartyInfo.SetEveryoneIsAssistant(isAssistant)
```

| Argument | Type | Notes |
|---|---|---|
| `isAssistant` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `updated` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.SetInstanceAbandonVoteResponse

```lua
C_PartyInfo.SetInstanceAbandonVoteResponse(response)
```

Vote on whether to abandon instance, true for yes, false for no

| Argument | Type | Notes |
|---|---|---|
| `response` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.SetLootMethod

```lua
success = C_PartyInfo.SetLootMethod(method, lootMaster?)
```

| Argument | Type | Notes |
|---|---|---|
| `method` | [`LootMethod`](types.md#enumlootmethod) |  |
| `lootMaster` | `string` | optional |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.SetRestrictPings

```lua
C_PartyInfo.SetRestrictPings(restrictTo)
```

| Argument | Type | Notes |
|---|---|---|
| `restrictTo` | [`RestrictPingsTo`](types-2.md#enumrestrictpingsto) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PartyInfo.StartInstanceAbandonVote

```lua
C_PartyInfo.StartInstanceAbandonVote()
```

Start the vote

Flags: `HasRestrictions`

### C_PartyInfo.UninviteUnit

```lua
C_PartyInfo.UninviteUnit(name, reason?, exactNameMatch?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `reason` | `cstring` | optional |
| `exactNameMatch` | `bool` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.LeavePartyConfirmReason

Enumeration · from [PartyInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PartyInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `QuestSync` | `0` |  |
| `RestrictedChallengeMode` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1
