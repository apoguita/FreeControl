# C_LootJournal

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [LootJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootJournalDocumentation.lua)

**Functions:** [`GetItemSetItems`](#c_lootjournalgetitemsetitems) · [`GetItemSets`](#c_lootjournalgetitemsets)

**Events:** [`LOOT_JOURNAL_ITEM_UPDATE`](events-2.md#loot_journal_item_update)

**Types:** [`LootJournalItemInfo`](#lootjournaliteminfo) · [`LootJournalItemSetInfo`](#lootjournalitemsetinfo)

## Functions

### C_LootJournal.GetItemSetItems

```lua
items = C_LootJournal.GetItemSetItems(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `items` | `table`&lt;[`LootJournalItemInfo`](#lootjournaliteminfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LootJournal.GetItemSets

```lua
itemSets = C_LootJournal.GetItemSets(classID?, specID?)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` | optional |
| `specID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `itemSets` | `table`&lt;[`LootJournalItemSetInfo`](#lootjournalitemsetinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

## Types

### LootJournalItemInfo

Structure · from [LootJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `icon` | `fileID` |  |
| `invType` | `luaIndex` |  |

### LootJournalItemSetInfo

Structure · from [LootJournal](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootJournalDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `setID` | `number` |  |
| `itemLevel` | `number` |  |
| `name` | `cstring` |  |
