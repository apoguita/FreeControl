# C_ScrappingMachineUI

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [ScrappingMachineUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ScrappingMachineUIDocumentation.lua)

**Functions:** [`CloseScrappingMachine`](#c_scrappingmachineuiclosescrappingmachine) · [`DropPendingScrapItemFromCursor`](#c_scrappingmachineuidroppendingscrapitemfromcursor) · [`GetCurrentPendingScrapItemLocationByIndex`](#c_scrappingmachineuigetcurrentpendingscrapitemlocationbyindex) · [`GetScrappingMachineName`](#c_scrappingmachineuigetscrappingmachinename) · [`GetScrapSpellID`](#c_scrappingmachineuigetscrapspellid) · [`HasScrappableItems`](#c_scrappingmachineuihasscrappableitems) · [`RemoveAllScrapItems`](#c_scrappingmachineuiremoveallscrapitems) · [`RemoveCurrentScrappingItem`](#c_scrappingmachineuiremovecurrentscrappingitem) · [`RemoveItemToScrap`](#c_scrappingmachineuiremoveitemtoscrap) · [`ScrapItems`](#c_scrappingmachineuiscrapitems) · [`ValidateScrappingList`](#c_scrappingmachineuivalidatescrappinglist)

**Events:** [`SCRAPPING_MACHINE_ITEM_ADDED`](events-2.md#scrapping_machine_item_added) · [`SCRAPPING_MACHINE_ITEM_REMOVED`](events-2.md#scrapping_machine_item_removed) · [`SCRAPPING_MACHINE_PENDING_ITEM_CHANGED`](events-2.md#scrapping_machine_pending_item_changed) · [`SCRAPPING_MACHINE_SCRAPPING_FINISHED`](events-2.md#scrapping_machine_scrapping_finished)

## Functions

### C_ScrappingMachineUI.CloseScrappingMachine

```lua
C_ScrappingMachineUI.CloseScrappingMachine()
```

### C_ScrappingMachineUI.DropPendingScrapItemFromCursor

```lua
C_ScrappingMachineUI.DropPendingScrapItemFromCursor(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ScrappingMachineUI.GetCurrentPendingScrapItemLocationByIndex

```lua
itemLoc = C_ScrappingMachineUI.GetCurrentPendingScrapItemLocationByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation` (`ItemLocationMixin`) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ScrappingMachineUI.GetScrappingMachineName

```lua
name = C_ScrappingMachineUI.GetScrappingMachineName()
```

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `MayReturnNothing`

### C_ScrappingMachineUI.GetScrapSpellID

```lua
spellID = C_ScrappingMachineUI.GetScrapSpellID()
```

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

### C_ScrappingMachineUI.HasScrappableItems

```lua
hasScrappableItems = C_ScrappingMachineUI.HasScrappableItems()
```

| Returns | Type | Notes |
|---|---|---|
| `hasScrappableItems` | `bool` |  |

### C_ScrappingMachineUI.RemoveAllScrapItems

```lua
C_ScrappingMachineUI.RemoveAllScrapItems()
```

### C_ScrappingMachineUI.RemoveCurrentScrappingItem

```lua
C_ScrappingMachineUI.RemoveCurrentScrappingItem()
```

### C_ScrappingMachineUI.RemoveItemToScrap

```lua
C_ScrappingMachineUI.RemoveItemToScrap(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ScrappingMachineUI.ScrapItems

```lua
C_ScrappingMachineUI.ScrapItems()
```

### C_ScrappingMachineUI.ValidateScrappingList

```lua
C_ScrappingMachineUI.ValidateScrappingList()
```
