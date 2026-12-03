# C_Heirloom

[API index](README.md)

Namespace · 24 functions on WoW Forever, 0 documented by Blizzard

**Functions:** [`CanHeirloomUpgradeFromPending`](#c_heirloomcanheirloomupgradefrompending) · [`CreateHeirloom`](#c_heirloomcreateheirloom) · [`GetClassAndSpecFilters`](#c_heirloomgetclassandspecfilters) · [`GetCollectedHeirloomFilter`](#c_heirloomgetcollectedheirloomfilter) · [`GetHeirloomInfo`](#c_heirloomgetheirloominfo) · [`GetHeirloomItemIDFromDisplayedIndex`](#c_heirloomgetheirloomitemidfromdisplayedindex) · [`GetHeirloomItemIDs`](#c_heirloomgetheirloomitemids) · [`GetHeirloomLink`](#c_heirloomgetheirloomlink) · [`GetHeirloomMaxUpgradeLevel`](#c_heirloomgetheirloommaxupgradelevel) · [`GetHeirloomSourceFilter`](#c_heirloomgetheirloomsourcefilter) · [`GetNumDisplayedHeirlooms`](#c_heirloomgetnumdisplayedheirlooms) · [`GetNumHeirlooms`](#c_heirloomgetnumheirlooms) · [`GetNumKnownHeirlooms`](#c_heirloomgetnumknownheirlooms) · [`GetUncollectedHeirloomFilter`](#c_heirloomgetuncollectedheirloomfilter) · [`IsItemHeirloom`](#c_heirloomisitemheirloom) · [`IsPendingHeirloomUpgrade`](#c_heirloomispendingheirloomupgrade) · [`PlayerHasHeirloom`](#c_heirloomplayerhasheirloom) · [`SetClassAndSpecFilters`](#c_heirloomsetclassandspecfilters) · [`SetCollectedHeirloomFilter`](#c_heirloomsetcollectedheirloomfilter) · [`SetHeirloomSourceFilter`](#c_heirloomsetheirloomsourcefilter) · [`SetSearch`](#c_heirloomsetsearch) · [`SetUncollectedHeirloomFilter`](#c_heirloomsetuncollectedheirloomfilter) · [`ShouldShowHeirloomHelp`](#c_heirloomshouldshowheirloomhelp) · [`UpgradeHeirloom`](#c_heirloomupgradeheirloom)

## Functions

### C_Heirloom.CanHeirloomUpgradeFromPending

```lua
C_Heirloom.CanHeirloomUpgradeFromPending(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.CreateHeirloom

```lua
C_Heirloom.CreateHeirloom(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.GetClassAndSpecFilters

```lua
classFilter, specFilter = C_Heirloom.GetClassAndSpecFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `classFilter` | `number` |  |
| `specFilter` | `number` |  |

**Not in Blizzard's docs**

### C_Heirloom.GetCollectedHeirloomFilter

```lua
C_Heirloom.GetCollectedHeirloomFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.GetHeirloomInfo

```lua
name, itemEquipLoc, isPvP, itemTexture, upgradeLevel, source, searchFiltered, effectiveLevel, minLevel, maxLevel = C_Heirloom.GetHeirloomInfo(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `itemEquipLoc` | `number` |  |
| `isPvP` | `boolean` |  |
| `itemTexture` | `number` |  |
| `upgradeLevel` | `number` |  |
| `source` | `string` |  |
| `searchFiltered` | `boolean` |  |
| `effectiveLevel` | `number` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |

**Not in Blizzard's docs**

### C_Heirloom.GetHeirloomItemIDFromDisplayedIndex

```lua
itemID = C_Heirloom.GetHeirloomItemIDFromDisplayedIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

**Not in Blizzard's docs**

### C_Heirloom.GetHeirloomItemIDs

```lua
C_Heirloom.GetHeirloomItemIDs(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.GetHeirloomLink

```lua
C_Heirloom.GetHeirloomLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.GetHeirloomMaxUpgradeLevel

```lua
upgradeLevel = C_Heirloom.GetHeirloomMaxUpgradeLevel(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `upgradeLevel` | `number` |  |

**Not in Blizzard's docs**

### C_Heirloom.GetHeirloomSourceFilter

```lua
C_Heirloom.GetHeirloomSourceFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.GetNumDisplayedHeirlooms

```lua
value = C_Heirloom.GetNumDisplayedHeirlooms()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `number` |  |

**Not in Blizzard's docs**

### C_Heirloom.GetNumHeirlooms

```lua
C_Heirloom.GetNumHeirlooms(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.GetNumKnownHeirlooms

```lua
C_Heirloom.GetNumKnownHeirlooms(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.GetUncollectedHeirloomFilter

```lua
C_Heirloom.GetUncollectedHeirloomFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.IsItemHeirloom

```lua
C_Heirloom.IsItemHeirloom(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.IsPendingHeirloomUpgrade

```lua
C_Heirloom.IsPendingHeirloomUpgrade(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.PlayerHasHeirloom

```lua
C_Heirloom.PlayerHasHeirloom(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.SetClassAndSpecFilters

```lua
C_Heirloom.SetClassAndSpecFilters(classID, specID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `specID` | `number` |  |

**Not in Blizzard's docs**

### C_Heirloom.SetCollectedHeirloomFilter

```lua
C_Heirloom.SetCollectedHeirloomFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.SetHeirloomSourceFilter

```lua
C_Heirloom.SetHeirloomSourceFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.SetSearch

```lua
C_Heirloom.SetSearch(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.SetUncollectedHeirloomFilter

```lua
C_Heirloom.SetUncollectedHeirloomFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.ShouldShowHeirloomHelp

```lua
C_Heirloom.ShouldShowHeirloomHelp(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_Heirloom.UpgradeHeirloom

```lua
C_Heirloom.UpgradeHeirloom(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**
