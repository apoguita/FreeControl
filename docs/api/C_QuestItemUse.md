# C_QuestItemUse

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [QuestItemUse](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/QuestItemUseDocumentation.lua)

**Functions:** [`CanUseQuestItemOnObject`](#c_questitemusecanusequestitemonobject)

## Functions

### C_QuestItemUse.CanUseQuestItemOnObject

```lua
canUse = C_QuestItemUse.CanUseQuestItemOnObject(item, unit, checkRange?)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation` (`ItemLocationMixin`) |  |
| `unit` | `UnitToken` |  |
| `checkRange` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
