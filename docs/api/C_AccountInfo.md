# C_AccountInfo

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [AccountInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AccountInfoDocumentation.lua)

**Functions:** [`GetIDFromBattleNetAccountGUID`](#c_accountinfogetidfrombattlenetaccountguid) · [`IsGUIDBattleNetAccountType`](#c_accountinfoisguidbattlenetaccounttype) · [`IsGUIDRelatedToLocalAccount`](#c_accountinfoisguidrelatedtolocalaccount)

## Functions

### C_AccountInfo.GetIDFromBattleNetAccountGUID

```lua
battleNetAccountID = C_AccountInfo.GetIDFromBattleNetAccountGUID(battleNetAccountGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battleNetAccountGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `battleNetAccountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountInfo.IsGUIDBattleNetAccountType

```lua
isBNet = C_AccountInfo.IsGUIDBattleNetAccountType(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isBNet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountInfo.IsGUIDRelatedToLocalAccount

```lua
isLocalUser = C_AccountInfo.IsGUIDRelatedToLocalAccount(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isLocalUser` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
