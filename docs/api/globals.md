# Global functions (part 1 of 2)

[API index](README.md) · Parts: **1** · [2](globals-2.md)

Global functions on WoW Forever: 2017, of which 726 are in Blizzard's docs. Each entry names the Blizzard system that documents it.

### AbbreviateLargeNumbers

```lua
result = AbbreviateLargeNumbers(number, options?)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |
| `options` | [`NumberAbbrevOptions`](types-2.md#numberabbrevoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted` · System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### AbbreviateNumbers

```lua
result = AbbreviateNumbers(number, options?)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |
| `options` | [`NumberAbbrevOptions`](types-2.md#numberabbrevoptions) | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted` · System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### AcceptAreaSpiritHeal

```lua
AcceptAreaSpiritHeal()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### AcceptBattlefieldPort

```lua
ret1 = AcceptBattlefieldPort(arg1, arg2)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `number` |  |
| `arg2` | `boolean` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### AcceptDuel

```lua
AcceptDuel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AcceptGroup

```lua
AcceptGroup(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AcceptGuild

```lua
AcceptGuild()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### AcceptProposal

```lua
AcceptProposal(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AcceptQuest

```lua
AcceptQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AcceptResurrect

```lua
AcceptResurrect()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### AcceptSpellConfirmationPrompt

```lua
AcceptSpellConfirmationPrompt(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AcceptTrade

```lua
AcceptTrade(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AcknowledgeAutoAcceptQuest

```lua
AcknowledgeAutoAcceptQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AcknowledgeSurvey

```lua
AcknowledgeSurvey(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AddAutoQuestPopUp

```lua
AddAutoQuestPopUp(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AddChatWindowChannel

```lua
AddChatWindowChannel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AddChatWindowMessages

```lua
AddChatWindowMessages(chatFrameID, group)
```

| Argument | Type | Notes |
|---|---|---|
| `chatFrameID` | `number` |  |
| `group` | `string` |  |

**Not in Blizzard's docs**

### addframetext

```lua
addframetext(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AddSourceLocationExclude

```lua
AddSourceLocationExclude(fileName)
```

| Argument | Type | Notes |
|---|---|---|
| `fileName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### Ambiguate

```lua
result = Ambiguate(fullName, context)
```

| Argument | Type | Notes |
|---|---|---|
| `fullName` | `cstring` |  |
| `context` | `cstring` | `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### AntiAliasingSupported

```lua
ret1 = AntiAliasingSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### ArchaeologyGetIconInfo

```lua
ArchaeologyGetIconInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ArchaeologyMapUpdateAll

```lua
ArchaeologyMapUpdateAll(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ArcheologyGetVisibleBlobID

```lua
ArcheologyGetVisibleBlobID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AreClassRolesSoftSuggestions

```lua
result = AreClassRolesSoftSuggestions()
```

If true, UnitGetAvailableRoles results should be treated as suggested role, not hard limits on what role the current player can display as.

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [UnitRole](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitRoleDocumentation.lua)

### AreDangerousScriptsAllowed

```lua
allowed = AreDangerousScriptsAllowed()
```

| Returns | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

System: [SlashCommand](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SlashCommandDocumentation.lua)

### AreTalentsLocked

```lua
AreTalentsLocked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AscendStop

```lua
AscendStop()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### assert

```lua
assert(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AssistUnit

```lua
AssistUnit(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `""` |
| `exactMatch` | `bool` | default `false` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [TargetScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TargetScriptDocumentation.lua)

### AttachGlyphToSpell

```lua
AttachGlyphToSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AttackTarget

```lua
AttackTarget()
```

System: [TargetScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TargetScriptDocumentation.lua)

### AutoChooseCurrentGraphicsSetting

```lua
AutoChooseCurrentGraphicsSetting(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AutoEquipCursorItem

```lua
AutoEquipCursorItem()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### AutoLootMailItem

```lua
AutoLootMailItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### AutoStoreGuildBankItem

```lua
AutoStoreGuildBankItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BattlefieldMgrEntryInviteResponse

```lua
BattlefieldMgrEntryInviteResponse(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BattlefieldMgrExitRequest

```lua
BattlefieldMgrExitRequest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BattlefieldMgrQueueInviteResponse

```lua
BattlefieldMgrQueueInviteResponse(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BattlefieldMgrQueueRequest

```lua
BattlefieldMgrQueueRequest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BeginTrade

```lua
BeginTrade()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### BNAcceptFriendInvite

```lua
BNAcceptFriendInvite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNCheckBattleTagInviteToGuildMember

```lua
BNCheckBattleTagInviteToGuildMember(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNCheckBattleTagInviteToUnit

```lua
BNCheckBattleTagInviteToUnit(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNConnected

```lua
BNConnected(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNDeclineFriendInvite

```lua
BNDeclineFriendInvite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNFeaturesEnabled

```lua
ret1 = BNFeaturesEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### BNFeaturesEnabledAndConnected

```lua
ret1 = BNFeaturesEnabledAndConnected()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### BNGetBlockedInfo

```lua
blockID, blockName = BNGetBlockedInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `blockID` | `number` |  |
| `blockName` | `string` |  |

**Not in Blizzard's docs**

### BNGetDisplayName

```lua
BNGetDisplayName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNGetFOFInfo

```lua
BNGetFOFInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNGetFriendIndex

```lua
BNGetFriendIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNGetInfo

```lua
ret1, ret2, ret3, ret4, ret5, ret6, ret7 = BNGetInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `nil` |  |
| `ret2` | `string` |  |
| `ret3` | `number` |  |
| `ret4` | `string` |  |
| `ret5` | `boolean` |  |
| `ret6` | `boolean` |  |
| `ret7` | `boolean` |  |

**Not in Blizzard's docs**

### BNGetNumBlocked

```lua
numBlocked = BNGetNumBlocked()
```

| Returns | Type | Notes |
|---|---|---|
| `numBlocked` | `number` |  |

**Not in Blizzard's docs**

### BNGetNumFOF

```lua
BNGetNumFOF(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNGetNumFriendInvites

```lua
numInvites = BNGetNumFriendInvites()
```

| Returns | Type | Notes |
|---|---|---|
| `numInvites` | `number` |  |

**Not in Blizzard's docs**

### BNGetNumFriends

```lua
numBNetTotal, numBNetOnline, numBNetFavorite, numBNetFavoriteOnline = BNGetNumFriends()
```

| Returns | Type | Notes |
|---|---|---|
| `numBNetTotal` | `number` |  |
| `numBNetOnline` | `number` |  |
| `numBNetFavorite` | `number` |  |
| `numBNetFavoriteOnline` | `number` |  |

**Not in Blizzard's docs**

### BNGetSelectedBlock

```lua
BNGetSelectedBlock(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNGetSelectedFriend

```lua
BNGetSelectedFriend(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNIsBlocked

```lua
BNIsBlocked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNIsFriend

```lua
BNIsFriend(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNIsSelf

```lua
BNIsSelf(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNRemoveFriend

```lua
BNRemoveFriend(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNRequestFOFInfo

```lua
BNRequestFOFInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNRequestInviteFriend

```lua
BNRequestInviteFriend(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNSendFriendInvite

```lua
BNSendFriendInvite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNSendFriendInviteByID

```lua
BNSendFriendInviteByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNSetFriendFavoriteFlag

```lua
BNSetFriendFavoriteFlag(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNSetFriendNote

```lua
BNSetFriendNote(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNSetSelectedBlock

```lua
BNSetSelectedBlock(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNSetSelectedFriend

```lua
BNSetSelectedFriend(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNSummonFriendByIndex

```lua
BNSummonFriendByIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BNTokenFindName

```lua
BNTokenFindName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BreakUpLargeNumbers

```lua
result = BreakUpLargeNumbers(largeNumber, natural)
```

| Argument | Type | Notes |
|---|---|---|
| `largeNumber` | `number` |  |
| `natural` | `bool` | default `false`; `NeverSecret` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted` · System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### BuybackItem

```lua
BuybackItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BuyGuildBankTab

```lua
BuyGuildBankTab(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BuyGuildCharter

```lua
BuyGuildCharter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BuyMerchantItem

```lua
BuyMerchantItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### BuyTrainerService

```lua
BuyTrainerService(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CalculateStringEditDistance

```lua
distance = CalculateStringEditDistance(firstString, secondString)
```

| Argument | Type | Notes |
|---|---|---|
| `firstString` | `stringView` |  |
| `secondString` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### CallCompanion

```lua
CallCompanion(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CameraOrSelectOrMoveStart

```lua
CameraOrSelectOrMoveStart()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### CameraOrSelectOrMoveStop

```lua
CameraOrSelectOrMoveStop(stickyFlag?)
```

| Argument | Type | Notes |
|---|---|---|
| `stickyFlag` | `boolean` | optional |

**Not in Blizzard's docs**

### CameraZoomIn

```lua
CameraZoomIn(increment?)
```

| Argument | Type | Notes |
|---|---|---|
| `increment` | `number` | optional |

**Not in Blizzard's docs**

### CameraZoomOut

```lua
CameraZoomOut(increment?)
```

| Argument | Type | Notes |
|---|---|---|
| `increment` | `number` | optional |

**Not in Blizzard's docs**

### canaccessallvalues

```lua
canAccessAllValues = canaccessallvalues(values, ...)
```

Returns true if the immediate calling function has appropriate permissions to access and operate on all supplied values.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `canAccessAllValues` | `bool` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### canaccesssecrets

```lua
canAccessSecrets = canaccesssecrets()
```

Returns true if the immediate calling function has appropriate permissions to access or operate on secret values.

| Returns | Type | Notes |
|---|---|---|
| `canAccessSecrets` | `bool` |  |

Flags: `SecureHooksAllowed=false` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### canaccesstable

```lua
canAccessTable = canaccesstable(table)
```

Returns true if the immediate calling function has appropriate permissions to index secret tables. This will return false if the caller cannot access the table value itself, or if access to the table contents is disallowed by taint.

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueReference` |  |

| Returns | Type | Notes |
|---|---|---|
| `canAccessTable` | `bool` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### canaccessvalue

```lua
canAccessValue = canaccessvalue(value)
```

Returns true if the immediate calling function has appropriate permissions to access and operate on a specific value.

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueReference` |  |

| Returns | Type | Notes |
|---|---|---|
| `canAccessValue` | `bool` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### CanAffordMerchantItem

```lua
value = CanAffordMerchantItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### CanAutoSetGamePadCursorControl

```lua
CanAutoSetGamePadCursorControl(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanBeRaidTarget

```lua
result = CanBeRaidTarget(target)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [RaidMarkers](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkersDocumentation.lua)

### CanCancelScene

```lua
CanCancelScene(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CancelAreaSpiritHeal

```lua
CancelAreaSpiritHeal()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CancelDuel

```lua
CancelDuel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CancelLogout

```lua
CancelLogout()
```

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### CancelMasterLootRoll

```lua
CancelMasterLootRoll(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CancelPendingEquip

```lua
CancelPendingEquip(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CancelPetPossess

```lua
CancelPetPossess(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CancelPreloadingMovie

```lua
CancelPreloadingMovie(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Movie](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MovieDocumentation.lua)

### CancelScene

```lua
CancelScene(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CancelShapeshiftForm

```lua
CancelShapeshiftForm()
```

**Not in Blizzard's docs**

### CancelSpellByName

```lua
CancelSpellByName(spell)
```

| Argument | Type | Notes |
|---|---|---|
| `spell` | `string` |  |

**Not in Blizzard's docs**

### CancelTrade

```lua
CancelTrade()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CancelTradeAccept

```lua
CancelTradeAccept(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CancelUnitBuff

```lua
CancelUnitBuff(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanChangePlayerDifficulty

```lua
canChange, notOnCooldown = CanChangePlayerDifficulty()
```

| Returns | Type | Notes |
|---|---|---|
| `canChange` | `bool` |  |
| `notOnCooldown` | `bool` |  |

Flags: `MayReturnNothing` · System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### CanComplainInboxItem

```lua
CanComplainInboxItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanDualWield

```lua
result = CanDualWield()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CanEditGuildBankTabInfo

```lua
CanEditGuildBankTabInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanEditGuildEvent

```lua
CanEditGuildEvent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanEditGuildInfo

```lua
value = CanEditGuildInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `oneornil` |  |

**Not in Blizzard's docs**

### CanEditGuildTabInfo

```lua
CanEditGuildTabInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanEditMOTD

```lua
canEdit = CanEditMOTD()
```

| Returns | Type | Notes |
|---|---|---|
| `canEdit` | `boolean` |  |

**Not in Blizzard's docs**

### CanEditPublicNote

```lua
CanEditPublicNote(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanEjectPassengerFromSeat

```lua
result = CanEjectPassengerFromSeat(virtualSeatIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `virtualSeatIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### CanExitVehicle

```lua
CanExitVehicle(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanGamePadControlCursor

```lua
CanGamePadControlCursor(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanGuildBankRepair

```lua
value = CanGuildBankRepair()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### CanGuildDemote

```lua
CanGuildDemote(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanGuildInvite

```lua
canInvite = CanGuildInvite()
```

| Returns | Type | Notes |
|---|---|---|
| `canInvite` | `boolean` |  |

**Not in Blizzard's docs**

### CanGuildPromote

```lua
CanGuildPromote(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanGuildRemove

```lua
CanGuildRemove(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanHearthAndResurrectFromArea

```lua
CanHearthAndResurrectFromArea(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanInitiateWarGame

```lua
CanInitiateWarGame(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanInspect

```lua
result = CanInspect(targetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `targetGUID` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CanItemBeSocketedToArtifact

```lua
CanItemBeSocketedToArtifact(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanJoinBattlefieldAsGroup

```lua
value = CanJoinBattlefieldAsGroup()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### CanLootUnit

```lua
hasLoot, canLoot = CanLootUnit(targetUnit)
```

| Argument | Type | Notes |
|---|---|---|
| `targetUnit` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasLoot` | `bool` |  |
| `canLoot` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CanMapChangeDifficulty

```lua
canChange = CanMapChangeDifficulty(mapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `canChange` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### CanMerchantRepair

```lua
value = CanMerchantRepair()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### CannotBeResurrected

```lua
ret1 = CannotBeResurrected()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### CanPartyLFGBackfill

```lua
CanPartyLFGBackfill(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanPortGraveyard

```lua
canPortGraveyard = CanPortGraveyard()
```

| Returns | Type | Notes |
|---|---|---|
| `canPortGraveyard` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CanReplaceGuildMaster

```lua
CanReplaceGuildMaster(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanResetTutorials

```lua
CanResetTutorials(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanScanResearchSite

```lua
CanScanResearchSite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanShowAchievementUI

```lua
CanShowAchievementUI(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanShowResetInstances

```lua
result = CanShowResetInstances()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### CanShowSetRoleButton

```lua
result = CanShowSetRoleButton()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [UnitRole](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitRoleDocumentation.lua)

### CanSignPetition

```lua
value = CanSignPetition()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### CanSolveArtifact

```lua
CanSolveArtifact(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanSwitchVehicleSeat

```lua
result = CanSwitchVehicleSeat()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### CanSwitchVehicleSeats

```lua
CanSwitchVehicleSeats(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanUpgradeToCurrentExpansion

```lua
canUpgradeExpansion = CanUpgradeToCurrentExpansion()
```

| Returns | Type | Notes |
|---|---|---|
| `canUpgradeExpansion` | `bool` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### CanViewGuildRecipes

```lua
CanViewGuildRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CanWithdrawGuildBankMoney

```lua
value = CanWithdrawGuildBankMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### CaseAccentInsensitiveParse

```lua
result = CaseAccentInsensitiveParse(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### CastPetAction

```lua
CastPetAction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CastShapeshiftForm

```lua
CastShapeshiftForm(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CastSpell

```lua
CastSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CastSpellByID

```lua
CastSpellByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CastSpellByName

```lua
CastSpellByName(arg1, arg2?)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `string` |  |
| `arg2` | `string` | optional |

**Not in Blizzard's docs**

### CenterCamera

```lua
CenterCamera()
```

**Not in Blizzard's docs**

### ChangeChatColor

```lua
ChangeChatColor(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelBan

```lua
ChannelBan(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelInvite

```lua
ChannelInvite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelKick

```lua
ChannelKick(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelModerator

```lua
ChannelModerator(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelSetAllSilent

```lua
ChannelSetAllSilent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelSetPartyMemberSilent

```lua
ChannelSetPartyMemberSilent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelToggleAnnouncements

```lua
ChannelToggleAnnouncements(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelUnban

```lua
ChannelUnban(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ChannelUnmoderator

```lua
ChannelUnmoderator(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CheckInbox

```lua
CheckInbox()
```

**Not in Blizzard's docs**

### CheckInteractDistance

```lua
result = CheckInteractDistance(unitGUID, distIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `unitGUID` | `UnitToken` |  |
| `distIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CheckTalentMasterDist

```lua
result = CheckTalentMasterDist()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CinematicFinished

```lua
CinematicFinished(movieType, userCanceled, didError)
```

| Argument | Type | Notes |
|---|---|---|
| `movieType` | [`CinematicType`](types.md#enumcinematictype) |  |
| `userCanceled` | `bool` | default `false` |
| `didError` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### CinematicStarted

```lua
CinematicStarted(movieType, movieID, canCancel)
```

| Argument | Type | Notes |
|---|---|---|
| `movieType` | [`CinematicType`](types.md#enumcinematictype) |  |
| `movieID` | `number` |  |
| `canCancel` | `bool` | default `true` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### ClassicExpansionAtLeast

```lua
isAtLeast = ClassicExpansionAtLeast(expansionLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAtLeast` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [ExpansionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionInfoDocumentation.lua)

### ClassicExpansionAtMost

```lua
isAtMost = ClassicExpansionAtMost(expansionLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAtMost` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [ExpansionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionInfoDocumentation.lua)

### ClearAchievementComparisonUnit

```lua
ClearAchievementComparisonUnit(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearAchievementSearchString

```lua
ClearAchievementSearchString(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearAllLFGDungeons

```lua
ClearAllLFGDungeons(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearAutoAcceptQuestSound

```lua
ClearAutoAcceptQuestSound(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearBattlemaster

```lua
ClearBattlemaster()
```

**Not in Blizzard's docs**

### ClearCursor

```lua
ClearCursor()
```

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### ClearCursorHoveredItem

```lua
ClearCursorHoveredItem()
```

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### ClearFailedPVPTalentIDs

```lua
ClearFailedPVPTalentIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearFailedTalentIDs

```lua
ClearFailedTalentIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearFocus

```lua
ClearFocus()
```

System: [TargetScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TargetScriptDocumentation.lua)

### ClearInspectPlayer

```lua
ClearInspectPlayer(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearOutage

```lua
ClearOutage()
```

Flags: `HasRestrictions` · System: [BNetOutage](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BNetOutageDocumentation.lua)

### ClearOverrideBindings

```lua
ClearOverrideBindings(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearPartyAssignment

```lua
ClearPartyAssignment(role, unit)
```

| Argument | Type | Notes |
|---|---|---|
| `role` | `string` |  |
| `unit` | `unit` |  |

**Not in Blizzard's docs**

### ClearPendingBindConversionItem

```lua
ClearPendingBindConversionItem()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### ClearRaidMarker

```lua
ClearRaidMarker(raidMarkerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `raidMarkerIndex` | `luaIndex` | default `MAX_RAID_MARKERS` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [RaidMarkers](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkersDocumentation.lua)

### ClearSendMail

```lua
ClearSendMail(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClearTarget

```lua
willMakeChange = ClearTarget()
```

| Returns | Type | Notes |
|---|---|---|
| `willMakeChange` | `bool` |  |

System: [TargetScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TargetScriptDocumentation.lua)

### ClearTutorials

```lua
ClearTutorials(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClickSendMailItemButton

```lua
ClickSendMailItemButton(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClickTargetTradeButton

```lua
ClickTargetTradeButton(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClickTradeButton

```lua
ClickTradeButton(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ClickWorldMapActionButton

```lua
ClickWorldMapActionButton(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CloseGuildBankFrame

```lua
CloseGuildBankFrame()
```

**Not in Blizzard's docs**

### CloseGuildRegistrar

```lua
CloseGuildRegistrar()
```

**Not in Blizzard's docs**

### CloseGuildRoster

```lua
CloseGuildRoster(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CloseItemText

```lua
CloseItemText()
```

**Not in Blizzard's docs**

### CloseLoot

```lua
CloseLoot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CloseMail

```lua
CloseMail()
```

**Not in Blizzard's docs**

### CloseMerchant

```lua
CloseMerchant()
```

**Not in Blizzard's docs**

### ClosePetition

```lua
ClosePetition()
```

**Not in Blizzard's docs**

### CloseQuest

```lua
CloseQuest()
```

**Not in Blizzard's docs**

### CloseResearch

```lua
CloseResearch()
```

**Not in Blizzard's docs**

### ClosestGameObjectPosition

```lua
xPos, yPos, distance = ClosestGameObjectPosition(gameObjectID)
```

| Argument | Type | Notes |
|---|---|---|
| `gameObjectID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `distance` | `number` |  |

Flags: `MayReturnNothing` `SecretReturns` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### ClosestUnitPosition

```lua
xPos, yPos, distance = ClosestUnitPosition(creatureID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `xPos` | `number` |  |
| `yPos` | `number` |  |
| `distance` | `number` |  |

Flags: `MayReturnNothing` `SecretReturns` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### CloseTabardCreation

```lua
CloseTabardCreation()
```

**Not in Blizzard's docs**

### CloseTaxiMap

```lua
CloseTaxiMap(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CloseTrade

```lua
CloseTrade()
```

**Not in Blizzard's docs**

### CloseTrainer

```lua
CloseTrainer()
```

**Not in Blizzard's docs**

### CollapseGuildTradeSkillHeader

```lua
CollapseGuildTradeSkillHeader(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CollapseQuestHeader

```lua
CollapseQuestHeader(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CollapseWarGameHeader

```lua
CollapseWarGameHeader(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### collectgarbage

```lua
collectgarbage(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CompleteLFGReadyCheck

```lua
CompleteLFGReadyCheck(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CompleteLFGRoleCheck

```lua
CompleteLFGRoleCheck(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CompleteQuest

```lua
CompleteQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ConfirmAcceptQuest

```lua
ConfirmAcceptQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ConfirmBNRequestInviteFriend

```lua
ConfirmBNRequestInviteFriend(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ConfirmLootRoll

```lua
ConfirmLootRoll(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ConfirmLootSlot

```lua
ConfirmLootSlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ConfirmTalentWipe

```lua
ConfirmTalentWipe()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### ConsoleEcho

```lua
result = ConsoleEcho(command, addToHistory, prefix?)
```

| Argument | Type | Notes |
|---|---|---|
| `command` | `cstring` |  |
| `addToHistory` | `bool` | default `false` |
| `prefix` | `cstring` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### ConsoleExec

```lua
result = ConsoleExec(command, addToHistory)
```

| Argument | Type | Notes |
|---|---|---|
| `command` | `cstring` |  |
| `addToHistory` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### ConsoleGetAllCommands

```lua
commands = ConsoleGetAllCommands()
```

| Returns | Type | Notes |
|---|---|---|
| `commands` | `table`&lt;[`ConsoleCommandInfo`](types.md#consolecommandinfo)&gt; |  |

System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### ConsoleGetColorFromType

```lua
color = ConsoleGetColorFromType(colorType)
```

| Argument | Type | Notes |
|---|---|---|
| `colorType` | [`ConsoleColorType`](types.md#enumconsolecolortype) |  |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGB` (`ColorMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### ConsoleGetFontHeight

```lua
fontHeightInPixels = ConsoleGetFontHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `fontHeightInPixels` | `number` |  |

System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### ConsoleIsActive

```lua
consoleIsActive = ConsoleIsActive()
```

| Returns | Type | Notes |
|---|---|---|
| `consoleIsActive` | `bool` |  |

System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### ConsolePrintAllMatchingCommands

```lua
ConsolePrintAllMatchingCommands(partialCommandText)
```

| Argument | Type | Notes |
|---|---|---|
| `partialCommandText` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### ConsoleSetFontHeight

```lua
ConsoleSetFontHeight(fontHeightInPixels)
```

| Argument | Type | Notes |
|---|---|---|
| `fontHeightInPixels` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### ConvertItemToBindToAccount

```lua
ConvertItemToBindToAccount()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### CopyToClipboard

```lua
length = CopyToClipboard(text, removeMarkup)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `removeMarkup` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `length` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [Os](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/OsDocumentation.lua)

### CreateAbbreviateConfig

```lua
config = CreateAbbreviateConfig(data)
```

| Argument | Type | Notes |
|---|---|---|
| `data` | `table`&lt;[`NumberAbbreviationBreakpoint`](types-2.md#numberabbreviationbreakpoint)&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `config` | `AbbreviateConfig` |  |

Flags: `RequiresRestrictedAbbreviationBreakpoints` `SecretArguments=NotAllowed` · System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### CreateFont

```lua
font = CreateFont(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `font` | `Font` (uiobject) |  |

**Not in Blizzard's docs**

### CreateFontFamily

```lua
fontFamily = CreateFontFamily(name, members)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `members` | `table`&lt;[`CreateFontFamilyMemberInfo`](types.md#createfontfamilymemberinfo)&gt; |  |

| Returns | Type | Notes |
|---|---|---|
| `fontFamily` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Font](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FontDocumentation.lua)

### CreateForbiddenFrame

```lua
frame = CreateForbiddenFrame(frameType, name?, parent?, template?, id?)
```

| Argument | Type | Notes |
|---|---|---|
| `frameType` | `string` |  |
| `name` | `any` | optional |
| `parent` | `Frame` (uiobject) | optional |
| `template` | `string` | optional |
| `id` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `frame` | `Frame` (uiobject) |  |

**Not in Blizzard's docs**

### CreateFrame

```lua
frame = CreateFrame(frameType, name?, parent?, template?, id?)
```

| Argument | Type | Notes |
|---|---|---|
| `frameType` | `string` |  |
| `name` | `any` | optional |
| `parent` | `Frame` (uiobject) | optional |
| `template` | `string` | optional |
| `id` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `frame` | `Frame` (uiobject) |  |

**Not in Blizzard's docs**

### CreateFrameWithOptions

```lua
frame = CreateFrameWithOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CreateFrameOptions`](types.md#createframeoptions) |  |

| Returns | Type | Notes |
|---|---|---|
| `frame` | `SimpleFrame` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### CreateFromMixins

```lua
object = CreateFromMixins(mixins, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `mixins` | `LuaValueVariant` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `object` | `LuaValueVariant` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### CreateMacro

```lua
CreateMacro(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CreateNewRaidProfile

```lua
CreateNewRaidProfile(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### CreateSecureDelegate

```lua
secureDelegateFunction = CreateSecureDelegate(luaFunction, options?)
```

Creates a secure delegate closure for a Lua function. The delegate invokes the original function in a protected call context with secure execution taint, and supports passing and returning values directly.

| Argument | Type | Notes |
|---|---|---|
| `luaFunction` | `LuaValueReference` | The Lua function to invoke through the secure delegate. |
| `options` | [`SecureDelegateOptions`](types-2.md#securedelegateoptions) | optional; Optional settings controlling secure delegate behavior. If omitted, default options are used. |

| Returns | Type | Notes |
|---|---|---|
| `secureDelegateFunction` | `LuaValueReference` | A secure delegate function that calls through to the original Lua function. |

Flags: `SecureHooksAllowed=false` `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### CreateUnitHealPredictionCalculator

```lua
healPredictionCalculator = CreateUnitHealPredictionCalculator()
```

| Returns | Type | Notes |
|---|---|---|
| `healPredictionCalculator` | `UnitHealPredictionCalculator` |  |

System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### CreateWindow

```lua
window? = CreateWindow(popupStyle, topMost)
```

| Argument | Type | Notes |
|---|---|---|
| `popupStyle` | `bool` | default `true` |
| `topMost` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `window` | `SimpleWindow` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### CursorHasItem

```lua
result = CursorHasItem()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### CursorHasMacro

```lua
result = CursorHasMacro()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### CursorHasMoney

```lua
result = CursorHasMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### CursorHasSpell

```lua
result = CursorHasSpell()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### date

```lua
date(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### debuglocals

```lua
debuglocals(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### debugprofilestart

```lua
debugprofilestart()
```

Starts a timer for profiling. The final time can be obtained by calling debugprofilestop.

System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### debugprofilestop

```lua
elapsedMilliseconds = debugprofilestop()
```

Returns the time in milliseconds since the last debugprofilestart call.

| Returns | Type | Notes |
|---|---|---|
| `elapsedMilliseconds` | `number` |  |

System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### debugstack

```lua
debugstack(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DeclineChannelInvite

```lua
DeclineChannelInvite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DeclineGroup

```lua
DeclineGroup(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DeclineGuild

```lua
DeclineGuild()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### DeclineName

```lua
declinedNames, ... = DeclineName(name, gender?, declensionSet, namePartType?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `gender` | [`UnitSex`](types-2.md#enumunitsex) | optional |
| `declensionSet` | `luaIndex` |  |
| `namePartType` | [`NamePartType`](types.md#enumnameparttype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `declinedNames` | `string` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1` · System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### DeclineQuest

```lua
DeclineQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DeclineResurrect

```lua
DeclineResurrect()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### DeclineSpellConfirmationPrompt

```lua
DeclineSpellConfirmationPrompt(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DeleteCursorItem

```lua
DeleteCursorItem()
```

Flags: `HasRestrictions` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### DeleteGMTicket

```lua
DeleteGMTicket(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DeleteInboxItem

```lua
DeleteInboxItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DeleteMacro

```lua
DeleteMacro()
```

**Not in Blizzard's docs**

### DeleteRaidProfile

```lua
DeleteRaidProfile(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DepositGuildBankMoney

```lua
DepositGuildBankMoney(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DescendStop

```lua
DescendStop()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### DestroyTotem

```lua
DestroyTotem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Totem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TotemDocumentation.lua)

### DetectWowMouse

```lua
DetectWowMouse(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### difftime

```lua
difftime(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DismissCompanion

```lua
DismissCompanion(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### Dismount

```lua
Dismount()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### DisplayChannelOwner

```lua
DisplayChannelOwner(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DoesCurrentLocaleSellExpansionLevels

```lua
regionSellsExpansions = DoesCurrentLocaleSellExpansionLevels()
```

| Returns | Type | Notes |
|---|---|---|
| `regionSellsExpansions` | `bool` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### DoesTemplateExist

```lua
DoesTemplateExist(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DoMasterLootRoll

```lua
DoMasterLootRoll(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### DropCursorMoney

```lua
DropCursorMoney()
```

Flags: `HasRestrictions` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### dropsecretaccess

```lua
dropsecretaccess()
```

Removes the ability for the immediate calling function to access secret values.

Flags: `SecureHooksAllowed=false` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### dumpobject

```lua
result? = dumpobject(value?)
```

Invokes the '__dump' metamethod on any value (if present), returning its result.

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueReference` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaValueReference` | nilable |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### DungeonAppearsInRandomLFD

```lua
DungeonAppearsInRandomLFD(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EditMacro

```lua
EditMacro(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_ClearSearch

```lua
EJ_ClearSearch(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_EndSearch

```lua
EJ_EndSearch(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetContentTuningID

```lua
EJ_GetContentTuningID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetCreatureInfo

```lua
EJ_GetCreatureInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetCurrentTier

```lua
EJ_GetCurrentTier(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetDifficulty

```lua
EJ_GetDifficulty(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetEncounterInfo

```lua
ret1, ret2, ret3, ret4, ret5, ret6, ret7, ret8 = EJ_GetEncounterInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `string` |  |
| `ret2` | `string` |  |
| `ret3` | `number` |  |
| `ret4` | `number` |  |
| `ret5` | `string` |  |
| `ret6` | `number` |  |
| `ret7` | `number` |  |
| `ret8` | `number` |  |

**Not in Blizzard's docs**

### EJ_GetEncounterInfoByIndex

```lua
EJ_GetEncounterInfoByIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetInstanceByIndex

```lua
EJ_GetInstanceByIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetInstanceForMap

```lua
EJ_GetInstanceForMap(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetInstanceInfo

```lua
EJ_GetInstanceInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetInvTypeSortOrder

```lua
EJ_GetInvTypeSortOrder(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetLootFilter

```lua
EJ_GetLootFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetMapEncounter

```lua
EJ_GetMapEncounter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetNumEncountersForLootByIndex

```lua
EJ_GetNumEncountersForLootByIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetNumLoot

```lua
ret1 = EJ_GetNumLoot()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### EJ_GetNumSearchResults

```lua
EJ_GetNumSearchResults(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetNumTiers

```lua
numTiers = EJ_GetNumTiers()
```

| Returns | Type | Notes |
|---|---|---|
| `numTiers` | `number` |  |

**Not in Blizzard's docs**

### EJ_GetSearchProgress

```lua
EJ_GetSearchProgress(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetSearchResult

```lua
EJ_GetSearchResult(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetSearchSize

```lua
EJ_GetSearchSize(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetSectionPath

```lua
EJ_GetSectionPath(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_GetTierInfo

```lua
EJ_GetTierInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_HandleLinkPath

```lua
EJ_HandleLinkPath(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_InstanceIsRaid

```lua
EJ_InstanceIsRaid(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_IsLootListOutOfDate

```lua
EJ_IsLootListOutOfDate(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_IsSearchFinished

```lua
EJ_IsSearchFinished(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_IsValidInstanceDifficulty

```lua
EJ_IsValidInstanceDifficulty(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_ResetLootFilter

```lua
EJ_ResetLootFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_SelectEncounter

```lua
EJ_SelectEncounter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_SelectInstance

```lua
EJ_SelectInstance(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_SelectTier

```lua
EJ_SelectTier(tier)
```

| Argument | Type | Notes |
|---|---|---|
| `tier` | `number` |  |

**Not in Blizzard's docs**

### EJ_SetDifficulty

```lua
EJ_SetDifficulty(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_SetLootFilter

```lua
EJ_SetLootFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EJ_SetSearch

```lua
EJ_SetSearch(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### EjectPassengerFromSeat

```lua
EjectPassengerFromSeat(virtualSeatIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `virtualSeatIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### EnumerateFrames

```lua
next? = EnumerateFrames(frame?)
```

| Argument | Type | Notes |
|---|---|---|
| `frame` | `Frame` (uiobject) | optional |

| Returns | Type | Notes |
|---|---|---|
| `next` | `Frame` (uiobject) | nilable |

**Not in Blizzard's docs**

### EnumerateServerChannels

```lua
channel, ... = EnumerateServerChannels()
```

| Returns | Type | Notes |
|---|---|---|
| `channel` | `string` |  |

**Not in Blizzard's docs** · Forever (wowless): `outstride=1`

### EquipCursorItem

```lua
EquipCursorItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### EquipPendingItem

```lua
EquipPendingItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### error

```lua
error(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ExpandGuildTradeSkillHeader

```lua
ExpandGuildTradeSkillHeader(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ExpandQuestHeader

```lua
ExpandQuestHeader(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ExpandWarGameHeader

```lua
ExpandWarGameHeader(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### fastrandom

```lua
fastrandom(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### FindSpellBookSlotBySpellID

```lua
slot = FindSpellBookSlotBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

**Not in Blizzard's docs**

### FlagTutorial

```lua
FlagTutorial(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### FlashClientIcon

```lua
FlashClientIcon(briefly)
```

| Argument | Type | Notes |
|---|---|---|
| `briefly` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### FlipCameraYaw

```lua
FlipCameraYaw(angle)
```

| Argument | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

**Not in Blizzard's docs**

### FlyoutHasSpell

```lua
FlyoutHasSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### FocusUnit

```lua
FocusUnit(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `""` |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [TargetScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TargetScriptDocumentation.lua)

### FollowUnit

```lua
FollowUnit(name, exactMatch)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `"0"` |
| `exactMatch` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### forceinsecure

```lua
forceinsecure(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ForceLogout

```lua
ForceLogout()
```

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### ForceQuit

```lua
ForceQuit()
```

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### ForfeitDuel

```lua
ForfeitDuel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### gcinfo

```lua
gcinfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAccountExpansionLevel

```lua
expansionLevel = GetAccountExpansionLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetAchievementCategory

```lua
GetAchievementCategory(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAchievementComparisonInfo

```lua
GetAchievementComparisonInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAchievementCriteriaInfo

```lua
ret1, ret2, ret3, ret4, ret5, ret6, ret7, ret8, ret9, ret10, ret11, ret12, ret13 = GetAchievementCriteriaInfo(achievementID, criteriaIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `criteriaIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `string` |  |
| `ret2` | `number` |  |
| `ret3` | `boolean` |  |
| `ret4` | `number` |  |
| `ret5` | `number` |  |
| `ret6` | `string` |  |
| `ret7` | `number` |  |
| `ret8` | `number` |  |
| `ret9` | `string` |  |
| `ret10` | `number` |  |
| `ret11` | `boolean` |  |
| `ret12` | `number` |  |
| `ret13` | `number` |  |

**Not in Blizzard's docs**

### GetAchievementCriteriaInfoByID

```lua
ret1, ret2, ret3, ret4, ret5, ret6, ret7, ret8, ret9, ret10, ret11, ret12, ret13 = GetAchievementCriteriaInfoByID(achievementID, criteriaID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `criteriaID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `string` |  |
| `ret2` | `number` |  |
| `ret3` | `boolean` |  |
| `ret4` | `number` |  |
| `ret5` | `number` |  |
| `ret6` | `string` |  |
| `ret7` | `number` |  |
| `ret8` | `number` |  |
| `ret9` | `string` |  |
| `ret10` | `number` |  |
| `ret11` | `boolean` |  |
| `ret12` | `number` |  |
| `ret13` | `number` |  |

**Not in Blizzard's docs**

### GetAchievementGuildRep

```lua
GetAchievementGuildRep(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAchievementInfo

```lua
ret1, ret2, ret3, ret4, ret5, ret6, ret7, ret8, ret9, ret10, ret11, ret12, ret13, ret14, ret15 = GetAchievementInfo(arg1, arg2?)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `number` |  |
| `arg2` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |
| `ret2` | `string` |  |
| `ret3` | `number` |  |
| `ret4` | `boolean` |  |
| `ret5` | `number` |  |
| `ret6` | `number` |  |
| `ret7` | `number` |  |
| `ret8` | `string` |  |
| `ret9` | `number` |  |
| `ret10` | `number` |  |
| `ret11` | `string` |  |
| `ret12` | `boolean` |  |
| `ret13` | `boolean` |  |
| `ret14` | `string` |  |
| `ret15` | `boolean` |  |

**Not in Blizzard's docs**

### GetAchievementLink

```lua
GetAchievementLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAchievementNumCriteria

```lua
ret1 = GetAchievementNumCriteria(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetAchievementNumRewards

```lua
GetAchievementNumRewards(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAchievementReward

```lua
GetAchievementReward(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAchievementSearchProgress

```lua
GetAchievementSearchProgress(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAchievementSearchSize

```lua
GetAchievementSearchSize(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetActionBarToggles

```lua
bottomLeftState, bottomRightState, sideRightState, sideRight2State, extra1State, extra2State, extra3State = GetActionBarToggles()
```

| Returns | Type | Notes |
|---|---|---|
| `bottomLeftState` | `boolean` |  |
| `bottomRightState` | `boolean` |  |
| `sideRightState` | `boolean` |  |
| `sideRight2State` | `boolean` |  |
| `extra1State` | `boolean` |  |
| `extra2State` | `boolean` |  |
| `extra3State` | `boolean` |  |

**Not in Blizzard's docs**

### GetActionInfo

```lua
GetActionInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetActiveArtifactByRace

```lua
GetActiveArtifactByRace(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetActiveLevel

```lua
GetActiveLevel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetActiveLootRollIDs

```lua
ret1 = GetActiveLootRollIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### GetActiveQuestID

```lua
activeQuestID = GetActiveQuestID(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `activeQuestID` | `number` |  |

**Not in Blizzard's docs**

### GetActiveTitle

```lua
title = GetActiveTitle(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `title` | `string` |  |

**Not in Blizzard's docs**

### GetAddOnCPUUsage

```lua
result = GetAddOnCPUUsage(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PerformanceScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerformanceDocumentation.lua)

### GetAddOnMemoryUsage

```lua
result = GetAddOnMemoryUsage(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PerformanceScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerformanceDocumentation.lua)

### GetAllowLowLevelRaid

```lua
result = GetAllowLowLevelRaid()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetAllowRecentAlliesSeeLocation

```lua
allowRecentAlliesSeeLocation = GetAllowRecentAlliesSeeLocation()
```

| Returns | Type | Notes |
|---|---|---|
| `allowRecentAlliesSeeLocation` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetAlternativeDefaultLanguage

```lua
GetAlternativeDefaultLanguage(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetArchaeologyInfo

```lua
GetArchaeologyInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetArchaeologyRaceInfo

```lua
name, texture, itemID, currencyAmount, projectAmount = GetArchaeologyRaceInfo(raceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `raceIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `texture` | `number` |  |
| `itemID` | `number` |  |
| `currencyAmount` | `number` |  |
| `projectAmount` | `number` |  |

**Not in Blizzard's docs**

### GetArchaeologyRaceInfoByID

```lua
GetArchaeologyRaceInfoByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAreaSpiritHealerTime

```lua
result = GetAreaSpiritHealerTime()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetAreaText

```lua
text = GetAreaText()
```

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

System: [ZoneScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ZoneScriptDocumentation.lua)

### GetArenaOpponentSpec

```lua
specializationID, gender = GetArenaOpponentSpec(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |
| `gender` | `number` |  |

Flags: `MayReturnNothing` `SecretReturns` `SecretArguments=AllowedWhenUntainted` · System: [PvpInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PvpInfoDocumentation.lua)

### GetArmorPenetration

```lua
result = GetArmorPenetration()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetArtifactInfoByRace

```lua
GetArtifactInfoByRace(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetArtifactProgress

```lua
GetArtifactProgress(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAttackPowerForStat

```lua
result = GetAttackPowerForStat(stat, value)
```

| Argument | Type | Notes |
|---|---|---|
| `stat` | `luaIndex` |  |
| `value` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetAutoDeclineGuildInvites

```lua
result = GetAutoDeclineGuildInvites()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetAutoDeclineNeighborhoodInvites

```lua
result = GetAutoDeclineNeighborhoodInvites()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetAutoQuestPopUp

```lua
questID, popupType = GetAutoQuestPopUp(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `popupType` | `string` |  |

**Not in Blizzard's docs**

### GetAvailableBandwidth

```lua
result = GetAvailableBandwidth()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [Streaming](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StreamingDocumentation.lua)

### GetAvailableLevel

```lua
GetAvailableLevel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetAvailableLocaleInfo

```lua
localeInfos = GetAvailableLocaleInfo(ignoreLocaleRestrictions)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreLocaleRestrictions` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `localeInfos` | `table`&lt;[`LocaleInfo`](types-2.md#localeinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Locale](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocaleDocumentation.lua)

### GetAvailableLocales

```lua
localeName, ... = GetAvailableLocales(ignoreLocaleRestrictions)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreLocaleRestrictions` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `localeName` | `cstring` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1` · System: [Locale](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocaleDocumentation.lua)

### GetAvailableQuestInfo

```lua
isTrivial, frequency, isRepeatable, isLegendary, questID = GetAvailableQuestInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isTrivial` | `boolean` |  |
| `frequency` | `number` |  |
| `isRepeatable` | `boolean` |  |
| `isLegendary` | `boolean` |  |
| `questID` | `number` |  |

**Not in Blizzard's docs**

### GetAvailableTitle

```lua
title = GetAvailableTitle(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `title` | `string` |  |

**Not in Blizzard's docs**

### GetAverageItemLevel

```lua
avgItemLevel, avgItemLevelEquipped, avgItemLevelPvp = GetAverageItemLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `avgItemLevel` | `number` |  |
| `avgItemLevelEquipped` | `number` |  |
| `avgItemLevelPvp` | `number` |  |

**Not in Blizzard's docs**

### GetAvoidance

```lua
result = GetAvoidance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetBackgroundLoadingStatus

```lua
result = GetBackgroundLoadingStatus()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [Streaming](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StreamingDocumentation.lua)

### GetBaseDifficultyID

```lua
baseDifficultyID = GetBaseDifficultyID(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `baseDifficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetBattlefieldArenaFaction

```lua
ret1 = GetBattlefieldArenaFaction()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetBattlefieldEstimatedWaitTime

```lua
GetBattlefieldEstimatedWaitTime(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBattlefieldInstanceExpiration

```lua
GetBattlefieldInstanceExpiration(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBattlefieldInstanceRunTime

```lua
GetBattlefieldInstanceRunTime(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBattlefieldMapIconScale

```lua
GetBattlefieldMapIconScale(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBattlefieldPortExpiration

```lua
expiration = GetBattlefieldPortExpiration(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `expiration` | `number` |  |

**Not in Blizzard's docs**

### GetBattlefieldStatus

```lua
queueStatus, queueMapName, queueInstanceID = GetBattlefieldStatus(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `queueStatus` | `string` |  |
| `queueMapName` | `string` |  |
| `queueInstanceID` | `number` |  |

**Not in Blizzard's docs**

### GetBattlefieldTeamInfo

```lua
GetBattlefieldTeamInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBattlefieldTimeWaited

```lua
GetBattlefieldTimeWaited(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBattlefieldWinner

```lua
GetBattlefieldWinner(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBattlegroundPoints

```lua
GetBattlegroundPoints(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBestFlexRaidChoice

```lua
GetBestFlexRaidChoice(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBestRFChoice

```lua
raid = GetBestRFChoice()
```

| Returns | Type | Notes |
|---|---|---|
| `raid` | `number` |  |

**Not in Blizzard's docs**

### GetBillingTimeRested

```lua
billingTimeRested = GetBillingTimeRested()
```

| Returns | Type | Notes |
|---|---|---|
| `billingTimeRested` | `number` |  |

System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### GetBinding

```lua
command, category, key, ... = GetBinding(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `command` | `string` |  |
| `category` | `string` |  |
| `key` | `string` |  |

**Not in Blizzard's docs** · Forever (wowless): `outstride=1`

### GetBindingAction

```lua
GetBindingAction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetBindingKey

```lua
key, ... = GetBindingKey(command)
```

| Argument | Type | Notes |
|---|---|---|
| `command` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `key` | `string` |  |

**Not in Blizzard's docs** · Forever (wowless): `outstride=1`

### GetBindingText

```lua
ret1 = GetBindingText()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `string` |  |

**Not in Blizzard's docs**

### GetBindLocation

```lua
result = GetBindLocation()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetBlockChance

```lua
result = GetBlockChance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetBuildInfo

```lua
buildVersion, buildNumber, buildDate, interfaceVersion, localizedVersion, buildInfo = GetBuildInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `buildVersion` | `cstring` |  |
| `buildNumber` | `cstring` |  |
| `buildDate` | `cstring` |  |
| `interfaceVersion` | `number` |  |
| `localizedVersion` | `cstring` |  |
| `buildInfo` | `string` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### GetBuildOption

```lua
isSet? = GetBuildOption(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSet` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### GetButtonMetatable

```lua
metatable = GetButtonMetatable()
```

| Returns | Type | Notes |
|---|---|---|
| `metatable` | `table` |  |

**Not in Blizzard's docs**

### GetBuybackItemInfo

```lua
name, icon, price, quantity, numAvailable, isUsable = GetBuybackItemInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `number` |  |
| `price` | `number` |  |
| `quantity` | `number` |  |
| `numAvailable` | `number` |  |
| `isUsable` | `boolean` |  |

**Not in Blizzard's docs**

### GetBuybackItemLink

```lua
itemLink = GetBuybackItemLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |

**Not in Blizzard's docs**

### GetCallPetSpellInfo

```lua
GetCallPetSpellInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCallstackHeight

```lua
height = GetCallstackHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `height` | `number` |  |

System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### GetCameraFOVDefaults

```lua
fieldOfViewDegreesDefault, fieldOfViewDegreesPlayerMin, fieldOfViewDegreesPlayerMax = GetCameraFOVDefaults()
```

| Returns | Type | Notes |
|---|---|---|
| `fieldOfViewDegreesDefault` | `number` |  |
| `fieldOfViewDegreesPlayerMin` | `number` |  |
| `fieldOfViewDegreesPlayerMax` | `number` |  |

System: [Camera](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CameraDocumentation.lua)

### GetCameraZoom

```lua
GetCameraZoom(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCategoryAchievementPoints

```lua
value = GetCategoryAchievementPoints(categoryID, includeSubCategories)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `includeSubCategories` | `boolean` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetCategoryInfo

```lua
ret1, ret2, ret3 = GetCategoryInfo(arg1)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `string` |  |
| `ret2` | `number` |  |
| `ret3` | `number` |  |

**Not in Blizzard's docs**

### GetCategoryList

```lua
ret1 = GetCategoryList()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### GetCategoryNumAchievements

```lua
GetCategoryNumAchievements(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCemeteryPreference

```lua
result = GetCemeteryPreference()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetChannelDisplayInfo

```lua
name, header, collapsed, channelNumber, count, active, category, channelType = GetChannelDisplayInfo(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `header` | `boolean` |  |
| `collapsed` | `boolean` |  |
| `channelNumber` | `number` |  |
| `count` | `number` |  |
| `active` | `boolean` |  |
| `category` | `string` |  |
| `channelType` | `string` |  |

**Not in Blizzard's docs**

### GetChannelList

```lua
GetChannelList(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetChannelName

```lua
GetChannelName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetChatTypeIndex

```lua
ret1 = GetChatTypeIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetChatWindowChannels

```lua
GetChatWindowChannels(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetChatWindowInfo

```lua
name, fontSize, r, g, b, alpha, shown, locked, docked?, uninteractable = GetChatWindowInfo(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `fontSize` | `number` |  |
| `r` | `number` |  |
| `g` | `number` |  |
| `b` | `number` |  |
| `alpha` | `number` |  |
| `shown` | `boolean` |  |
| `locked` | `boolean` |  |
| `docked` | `number` | nilable |
| `uninteractable` | `boolean` |  |

**Not in Blizzard's docs**

### GetChatWindowMessages

```lua
type, ... = GetChatWindowMessages(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `type` | `string` |  |

**Not in Blizzard's docs** · Forever (wowless): `outstride=1`

### GetChatWindowSavedDimensions

```lua
GetChatWindowSavedDimensions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetChatWindowSavedPosition

```lua
GetChatWindowSavedPosition(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetClassicExpansionLevel

```lua
expansionLevel = GetClassicExpansionLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

System: [ExpansionInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionInfoDocumentation.lua)

### GetClassInfo

```lua
className, classFile, classID = GetClassInfo(classIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `classIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `className` | `string` |  |
| `classFile` | `string` |  |
| `classID` | `number` |  |

**Not in Blizzard's docs** · Forever (wowless): `mayreturnnothing`

### GetClickFrame

```lua
frame? = GetClickFrame(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `frame` | `Frame` (uiobject) | nilable |

**Not in Blizzard's docs**

### GetClientDisplayExpansionLevel

```lua
expansionLevel = GetClientDisplayExpansionLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetCollapsingStarCost

```lua
cost = GetCollapsingStarCost()
```

| Returns | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCombatRating

```lua
result? = GetCombatRating(ratingIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `ratingIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCombatRatingBonus

```lua
result? = GetCombatRatingBonus(ratingIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `ratingIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCombatRatingBonusForCombatRatingValue

```lua
result? = GetCombatRatingBonusForCombatRatingValue(ratingIndex, value)
```

| Argument | Type | Notes |
|---|---|---|
| `ratingIndex` | `luaIndex` |  |
| `value` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetComboPoints

```lua
result = GetComboPoints(unit, target)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `target` | `UnitTokenPvPRestrictedForAddOns` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitPowerRestricted` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetCompanionInfo

```lua
GetCompanionInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetComparisonAchievementPoints

```lua
GetComparisonAchievementPoints(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetComparisonCategoryNumAchievements

```lua
GetComparisonCategoryNumAchievements(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetComparisonStatistic

```lua
GetComparisonStatistic(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCorpseRecoveryDelay

```lua
result = GetCorpseRecoveryDelay()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCorruption

```lua
result = GetCorruption()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCorruptionResistance

```lua
result = GetCorruptionResistance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCreditsDisplayInfo

```lua
info = GetCreditsDisplayInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`CreditsDisplayInfo`](types.md#creditsdisplayinfo)&gt; |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetCritChance

```lua
result = GetCritChance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCritChanceFromStat

```lua
critChance = GetCritChanceFromStat(stat, value)
```

| Argument | Type | Notes |
|---|---|---|
| `stat` | `luaIndex` |  |
| `value` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `critChance` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCritChanceProvidesParryEffect

```lua
result = GetCritChanceProvidesParryEffect()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetCriteriaSpell

```lua
GetCriteriaSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCurrentArenaSeason

```lua
value = GetCurrentArenaSeason()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetCurrentBindingSet

```lua
ret1 = GetCurrentBindingSet()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetCurrentCinematicSummary

```lua
summary = GetCurrentCinematicSummary()
```

| Returns | Type | Notes |
|---|---|---|
| `summary` | `cstring` |  |

System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### GetCurrentEnvironment

```lua
GetCurrentEnvironment(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCurrentEventID

```lua
eventID? = GetCurrentEventID()
```

| Returns | Type | Notes |
|---|---|---|
| `eventID` | `number` | nilable |

System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### GetCurrentGlyphNameForSpell

```lua
GetCurrentGlyphNameForSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCurrentGraphicsAPI

```lua
GetCurrentGraphicsAPI(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCurrentGraphicsSetting

```lua
GetCurrentGraphicsSetting()
```

**Not in Blizzard's docs**

### GetCurrentGuildBankTab

```lua
ret1 = GetCurrentGuildBankTab()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetCurrentKeyBoardFocus

```lua
GetCurrentKeyBoardFocus(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCurrentLevelFeatures

```lua
GetCurrentLevelFeatures(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetCurrentRegion

```lua
region = GetCurrentRegion()
```

| Returns | Type | Notes |
|---|---|---|
| `region` | `number` |  |

System: [Locale](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocaleDocumentation.lua)

### GetCurrentRegionName

```lua
regionName = GetCurrentRegionName()
```

| Returns | Type | Notes |
|---|---|---|
| `regionName` | `cstring` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetCurrentScaledResolution

```lua
width, height = GetCurrentScaledResolution()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `number` |  |
| `height` | `number` |  |

**Not in Blizzard's docs**

### GetCurrentTitle

```lua
result = GetCurrentTitle()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [Title](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TitleDocumentation.lua)

### GetCursorCenterPosition

```lua
posX, posY = GetCursorCenterPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `posX` | `number` |  |
| `posY` | `number` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### GetCursorDelta

```lua
deltaX, deltaY = GetCursorDelta()
```

| Returns | Type | Notes |
|---|---|---|
| `deltaX` | `number` |  |
| `deltaY` | `number` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### GetCursorInfo

```lua
GetCursorInfo()
```

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### GetCursorMoney

```lua
amount = GetCursorMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### GetCursorPosition

```lua
posX, posY = GetCursorPosition()
```

| Returns | Type | Notes |
|---|---|---|
| `posX` | `number` |  |
| `posY` | `number` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### GetDailyQuestsCompleted

```lua
ret1 = GetDailyQuestsCompleted()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetDefaultLanguage

```lua
language, languageID = GetDefaultLanguage()
```

| Returns | Type | Notes |
|---|---|---|
| `language` | `string` |  |
| `languageID` | `number` |  |

**Not in Blizzard's docs**

### GetDefaultScale

```lua
scale = GetDefaultScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

System: [Screen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScreenDocumentation.lua)

### GetDemotionRank

```lua
GetDemotionRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetDifficultyInfo

```lua
name, instanceType, isHeroic, isChallengeMode, displayHeroic, displayMythic, toggleDifficultyID?, isLFR, minPlayers?, maxPlayers?, isUserSelectable = GetDifficultyInfo(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `isHeroic` | `bool` |  |
| `isChallengeMode` | `bool` |  |
| `displayHeroic` | `bool` |  |
| `displayMythic` | `bool` |  |
| `toggleDifficultyID` | `number` | nilable |
| `isLFR` | `bool` |  |
| `minPlayers` | `number` | nilable |
| `maxPlayers` | `number` | nilable |
| `isUserSelectable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetDodgeChance

```lua
result = GetDodgeChance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetDodgeChanceFromAttribute

```lua
result = GetDodgeChanceFromAttribute()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetDownloadedPercentage

```lua
result = GetDownloadedPercentage()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [Streaming](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StreamingDocumentation.lua)

### GetDungeonDifficultyID

```lua
result = GetDungeonDifficultyID()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetDungeonForRandomSlot

```lua
GetDungeonForRandomSlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetEditBoxMetatable

```lua
GetEditBoxMetatable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetEquipmentNameFromSpell

```lua
GetEquipmentNameFromSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetErrorCallstackHeight

```lua
height? = GetErrorCallstackHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `height` | `number` | nilable |

System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### geterrorhandler

```lua
geterrorhandler(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetEventCPUUsage

```lua
call_time, call_count = GetEventCPUUsage()
```

| Returns | Type | Notes |
|---|---|---|
| `call_time` | `number` |  |
| `call_count` | `number` |  |

System: [PerformanceScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerformanceDocumentation.lua)

### GetEventTime

```lua
totalElapsedTime, numExecutedHandlers, slowestHandlerName, slowestHandlerTime = GetEventTime(eventProfileIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `eventProfileIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `totalElapsedTime` | `number` |  |
| `numExecutedHandlers` | `number` |  |
| `slowestHandlerName` | `cstring` |  |
| `slowestHandlerTime` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### GetEvictionTimeRemaining

```lua
result = GetEvictionTimeRemaining()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetExpansionDisplayInfo

```lua
info? = GetExpansionDisplayInfo(expansionLevel, desiredReleaseType?)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |
| `desiredReleaseType` | [`ReleaseType`](types.md#enumreleasetype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ExpansionDisplayInfo`](types-2.md#expansiondisplayinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetExpansionForLevel

```lua
expansionLevel = GetExpansionForLevel(playerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetExpansionLevel

```lua
expansionLevel = GetExpansionLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetExpansionTrialInfo

```lua
isExpansionTrialAccount, expansionTrialRemainingSeconds? = GetExpansionTrialInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `isExpansionTrialAccount` | `bool` |  |
| `expansionTrialRemainingSeconds` | `time_t` | nilable |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetExpertise

```lua
mainhandExpertise, offhandExpertise, rangedExpertise = GetExpertise()
```

| Returns | Type | Notes |
|---|---|---|
| `mainhandExpertise` | `number` |  |
| `offhandExpertise` | `number` |  |
| `rangedExpertise` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetExpertisePercent

```lua
mainhandExpertisePercent, offhandExpertisePercent, rangedExpertisePercent = GetExpertisePercent()
```

| Returns | Type | Notes |
|---|---|---|
| `mainhandExpertisePercent` | `number` |  |
| `offhandExpertisePercent` | `number` |  |
| `rangedExpertisePercent` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetFailedPVPTalentIDs

```lua
GetFailedPVPTalentIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetFailedTalentIDs

```lua
GetFailedTalentIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### getfenv

```lua
getfenv(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetFileIDFromPath

```lua
fileID = GetFileIDFromPath(filePath)
```

| Argument | Type | Notes |
|---|---|---|
| `filePath` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `fileID` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### GetFileStreamingStatus

```lua
result = GetFileStreamingStatus()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [Streaming](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/StreamingDocumentation.lua)

### GetFilteredAchievementID

```lua
GetFilteredAchievementID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetFlexRaidDungeonInfo

```lua
GetFlexRaidDungeonInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetFlyoutID

```lua
GetFlyoutID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetFlyoutInfo

```lua
name, description, numSlots, isKnown = GetFlyoutInfo(flyoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
| `numSlots` | `number` |  |
| `isKnown` | `boolean` |  |

**Not in Blizzard's docs**

### GetFlyoutSlotInfo

```lua
GetFlyoutSlotInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetFollowerTypeIDFromSpell

```lua
GetFollowerTypeIDFromSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetFontInfo

```lua
info? = GetFontInfo(fontObject)
```

| Argument | Type | Notes |
|---|---|---|
| `fontObject` | `SimpleFont` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`FontScriptInfo`](types-2.md#fontscriptinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Font](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FontDocumentation.lua)

### GetFonts

```lua
fontNames = GetFonts()
```

| Returns | Type | Notes |
|---|---|---|
| `fontNames` | `table`&lt;`cstring`&gt; |  |

System: [Font](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FontDocumentation.lua)

### GetFontStringMetatable

```lua
metatable = GetFontStringMetatable()
```

| Returns | Type | Notes |
|---|---|---|
| `metatable` | `table` |  |

**Not in Blizzard's docs**

### GetForbiddenObjectTable

```lua
forbiddenTable = GetForbiddenObjectTable(object)
```

| Argument | Type | Notes |
|---|---|---|
| `object` | `FrameScriptObject` |  |

| Returns | Type | Notes |
|---|---|---|
| `forbiddenTable` | `FrameScriptObject` |  |

Flags: `Environment=SecureOnly` `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### GetFrameCPUUsage

```lua
call_time, call_count = GetFrameCPUUsage(frame, includeChildren)
```

| Argument | Type | Notes |
|---|---|---|
| `frame` | `SimpleFrame` |  |
| `includeChildren` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `call_time` | `number` |  |
| `call_count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PerformanceScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerformanceDocumentation.lua)

### GetFrameMetatable

```lua
metatable = GetFrameMetatable()
```

| Returns | Type | Notes |
|---|---|---|
| `metatable` | `table` |  |

**Not in Blizzard's docs**

### GetFramerate

```lua
framerate = GetFramerate()
```

| Returns | Type | Notes |
|---|---|---|
| `framerate` | `number` |  |

System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### GetFramesRegisteredForEvent

```lua
GetFramesRegisteredForEvent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetFunctionCPUUsage

```lua
call_time, call_count = GetFunctionCPUUsage()
```

| Returns | Type | Notes |
|---|---|---|
| `call_time` | `number` |  |
| `call_count` | `number` |  |

System: [PerformanceScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerformanceDocumentation.lua)

### GetGameMessageInfo

```lua
errorName, soundKitID?, voiceID? = GetGameMessageInfo(gameErrorIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `gameErrorIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `errorName` | `cstring` |  |
| `soundKitID` | `number` | nilable |
| `voiceID` | `number` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [GameError](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameErrorDocumentation.lua)

### GetGameTime

```lua
hour, minute = GetGameTime()
```

| Returns | Type | Notes |
|---|---|---|
| `hour` | `number` |  |
| `minute` | `number` |  |

System: [SystemTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemTimeDocumentation.lua)

### GetGlancingBlowChance

```lua
result = GetGlancingBlowChance(playerWeaponSkill?, targetDefenseSkill)
```

If no playerWeaponSkill value is provided, uses the skill value for the player's main hand weapon/shapeshift form.

| Argument | Type | Notes |
|---|---|---|
| `playerWeaponSkill` | `number` | optional |
| `targetDefenseSkill` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetGlancingBlowPenalty

```lua
result = GetGlancingBlowPenalty(playerWeaponSkill?, targetDefenseSkill)
```

If no playerWeaponSkill value is provided, uses the skill value for the player's main hand weapon/shapeshift form.

| Argument | Type | Notes |
|---|---|---|
| `playerWeaponSkill` | `number` | optional |
| `targetDefenseSkill` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetGlobalEnvironment

```lua
GetGlobalEnvironment(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGMStatus

```lua
GetGMStatus(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGMTicket

```lua
GetGMTicket(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGraphicsAPIs

```lua
graphicsAPIs, ... = GetGraphicsAPIs()
```

| Returns | Type | Notes |
|---|---|---|
| `graphicsAPIs` | `string` |  |

**Not in Blizzard's docs** · Forever (wowless): `outstride=1`

### GetGraphicsCVarValueForQualityLevel

```lua
GetGraphicsCVarValueForQualityLevel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGreetingText

```lua
greetingText = GetGreetingText()
```

| Returns | Type | Notes |
|---|---|---|
| `greetingText` | `string` |  |

**Not in Blizzard's docs**

### GetGroupMemberCounts

```lua
data = GetGroupMemberCounts()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `table` |  |

**Not in Blizzard's docs**

### GetGuildAchievementMemberInfo

```lua
GetGuildAchievementMemberInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildAchievementMembers

```lua
GetGuildAchievementMembers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildAchievementNumMembers

```lua
GetGuildAchievementNumMembers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildBankBonusDepositMoney

```lua
GetGuildBankBonusDepositMoney(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildBankItemInfo

```lua
texture, itemCount, locked, isFiltered, quality = GetGuildBankItemInfo(tab, index)
```

| Argument | Type | Notes |
|---|---|---|
| `tab` | `number` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `texture` | `number` |  |
| `itemCount` | `number` |  |
| `locked` | `boolean` |  |
| `isFiltered` | `boolean` |  |
| `quality` | `number` |  |

**Not in Blizzard's docs**

### GetGuildBankItemLink

```lua
itemLink = GetGuildBankItemLink(tab, index)
```

| Argument | Type | Notes |
|---|---|---|
| `tab` | `number` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |

**Not in Blizzard's docs**

### GetGuildBankMoney

```lua
value = GetGuildBankMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetGuildBankMoneyTransaction

```lua
type, user, amount, years, months, days, hours = GetGuildBankMoneyTransaction(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `type` | `string` |  |
| `user` | `string` |  |
| `amount` | `number` |  |
| `years` | `number` |  |
| `months` | `number` |  |
| `days` | `number` |  |
| `hours` | `number` |  |

**Not in Blizzard's docs**

### GetGuildBankTabCost

```lua
GetGuildBankTabCost(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildBankTabInfo

```lua
GetGuildBankTabInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildBankTabPermissions

```lua
GetGuildBankTabPermissions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildBankText

```lua
text = GetGuildBankText(tabIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `tabIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |

**Not in Blizzard's docs**

### GetGuildBankTransaction

```lua
GetGuildBankTransaction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildBankWithdrawGoldLimit

```lua
GetGuildBankWithdrawGoldLimit(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildBankWithdrawMoney

```lua
value = GetGuildBankWithdrawMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetGuildCategoryList

```lua
GetGuildCategoryList(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildChallengeInfo

```lua
index, current, max = GetGuildChallengeInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `current` | `number` |  |
| `max` | `number` |  |

**Not in Blizzard's docs**

### GetGuildCharterCost

```lua
GetGuildCharterCost(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildEventInfo

```lua
type, player1, player2, rank, year, month, day, hour = GetGuildEventInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `type` | `number` |  |
| `player1` | `string` |  |
| `player2` | `string` |  |
| `rank` | `number` |  |
| `year` | `number` |  |
| `month` | `number` |  |
| `day` | `number` |  |
| `hour` | `number` |  |

**Not in Blizzard's docs**

### GetGuildFactionGroup

```lua
GetGuildFactionGroup(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildInfo

```lua
guildName, guildRankName, guildRankIndex = GetGuildInfo(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `guildName` | `string` |  |
| `guildRankName` | `string` |  |
| `guildRankIndex` | `number` |  |

**Not in Blizzard's docs**

### GetGuildLogoInfo

```lua
GetGuildLogoInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildMemberRecipes

```lua
GetGuildMemberRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildNewsFilters

```lua
GetGuildNewsFilters(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildNewsMemberName

```lua
GetGuildNewsMemberName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildNewsSort

```lua
GetGuildNewsSort(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildPerkInfo

```lua
name, spellID, iconTexture = GetGuildPerkInfo(index?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `spellID` | `number` |  |
| `iconTexture` | `number` |  |

**Not in Blizzard's docs**

### GetGuildRecipeInfoPostQuery

```lua
GetGuildRecipeInfoPostQuery(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildRecipeMember

```lua
GetGuildRecipeMember(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildRenameRequired

```lua
GetGuildRenameRequired(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildRewardInfo

```lua
achievementID, itemID, itemName, iconTexture, repLevel, moneyCost = GetGuildRewardInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `itemID` | `number` |  |
| `itemName` | `string` |  |
| `iconTexture` | `number` |  |
| `repLevel` | `number` |  |
| `moneyCost` | `number` |  |

**Not in Blizzard's docs**

### GetGuildRosterInfo

```lua
name, rank, rankIndex, class, zone, officerNote, isOnline, isAway = GetGuildRosterInfo(guildIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `guildIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `rank` | `string` |  |
| `rankIndex` | `number` |  |
| `class` | `string` |  |
| `zone` | `string` |  |
| `officerNote` | `string` |  |
| `isOnline` | `boolean` |  |
| `isAway` | `boolean` |  |

**Not in Blizzard's docs**

### GetGuildRosterLargestAchievementPoints

```lua
GetGuildRosterLargestAchievementPoints(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildRosterLastOnline

```lua
GetGuildRosterLastOnline(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildRosterSelection

```lua
memberIndex = GetGuildRosterSelection()
```

| Returns | Type | Notes |
|---|---|---|
| `memberIndex` | `number` |  |

**Not in Blizzard's docs**

### GetGuildRosterShowOffline

```lua
value = GetGuildRosterShowOffline()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### GetGuildTabardFiles

```lua
GetGuildTabardFiles(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetGuildTradeSkillInfo

```lua
GetGuildTradeSkillInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetHaste

```lua
result = GetHaste()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetHealthRegen

```lua
healthRegen, combatHealthRegen = GetHealthRegen()
```

| Returns | Type | Notes |
|---|---|---|
| `healthRegen` | `number` |  |
| `combatHealthRegen` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetHealthRegenFromSpirit

```lua
healthRegen, combatHealthRegen = GetHealthRegenFromSpirit()
```

| Returns | Type | Notes |
|---|---|---|
| `healthRegen` | `number` |  |
| `combatHealthRegen` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetHitModifier

```lua
result = GetHitModifier()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetHomePartyInfo

```lua
GetHomePartyInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInboxHeaderInfo

```lua
packageIcon, stationeryIcon, sender, subject, money, codAmount, daysLeft, hasItem?, wasRead, wasReturned, textCreated, canReply, isGM = GetInboxHeaderInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `packageIcon` | `string` |  |
| `stationeryIcon` | `string` |  |
| `sender` | `string` |  |
| `subject` | `string` |  |
| `money` | `number` |  |
| `codAmount` | `number` |  |
| `daysLeft` | `number` |  |
| `hasItem` | `number` | nilable |
| `wasRead` | `oneornil` |  |
| `wasReturned` | `oneornil` |  |
| `textCreated` | `oneornil` |  |
| `canReply` | `oneornil` |  |
| `isGM` | `oneornil` |  |

**Not in Blizzard's docs**

### GetInboxInvoiceInfo

```lua
GetInboxInvoiceInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInboxItem

```lua
GetInboxItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInboxItemLink

```lua
itemLink = GetInboxItemLink(index, attachmentIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `attachmentIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |

**Not in Blizzard's docs**

### GetInboxNumItems

```lua
numItems, totalItems = GetInboxNumItems()
```

| Returns | Type | Notes |
|---|---|---|
| `numItems` | `number` |  |
| `totalItems` | `number` |  |

**Not in Blizzard's docs**

### GetInboxText

```lua
GetInboxText(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInspectArenaData

```lua
GetInspectArenaData(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInspectHonorData

```lua
sessionHK, sessionDK, yesterdayHK, yesterdayHonor, thisweekHK, thisweekHonor, lastweekHK, lastweekHonor, lastweekStanding, lifetimeHK, lifetimeDK, lifetimeRank = GetInspectHonorData()
```

| Returns | Type | Notes |
|---|---|---|
| `sessionHK` | `number` |  |
| `sessionDK` | `number` |  |
| `yesterdayHK` | `number` |  |
| `yesterdayHonor` | `number` |  |
| `thisweekHK` | `number` |  |
| `thisweekHonor` | `number` |  |
| `lastweekHK` | `number` |  |
| `lastweekHonor` | `number` |  |
| `lastweekStanding` | `number` |  |
| `lifetimeHK` | `number` |  |
| `lifetimeDK` | `number` |  |
| `lifetimeRank` | `number` |  |

**Not in Blizzard's docs**

### GetInspectTalent

```lua
GetInspectTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInstanceBootTimeRemaining

```lua
result = GetInstanceBootTimeRemaining()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetInstanceInfo

```lua
name, instanceType, difficultyID, difficultyName, maxPlayers, dynamicDifficulty, isDynamic?, instanceID, instanceGroupSize, lfgDungeonID?, hasWorldTier = GetInstanceInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `instanceType` | `cstring` |  |
| `difficultyID` | `number` |  |
| `difficultyName` | `cstring` |  |
| `maxPlayers` | `number` |  |
| `dynamicDifficulty` | `number` |  |
| `isDynamic` | `bool` | nilable |
| `instanceID` | `number` |  |
| `instanceGroupSize` | `number` |  |
| `lfgDungeonID` | `number` | nilable |
| `hasWorldTier` | `bool` | default `false` |

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetInstanceLockTimeRemaining

```lua
timeLeft, extending, encountersTotal, encountersCompleted = GetInstanceLockTimeRemaining()
```

| Returns | Type | Notes |
|---|---|---|
| `timeLeft` | `number` |  |
| `extending` | `bool` |  |
| `encountersTotal` | `number` |  |
| `encountersCompleted` | `number` |  |

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetInstanceLockTimeRemainingEncounter

```lua
encounterName, texture, isKilled, ineligible = GetInstanceLockTimeRemainingEncounter(encounterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `encounterName` | `cstring` |  |
| `texture` | `cstring` |  |
| `isKilled` | `bool` |  |
| `ineligible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetInventoryAlertStatus

```lua
GetInventoryAlertStatus(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInventoryItemBroken

```lua
GetInventoryItemBroken(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInventoryItemCooldown

```lua
start, duration, enable = GetInventoryItemCooldown(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `duration` | `number` |  |
| `enable` | `number` |  |

**Not in Blizzard's docs**

### GetInventoryItemCount

```lua
ret1 = GetInventoryItemCount(arg1, arg2)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `string` |  |
| `arg2` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetInventoryItemDurability

```lua
GetInventoryItemDurability(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInventoryItemEquippedUnusable

```lua
GetInventoryItemEquippedUnusable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInventoryItemID

```lua
GetInventoryItemID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInventoryItemLink

```lua
GetInventoryItemLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInventoryItemQuality

```lua
GetInventoryItemQuality(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInventoryItemsForSlot

```lua
GetInventoryItemsForSlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInventoryItemTexture

```lua
GetInventoryItemTexture(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetInviteConfirmationInfo

```lua
GetInviteConfirmationInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetItemLevelColor

```lua
GetItemLevelColor(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetJailersTowerLevel

```lua
result = GetJailersTowerLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetJournalInfoForSpellConfirmation

```lua
GetJournalInfoForSpellConfirmation(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLanguageByIndex

```lua
GetLanguageByIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLatestCompletedAchievements

```lua
GetLatestCompletedAchievements(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLatestCompletedComparisonAchievements

```lua
GetLatestCompletedComparisonAchievements(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLatestThreeSenders

```lua
GetLatestThreeSenders(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLatestUpdatedComparisonStats

```lua
GetLatestUpdatedComparisonStats(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLatestUpdatedStats

```lua
GetLatestUpdatedStats(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLegacyRaidDifficultyID

```lua
result? = GetLegacyRaidDifficultyID()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetLFDChoiceCollapseState

```lua
LFGCollapseList = GetLFDChoiceCollapseState(LFGCollapseList?)
```

| Argument | Type | Notes |
|---|---|---|
| `LFGCollapseList` | `table` | optional |

| Returns | Type | Notes |
|---|---|---|
| `LFGCollapseList` | `table` |  |

**Not in Blizzard's docs**

### GetLFDChoiceEnabledState

```lua
GetLFDChoiceEnabledState(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFDChoiceOrder

```lua
ret1 = GetLFDChoiceOrder()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### GetLFDLockInfo

```lua
playerName, lockedReason, subReason1, subReason2, secondReasonID, secondReasonString = GetLFDLockInfo(dungeonID, index)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `lockedReason` | `string` |  |
| `subReason1` | `string` |  |
| `subReason2` | `string` |  |
| `secondReasonID` | `string` |  |
| `secondReasonString` | `string` |  |

**Not in Blizzard's docs**

### GetLFDLockPlayerCount

```lua
count = GetLFDLockPlayerCount()
```

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

**Not in Blizzard's docs**

### GetLFDRoleLockInfo

```lua
GetLFDRoleLockInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFDRoleRestrictions

```lua
tankLocked, healerLocked, dpsLocked = GetLFDRoleRestrictions(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `tankLocked` | `boolean` |  |
| `healerLocked` | `boolean` |  |
| `dpsLocked` | `boolean` |  |

**Not in Blizzard's docs**

### GetLFGBootProposal

```lua
voteInProgress, didVote, myVote, targetName, totalVotes, bootVotes, timeLeft, reason = GetLFGBootProposal()
```

| Returns | Type | Notes |
|---|---|---|
| `voteInProgress` | `boolean` |  |
| `didVote` | `boolean` |  |
| `myVote` | `number` |  |
| `targetName` | `string` |  |
| `totalVotes` | `number` |  |
| `bootVotes` | `number` |  |
| `timeLeft` | `number` |  |
| `reason` | `string` |  |

**Not in Blizzard's docs**

### GetLFGCategoryForID

```lua
GetLFGCategoryForID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGCompletionReward

```lua
name, typeID, subtypeID, iconTextureFile, moneyBase, moneyVar, experienceBase, experienceVar, numStrangers, numRewards = GetLFGCompletionReward()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `typeID` | `number` |  |
| `subtypeID` | `number` |  |
| `iconTextureFile` | `number` |  |
| `moneyBase` | `number` |  |
| `moneyVar` | `number` |  |
| `experienceBase` | `number` |  |
| `experienceVar` | `number` |  |
| `numStrangers` | `number` |  |
| `numRewards` | `number` |  |

**Not in Blizzard's docs**

### GetLFGCompletionRewardItem

```lua
texture, quantity, isBonus, bonusQuantity, name, quality, id, objectType = GetLFGCompletionRewardItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `texture` | `number` |  |
| `quantity` | `number` |  |
| `isBonus` | `boolean` |  |
| `bonusQuantity` | `number` |  |
| `name` | `string` |  |
| `quality` | `number` |  |
| `id` | `number` |  |
| `objectType` | `number` |  |

**Not in Blizzard's docs**

### GetLFGCompletionRewardItemLink

```lua
rewardItemLink = GetLFGCompletionRewardItemLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rewardItemLink` | `string` |  |

**Not in Blizzard's docs**

### GetLFGDeserterExpiration

```lua
ret1 = GetLFGDeserterExpiration()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetLFGDungeonEncounterInfo

```lua
GetLFGDungeonEncounterInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGDungeonInfo

```lua
name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficulty, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers, isRandomTimewalker, mapName, minGear, isScalingDungeon = GetLFGDungeonInfo(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `typeID` | `number` |  |
| `subtypeID` | `number` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `recLevel` | `number` |  |
| `minRecLevel` | `number` |  |
| `maxRecLevel` | `number` |  |
| `expansionLevel` | `number` |  |
| `groupID` | `number` |  |
| `textureFilename` | `number` |  |
| `difficulty` | `number` |  |
| `maxPlayers` | `number` |  |
| `description` | `string` |  |
| `isHoliday` | `boolean` |  |
| `bonusRepAmount` | `number` |  |
| `minPlayers` | `number` |  |
| `isRandomTimewalker` | `boolean` |  |
| `mapName` | `string` |  |
| `minGear` | `number` |  |
| `isScalingDungeon` | `boolean` |  |

**Not in Blizzard's docs**

### GetLFGDungeonNumEncounters

```lua
numEncounters, numCompleted = GetLFGDungeonNumEncounters(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `numEncounters` | `number` |  |
| `numCompleted` | `number` |  |

**Not in Blizzard's docs**

### GetLFGDungeonRewardCapBarInfo

```lua
GetLFGDungeonRewardCapBarInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGDungeonRewardCapInfo

```lua
currencyID, currencyQuantity, specificQuantity, specificLimit, overallQuantity, overallLimit, periodPurseQuantity, periodPurseLimit, purseQuantity, purseLimit, isWeekly = GetLFGDungeonRewardCapInfo(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `currencyQuantity` | `number` |  |
| `specificQuantity` | `number` |  |
| `specificLimit` | `number` |  |
| `overallQuantity` | `number` |  |
| `overallLimit` | `number` |  |
| `periodPurseQuantity` | `number` |  |
| `periodPurseLimit` | `number` |  |
| `purseQuantity` | `number` |  |
| `purseLimit` | `number` |  |
| `isWeekly` | `boolean` |  |

**Not in Blizzard's docs**

### GetLFGDungeonRewardInfo

```lua
name, texture, numItems, isBonusReward, rewardType, rewardID, quality = GetLFGDungeonRewardInfo(dungeonID, index)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `texture` | `number` |  |
| `numItems` | `number` |  |
| `isBonusReward` | `boolean` |  |
| `rewardType` | `number` |  |
| `rewardID` | `number` |  |
| `quality` | `number` |  |

**Not in Blizzard's docs**

### GetLFGDungeonRewardLink

```lua
GetLFGDungeonRewardLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGDungeonRewards

```lua
doneToday, moneyAmount, moneyVar, experienceGained, experienceVar, numRewards, spellID = GetLFGDungeonRewards(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `doneToday` | `number` |  |
| `moneyAmount` | `number` |  |
| `moneyVar` | `number` |  |
| `experienceGained` | `number` |  |
| `experienceVar` | `number` |  |
| `numRewards` | `number` |  |
| `spellID` | `number` |  |

**Not in Blizzard's docs**

### GetLFGDungeonShortageRewardInfo

```lua
GetLFGDungeonShortageRewardInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGDungeonShortageRewardLink

```lua
GetLFGDungeonShortageRewardLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGInfoServer

```lua
GetLFGInfoServer(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGInviteRoleAvailability

```lua
GetLFGInviteRoleAvailability(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGInviteRoleRestrictions

```lua
GetLFGInviteRoleRestrictions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGProposal

```lua
GetLFGProposal(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGProposalEncounter

```lua
GetLFGProposalEncounter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGProposalMember

```lua
GetLFGProposalMember(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGQueuedList

```lua
GetLFGQueuedList(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGQueueStats

```lua
GetLFGQueueStats(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGRandomCooldownExpiration

```lua
GetLFGRandomCooldownExpiration(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGRandomDungeonInfo

```lua
id, name = GetLFGRandomDungeonInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `string` |  |

**Not in Blizzard's docs**

### GetLFGReadyCheckUpdate

```lua
GetLFGReadyCheckUpdate(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGReadyCheckUpdateBattlegroundInfo

```lua
GetLFGReadyCheckUpdateBattlegroundInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGRoles

```lua
GetLFGRoles(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGRoleShortageRewards

```lua
eligible, forTank, forHealer, forDamage, itemCount, money, xp = GetLFGRoleShortageRewards(dungeonID, shortageIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |
| `shortageIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `eligible` | `number` |  |
| `forTank` | `number` |  |
| `forHealer` | `number` |  |
| `forDamage` | `number` |  |
| `itemCount` | `number` |  |
| `money` | `number` |  |
| `xp` | `number` |  |

**Not in Blizzard's docs**

### GetLFGRoleUpdate

```lua
GetLFGRoleUpdate(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGRoleUpdateBattlegroundInfo

```lua
GetLFGRoleUpdateBattlegroundInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGRoleUpdateMember

```lua
GetLFGRoleUpdateMember(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGRoleUpdateSlot

```lua
GetLFGRoleUpdateSlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFGSuspendedPlayers

```lua
GetLFGSuspendedPlayers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLFRChoiceOrder

```lua
ret1 = GetLFRChoiceOrder()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### GetLifesteal

```lua
result = GetLifesteal()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetLocale

```lua
localeName = GetLocale()
```

| Returns | Type | Notes |
|---|---|---|
| `localeName` | `cstring` |  |

System: [Locale](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocaleDocumentation.lua)

### GetLocalGameTime

```lua
hour, minute = GetLocalGameTime()
```

| Returns | Type | Notes |
|---|---|---|
| `hour` | `number` |  |
| `minute` | `number` |  |

System: [SystemTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemTimeDocumentation.lua)

### GetLooseMacroIcons

```lua
GetLooseMacroIcons(iconTable?)
```

| Argument | Type | Notes |
|---|---|---|
| `iconTable` | `table` | optional |

**Not in Blizzard's docs**

### GetLooseMacroItemIcons

```lua
GetLooseMacroItemIcons(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLootInfo

```lua
GetLootInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLootRollItemInfo

```lua
texture, name, count, quality, bindOnPickUp, canNeed, canGreed, canDisenchant, reasonNeed, reasonGreed, reasonDisenchant, deSkillRequired = GetLootRollItemInfo(rollID)
```

| Argument | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `texture` | `string` |  |
| `name` | `string` |  |
| `count` | `number` |  |
| `quality` | `number` |  |
| `bindOnPickUp` | `boolean` |  |
| `canNeed` | `boolean` |  |
| `canGreed` | `boolean` |  |
| `canDisenchant` | `boolean` |  |
| `reasonNeed` | `number` |  |
| `reasonGreed` | `number` |  |
| `reasonDisenchant` | `number` |  |
| `deSkillRequired` | `number` |  |

**Not in Blizzard's docs**

### GetLootRollItemLink

```lua
GetLootRollItemLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLootRollTimeLeft

```lua
GetLootRollTimeLeft(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLootSlotInfo

```lua
ret1, ret2, ret3, ret4, ret5, ret6, ret7, ret8, ret9 = GetLootSlotInfo(arg1)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `string` |  |
| `ret2` | `string` |  |
| `ret3` | `number` |  |
| `ret4` | `number` |  |
| `ret5` | `number` |  |
| `ret6` | `boolean` |  |
| `ret7` | `boolean` |  |
| `ret8` | `number` |  |
| `ret9` | `boolean` |  |

**Not in Blizzard's docs**

### GetLootSlotLink

```lua
GetLootSlotLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLootSlotType

```lua
slotType = GetLootSlotType(slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `slotIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `slotType` | `number` |  |

**Not in Blizzard's docs**

### GetLootSourceInfo

```lua
GetLootSourceInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetLootSpecialization

```lua
specializationID = GetLootSpecialization()
```

| Returns | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetLootThreshold

```lua
ret1 = GetLootThreshold()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetMacroBody

```lua
GetMacroBody(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMacroIcons

```lua
iconTable = GetMacroIcons(iconTable?)
```

| Argument | Type | Notes |
|---|---|---|
| `iconTable` | `table` | optional |

| Returns | Type | Notes |
|---|---|---|
| `iconTable` | `table` |  |

**Not in Blizzard's docs**

### GetMacroIndexByName

```lua
macroSlot = GetMacroIndexByName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `macroSlot` | `number` |  |

**Not in Blizzard's docs**

### GetMacroInfo

```lua
name, icon, body = GetMacroInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `number` |  |
| `body` | `string` |  |

**Not in Blizzard's docs**

### GetMacroItem

```lua
GetMacroItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMacroItemIcons

```lua
GetMacroItemIcons(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMacroSpell

```lua
GetMacroSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetManaRegen

```lua
baseManaRegen, castingManaRegen = GetManaRegen()
```

| Returns | Type | Notes |
|---|---|---|
| `baseManaRegen` | `number` |  |
| `castingManaRegen` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetManaRegenFromSpirit

```lua
powerRegen, combatPowerRegen = GetManaRegenFromSpirit()
```

| Returns | Type | Notes |
|---|---|---|
| `powerRegen` | `number` |  |
| `combatPowerRegen` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetMasterLootCandidate

```lua
candidate = GetMasterLootCandidate(slot, index)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `candidate` | `string` |  |

**Not in Blizzard's docs**

### GetMastery

```lua
result = GetMastery()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetMasteryEffect

```lua
masteryEffect, bonusCoefficient = GetMasteryEffect()
```

| Returns | Type | Notes |
|---|---|---|
| `masteryEffect` | `number` |  |
| `bonusCoefficient` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetMaxBattlefieldID

```lua
ret1 = GetMaxBattlefieldID()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetMaximumExpansionLevel

```lua
expansionLevel = GetMaximumExpansionLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetMaxLevelForExpansionLevel

```lua
maxLevel = GetMaxLevelForExpansionLevel(expansionLevel)
```

Maps an expansion level to a maximum character level for that expansion.

| Argument | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetMaxLevelForLatestExpansion

```lua
maxLevel = GetMaxLevelForLatestExpansion()
```

| Returns | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetMaxLevelForPlayerExpansion

```lua
maxLevel = GetMaxLevelForPlayerExpansion()
```

| Returns | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetMaxNumCUFProfiles

```lua
GetMaxNumCUFProfiles(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMaxPlayerLevel

```lua
maxPlayerLevel = GetMaxPlayerLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `maxPlayerLevel` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetMaxRenderScale

```lua
value = GetMaxRenderScale()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetMaxRewardCurrencies

```lua
maxRewardCurrencies = GetMaxRewardCurrencies()
```

| Returns | Type | Notes |
|---|---|---|
| `maxRewardCurrencies` | `number` |  |

**Not in Blizzard's docs**

### GetMaxTalentTier

```lua
GetMaxTalentTier(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMeleeHaste

```lua
result = GetMeleeHaste()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetMerchantFilter

```lua
currentFilter = GetMerchantFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `currentFilter` | `number` |  |

**Not in Blizzard's docs**

### GetMerchantItemCostInfo

```lua
GetMerchantItemCostInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMerchantItemCostItem

```lua
GetMerchantItemCostItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMerchantItemID

```lua
itemID = GetMerchantItemID(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

**Not in Blizzard's docs**

### GetMerchantItemLink

```lua
itemLink = GetMerchantItemLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |

**Not in Blizzard's docs**

### GetMerchantItemMaxStack

```lua
GetMerchantItemMaxStack(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMerchantNumItems

```lua
numMerchantItems = GetMerchantNumItems()
```

| Returns | Type | Notes |
|---|---|---|
| `numMerchantItems` | `number` |  |

**Not in Blizzard's docs**

### getmetatable

```lua
getmetatable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMinimapZoneText

```lua
text = GetMinimapZoneText()
```

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

System: [ZoneScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ZoneScriptDocumentation.lua)

### GetMinimumExpansionLevel

```lua
expansionLevel = GetMinimumExpansionLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetMinRenderScale

```lua
value = GetMinRenderScale()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetMirrorTimerInfo

```lua
name, startValue, maxValue, scale, paused, label, spellID = GetMirrorTimerInfo(timerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `timerIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `startValue` | `number` |  |
| `maxValue` | `number` |  |
| `scale` | `number` |  |
| `paused` | `number` |  |
| `label` | `cstring` |  |
| `spellID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [MirrorTimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MirrorTimerDocumentation.lua)

### GetMirrorTimerProgress

```lua
progress? = GetMirrorTimerProgress(timerName)
```

| Argument | Type | Notes |
|---|---|---|
| `timerName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `progress` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [MirrorTimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MirrorTimerDocumentation.lua)

### GetModifiedClick

```lua
GetModifiedClick(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetModifiedClickAction

```lua
GetModifiedClickAction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetModResilienceDamageReduction

```lua
result = GetModResilienceDamageReduction()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetMoney

```lua
result = GetMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetMonitorAspectRatio

```lua
GetMonitorAspectRatio(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMonitorCount

```lua
GetMonitorCount(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMonitorName

```lua
GetMonitorName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetMouseButtonClicked

```lua
buttonName = GetMouseButtonClicked()
```

| Returns | Type | Notes |
|---|---|---|
| `buttonName` | `cstring` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### GetMouseButtonName

```lua
buttonName = GetMouseButtonName(button)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` |  |

| Returns | Type | Notes |
|---|---|---|
| `buttonName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### GetMouseFoci

```lua
region = GetMouseFoci()
```

| Returns | Type | Notes |
|---|---|---|
| `region` | `table`&lt;`ScriptRegion`&gt; |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### GetMovieDownloadProgress

```lua
inProgress, downloaded, total = GetMovieDownloadProgress(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `inProgress` | `bool` |  |
| `downloaded` | `BigUInteger` |  |
| `total` | `BigUInteger` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Movie](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MovieDocumentation.lua)

### GetMultiCastTotemSpells

```lua
GetMultiCastTotemSpells(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNativeRealmID

```lua
nativeRealmID = GetNativeRealmID()
```

| Returns | Type | Notes |
|---|---|---|
| `nativeRealmID` | `number` |  |

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### GetNegativeCorruptionEffectInfo

```lua
corruptionEffects = GetNegativeCorruptionEffectInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `corruptionEffects` | `table`&lt;[`CorruptionEffectInfo`](types.md#corruptioneffectinfo)&gt; |  |

System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetNetIpTypes

```lua
ipTypes, ... = GetNetIpTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `ipTypes` | `ConnectionIptype` | repeats (stride index 1) |

Forever (wowless): `outstride=1` · System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### GetNetStats

```lua
in, out, latencyList, ... = GetNetStats()
```

| Returns | Type | Notes |
|---|---|---|
| `in` | `number` |  |
| `out` | `number` |  |
| `latencyList` | `number` | repeats (stride index 1) |

Forever (wowless): `outstride=1` · System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### GetNextAchievement

```lua
GetNextAchievement(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNextAvailableRaidTargetMarkerIndex

```lua
nextAvailableRaidTargetMarkerIndex = GetNextAvailableRaidTargetMarkerIndex(startIndex, reverseSearch, wrapSearch, treatDeadNonFriendlyAsAvailable)
```

| Argument | Type | Notes |
|---|---|---|
| `startIndex` | `luaIndex` |  |
| `reverseSearch` | `bool` | default `false` |
| `wrapSearch` | `bool` | default `false` |
| `treatDeadNonFriendlyAsAvailable` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `nextAvailableRaidTargetMarkerIndex` | `luaIndex` |  |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted` · System: [RaidMarkers](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkersDocumentation.lua)

### GetNextCompleatedTutorial

```lua
GetNextCompleatedTutorial(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNextPendingInviteConfirmation

```lua
firstInvite? = GetNextPendingInviteConfirmation()
```

| Returns | Type | Notes |
|---|---|---|
| `firstInvite` | `number` | nilable |

**Not in Blizzard's docs**

### GetNormalizedRealmName

```lua
result = GetNormalizedRealmName()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetNumActiveQuests

```lua
numActiveQuests = GetNumActiveQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `numActiveQuests` | `number` |  |

**Not in Blizzard's docs**

### GetNumArchaeologyRaces

```lua
ret1 = GetNumArchaeologyRaces()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumArenaOpponents

```lua
ret1 = GetNumArenaOpponents()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumArenaOpponentSpecs

```lua
ret1 = GetNumArenaOpponentSpecs()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumArtifactsByRace

```lua
ret1 = GetNumArtifactsByRace()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumAutoQuestPopUps

```lua
numAutoQuestPopUps = GetNumAutoQuestPopUps()
```

| Returns | Type | Notes |
|---|---|---|
| `numAutoQuestPopUps` | `number` |  |

**Not in Blizzard's docs**

### GetNumAvailableQuests

```lua
numAvailableQuests = GetNumAvailableQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `numAvailableQuests` | `number` |  |

**Not in Blizzard's docs**

### GetNumBattlefieldFlagPositions

```lua
ret1 = GetNumBattlefieldFlagPositions()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumBattlefieldScores

```lua
value = GetNumBattlefieldScores()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetNumBattlefieldVehicles

```lua
GetNumBattlefieldVehicles(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumBattlegroundTypes

```lua
ret1 = GetNumBattlegroundTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumBindings

```lua
ret1 = GetNumBindings()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumBuybackItems

```lua
numBuybackItems = GetNumBuybackItems()
```

| Returns | Type | Notes |
|---|---|---|
| `numBuybackItems` | `number` |  |

**Not in Blizzard's docs**

### GetNumChannelMembers

```lua
GetNumChannelMembers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumClasses

```lua
numClasses = GetNumClasses()
```

| Returns | Type | Notes |
|---|---|---|
| `numClasses` | `number` |  |

**Not in Blizzard's docs**

### GetNumCompanions

```lua
count = GetNumCompanions(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

**Not in Blizzard's docs**

### GetNumComparisonCompletedAchievements

```lua
GetNumComparisonCompletedAchievements(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumCompletedAchievements

```lua
numAchievements, numCompleted = GetNumCompletedAchievements(forGuild?)
```

| Argument | Type | Notes |
|---|---|---|
| `forGuild` | `boolean` | optional |

| Returns | Type | Notes |
|---|---|---|
| `numAchievements` | `number` |  |
| `numCompleted` | `number` |  |

**Not in Blizzard's docs**

### GetNumDeclensionSets

```lua
numDeclensionSets = GetNumDeclensionSets(name, gender?, namePartType?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `gender` | [`UnitSex`](types-2.md#enumunitsex) | optional |
| `namePartType` | [`NamePartType`](types.md#enumnameparttype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `numDeclensionSets` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### GetNumDisplayChannels

```lua
ret1 = GetNumDisplayChannels()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumDungeonForRandomSlot

```lua
GetNumDungeonForRandomSlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumExpansions

```lua
numExpansions = GetNumExpansions()
```

| Returns | Type | Notes |
|---|---|---|
| `numExpansions` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetNumFilteredAchievements

```lua
GetNumFilteredAchievements(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumFlexRaidDungeons

```lua
GetNumFlexRaidDungeons(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumFlyouts

```lua
GetNumFlyouts(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumGroupChannels

```lua
GetNumGroupChannels(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumGroupMembers

```lua
ret1 = GetNumGroupMembers()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildBankMoneyTransactions

```lua
value = GetNumGuildBankMoneyTransactions()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildBankTabs

```lua
ret1 = GetNumGuildBankTabs()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildBankTransactions

```lua
GetNumGuildBankTransactions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumGuildChallenges

```lua
numChallenges = GetNumGuildChallenges()
```

| Returns | Type | Notes |
|---|---|---|
| `numChallenges` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildEvents

```lua
numEvents = GetNumGuildEvents()
```

| Returns | Type | Notes |
|---|---|---|
| `numEvents` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildMembers

```lua
totalMembers, onlineMembers, onlineAndMobileMembers = GetNumGuildMembers()
```

| Returns | Type | Notes |
|---|---|---|
| `totalMembers` | `number` |  |
| `onlineMembers` | `number` |  |
| `onlineAndMobileMembers` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildNews

```lua
numNews = GetNumGuildNews()
```

| Returns | Type | Notes |
|---|---|---|
| `numNews` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildPerks

```lua
numGuildPerks = GetNumGuildPerks()
```

| Returns | Type | Notes |
|---|---|---|
| `numGuildPerks` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildRewards

```lua
numRewards = GetNumGuildRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `numRewards` | `number` |  |

**Not in Blizzard's docs**

### GetNumGuildTradeSkill

```lua
GetNumGuildTradeSkill(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumLanguages

```lua
ret1 = GetNumLanguages()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumLootItems

```lua
ret1 = GetNumLootItems()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumMacros

```lua
global, perChar = GetNumMacros()
```

| Returns | Type | Notes |
|---|---|---|
| `global` | `number` |  |
| `perChar` | `number` |  |

**Not in Blizzard's docs**

### GetNumMembersInRank

```lua
GetNumMembersInRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumModifiedClickActions

```lua
GetNumModifiedClickActions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumPetitionNames

```lua
value = GetNumPetitionNames()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetNumQuestChoices

```lua
numChoices = GetNumQuestChoices()
```

| Returns | Type | Notes |
|---|---|---|
| `numChoices` | `number` |  |

**Not in Blizzard's docs**

### GetNumQuestCurrencies

```lua
numQuestCurrencies = GetNumQuestCurrencies()
```

| Returns | Type | Notes |
|---|---|---|
| `numQuestCurrencies` | `number` |  |

**Not in Blizzard's docs**

### GetNumQuestItemDrops

```lua
GetNumQuestItemDrops(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumQuestItems

```lua
numRequiredItems = GetNumQuestItems()
```

| Returns | Type | Notes |
|---|---|---|
| `numRequiredItems` | `number` |  |

**Not in Blizzard's docs**

### GetNumQuestLeaderBoards

```lua
numObjectives = GetNumQuestLeaderBoards(questLogIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `numObjectives` | `number` |  |

**Not in Blizzard's docs**

### GetNumQuestLogChoices

```lua
ret1 = GetNumQuestLogChoices()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumQuestLogRewardFactions

```lua
GetNumQuestLogRewardFactions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumQuestLogRewards

```lua
ret1 = GetNumQuestLogRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumQuestLogTasks

```lua
GetNumQuestLogTasks(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumQuestRewards

```lua
numRewards = GetNumQuestRewards()
```

| Returns | Type | Notes |
|---|---|---|
| `numRewards` | `number` |  |

**Not in Blizzard's docs**

### GetNumRaidProfiles

```lua
GetNumRaidProfiles(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumRandomDungeons

```lua
value = GetNumRandomDungeons()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetNumRandomScenarios

```lua
value = GetNumRandomScenarios()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetNumRFDungeons

```lua
value = GetNumRFDungeons()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetNumRoutes

```lua
GetNumRoutes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumSavedInstances

```lua
ret1 = GetNumSavedInstances()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumSavedWorldBosses

```lua
numSavedWorldBosses = GetNumSavedWorldBosses()
```

| Returns | Type | Notes |
|---|---|---|
| `numSavedWorldBosses` | `number` |  |

**Not in Blizzard's docs**

### GetNumScenarios

```lua
GetNumScenarios(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumShapeshiftForms

```lua
ret1 = GetNumShapeshiftForms()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumSpecGroups

```lua
ret1 = GetNumSpecGroups()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumSpecializations

```lua
ret1 = GetNumSpecializations()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumSubgroupMembers

```lua
ret1 = GetNumSubgroupMembers()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetNumTitles

```lua
result = GetNumTitles()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [Title](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TitleDocumentation.lua)

### GetNumTotemSlots

```lua
numSlots = GetNumTotemSlots()
```

| Returns | Type | Notes |
|---|---|---|
| `numSlots` | `number` |  |

System: [Totem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TotemDocumentation.lua)

### GetNumTrainerServices

```lua
numServices = GetNumTrainerServices()
```

| Returns | Type | Notes |
|---|---|---|
| `numServices` | `number` |  |

**Not in Blizzard's docs**

### GetNumTreasurePickerItems

```lua
GetNumTreasurePickerItems(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumUnspentPvpTalents

```lua
GetNumUnspentPvpTalents(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetNumUnspentTalents

```lua
numUnspentTalents = GetNumUnspentTalents()
```

| Returns | Type | Notes |
|---|---|---|
| `numUnspentTalents` | `number` |  |

**Not in Blizzard's docs**

### GetNumWarGameTypes

```lua
GetNumWarGameTypes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetObjectiveText

```lua
GetObjectiveText(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetOffhandHitModifier

```lua
result = GetOffhandHitModifier()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetOptOutOfLoot

```lua
GetOptOutOfLoot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetOSLocale

```lua
localeName = GetOSLocale()
```

| Returns | Type | Notes |
|---|---|---|
| `localeName` | `cstring` |  |

System: [Locale](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocaleDocumentation.lua)

### GetOverrideAPBySpellPower

```lua
result = GetOverrideAPBySpellPower()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetOverrideSpellPowerByAP

```lua
result = GetOverrideSpellPowerByAP()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetParryChance

```lua
result = GetParryChance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetParryChanceFromAttribute

```lua
result = GetParryChanceFromAttribute()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPartyAssignment

```lua
GetPartyAssignment(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPartyLFGBackfillInfo

```lua
GetPartyLFGBackfillInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPartyLFGID

```lua
ret1 = GetPartyLFGID()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetPendingGlyphName

```lua
GetPendingGlyphName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPendingInviteConfirmations

```lua
GetPendingInviteConfirmations(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPersonalRatedInfo

```lua
rating, seasonBest, weeklyBest, seasonPlayed, seasonWon, weeklyPlayed, weeklyWon, lastWeeksBest, hasWon, pvpTier, ranking, teamSize = GetPersonalRatedInfo(bracketIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bracketIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `rating` | `number` |  |
| `seasonBest` | `number` |  |
| `weeklyBest` | `number` |  |
| `seasonPlayed` | `number` |  |
| `seasonWon` | `number` |  |
| `weeklyPlayed` | `number` |  |
| `weeklyWon` | `number` |  |
| `lastWeeksBest` | `number` |  |
| `hasWon` | `number` |  |
| `pvpTier` | `number` |  |
| `ranking` | `number` |  |
| `teamSize` | `number` |  |

**Not in Blizzard's docs**

### GetPetActionCooldown

```lua
GetPetActionCooldown(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPetActionInfo

```lua
GetPetActionInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPetActionSlotUsable

```lua
GetPetActionSlotUsable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPetActionsUsable

```lua
GetPetActionsUsable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPetCritChance

```lua
meleeCrit, spellCrit = GetPetCritChance()
```

| Returns | Type | Notes |
|---|---|---|
| `meleeCrit` | `number` |  |
| `spellCrit` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPetDodgeChance

```lua
result = GetPetDodgeChance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPetExperience

```lua
currXP, nextXP = GetPetExperience()
```

| Returns | Type | Notes |
|---|---|---|
| `currXP` | `number` |  |
| `nextXP` | `number` |  |

**Not in Blizzard's docs**

### GetPetHitChanceModifier

```lua
result = GetPetHitChanceModifier()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPetIcon

```lua
GetPetIcon(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPetitionInfo

```lua
petitionType, title, bodyText, maxSignatures, originatorName, isOriginator, minSignatures = GetPetitionInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `petitionType` | `string` |  |
| `title` | `string` |  |
| `bodyText` | `string` |  |
| `maxSignatures` | `number` |  |
| `originatorName` | `string` |  |
| `isOriginator` | `boolean` |  |
| `minSignatures` | `number` |  |

**Not in Blizzard's docs**

### GetPetitionNameInfo

```lua
name = GetPetitionNameInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

**Not in Blizzard's docs**

### GetPetMeleeHaste

```lua
result = GetPetMeleeHaste()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPetSpellBonusDamage

```lua
result = GetPetSpellBonusDamage()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPetSpellHitChanceModifier

```lua
result = GetPetSpellHitChanceModifier()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPetTimeRemaining

```lua
GetPetTimeRemaining(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPhysicalScreenSize

```lua
sizeX, sizeY = GetPhysicalScreenSize()
```

| Returns | Type | Notes |
|---|---|---|
| `sizeX` | `number` |  |
| `sizeY` | `number` |  |

System: [Screen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScreenDocumentation.lua)

### GetPlayerFacing

```lua
result? = GetPlayerFacing()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPlayerInfoByGUID

```lua
localizedClass, englishClass, localizedRace, englishRace, sex, name, realmName, level? = GetPlayerInfoByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `localizedClass` | `cstring` |  |
| `englishClass` | `cstring` |  |
| `localizedRace` | `cstring` |  |
| `englishRace` | `cstring` |  |
| `sex` | `number` |  |
| `name` | `string` |  |
| `realmName` | `cstring` |  |
| `level` | `number` | nilable |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPlayerTradeCurrency

```lua
GetPlayerTradeCurrency(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPlayerTradeMoney

```lua
ret1 = GetPlayerTradeMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetPossessInfo

```lua
GetPossessInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPowerRegen

```lua
basePowerRegen, castingPowerRegen = GetPowerRegen()
```

| Returns | Type | Notes |
|---|---|---|
| `basePowerRegen` | `number` |  |
| `castingPowerRegen` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPowerRegenForPowerType

```lua
basePowerRegen, castingPowerRegen = GetPowerRegenForPowerType(powerType)
```

| Argument | Type | Notes |
|---|---|---|
| `powerType` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `basePowerRegen` | `number` |  |
| `castingPowerRegen` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPrevCompleatedTutorial

```lua
GetPrevCompleatedTutorial(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPreviousAchievement

```lua
GetPreviousAchievement(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPreviousArenaSeason

```lua
GetPreviousArenaSeason(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPrimarySpecialization

```lua
GetPrimarySpecialization(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetProfessionInfo

```lua
GetProfessionInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetProfessions

```lua
prof1?, prof2?, archaeology?, fishing?, cooking? = GetProfessions()
```

| Returns | Type | Notes |
|---|---|---|
| `prof1` | `number` | nilable |
| `prof2` | `number` | nilable |
| `archaeology` | `number` | nilable |
| `fishing` | `number` | nilable |
| `cooking` | `number` | nilable |

**Not in Blizzard's docs**

### GetProgressText

```lua
progressText = GetProgressText()
```

| Returns | Type | Notes |
|---|---|---|
| `progressText` | `string` |  |

**Not in Blizzard's docs**

### GetPromotionRank

```lua
GetPromotionRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetProtocolTypes

```lua
protocolTypes, ... = GetProtocolTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `protocolTypes` | `ConnectionProtocol` | repeats (stride index 1) |

Forever (wowless): `outstride=1` · System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### GetPVPDesired

```lua
result = GetPVPDesired()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPVPGearStatRules

```lua
result = GetPVPGearStatRules()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPVPLifetimeStats

```lua
lifetimeHonorableKills, lifetimeMaxPVPRank = GetPVPLifetimeStats()
```

| Returns | Type | Notes |
|---|---|---|
| `lifetimeHonorableKills` | `number` |  |
| `lifetimeMaxPVPRank` | [`PvPRanks`](types.md#enumpvpranks) |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPvpPowerDamage

```lua
result = GetPvpPowerDamage()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPvpPowerHealing

```lua
result = GetPvpPowerHealing()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPVPRoles

```lua
ret1, ret2, ret3 = GetPVPRoles()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |
| `ret2` | `boolean` |  |
| `ret3` | `boolean` |  |

**Not in Blizzard's docs**

### GetPVPSessionStats

```lua
honorableKills, dishonorableKills = GetPVPSessionStats()
```

| Returns | Type | Notes |
|---|---|---|
| `honorableKills` | `number` |  |
| `dishonorableKills` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPvpTalentInfoByID

```lua
GetPvpTalentInfoByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPvpTalentInfoBySpecialization

```lua
GetPvpTalentInfoBySpecialization(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPvpTalentLink

```lua
GetPvpTalentLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetPVPTimer

```lua
result = GetPVPTimer()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetPVPYesterdayStats

```lua
honorableKills, dishonorableKills = GetPVPYesterdayStats()
```

| Returns | Type | Notes |
|---|---|---|
| `honorableKills` | `number` |  |
| `dishonorableKills` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetQuestBackgroundMaterial

```lua
GetQuestBackgroundMaterial(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestCurrencyID

```lua
currencyID = GetQuestCurrencyID(type, index)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `string` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

**Not in Blizzard's docs**

### GetQuestExpansion

```lua
GetQuestExpansion(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestFactionGroup

```lua
GetQuestFactionGroup(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestID

```lua
questID = GetQuestID()
```

| Returns | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

**Not in Blizzard's docs**

### GetQuestItemInfo

```lua
name, texture, count, quality, isUsable, itemID = GetQuestItemInfo(type, index)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `string` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `texture` | `string` |  |
| `count` | `number` |  |
| `quality` | `number` |  |
| `isUsable` | `oneornil` |  |
| `itemID` | `number` |  |

**Not in Blizzard's docs**

### GetQuestItemInfoLootType

```lua
lootType = GetQuestItemInfoLootType(questItemType, index)
```

| Argument | Type | Notes |
|---|---|---|
| `questItemType` | `string` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `lootType` | `number` |  |

**Not in Blizzard's docs**

### GetQuestItemLink

```lua
itemLink = GetQuestItemLink(type, index)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `string` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |

**Not in Blizzard's docs**

### GetQuestLink

```lua
GetQuestLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogChoiceInfo

```lua
name, texture, quantity, quality, isUsable, itemID = GetQuestLogChoiceInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `texture` | `number` |  |
| `quantity` | `number` |  |
| `quality` | `number` |  |
| `isUsable` | `boolean` |  |
| `itemID` | `number` |  |

**Not in Blizzard's docs**

### GetQuestLogChoiceInfoLootType

```lua
GetQuestLogChoiceInfoLootType(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogCompletionText

```lua
GetQuestLogCompletionText(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogCriteriaSpell

```lua
GetQuestLogCriteriaSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogItemDrop

```lua
GetQuestLogItemDrop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogItemLink

```lua
GetQuestLogItemLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogLeaderBoard

```lua
text, type, finished = GetQuestLogLeaderBoard(objectiveIndex, questLogIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `objectiveIndex` | `number` |  |
| `questLogIndex` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `type` | `string` |  |
| `finished` | `boolean` |  |

**Not in Blizzard's docs**

### GetQuestLogPortraitTurnIn

```lua
GetQuestLogPortraitTurnIn(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogQuestText

```lua
GetQuestLogQuestText(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogQuestType

```lua
GetQuestLogQuestType(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogRewardArtifactXP

```lua
GetQuestLogRewardArtifactXP(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogRewardFactionInfo

```lua
GetQuestLogRewardFactionInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogRewardHonor

```lua
value = GetQuestLogRewardHonor()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetQuestLogRewardInfo

```lua
name, texture, quantity, quality, isUsable, itemID = GetQuestLogRewardInfo(itemIndex, questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemIndex` | `number` |  |
| `questID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `texture` | `number` |  |
| `quantity` | `number` |  |
| `quality` | `number` |  |
| `isUsable` | `boolean` |  |
| `itemID` | `number` |  |

**Not in Blizzard's docs**

### GetQuestLogRewardMoney

```lua
ret1 = GetQuestLogRewardMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetQuestLogRewardSkillPoints

```lua
GetQuestLogRewardSkillPoints(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogRewardTitle

```lua
GetQuestLogRewardTitle(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogRewardXP

```lua
GetQuestLogRewardXP(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogSpecialItemCooldown

```lua
GetQuestLogSpecialItemCooldown(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogSpecialItemInfo

```lua
GetQuestLogSpecialItemInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestLogTimeLeft

```lua
ret1 = GetQuestLogTimeLeft()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetQuestMoneyToGet

```lua
money = GetQuestMoneyToGet()
```

| Returns | Type | Notes |
|---|---|---|
| `money` | `number` |  |

**Not in Blizzard's docs**

### GetQuestObjectiveInfo

```lua
GetQuestObjectiveInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestPOIBlobCount

```lua
GetQuestPOIBlobCount(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestPOILeaderBoard

```lua
GetQuestPOILeaderBoard(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestPOIs

```lua
GetQuestPOIs(poiTable?)
```

| Argument | Type | Notes |
|---|---|---|
| `poiTable` | `table` | optional |

**Not in Blizzard's docs**

### GetQuestPortraitGiver

```lua
GetQuestPortraitGiver(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestPortraitTurnIn

```lua
questPortrait, questPortraitText, questPortraitName = GetQuestPortraitTurnIn()
```

| Returns | Type | Notes |
|---|---|---|
| `questPortrait` | `number` |  |
| `questPortraitText` | `string` |  |
| `questPortraitName` | `string` |  |

**Not in Blizzard's docs**

### GetQuestProgressBarPercent

```lua
GetQuestProgressBarPercent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestResetTime

```lua
GetQuestResetTime(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestReward

```lua
GetQuestReward(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestSortIndex

```lua
GetQuestSortIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestText

```lua
GetQuestText(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetQuestUiMapID

```lua
GetQuestUiMapID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRaidDifficultyID

```lua
result? = GetRaidDifficultyID()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### GetRaidProfileFlattenedOptions

```lua
GetRaidProfileFlattenedOptions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRaidProfileName

```lua
GetRaidProfileName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRaidProfileOption

```lua
GetRaidProfileOption(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRaidProfileSavedPosition

```lua
GetRaidProfileSavedPosition(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRaidRosterInfo

```lua
name, rank, subgroup, level, class, fileName, zone, online, isDead, role, isML, combatRole = GetRaidRosterInfo(raidIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `raidIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `rank` | `number` |  |
| `subgroup` | `number` |  |
| `level` | `number` |  |
| `class` | `string` |  |
| `fileName` | `string` |  |
| `zone` | `string` |  |
| `online` | `oneornil` |  |
| `isDead` | `oneornil` |  |
| `role` | `string` |  |
| `isML` | `oneornil` |  |
| `combatRole` | `string` |  |

**Not in Blizzard's docs**

### GetRaidTargetIndex

```lua
result? = GetRaidTargetIndex(target)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `luaIndex` | nilable |

Flags: `SecretReturns` `SecretArguments=AllowedWhenUntainted` · System: [RaidMarkers](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkersDocumentation.lua)

### GetRandomDungeonBestChoice

```lua
bestChoice = GetRandomDungeonBestChoice()
```

| Returns | Type | Notes |
|---|---|---|
| `bestChoice` | `number` |  |

**Not in Blizzard's docs**

### GetRandomScenarioBestChoice

```lua
GetRandomScenarioBestChoice(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRandomScenarioInfo

```lua
id, name, typeID, subtype, minLevel, maxLevel = GetRandomScenarioInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `string` |  |
| `typeID` | `number` |  |
| `subtype` | `number` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |

**Not in Blizzard's docs**

### GetRangedAttackPowerForStat

```lua
result = GetRangedAttackPowerForStat(stat, value)
```

| Argument | Type | Notes |
|---|---|---|
| `stat` | `luaIndex` |  |
| `value` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRangedCritChance

```lua
result = GetRangedCritChance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRangedHaste

```lua
result, quiverHaste = GetRangedHaste()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |
| `quiverHaste` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRangedHitModifier

```lua
result = GetRangedHitModifier()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRatedBattleGroundInfo

```lua
GetRatedBattleGroundInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetReadyCheckStatus

```lua
readyCheckStatus? = GetReadyCheckStatus(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `unit` | optional |

| Returns | Type | Notes |
|---|---|---|
| `readyCheckStatus` | `string` | nilable |

**Not in Blizzard's docs**

### GetReadyCheckTimeLeft

```lua
GetReadyCheckTimeLeft(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRealmID

```lua
realmID = GetRealmID()
```

| Returns | Type | Notes |
|---|---|---|
| `realmID` | `number` |  |

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### GetRealmName

```lua
realmName = GetRealmName()
```

| Returns | Type | Notes |
|---|---|---|
| `realmName` | `cstring` |  |

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### GetRealZoneText

```lua
text = GetRealZoneText(mapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [ZoneScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ZoneScriptDocumentation.lua)

### GetReleaseTimeRemaining

```lua
result = GetReleaseTimeRemaining()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRepairAllCost

```lua
ret1 = GetRepairAllCost()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetResSicknessDuration

```lua
result? = GetResSicknessDuration()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | nilable |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRestrictedAccountData

```lua
maxLevel, maxMoney, professionCap = GetRestrictedAccountData()
```

| Returns | Type | Notes |
|---|---|---|
| `maxLevel` | `number` |  |
| `maxMoney` | `WOWMONEY` |  |
| `professionCap` | `number` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRestState

```lua
exhaustionID, name, factor = GetRestState()
```

| Returns | Type | Notes |
|---|---|---|
| `exhaustionID` | `number` |  |
| `name` | `cstring` |  |
| `factor` | `number` |  |

Flags: `MayReturnNothing` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRewardArtifactXP

```lua
artifactXP, artifactCategory = GetRewardArtifactXP()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactXP` | `number` |  |
| `artifactCategory` | `number` |  |

**Not in Blizzard's docs**

### GetRewardHonor

```lua
value = GetRewardHonor()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetRewardMoney

```lua
money = GetRewardMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `money` | `number` |  |

**Not in Blizzard's docs**

### GetRewardNumSkillUps

```lua
GetRewardNumSkillUps(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRewardPackArtifactPower

```lua
GetRewardPackArtifactPower(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRewardPackCurrencies

```lua
GetRewardPackCurrencies(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRewardPackItems

```lua
GetRewardPackItems(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRewardPackMoney

```lua
GetRewardPackMoney(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRewardPackTitle

```lua
GetRewardPackTitle(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRewardPackTitleName

```lua
GetRewardPackTitleName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRewardSkillLineID

```lua
GetRewardSkillLineID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRewardSkillPoints

```lua
skillName, skillIcon, skillPoints = GetRewardSkillPoints()
```

| Returns | Type | Notes |
|---|---|---|
| `skillName` | `string` |  |
| `skillIcon` | `number` |  |
| `skillPoints` | `number` |  |

**Not in Blizzard's docs**

### GetRewardText

```lua
rewardText = GetRewardText()
```

| Returns | Type | Notes |
|---|---|---|
| `rewardText` | `string` |  |

**Not in Blizzard's docs**

### GetRewardTitle

```lua
playerTitle = GetRewardTitle()
```

| Returns | Type | Notes |
|---|---|---|
| `playerTitle` | `string` |  |

**Not in Blizzard's docs**

### GetRewardXP

```lua
xp = GetRewardXP()
```

| Returns | Type | Notes |
|---|---|---|
| `xp` | `number` |  |

**Not in Blizzard's docs**

### GetRFDungeonInfo

```lua
id, name, typeID, subtype, minLevel, maxLevel = GetRFDungeonInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `string` |  |
| `typeID` | `number` |  |
| `subtype` | `number` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |

**Not in Blizzard's docs**

### GetRuneCooldown

```lua
startTime, duration, isRuneReady = GetRuneCooldown(runeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `runeIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `isRuneReady` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRuneCount

```lua
result = GetRuneCount(runeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `runeIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetRunningMacro

```lua
GetRunningMacro(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetRunningMacroButton

```lua
GetRunningMacroButton(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSavedInstanceChatLink

```lua
link = GetSavedInstanceChatLink()
```

| Returns | Type | Notes |
|---|---|---|
| `link` | `string` |  |

**Not in Blizzard's docs**

### GetSavedInstanceEncounterInfo

```lua
GetSavedInstanceEncounterInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSavedInstanceInfo

```lua
ret1, ret2, ret3, ret4, ret5, ret6, ret7, ret8, ret9, ret10, ret11, ret12, ret13 = GetSavedInstanceInfo(arg1)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `string` |  |
| `ret2` | `number` |  |
| `ret3` | `number` |  |
| `ret4` | `number` |  |
| `ret5` | `boolean` |  |
| `ret6` | `boolean` |  |
| `ret7` | `number` |  |
| `ret8` | `boolean` |  |
| `ret9` | `number` |  |
| `ret10` | `string` |  |
| `ret11` | `number` |  |
| `ret12` | `number` |  |
| `ret13` | `boolean` |  |

**Not in Blizzard's docs**

### GetSavedWorldBossInfo

```lua
name, worldBossID, reset = GetSavedWorldBossInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `worldBossID` | `number` |  |
| `reset` | `number` |  |

**Not in Blizzard's docs**

### GetScenariosChoiceOrder

```lua
allScenarios = GetScenariosChoiceOrder(allScenarios?)
```

| Argument | Type | Notes |
|---|---|---|
| `allScenarios` | `table` | optional |

| Returns | Type | Notes |
|---|---|---|
| `allScenarios` | `table` |  |

**Not in Blizzard's docs**

### GetScreenDPIScale

```lua
scale = GetScreenDPIScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

System: [Screen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScreenDocumentation.lua)

### GetScreenHeight

```lua
height = GetScreenHeight()
```

| Returns | Type | Notes |
|---|---|---|
| `height` | `number` |  |

System: [Screen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScreenDocumentation.lua)

### GetScreenWidth

```lua
width = GetScreenWidth()
```

| Returns | Type | Notes |
|---|---|---|
| `width` | `number` |  |

System: [Screen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScreenDocumentation.lua)

### GetScriptBucketThrottleLimits

```lua
limits = GetScriptBucketThrottleLimits()
```

| Returns | Type | Notes |
|---|---|---|
| `limits` | [`ScriptBucketThrottleLimits`](types-2.md#scriptbucketthrottlelimits) |  |

System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### GetScriptCPUUsage

```lua
result = GetScriptCPUUsage()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

System: [PerformanceScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerformanceDocumentation.lua)

### GetSecondsUntilParentalControlsKick

```lua
remaining? = GetSecondsUntilParentalControlsKick()
```

| Returns | Type | Notes |
|---|---|---|
| `remaining` | `number` | nilable |

System: [ParentalControls](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ParentalControlsDocumentation.lua)

### GetSelectedArtifactInfo

```lua
GetSelectedArtifactInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSelectedDisplayChannel

```lua
GetSelectedDisplayChannel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSelectedWarGameType

```lua
GetSelectedWarGameType(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSendMailCOD

```lua
GetSendMailCOD(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSendMailItem

```lua
GetSendMailItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSendMailItemLink

```lua
GetSendMailItemLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSendMailMoney

```lua
GetSendMailMoney(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSendMailPrice

```lua
ret1 = GetSendMailPrice()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetServerExpansionLevel

```lua
serverExpansionLevel = GetServerExpansionLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `serverExpansionLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetServerTime

```lua
time = GetServerTime()
```

| Returns | Type | Notes |
|---|---|---|
| `time` | `number` |  |

System: [SystemTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemTimeDocumentation.lua)

### GetSessionTime

```lua
time = GetSessionTime()
```

| Returns | Type | Notes |
|---|---|---|
| `time` | `number` |  |

System: [SystemTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemTimeDocumentation.lua)

### GetShapeshiftForm

```lua
ret1 = GetShapeshiftForm(arg1?)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `boolean` | optional |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetShapeshiftFormCooldown

```lua
GetShapeshiftFormCooldown(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetShapeshiftFormID

```lua
index = GetShapeshiftFormID()
```

| Returns | Type | Notes |
|---|---|---|
| `index` | `number` |  |

**Not in Blizzard's docs**

### GetShapeshiftFormInfo

```lua
GetShapeshiftFormInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSheathState

```lua
result? = GetSheathState()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetShieldBlock

```lua
result = GetShieldBlock()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSoundEntryCount

```lua
GetSoundEntryCount(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSourceLocation

```lua
location = GetSourceLocation()
```

| Returns | Type | Notes |
|---|---|---|
| `location` | `string` |  |

Flags: `MayReturnNothing` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### GetSpecializationInfoByID

```lua
id, name, description, texture, role, classFile, className = GetSpecializationInfoByID(specID, gender)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `gender` | `gender` |  |

| Returns | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `string` |  |
| `description` | `string` |  |
| `texture` | `number` |  |
| `role` | `string` |  |
| `classFile` | `string` |  |
| `className` | `string` |  |

**Not in Blizzard's docs** · Forever (wowless): `mayreturnnothing`

### GetSpecializationInfoForClassID

```lua
id, name, description, icon, role, recommended, allowedForBoost, masterySpell1?, masterySpell2? = GetSpecializationInfoForClassID(classID, index, gender?)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `index` | `luaIndex` |  |
| `gender` | [`UnitSex`](types-2.md#enumunitsex) | optional |

| Returns | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `icon` | `fileID` |  |
| `role` | `cstring` |  |
| `recommended` | `bool` |  |
| `allowedForBoost` | `bool` |  |
| `masterySpell1` | `number` | nilable |
| `masterySpell2` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `mayreturnnothing` · System: [SpecializationShared](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationSharedDocumentation.lua)

### GetSpecializationInfoForSpecID

```lua
id, name, description, icon, role, recommended, allowedForBoost, masterySpell1?, masterySpell2? = GetSpecializationInfoForSpecID(specID, gender?)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `gender` | [`UnitSex`](types-2.md#enumunitsex) | optional |

| Returns | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `icon` | `fileID` |  |
| `role` | `cstring` |  |
| `recommended` | `bool` |  |
| `allowedForBoost` | `bool` |  |
| `masterySpell1` | `number` | nilable |
| `masterySpell2` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [SpecializationShared](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationSharedDocumentation.lua)

### GetSpecializationNameForSpecID

```lua
name? = GetSpecializationNameForSpecID(specID, gender?)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `gender` | [`UnitSex`](types-2.md#enumunitsex) | optional |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [SpecializationShared](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationSharedDocumentation.lua)

### GetSpecializationRole

```lua
role = GetSpecializationRole(spec)
```

| Argument | Type | Notes |
|---|---|---|
| `spec` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `role` | `string` |  |

**Not in Blizzard's docs**

### GetSpecializationRoleByID

```lua
GetSpecializationRoleByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSpecializationRoleEnum

```lua
GetSpecializationRoleEnum(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSpecializationRoleEnumByID

```lua
GetSpecializationRoleEnumByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSpecializationSpells

```lua
GetSpecializationSpells(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSpecializationSystem

```lua
system = GetSpecializationSystem()
```

| Returns | Type | Notes |
|---|---|---|
| `system` | [`SpecializationSystem`](types-2.md#enumspecializationsystem) |  |

System: [SpecializationShared](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationSharedDocumentation.lua)

### GetSpecsForSpell

```lua
GetSpecsForSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSpeed

```lua
result = GetSpeed()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSpellBaseCooldown

```lua
GetSpellBaseCooldown(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetSpellBonusDamage

```lua
result? = GetSpellBonusDamage(school)
```

| Argument | Type | Notes |
|---|---|---|
| `school` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSpellBonusHealing

```lua
result = GetSpellBonusHealing()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSpellConfirmationPromptsInfo

```lua
ret1 = GetSpellConfirmationPromptsInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### GetSpellCritChance

```lua
result = GetSpellCritChance()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSpellCritChanceFromStat

```lua
spellCritChance = GetSpellCritChanceFromStat(stat, value)
```

| Argument | Type | Notes |
|---|---|---|
| `stat` | `luaIndex` |  |
| `value` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `spellCritChance` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSpellHitModifier

```lua
result = GetSpellHitModifier()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSpellPenetration

```lua
result = GetSpellPenetration()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSpellsForCharacterUpgradeTier

```lua
GetSpellsForCharacterUpgradeTier(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetStatistic

```lua
GetStatistic(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetStatisticsCategoryList

```lua
GetStatisticsCategoryList(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetStringFromModifiers

```lua
modifierString = GetStringFromModifiers(modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `modifiers` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `modifierString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### GetSturdiness

```lua
result = GetSturdiness()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetSubZoneText

```lua
text = GetSubZoneText()
```

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

System: [ZoneScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ZoneScriptDocumentation.lua)

### GetSuggestedGroupSize

```lua
GetSuggestedGroupSize(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTabardCreationCost

```lua
ret1 = GetTabardCreationCost()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GetTabardInfo

```lua
GetTabardInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTalentInfoByID

```lua
GetTalentInfoByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTalentInfoBySpecialization

```lua
talentID, name, texture, selected, available, spellID, unknown?, row, column, known, grantedByAura = GetTalentInfoBySpecialization(specIndex, tier, column)
```

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `number` |  |
| `tier` | `number` |  |
| `column` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `name` | `string` |  |
| `texture` | `number` |  |
| `selected` | `boolean` |  |
| `available` | `boolean` |  |
| `spellID` | `number` |  |
| `unknown` | `unknown` | nilable |
| `row` | `number` |  |
| `column` | `number` |  |
| `known` | `boolean` |  |
| `grantedByAura` | `boolean` |  |

**Not in Blizzard's docs**

### GetTalentLink

```lua
GetTalentLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTalentTierInfo

```lua
GetTalentTierInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTargetTradeCurrency

```lua
GetTargetTradeCurrency(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTargetTradeMoney

```lua
money = GetTargetTradeMoney()
```

| Returns | Type | Notes |
|---|---|---|
| `money` | `number` |  |

**Not in Blizzard's docs**

### GetTaskInfo

```lua
GetTaskInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTaskPOIs

```lua
GetTaskPOIs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTasksTable

```lua
ret1 = GetTasksTable()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### GetTaxiBenchmarkMode

```lua
result = GetTaxiBenchmarkMode()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetTaxiMapID

```lua
GetTaxiMapID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetText

```lua
text = GetText(token, gender?, ordinal?)
```

| Argument | Type | Notes |
|---|---|---|
| `token` | `string` |  |
| `gender` | `number` | optional |
| `ordinal` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `text` | `string` |  |

**Not in Blizzard's docs**

### GetTextureMetatable

```lua
metatable = GetTextureMetatable()
```

| Returns | Type | Notes |
|---|---|---|
| `metatable` | `table` |  |

**Not in Blizzard's docs**

### GetThreatStatusColor

```lua
colorR, colorG, colorB = GetThreatStatusColor(gameErrorIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `gameErrorIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Threat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ThreatDocumentation.lua)

### GetTickTime

```lua
time = GetTickTime()
```

| Returns | Type | Notes |
|---|---|---|
| `time` | `number` |  |

System: [SystemTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemTimeDocumentation.lua)

### GetTime

```lua
time = GetTime()
```

| Returns | Type | Notes |
|---|---|---|
| `time` | `number` |  |

System: [SystemTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemTimeDocumentation.lua)

### GetTimePreciseSec

```lua
time = GetTimePreciseSec()
```

| Returns | Type | Notes |
|---|---|---|
| `time` | `number` |  |

System: [Os](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/OsDocumentation.lua)

### GetTitleName

```lua
titleString, playerTitle = GetTitleName(titleMaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `titleMaskID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `titleString` | `string` |  |
| `playerTitle` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Title](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TitleDocumentation.lua)

### GetTitleText

```lua
titleText = GetTitleText()
```

| Returns | Type | Notes |
|---|---|---|
| `titleText` | `string` |  |

**Not in Blizzard's docs**

### GetTotalAchievementPoints

```lua
points = GetTotalAchievementPoints()
```

| Returns | Type | Notes |
|---|---|---|
| `points` | `number` |  |

**Not in Blizzard's docs**

### GetTotemCannotDismiss

```lua
cannotDismiss? = GetTotemCannotDismiss(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `cannotDismiss` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Totem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TotemDocumentation.lua)

### GetTotemDuration

```lua
duration = GetTotemDuration(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Totem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TotemDocumentation.lua)

### GetTotemInfo

```lua
haveTotem, totemName, startTime, duration, icon, modRate, spellID = GetTotemInfo(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `haveTotem` | `bool` |  |
| `totemName` | `cstring` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `icon` | `fileID` |  |
| `modRate` | `number` |  |
| `spellID` | `number` |  |

Flags: `MayReturnNothing` `SecretWhenTotemSlotSecret` `SecretArguments=AllowedWhenUntainted` · System: [Totem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TotemDocumentation.lua)

### GetTotemTimeLeft

```lua
timeLeft? = GetTotemTimeLeft(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `timeLeft` | `number` | nilable |

Flags: `SecretWhenTotemSlotSecret` `SecretArguments=AllowedWhenUntainted` · System: [Totem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TotemDocumentation.lua)

### GetTradePlayerItemInfo

```lua
name, texture, numItems, quality, enchantment?, canLoseTransmog, isBound, itemID = GetTradePlayerItemInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `texture` | `number` |  |
| `numItems` | `number` |  |
| `quality` | `number` |  |
| `enchantment` | `string` | nilable |
| `canLoseTransmog` | `boolean` |  |
| `isBound` | `boolean` |  |
| `itemID` | `number` |  |

**Not in Blizzard's docs**

### GetTradePlayerItemLink

```lua
itemLink = GetTradePlayerItemLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |

**Not in Blizzard's docs**

### GetTradeTargetItemInfo

```lua
name, texture, numItems, quality, isUsable, enchantment?, itemID = GetTradeTargetItemInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `texture` | `number` |  |
| `numItems` | `number` |  |
| `quality` | `number` |  |
| `isUsable` | `boolean` |  |
| `enchantment` | `string` | nilable |
| `itemID` | `number` |  |

**Not in Blizzard's docs**

### GetTradeTargetItemLink

```lua
itemLink = GetTradeTargetItemLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |

**Not in Blizzard's docs**

### GetTrainerGreetingText

```lua
value = GetTrainerGreetingText()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `string` |  |

**Not in Blizzard's docs**

### GetTrainerSelectionIndex

```lua
value = GetTrainerSelectionIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### GetTrainerServiceAbilityReq

```lua
ability, hasReq = GetTrainerServiceAbilityReq(skillIndex, index)
```

| Argument | Type | Notes |
|---|---|---|
| `skillIndex` | `number` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ability` | `number` |  |
| `hasReq` | `boolean` |  |

**Not in Blizzard's docs**

### GetTrainerServiceCost

```lua
money, isProfession = GetTrainerServiceCost(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `money` | `number` |  |
| `isProfession` | `boolean` |  |

**Not in Blizzard's docs**

### GetTrainerServiceDescription

```lua
GetTrainerServiceDescription(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTrainerServiceIcon

```lua
GetTrainerServiceIcon(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTrainerServiceInfo

```lua
name, rank, category, expanded = GetTrainerServiceInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `rank` | `string` |  |
| `category` | `string` |  |
| `expanded` | `oneornil` |  |

**Not in Blizzard's docs**

### GetTrainerServiceItemLink

```lua
GetTrainerServiceItemLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTrainerServiceLevelReq

```lua
GetTrainerServiceLevelReq(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTrainerServiceNumAbilityReq

```lua
numRequirements = GetTrainerServiceNumAbilityReq(skillIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `skillIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `numRequirements` | `number` |  |

**Not in Blizzard's docs**

### GetTrainerServiceSkillLine

```lua
GetTrainerServiceSkillLine(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTrainerServiceSkillReq

```lua
GetTrainerServiceSkillReq(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTrainerServiceStepIndex

```lua
value? = GetTrainerServiceStepIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` | nilable |

**Not in Blizzard's docs**

### GetTrainerServiceTypeFilter

```lua
GetTrainerServiceTypeFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTrainerTradeskillRankValues

```lua
rank, maxRank, rankModifier = GetTrainerTradeskillRankValues()
```

| Returns | Type | Notes |
|---|---|---|
| `rank` | `number` |  |
| `maxRank` | `number` |  |
| `rankModifier` | `number` |  |

**Not in Blizzard's docs**

### GetTreasurePickerItemInfo

```lua
GetTreasurePickerItemInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetTutorialsEnabled

```lua
ret1 = GetTutorialsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### GetUICameraInfo

```lua
posX, posY, posZ, lookAtX, lookAtY, lookAtZ, animID, animVariation, animFrame, useModelCenter = GetUICameraInfo(uiCameraID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiCameraID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `posX` | `number` |  |
| `posY` | `number` |  |
| `posZ` | `number` |  |
| `lookAtX` | `number` |  |
| `lookAtY` | `number` |  |
| `lookAtZ` | `number` |  |
| `animID` | `number` |  |
| `animVariation` | `number` |  |
| `animFrame` | `number` |  |
| `useModelCenter` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Camera](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CameraDocumentation.lua)

### GetUnitChargedPowerPoints

```lua
pointIndices = GetUnitChargedPowerPoints(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `pointIndices` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretWhenUnitPowerRestricted` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitEmpowerHoldAtMaxTime

```lua
holdAtMaxTime = GetUnitEmpowerHoldAtMaxTime(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `holdAtMaxTime` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitEmpowerMinHoldTime

```lua
minHoldTime = GetUnitEmpowerMinHoldTime(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `minHoldTime` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitEmpowerStageDuration

```lua
duration = GetUnitEmpowerStageDuration(unit, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `number` |  |

Flags: `SecretWhenUnitSpellCastRestricted` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitHealthModifier

```lua
result = GetUnitHealthModifier(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitMaxHealthModifier

```lua
result = GetUnitMaxHealthModifier(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitPowerBarInfo

```lua
info = GetUnitPowerBarInfo(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`UnitPowerBarInfo`](types-2.md#unitpowerbarinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitPowerBarInfoByID

```lua
info = GetUnitPowerBarInfoByID(barID)
```

| Argument | Type | Notes |
|---|---|---|
| `barID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`UnitPowerBarInfo`](types-2.md#unitpowerbarinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitPowerBarStrings

```lua
name?, tooltip?, cost? = GetUnitPowerBarStrings(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` | nilable |
| `tooltip` | `cstring` | nilable |
| `cost` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitPowerBarStringsByID

```lua
name?, tooltip?, cost? = GetUnitPowerBarStringsByID(barID)
```

| Argument | Type | Notes |
|---|---|---|
| `barID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` | nilable |
| `tooltip` | `cstring` | nilable |
| `cost` | `cstring` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitPowerBarTextureInfo

```lua
texture, colorR, colorG, colorB, colorA = GetUnitPowerBarTextureInfo(unitToken, textureIndex, timerIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `textureIndex` | `luaIndex` |  |
| `timerIndex` | `luaIndex` | optional |

| Returns | Type | Notes |
|---|---|---|
| `texture` | `fileID` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitPowerBarTextureInfoByID

```lua
texture, colorR, colorG, colorB, colorA = GetUnitPowerBarTextureInfoByID(barID, textureIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `barID` | `number` |  |
| `textureIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `texture` | `fileID` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitPowerModifier

```lua
result = GetUnitPowerModifier(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitSpeed

```lua
currentSpeed, runSpeed, flightSpeed, swimSpeed = GetUnitSpeed(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `currentSpeed` | `number` |  |
| `runSpeed` | `number` |  |
| `flightSpeed` | `number` |  |
| `swimSpeed` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUnitTotalModifiedMaxHealthPercent

```lua
result = GetUnitTotalModifiedMaxHealthPercent(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetUpgradeExpansionLevel

```lua
upgradeExpansionLevel = GetUpgradeExpansionLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `upgradeExpansionLevel` | `number` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### GetVehicleUIIndicator

```lua
backgroundTextureID, numSeatIndicators = GetVehicleUIIndicator(vehicleIndicatorID)
```

| Argument | Type | Notes |
|---|---|---|
| `vehicleIndicatorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `backgroundTextureID` | `fileID` |  |
| `numSeatIndicators` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetVehicleUIIndicatorSeat

```lua
virtualSeatIndex, xPos, yPos = GetVehicleUIIndicatorSeat(vehicleIndicatorID, indicatorSeatIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `vehicleIndicatorID` | `number` |  |
| `indicatorSeatIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `virtualSeatIndex` | `number` |  |
| `xPos` | `number` |  |
| `yPos` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### GetVersatilityBonus

```lua
result = GetVersatilityBonus(combatRating)
```

| Argument | Type | Notes |
|---|---|---|
| `combatRating` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretWhenUnitStatsRestricted` `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetVideoCaps

```lua
GetVideoCaps(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetWarGameQueueStatus

```lua
GetWarGameQueueStatus(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetWarGameTypeInfo

```lua
GetWarGameTypeInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetWebTicket

```lua
GetWebTicket(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetWorldElapsedTime

```lua
GetWorldElapsedTime(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetWorldElapsedTimers

```lua
GetWorldElapsedTimers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetWorldMapActionButtonSpellInfo

```lua
GetWorldMapActionButtonSpellInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetWorldPVPQueueStatus

```lua
GetWorldPVPQueueStatus(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GetXPExhaustion

```lua
result? = GetXPExhaustion()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` | nilable |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### GetZoneText

```lua
text = GetZoneText()
```

| Returns | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

System: [ZoneScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ZoneScriptDocumentation.lua)

### GiveMasterLoot

```lua
GiveMasterLoot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMEuropaBugsEnabled

```lua
GMEuropaBugsEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMEuropaComplaintsEnabled

```lua
GMEuropaComplaintsEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMEuropaSuggestionsEnabled

```lua
GMEuropaSuggestionsEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMEuropaTicketsEnabled

```lua
GMEuropaTicketsEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMItemRestorationButtonEnabled

```lua
GMItemRestorationButtonEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMQuickTicketSystemEnabled

```lua
GMQuickTicketSystemEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMQuickTicketSystemThrottled

```lua
GMQuickTicketSystemThrottled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMReportLag

```lua
GMReportLag(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMRequestPlayerInfo

```lua
GMRequestPlayerInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMResponseResolve

```lua
GMResponseResolve(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMSurveyAnswer

```lua
GMSurveyAnswer(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMSurveyAnswerSubmit

```lua
GMSurveyAnswerSubmit(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMSurveyCommentSubmit

```lua
GMSurveyCommentSubmit(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMSurveyNumAnswers

```lua
GMSurveyNumAnswers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMSurveyQuestion

```lua
GMSurveyQuestion(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GMSurveySubmit

```lua
GMSurveySubmit(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GroupHasOfflineMember

```lua
GroupHasOfflineMember(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlAddRank

```lua
GuildControlAddRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlDelRank

```lua
GuildControlDelRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlGetAllowedShifts

```lua
GuildControlGetAllowedShifts(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlGetNumRanks

```lua
ret1 = GuildControlGetNumRanks()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### GuildControlGetRank

```lua
GuildControlGetRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlGetRankName

```lua
value = GuildControlGetRankName(rank)
```

| Argument | Type | Notes |
|---|---|---|
| `rank` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `string` |  |

**Not in Blizzard's docs**

### GuildControlSaveRank

```lua
GuildControlSaveRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlSetRank

```lua
GuildControlSetRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlSetRankFlag

```lua
GuildControlSetRankFlag(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlShiftRankDown

```lua
GuildControlShiftRankDown(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildControlShiftRankUp

```lua
GuildControlShiftRankUp(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildInfo

```lua
GuildInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildMasterAbsent

```lua
GuildMasterAbsent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildNewsSetSticky

```lua
GuildNewsSetSticky(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### GuildNewsSort

```lua
GuildNewsSort(unknown)
```

| Argument | Type | Notes |
|---|---|---|
| `unknown` | `number` |  |

**Not in Blizzard's docs**

### HandleAtlasMemberCommand

```lua
HandleAtlasMemberCommand(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### hasanysecretvalues

```lua
isAnyValueSecret = hasanysecretvalues(values, ...)
```

Returns true if a supplied value is a secret value.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `isAnyValueSecret` | `bool` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### HasAPEffectsSpellPower

```lua
result = HasAPEffectsSpellPower()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### HasArtifactEquipped

```lua
ret1 = HasArtifactEquipped()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `oneornil` |  |

**Not in Blizzard's docs**

### HasAttachedGlyph

```lua
HasAttachedGlyph(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### HasCompletedAnyAchievement

```lua
HasCompletedAnyAchievement(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### HasDualWieldPenalty

```lua
result = HasDualWieldPenalty()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### HasFullControl

```lua
result = HasFullControl()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### HasIgnoreDualWieldWeapon

```lua
result = HasIgnoreDualWieldWeapon()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### HasInboxItem

```lua
HasInboxItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### HasKey

```lua
hasKey = HasKey()
```

| Returns | Type | Notes |
|---|---|---|
| `hasKey` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### HasLFGRestrictions

```lua
HasLFGRestrictions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### HasLoadedCUFProfiles

```lua
ret1 = HasLoadedCUFProfiles()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### HasLootSpecializations

```lua
hasLootSpecializations = HasLootSpecializations()
```

| Returns | Type | Notes |
|---|---|---|
| `hasLootSpecializations` | `bool` |  |

System: [SpecializationShared](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpecializationSharedDocumentation.lua)

### HasNewMail

```lua
value = HasNewMail()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### HasNoReleaseAura

```lua
hasCannotReleaseEffect, longestDuration, hasUntilCancelledDuration = HasNoReleaseAura()
```

| Returns | Type | Notes |
|---|---|---|
| `hasCannotReleaseEffect` | `bool` |  |
| `longestDuration` | `number` |  |
| `hasUntilCancelledDuration` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### HasPendingGlyphCast

```lua
HasPendingGlyphCast(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### HasPetUI

```lua
HasPetUI(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### HasSendMailItem

```lua
value = HasSendMailItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### HasSPEffectsAttackPower

```lua
result = HasSPEffectsAttackPower()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### HasWandEquipped

```lua
HasWandEquipped(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### HaveQuestData

```lua
value = HaveQuestData(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### HaveQuestRewardData

```lua
value = HaveQuestRewardData(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### HearthAndResurrectFromArea

```lua
HearthAndResurrectFromArea(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### HideRepairCursor

```lua
HideRepairCursor(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### hooksecurefunc

```lua
hooksecurefunc(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### import

```lua
import(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### InboxItemCanDelete

```lua
value = InboxItemCanDelete(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### InCinematic

```lua
inCinematic = InCinematic()
```

| Returns | Type | Notes |
|---|---|---|
| `inCinematic` | `bool` |  |

System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### InCombatLockdown

```lua
inCombatLockdown = InCombatLockdown()
```

| Returns | Type | Notes |
|---|---|---|
| `inCombatLockdown` | `bool` |  |

System: [RestrictedActions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsDocumentation.lua)

### InGuildParty

```lua
inGroup, numGuildPresent, numGuildRequired, xpMultiplier = InGuildParty()
```

| Returns | Type | Notes |
|---|---|---|
| `inGroup` | `boolean` |  |
| `numGuildPresent` | `number` |  |
| `numGuildRequired` | `number` |  |
| `xpMultiplier` | `number` |  |

**Not in Blizzard's docs**

### InitiateRolePoll

```lua
result = InitiateRolePoll()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [UnitRole](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitRoleDocumentation.lua)

### InitiateTrade

```lua
InitiateTrade(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### InRepairMode

```lua
InRepairMode(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ipairs

```lua
ipairs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### Is64BitClient

```lua
is64Bit = Is64BitClient()
```

| Returns | Type | Notes |
|---|---|---|
| `is64Bit` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsAccountSecured

```lua
result = IsAccountSecured()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsAchievementEligible

```lua
IsAchievementEligible(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsActiveBattlefieldArena

```lua
IsActiveBattlefieldArena(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsActiveQuestTrivial

```lua
isActiveQuestTrivial = IsActiveQuestTrivial(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isActiveQuestTrivial` | `boolean` |  |

**Not in Blizzard's docs**

### IsAdvancedFlyableArea

```lua
result = IsAdvancedFlyableArea()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsAllowedToUserTeleport

```lua
IsAllowedToUserTeleport(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsAltKeyDown

```lua
down = IsAltKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsArenaSkirmish

```lua
IsArenaSkirmish(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsArtifactCompletionHistoryAvailable

```lua
IsArtifactCompletionHistoryAvailable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsAvailableQuestTrivial

```lua
IsAvailableQuestTrivial(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsBetaBuild

```lua
isBetaBuild = IsBetaBuild()
```

| Returns | Type | Notes |
|---|---|---|
| `isBetaBuild` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsBindingForGamePad

```lua
IsBindingForGamePad(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsBNLogin

```lua
IsBNLogin(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsBreadcrumbQuest

```lua
IsBreadcrumbQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsCastingGlyph

```lua
IsCastingGlyph(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsCemeterySelectionAvailable

```lua
result = IsCemeterySelectionAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsCharacterNewlyBoosted

```lua
newlyBoosted = IsCharacterNewlyBoosted()
```

| Returns | Type | Notes |
|---|---|---|
| `newlyBoosted` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsChatAFK

```lua
IsChatAFK(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsChatChannelRaid

```lua
IsChatChannelRaid(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsChatDND

```lua
IsChatDND(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsControlKeyDown

```lua
down = IsControlKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsCpuBound

```lua
isCpuBound? = IsCpuBound()
```

| Returns | Type | Notes |
|---|---|---|
| `isCpuBound` | `bool` | nilable |

System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### IsCurrentQuestFailed

```lua
IsCurrentQuestFailed(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsCursorVisible

```lua
visible = IsCursorVisible()
```

| Returns | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsDebugBuild

```lua
isDebugBuild = IsDebugBuild()
```

| Returns | Type | Notes |
|---|---|---|
| `isDebugBuild` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsDemonHunterAvailable

```lua
available = IsDemonHunterAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `available` | `bool` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### IsDisplayChannelModerator

```lua
IsDisplayChannelModerator(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsDisplayChannelOwner

```lua
IsDisplayChannelOwner(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsDrivableArea

```lua
result = IsDrivableArea()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsDualWielding

```lua
result = IsDualWielding()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsEuropeanNumbers

```lua
enabled = IsEuropeanNumbers()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### IsEveryoneAssistant

```lua
value = IsEveryoneAssistant()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### IsExpansionTrial

```lua
isExpansionTrialAccount = IsExpansionTrial()
```

| Returns | Type | Notes |
|---|---|---|
| `isExpansionTrialAccount` | `bool` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### IsFalling

```lua
result = IsFalling(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### IsFishingLoot

```lua
IsFishingLoot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsFlyableArea

```lua
result = IsFlyableArea()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsFlying

```lua
result = IsFlying(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### IsGamePadCursorControlEnabled

```lua
IsGamePadCursorControlEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsGamePadFreelookEnabled

```lua
IsGamePadFreelookEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsGMClient

```lua
isGM = IsGMClient()
```

| Returns | Type | Notes |
|---|---|---|
| `isGM` | `boolean` |  |

**Not in Blizzard's docs**

### IsGraphicsCVarValueSupported

```lua
IsGraphicsCVarValueSupported(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsGraphicsSettingValueSupported

```lua
IsGraphicsSettingValueSupported(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsGuildLeader

```lua
result = IsGuildLeader()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsGuildMember

```lua
IsGuildMember(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsGuildRankAssignmentAllowed

```lua
IsGuildRankAssignmentAllowed(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInActiveWorldPVP

```lua
ret1 = IsInActiveWorldPVP(arg1?)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `string` | optional |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `oneornil` |  |

**Not in Blizzard's docs**

### IsInAuthenticatedRank

```lua
IsInAuthenticatedRank(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInCinematicScene

```lua
IsInCinematicScene(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsIndoors

```lua
result = IsIndoors()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsInGlobalEnvironment

```lua
IsInGlobalEnvironment(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInGroup

```lua
IsInGroup(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInGuild

```lua
result = IsInGuild()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsInGuildGroup

```lua
IsInGuildGroup(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInInstance

```lua
isInInstance, instanceType = IsInInstance()
```

| Returns | Type | Notes |
|---|---|---|
| `isInInstance` | `bool` |  |
| `instanceType` | `cstring` |  |

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### IsInJailersTower

```lua
result = IsInJailersTower()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsInLFGDungeon

```lua
IsInLFGDungeon(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInRaid

```lua
IsInRaid(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInsane

```lua
result = IsInsane()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsInScenarioGroup

```lua
IsInScenarioGroup(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInventoryItemLocked

```lua
IsInventoryItemLocked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsInventoryItemProfessionBag

```lua
IsInventoryItemProfessionBag(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsItemPreferredArmorType

```lua
isItemPreferredArmorType = IsItemPreferredArmorType(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isItemPreferredArmorType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsJailersTowerLayerTimeLocked

```lua
result = IsJailersTowerLayerTimeLocked(layerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `layerLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsKeyDown

```lua
down? = IsKeyDown(keyOrMouseName, excludeBindingState)
```

| Argument | Type | Notes |
|---|---|---|
| `keyOrMouseName` | `cstring` |  |
| `excludeBindingState` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsLeftAltKeyDown

```lua
down = IsLeftAltKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsLeftControlKeyDown

```lua
down = IsLeftControlKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsLeftMetaKeyDown

```lua
down = IsLeftMetaKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsLeftShiftKeyDown

```lua
down = IsLeftShiftKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsLegacyDifficulty

```lua
result? = IsLegacyDifficulty(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### IsLFGComplete

```lua
IsLFGComplete(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsLFGDungeonJoinable

```lua
isAvailable, isAvailableToPlayer, hideIfNotJoinable, totalGroupSizeRequired = IsLFGDungeonJoinable(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `boolean` |  |
| `isAvailableToPlayer` | `boolean` |  |
| `hideIfNotJoinable` | `boolean` |  |
| `totalGroupSizeRequired` | `number` |  |

**Not in Blizzard's docs**

### IsLinuxClient

```lua
isLinux = IsLinuxClient()
```

| Returns | Type | Notes |
|---|---|---|
| `isLinux` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsLoggedIn

```lua
result = IsLoggedIn()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsMacClient

```lua
isMac = IsMacClient()
```

| Returns | Type | Notes |
|---|---|---|
| `isMac` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsMasterLooter

```lua
IsMasterLooter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsMetaKeyDown

```lua
down = IsMetaKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsModifiedClick

```lua
value = IsModifiedClick(action?)
```

| Argument | Type | Notes |
|---|---|---|
| `action` | `string` | optional |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### IsModifierKeyDown

```lua
down = IsModifierKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsMounted

```lua
result = IsMounted()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsMouseButtonDown

```lua
down = IsMouseButtonDown(button?)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `mouseButton` | optional |

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsMouselooking

```lua
IsMouselooking(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsMovieLocal

```lua
isLocal = IsMovieLocal(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isLocal` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Movie](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MovieDocumentation.lua)

### IsMoviePlayable

```lua
isPlayable = IsMoviePlayable(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isPlayable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Movie](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MovieDocumentation.lua)

### IsMovieReadable

```lua
readable = IsMovieReadable(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `readable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Movie](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MovieDocumentation.lua)

### IsOnGroundFloorInJailersTower

```lua
result = IsOnGroundFloorInJailersTower()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsOnTournamentRealm

```lua
result = IsOnTournamentRealm()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### IsOutdoors

```lua
result = IsOutdoors()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsOutlineModeSupported

```lua
IsOutlineModeSupported(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsOutOfBounds

```lua
result = IsOutOfBounds()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsPartyLFG

```lua
IsPartyLFG(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsPartyWorldPVP

```lua
IsPartyWorldPVP(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsPendingGlyphRemoval

```lua
IsPendingGlyphRemoval(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsPetActive

```lua
IsPetActive(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsPetAttackAction

```lua
ret1 = IsPetAttackAction(arg1)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### IsPetAttackActive

```lua
IsPetAttackActive(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsPlayerInGuildFromGUID

```lua
IsInGuild = IsPlayerInGuildFromGUID(playerGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `IsInGuild` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### IsPlayerInWorld

```lua
result = IsPlayerInWorld()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsPlayerMoving

```lua
result = IsPlayerMoving()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsPlayerNeutral

```lua
IsPlayerNeutral(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsPublicBuild

```lua
isPublicBuild = IsPublicBuild()
```

| Returns | Type | Notes |
|---|---|---|
| `isPublicBuild` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsPublicTestClient

```lua
isPublicTestClient = IsPublicTestClient()
```

Reflects the state of the OnlyBetaAndPTR TOC directive

| Returns | Type | Notes |
|---|---|---|
| `isPublicTestClient` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsPVPTimerRunning

```lua
result = IsPVPTimerRunning()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsQuestCompletable

```lua
isCompletable = IsQuestCompletable()
```

| Returns | Type | Notes |
|---|---|---|
| `isCompletable` | `boolean` |  |

**Not in Blizzard's docs**

### IsQuestIDValidSpellTarget

```lua
IsQuestIDValidSpellTarget(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsQuestItemHidden

```lua
hidden = IsQuestItemHidden(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hidden` | `number` |  |

**Not in Blizzard's docs**

### IsQuestLogSpecialItemInRange

```lua
IsQuestLogSpecialItemInRange(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsQuestSequenced

```lua
IsQuestSequenced(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsRaidMarkerActive

```lua
result = IsRaidMarkerActive(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted` · System: [RaidMarkers](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkersDocumentation.lua)

### IsRaidMarkerSystemEnabled

```lua
enabled = IsRaidMarkerSystemEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

System: [RaidMarkers](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkersDocumentation.lua)

### IsRangedWeapon

```lua
result = IsRangedWeapon()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsResting

```lua
result = IsResting()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsRestrictedAccount

```lua
result = IsRestrictedAccount()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsRightAltKeyDown

```lua
down = IsRightAltKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsRightControlKeyDown

```lua
down = IsRightControlKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsRightMetaKeyDown

```lua
down = IsRightMetaKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsRightShiftKeyDown

```lua
down = IsRightShiftKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### issecrettable

```lua
isSecretOrContentsSecret = issecrettable(table)
```

Returns true if a supplied value is a secret table. This function will return true if the table value itself is secret, or if flags on the table are set such that accesses of the table would produce secrets.

| Argument | Type | Notes |
|---|---|---|
| `table` | `LuaValueReference` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSecretOrContentsSecret` | `bool` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### issecretvalue

```lua
isSecret = issecretvalue(value)
```

Returns true if a supplied value is a secret value.

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueReference` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSecret` | `bool` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### issecure

```lua
issecure(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### issecurevalue

```lua
issecurevalue(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### issecurevariable

```lua
issecurevariable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsSelectedSpellBookItem

```lua
IsSelectedSpellBookItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsServerControlledBackfill

```lua
IsServerControlledBackfill(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsShiftKeyDown

```lua
down = IsShiftKeyDown()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsSpecializationActivateSpell

```lua
IsSpecializationActivateSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsSpellClassOrSpec

```lua
IsSpellClassOrSpec(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsSpellValidForPendingGlyph

```lua
IsSpellValidForPendingGlyph(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsStealthed

```lua
result = IsStealthed()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### IsStoryQuest

```lua
IsStoryQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsSubmerged

```lua
result = IsSubmerged(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### IsSwimming

```lua
result = IsSwimming(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### IsTargetLoose

```lua
isTargetLoose = IsTargetLoose()
```

| Returns | Type | Notes |
|---|---|---|
| `isTargetLoose` | `bool` |  |

System: [TargetScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TargetScriptDocumentation.lua)

### IsTestBuild

```lua
isTestBuild = IsTestBuild()
```

| Returns | Type | Notes |
|---|---|---|
| `isTestBuild` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsThreatWarningEnabled

```lua
result = IsThreatWarningEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [Threat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ThreatDocumentation.lua)

### IsTitleKnown

```lua
result = IsTitleKnown(titleMaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `titleMaskID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Title](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TitleDocumentation.lua)

### IsTradeskillTrainer

```lua
value = IsTradeskillTrainer()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### IsTrialAccount

```lua
isTrialAccount = IsTrialAccount()
```

| Returns | Type | Notes |
|---|---|---|
| `isTrialAccount` | `bool` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### IsTutorialFlagged

```lua
IsTutorialFlagged(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsUnitModelReadyForUI

```lua
isReady = IsUnitModelReadyForUI(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### IsUsingFixedTimeStep

```lua
isUsingFixedTimeStep = IsUsingFixedTimeStep()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingFixedTimeStep` | `bool` |  |

System: [SystemTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SystemTimeDocumentation.lua)

### IsUsingGamepad

```lua
down = IsUsingGamepad()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsUsingMouse

```lua
down = IsUsingMouse()
```

| Returns | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### IsUsingVehicleControls

```lua
IsUsingVehicleControls(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsVehicleAimAngleAdjustable

```lua
IsVehicleAimAngleAdjustable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsVehicleAimPowerAdjustable

```lua
IsVehicleAimPowerAdjustable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsVeteranTrialAccount

```lua
isVeteranTrialAccount = IsVeteranTrialAccount()
```

| Returns | Type | Notes |
|---|---|---|
| `isVeteranTrialAccount` | `bool` |  |

System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### IsWargame

```lua
IsWargame(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### IsWindowsClient

```lua
isWindows = IsWindowsClient()
```

| Returns | Type | Notes |
|---|---|---|
| `isWindows` | `bool` |  |

System: [Build](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BuildDocumentation.lua)

### IsXPUserDisabled

```lua
result = IsXPUserDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### ItemAddedToArtifact

```lua
ItemAddedToArtifact(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ItemCanTargetGarrisonFollowerAbility

```lua
ItemCanTargetGarrisonFollowerAbility(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ItemTextGetCreator

```lua
creatorName = ItemTextGetCreator()
```

| Returns | Type | Notes |
|---|---|---|
| `creatorName` | `string` |  |

**Not in Blizzard's docs**

### ItemTextGetItem

```lua
textName = ItemTextGetItem()
```

| Returns | Type | Notes |
|---|---|---|
| `textName` | `string` |  |

**Not in Blizzard's docs**

### ItemTextGetMaterial

```lua
materialName? = ItemTextGetMaterial()
```

| Returns | Type | Notes |
|---|---|---|
| `materialName` | `string` | nilable |

**Not in Blizzard's docs**

### ItemTextGetPage

```lua
pageNum = ItemTextGetPage()
```

| Returns | Type | Notes |
|---|---|---|
| `pageNum` | `number` |  |

**Not in Blizzard's docs**

### ItemTextGetText

```lua
pageBody = ItemTextGetText()
```

| Returns | Type | Notes |
|---|---|---|
| `pageBody` | `string` |  |

**Not in Blizzard's docs**

### ItemTextHasNextPage

```lua
value = ItemTextHasNextPage()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `oneornil` |  |

**Not in Blizzard's docs**

### ItemTextIsFullPage

```lua
value = ItemTextIsFullPage()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### ItemTextNextPage

```lua
ItemTextNextPage(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ItemTextPrevPage

```lua
ItemTextPrevPage(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinArena

```lua
JoinArena(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinChannelByName

```lua
JoinChannelByName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinLFG

```lua
JoinLFG(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinPermanentChannel

```lua
JoinPermanentChannel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinRatedBattlefield

```lua
JoinRatedBattlefield(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinRatedSoloShuffle

```lua
JoinRatedSoloShuffle(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinSingleLFG

```lua
JoinSingleLFG(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinSkirmish

```lua
JoinSkirmish(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JoinTemporaryChannel

```lua
JoinTemporaryChannel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### JumpOrAscendStart

```lua
JumpOrAscendStart()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### LaunchURL

```lua
LaunchURL(url)
```

| Argument | Type | Notes |
|---|---|---|
| `url` | `cstring` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [URL](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/URLDocumentation.lua)

### LearnPvpTalent

```lua
LearnPvpTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LearnPvpTalents

```lua
LearnPvpTalents(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LearnTalent

```lua
LearnTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LearnTalents

```lua
LearnTalents(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LeaveBattlefield

```lua
LeaveBattlefield(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LeaveChannelByLocalID

```lua
LeaveChannelByLocalID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LeaveChannelByName

```lua
LeaveChannelByName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LeaveLFG

```lua
LeaveLFG(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LeaveSingleLFG

```lua
LeaveSingleLFG(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LFGTeleport

```lua
LFGTeleport(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ListChannelByName

```lua
ListChannelByName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ListChannels

```lua
ListChannels(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LoadBindings

```lua
LoadBindings(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### loadstring

```lua
loadstring(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### loadstring_untainted

```lua
loadstring_untainted(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LoadURLIndex

```lua
LoadURLIndex(index, param?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `param` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [URL](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/URLDocumentation.lua)

### LocalizedClassList

```lua
result = LocalizedClassList(isFemale)
```

| Argument | Type | Notes |
|---|---|---|
| `isFemale` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `result` | `LuaValueVariant` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Localization](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LocalizationDocumentation.lua)

### LoggingChat

```lua
value = LoggingChat(value?)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `boolean` | optional |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### LoggingCombat

```lua
value = LoggingCombat(value?)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `boolean` | optional |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### Logout

```lua
Logout()
```

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### LootMoneyNotify

```lua
LootMoneyNotify(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LootSlot

```lua
LootSlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### LootSlotHasItem

```lua
LootSlotHasItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MakeModifiers

```lua
modifiers = MakeModifiers()
```

| Returns | Type | Notes |
|---|---|---|
| `modifiers` | `number` |  |

System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### mapvalues

```lua
mapped, ... = mapvalues(func, values, ...)
```

Applies a given function over all supplied values individually, replacing the value with the result of the call.

| Argument | Type | Notes |
|---|---|---|
| `func` | `LuaValueReference` |  |
| `values` | `LuaValueReference` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `mapped` | `LuaValueReference` | repeats (stride index 1) |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` `outstride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### Mixin

```lua
outObject = Mixin(object, mixins, ...)
```

| Argument | Type | Notes |
|---|---|---|
| `object` | `LuaValueVariant` |  |
| `mixins` | `LuaValueVariant` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `outObject` | `LuaValueVariant` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### MouselookStart

```lua
MouselookStart(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MouselookStop

```lua
MouselookStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MouseOverrideCinematicDisable

```lua
MouseOverrideCinematicDisable(doOverride)
```

| Argument | Type | Notes |
|---|---|---|
| `doOverride` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### MoveAndSteerStart

```lua
MoveAndSteerStart()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### MoveAndSteerStop

```lua
MoveAndSteerStop()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### MoveBackwardStart

```lua
MoveBackwardStart()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### MoveBackwardStop

```lua
MoveBackwardStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs** · Forever (wowless): `protected`

### MoveForwardStart

```lua
MoveForwardStart()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### MoveForwardStop

```lua
MoveForwardStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs** · Forever (wowless): `protected`

### MoveViewDownStart

```lua
MoveViewDownStart(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewDownStop

```lua
MoveViewDownStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewInStart

```lua
MoveViewInStart()
```

**Not in Blizzard's docs**

### MoveViewInStop

```lua
MoveViewInStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewLeftStart

```lua
MoveViewLeftStart(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewLeftStop

```lua
MoveViewLeftStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewOutStart

```lua
MoveViewOutStart()
```

**Not in Blizzard's docs**

### MoveViewOutStop

```lua
MoveViewOutStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewRightStart

```lua
MoveViewRightStart(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewRightStop

```lua
MoveViewRightStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewUpStart

```lua
MoveViewUpStart(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MoveViewUpStop

```lua
MoveViewUpStop(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MultiSampleAntiAliasingSupported

```lua
MultiSampleAntiAliasingSupported(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### MuteSoundFile

```lua
MuteSoundFile(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### NeutralPlayerSelectFaction

```lua
NeutralPlayerSelectFaction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### newproxy

```lua
newproxy(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### next

```lua
next(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### NextView

```lua
NextView()
```

**Not in Blizzard's docs**

### NoPlayTime

```lua
result? = NoPlayTime()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` | nilable |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### NotifyInspect

```lua
NotifyInspect(targetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `targetGUID` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### NotWhileDeadError

```lua
NotWhileDeadError()
```

System: [GameError](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameErrorDocumentation.lua)

### NumTaxiNodes

```lua
NumTaxiNodes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### OfferPetition

```lua
OfferPetition(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### OpeningCinematic

```lua
OpeningCinematic()
```

System: [Cinematic](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CinematicDocumentation.lua)

### OpenTrainer

```lua
OpenTrainer(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### OutageDetected

```lua
OutageDetected()
```

Flags: `HasRestrictions` · System: [BNetOutage](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/BNetOutageDocumentation.lua)

### pairs

```lua
pairs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PartialPlayTime

```lua
result? = PartialPlayTime()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` | nilable |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PartyLFGStartBackfill

```lua
PartyLFGStartBackfill(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### pcall

```lua
pcall(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### pcallwithenv

```lua
pcallwithenv(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetAggressiveMode

```lua
PetAggressiveMode(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetAttack

```lua
PetAttack(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `unit` | optional |

**Not in Blizzard's docs**

### PetCanBeAbandoned

```lua
PetCanBeAbandoned(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetCanBeDismissed

```lua
PetCanBeDismissed(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetDefensiveAssistMode

```lua
PetDefensiveAssistMode(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetDefensiveMode

```lua
PetDefensiveMode(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetDismiss

```lua
PetDismiss(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetFollow

```lua
PetFollow(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetHasActionBar

```lua
PetHasActionBar(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetHasSpellbook

```lua
PetHasSpellbook(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetMoveTo

```lua
PetMoveTo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetPassiveMode

```lua
PetPassiveMode(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetStopAttack

```lua
PetStopAttack(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetUsesPetFrame

```lua
PetUsesPetFrame(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PetWait

```lua
PetWait(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupAction

```lua
PickupAction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupBagFromSlot

```lua
PickupBagFromSlot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupCompanion

```lua
PickupCompanion(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupGuildBankItem

```lua
PickupGuildBankItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupGuildBankMoney

```lua
PickupGuildBankMoney(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupInventoryItem

```lua
PickupInventoryItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupMacro

```lua
PickupMacro(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupMerchantItem

```lua
PickupMerchantItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupPetAction

```lua
PickupPetAction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupPetSpell

```lua
PickupPetSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupPlayerMoney

```lua
PickupPlayerMoney(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### PickupPvpTalent

```lua
PickupPvpTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PickupTalent

```lua
PickupTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PitchDownStart

```lua
PitchDownStart()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### PitchDownStop

```lua
PitchDownStop()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### PitchUpStart

```lua
PitchUpStart()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### PitchUpStop

```lua
PitchUpStop()
```

**Not in Blizzard's docs** · Forever (wowless): `protected`

### PlaceAction

```lua
PlaceAction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PlaceRaidMarker

```lua
PlaceRaidMarker(index, token?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `token` | `cstring` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [RaidMarkers](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkersDocumentation.lua)

### PlatformIsHandheld

```lua
isHandheld = PlatformIsHandheld()
```

| Returns | Type | Notes |
|---|---|---|
| `isHandheld` | `bool` |  |

System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### PlayAutoAcceptQuestSound

```lua
PlayAutoAcceptQuestSound(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PlayerCanTeleport

```lua
result = PlayerCanTeleport()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PlayerEffectiveAttackPower

```lua
mainHandAttackPower, offHandAttackPower, rangedAttackPower, baseAttackPower, baseRangedAttackPower = PlayerEffectiveAttackPower()
```

| Returns | Type | Notes |
|---|---|---|
| `mainHandAttackPower` | `number` |  |
| `offHandAttackPower` | `number` |  |
| `rangedAttackPower` | `number` |  |
| `baseAttackPower` | `number` |  |
| `baseRangedAttackPower` | `number` |  |

Flags: `MayReturnNothing` `SecretWhenUnitStatsRestricted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PlayerGetTimerunningSeasonID

```lua
timerunningSeasonID? = PlayerGetTimerunningSeasonID()
```

| Returns | Type | Notes |
|---|---|---|
| `timerunningSeasonID` | `number` | nilable |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PlayerHasToy

```lua
value = PlayerHasToy(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### PlayerIsInCombat

```lua
playerIsInCombat = PlayerIsInCombat()
```

| Returns | Type | Notes |
|---|---|---|
| `playerIsInCombat` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PlayerIsPVPInactive

```lua
result = PlayerIsPVPInactive(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PlayerIsSpellTarget

```lua
result = PlayerIsSpellTarget(unit)
```

If the unit is currently casting a spell, returns whether spell's target unit is the player. Returns false if the unit is not casting a spell or the spell has no target.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretReturns` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PlayerIsTimerunning

```lua
playerIsTimerunning = PlayerIsTimerunning()
```

| Returns | Type | Notes |
|---|---|---|
| `playerIsTimerunning` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PlayerVehicleHasComboPoints

```lua
vehicleHasComboPoints = PlayerVehicleHasComboPoints()
```

| Returns | Type | Notes |
|---|---|---|
| `vehicleHasComboPoints` | `bool` |  |

System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### PlayMusic

```lua
PlayMusic(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PlaySoundFile

```lua
PlaySoundFile(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PortGraveyard

```lua
PortGraveyard()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### PreloadMovie

```lua
PreloadMovie(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Movie](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/MovieDocumentation.lua)

### PrevView

```lua
PrevView()
```

**Not in Blizzard's docs**

### ProcessExceptionClient

```lua
ProcessExceptionClient(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ProcessQuestLogRewardFactions

```lua
ProcessQuestLogRewardFactions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PutItemInBackpack

```lua
PutItemInBackpack(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### PutItemInBag

```lua
PutItemInBag(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QueryGuildBankLog

```lua
QueryGuildBankLog(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QueryGuildBankTab

```lua
QueryGuildBankTab(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

**Not in Blizzard's docs**

### QueryGuildBankText

```lua
QueryGuildBankText(tabIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `tabIndex` | `number` |  |

**Not in Blizzard's docs**

### QueryGuildEventLog

```lua
QueryGuildEventLog(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QueryGuildNews

```lua
QueryGuildNews(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QueryGuildRecipes

```lua
QueryGuildRecipes(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestChooseRewardError

```lua
QuestChooseRewardError(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestFlagsPVP

```lua
QuestFlagsPVP(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestGetAutoAccept

```lua
QuestGetAutoAccept(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestGetAutoLaunched

```lua
QuestGetAutoLaunched(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestHasPOIInfo

```lua
QuestHasPOIInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestIsDaily

```lua
QuestIsDaily(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestIsFromAdventureMap

```lua
QuestIsFromAdventureMap(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestIsFromAreaTrigger

```lua
QuestIsFromAreaTrigger(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestIsWeekly

```lua
QuestIsWeekly(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestLogPushQuest

```lua
QuestLogPushQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestLogRewardHasTreasurePicker

```lua
QuestLogRewardHasTreasurePicker(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestLogShouldShowPortrait

```lua
QuestLogShouldShowPortrait(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### QuestMapUpdateAllQuests

```lua
ret1 = QuestMapUpdateAllQuests()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### QuestPOIUpdateIcons

```lua
QuestPOIUpdateIcons(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### Quit

```lua
Quit()
```

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### RaidProfileExists

```lua
RaidProfileExists(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RaidProfileHasUnsavedChanges

```lua
RaidProfileHasUnsavedChanges(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RandomRoll

```lua
RandomRoll(min, max)
```

| Argument | Type | Notes |
|---|---|---|
| `min` | `number` |  |
| `max` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### rawequal

```lua
rawequal(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### rawget

```lua
rawget(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### rawset

```lua
rawset(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ReagentsFromBankAllowed

```lua
allowed = ReagentsFromBankAllowed()
```

| Returns | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### RedockChatWindows

```lua
RedockChatWindows()
```

**Not in Blizzard's docs**

### RefreshLFGList

```lua
RefreshLFGList(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RegionalUniqueNamesEnabled

```lua
result = RegionalUniqueNamesEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### RegisterEventCallback

```lua
RegisterEventCallback(eventName, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `callback` | [`EventCallbackType`](types-2.md#eventcallbacktype) |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### RegisterStaticConstants

```lua
RegisterStaticConstants(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RegisterUnitEventCallback

```lua
RegisterUnitEventCallback(eventName, callback, unit)
```

| Argument | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `callback` | [`EventCallbackType`](types-2.md#eventcallbacktype) |  |
| `unit` | `UnitToken` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### RejectProposal

```lua
RejectProposal(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ReleaseAction

```lua
ReleaseAction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RemoveAutoQuestPopUp

```lua
RemoveAutoQuestPopUp(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RemoveChatWindowChannel

```lua
RemoveChatWindowChannel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RemoveChatWindowMessages

```lua
RemoveChatWindowMessages(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RemoveItemFromArtifact

```lua
RemoveItemFromArtifact(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RemovePvpTalent

```lua
RemovePvpTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RemoveRaidTargets

```lua
RemoveRaidTargets()
```

Removes all assigned raid target markers.

Flags: `HasRestrictions` · System: [RaidMarkers](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RaidMarkersDocumentation.lua)

### RemoveTalent

```lua
RemoveTalent(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RenamePetition

```lua
RenamePetition(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RepairAllItems

```lua
RepairAllItems(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ReplaceGuildMaster

```lua
ReplaceGuildMaster(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RepopMe

```lua
RepopMe()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### ReportBug

```lua
ReportBug(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### ReportPlayerIsPVPAFK

```lua
ReportPlayerIsPVPAFK(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### ReportSuggestion

```lua
ReportSuggestion(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### RequestBattlefieldScoreData

```lua
RequestBattlefieldScoreData(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestBattlegroundInstanceInfo

```lua
RequestBattlegroundInstanceInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestBottomLeftActionBar

```lua
RequestBottomLeftActionBar(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestGuildChallengeInfo

```lua
RequestGuildChallengeInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestGuildPartyState

```lua
RequestGuildPartyState()
```

**Not in Blizzard's docs**

### RequestGuildRewards

```lua
RequestGuildRewards(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestLFDPartyLockInfo

```lua
RequestLFDPartyLockInfo()
```

**Not in Blizzard's docs**

### RequestLFDPlayerLockInfo

```lua
RequestLFDPlayerLockInfo()
```

**Not in Blizzard's docs**

### RequestPVPOptionsEnabled

```lua
RequestPVPOptionsEnabled(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestPVPRewards

```lua
RequestPVPRewards(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestRaidInfo

```lua
RequestRaidInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestRandomBattlegroundInstanceInfo

```lua
RequestRandomBattlegroundInstanceInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestRatedInfo

```lua
RequestRatedInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RequestTimePlayed

```lua
RequestTimePlayed()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### RequeueSkirmish

```lua
RequeueSkirmish(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ResetChatColors

```lua
ResetChatColors(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ResetChatWindows

```lua
ResetChatWindows(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ResetCPUUsage

```lua
ResetCPUUsage()
```

System: [PerformanceScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PerformanceDocumentation.lua)

### ResetCursor

```lua
ResetCursor()
```

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### ResetInstances

```lua
ResetInstances()
```

System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### ResetSetMerchantFilter

```lua
ResetSetMerchantFilter()
```

**Not in Blizzard's docs**

### ResetTutorials

```lua
ResetTutorials(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ResetView

```lua
ResetView(view)
```

| Argument | Type | Notes |
|---|---|---|
| `view` | `number` |  |

**Not in Blizzard's docs**

### ResistancePercent

```lua
result = ResistancePercent(resistance, casterLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `resistance` | `number` |  |
| `casterLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Unit](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UnitDocumentation.lua)

### RespondInstanceLock

```lua
RespondInstanceLock(acceptLock)
```

| Argument | Type | Notes |
|---|---|---|
| `acceptLock` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### RespondMailLockSendItem

```lua
RespondMailLockSendItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RespondToInviteConfirmation

```lua
RespondToInviteConfirmation(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RestartGx

```lua
RestartGx()
```

System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### RestoreRaidProfileFromCopy

```lua
RestoreRaidProfileFromCopy(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### ResurrectGetOfferer

```lua
name = ResurrectGetOfferer()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### ResurrectHasSickness

```lua
result = ResurrectHasSickness()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### ResurrectHasTimer

```lua
result = ResurrectHasTimer()
```

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### RetrieveCorpse

```lua
RetrieveCorpse()
```

System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### ReturnInboxItem

```lua
ReturnInboxItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RollOnLoot

```lua
RollOnLoot(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RunBinding

```lua
RunBinding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RunMacro

```lua
RunMacro(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### RunScript

```lua
RunScript(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### SaveBindings

```lua
SaveBindings(arg1)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `number` |  |

**Not in Blizzard's docs**

### SaveRaidProfileCopy

```lua
SaveRaidProfileCopy(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SaveView

```lua
SaveView(view)
```

| Argument | Type | Notes |
|---|---|---|
| `view` | `number` |  |

**Not in Blizzard's docs**

### Screenshot

```lua
Screenshot()
```

System: [Client](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClientDocumentation.lua)

### scrub

```lua
scrubbed, ... = scrub(values, ...)
```

Returns a transformed list of values with inputs that are either secret or are not string, number, or boolean type replaced by nil values.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `scrubbed` | `LuaValueReference` | repeats (stride index 1) |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` `outstride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### scrubsecretvalues

```lua
scrubbed, ... = scrubsecretvalues(values, ...)
```

Returns a transformed list of values with inputs that are secret values replaced by nil values.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `scrubbed` | `LuaValueReference` | repeats (stride index 1) |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` `outstride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### SearchLFGGetEncounterResults

```lua
SearchLFGGetEncounterResults(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SearchLFGGetJoinedID

```lua
SearchLFGGetJoinedID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SearchLFGGetNumResults

```lua
SearchLFGGetNumResults(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SearchLFGGetPartyResults

```lua
SearchLFGGetPartyResults(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SearchLFGGetResults

```lua
SearchLFGGetResults(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SearchLFGJoin

```lua
SearchLFGJoin(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SearchLFGLeave

```lua
SearchLFGLeave(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SearchLFGSort

```lua
SearchLFGSort(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### secretunwrap

```lua
unwrapped, ... = secretunwrap(values, ...)
```

Unwraps all supplied secrets, converting them back to regular values.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `unwrapped` | `LuaValueReference` | repeats (stride index 1) |

Flags: `SecureHooksAllowed=false` `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` `outstride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### secretwrap

```lua
wrapped, ... = secretwrap(values, ...)
```

Converts all supplied values to secret values, preventing most operations on them from occurring on tainted code paths.

| Argument | Type | Notes |
|---|---|---|
| `values` | `LuaValueReference` | repeats (stride index 1) |

| Returns | Type | Notes |
|---|---|---|
| `wrapped` | `LuaValueReference` | repeats (stride index 1) |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` `outstride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### securecall

```lua
securecall(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### securecallfunction

```lua
securecallfunction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### securecallmethod

```lua
results, ... = securecallmethod(object, method, arguments, ...)
```

Invokes a named method on an object with a secure call barrier that prevents errors or taint from function lookup and execution from propagating to the caller.

| Argument | Type | Notes |
|---|---|---|
| `object` | `LuaValueReference` | The table on which to look up the named method from. Lookup of the method uses raw access and ignores any associated metatable. |
| `method` | `cstring` | The name of a method to retrieve. |
| `arguments` | `LuaValueReference` | repeats (stride index 1); Arguments to supply to the method. The initial 'object' parameter is always supplied as the first argument, followed by these values. |

| Returns | Type | Notes |
|---|---|---|
| `results` | `LuaValueReference` | repeats (stride index 1); Results from the executed function. If an error occurred, this result list will be empty. |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `instride=1` `outstride=1` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### SecureCmdOptionParse

```lua
result?, target? = SecureCmdOptionParse(command)
```

| Argument | Type | Notes |
|---|---|---|
| `command` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `string` | nilable |
| `target` | `string` | nilable |

**Not in Blizzard's docs**

### securecopy

```lua
copy = securecopy(value?, options?)
```

Securely copies a Lua value. Tables are deep-copied with recursive and shared references preserved. Copied values receive the current execution taint.

| Argument | Type | Notes |
|---|---|---|
| `value` | `LuaValueReference` | optional; The Lua value to copy. |
| `options` | [`SecureCopyOptions`](types-2.md#securecopyoptions) | optional; Optional settings controlling value copying behavior. If omitted, default secure copy options are used. |

| Returns | Type | Notes |
|---|---|---|
| `copy` | `LuaValueReference` | The copied value. For tables, recursive and shared references within the copied graph are preserved. |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)

### secureexecuterange

```lua
secureexecuterange(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### select

```lua
select(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SelectActiveQuest

```lua
SelectActiveQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SelectAvailableQuest

```lua
SelectAvailableQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SelectedRealmName

```lua
selectedRealmName = SelectedRealmName()
```

| Returns | Type | Notes |
|---|---|---|
| `selectedRealmName` | `cstring` |  |

System: [ConnectionScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConnectionDocumentation.lua)

### SelectTrainerService

```lua
SelectTrainerService(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SellCursorItem

```lua
SellCursorItem()
```

System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### SendMail

```lua
SendMail(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SendSubscriptionInterstitialResponse

```lua
SendSubscriptionInterstitialResponse(response)
```

| Argument | Type | Notes |
|---|---|---|
| `response` | [`SubscriptionInterstitialResponseType`](types-2.md#enumsubscriptioninterstitialresponsetype) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · System: [Expansion](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ExpansionDocumentation.lua)

### SendSystemMessage

```lua
SendSystemMessage(msg)
```

| Argument | Type | Notes |
|---|---|---|
| `msg` | `string` |  |

**Not in Blizzard's docs**

### SetAchievementComparisonUnit

```lua
SetAchievementComparisonUnit(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetAchievementSearchString

```lua
SetAchievementSearchString(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetActionBarToggles

```lua
SetActionBarToggles(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetAllowDangerousScripts

```lua
SetAllowDangerousScripts(allowed)
```

| Argument | Type | Notes |
|---|---|---|
| `allowed` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [SlashCommand](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SlashCommandDocumentation.lua)

### SetAllowLowLevelRaid

```lua
SetAllowLowLevelRaid(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### SetAllowRecentAlliesSeeLocation

```lua
SetAllowRecentAlliesSeeLocation(allowRecentAlliesSeeLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `allowRecentAlliesSeeLocation` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### SetAutoDeclineGuildInvites

```lua
SetAutoDeclineGuildInvites(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### SetAutoDeclineNeighborhoodInvites

```lua
SetAutoDeclineNeighborhoodInvites(allow)
```

| Argument | Type | Notes |
|---|---|---|
| `allow` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### SetBattlefieldScoreFaction

```lua
SetBattlefieldScoreFaction(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetBinding

```lua
SetBinding(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetBindingClick

```lua
SetBindingClick(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetBindingItem

```lua
SetBindingItem(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetBindingMacro

```lua
SetBindingMacro(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetBindingSpell

```lua
SetBindingSpell(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetCemeteryPreference

```lua
SetCemeteryPreference(cemetaryID)
```

| Argument | Type | Notes |
|---|---|---|
| `cemetaryID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [PlayerScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PlayerScriptDocumentation.lua)

### SetChannelOwner

```lua
SetChannelOwner(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChannelPassword

```lua
SetChannelPassword(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatColorNameByClass

```lua
SetChatColorNameByClass(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowAlpha

```lua
SetChatWindowAlpha(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowColor

```lua
SetChatWindowColor(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowDocked

```lua
SetChatWindowDocked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowLocked

```lua
SetChatWindowLocked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowName

```lua
SetChatWindowName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowSavedDimensions

```lua
SetChatWindowSavedDimensions(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowSavedPosition

```lua
SetChatWindowSavedPosition(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowShown

```lua
SetChatWindowShown(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetChatWindowSize

```lua
SetChatWindowSize(chatFrameID, fontSize)
```

| Argument | Type | Notes |
|---|---|---|
| `chatFrameID` | `number` |  |
| `fontSize` | `number` |  |

**Not in Blizzard's docs**

### SetChatWindowUninteractable

```lua
SetChatWindowUninteractable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetConsoleKey

```lua
SetConsoleKey(keystring)
```

| Argument | Type | Notes |
|---|---|---|
| `keystring` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Console](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ConsoleDocumentation.lua)

### SetCurrentGraphicsSetting

```lua
SetCurrentGraphicsSetting(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetCurrentGuildBankTab

```lua
SetCurrentGuildBankTab(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### SetCurrentTitle

```lua
SetCurrentTitle(titleMaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `titleMaskID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Title](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TitleDocumentation.lua)

### SetCursor

```lua
result = SetCursor(name?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | optional |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### SetCursorByMode

```lua
result = SetCursorByMode(mode)
```

| Argument | Type | Notes |
|---|---|---|
| `mode` | [`Cursormode`](types.md#enumcursormode) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### SetCursorHoveredItem

```lua
SetCursorHoveredItem(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### SetCursorHoveredItemTradeItem

```lua
SetCursorHoveredItemTradeItem(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### SetCursorPosition

```lua
SetCursorPosition(xPosition, yPosition)
```

Insecure code can only call this once in response to gamepad input hardware events.

| Argument | Type | Notes |
|---|---|---|
| `xPosition` | `uiUnit` |  |
| `yPosition` | `uiUnit` |  |

Flags: `RequiresLimitedInput` `SecretArguments=AllowedWhenUntainted` · System: [Input](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InputDocumentation.lua)

### SetCursorVirtualItem

```lua
SetCursorVirtualItem(itemInfo, cursorType)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `cursorType` | [`UICursorType`](types-2.md#enumuicursortype) |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [GameCursor](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GameCursorDocumentation.lua)

### SetDungeonDifficultyID

```lua
SetDungeonDifficultyID(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [Instance](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceDocumentation.lua)

### SetErrorCallstackHeight

```lua
SetErrorCallstackHeight(height?)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `number` | optional |

Flags: `SecretArguments=AllowedWhenUntainted` · System: [FrameScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua)
