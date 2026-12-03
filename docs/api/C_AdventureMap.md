# C_AdventureMap

[API index](README.md)

Namespace · 13 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [AdventureMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureMapDocumentation.lua)

**Functions:** [`Close`](#c_adventuremapclose) · [`GetAdventureMapTextureKit`](#c_adventuremapgetadventuremaptexturekit) · [`GetMapID`](#c_adventuremapgetmapid) · [`GetMapInsetDetailTileInfo`](#c_adventuremapgetmapinsetdetailtileinfo) · [`GetMapInsetInfo`](#c_adventuremapgetmapinsetinfo) · [`GetNumMapInsets`](#c_adventuremapgetnummapinsets) · [`GetNumQuestOffers`](#c_adventuremapgetnumquestoffers) · [`GetNumZoneChoices`](#c_adventuremapgetnumzonechoices) · [`GetQuestInfo`](#c_adventuremapgetquestinfo) · [`GetQuestOfferInfo`](#c_adventuremapgetquestofferinfo) · [`GetQuestPortraitInfo`](#c_adventuremapgetquestportraitinfo) · [`GetZoneChoiceInfo`](#c_adventuremapgetzonechoiceinfo) · [`StartQuest`](#c_adventuremapstartquest)

**Events:** [`ADVENTURE_MAP_CLOSE`](events-1.md#adventure_map_close) · [`ADVENTURE_MAP_OPEN`](events-1.md#adventure_map_open) · [`ADVENTURE_MAP_QUEST_UPDATE`](events-1.md#adventure_map_quest_update) · [`ADVENTURE_MAP_UPDATE_INSETS`](events-1.md#adventure_map_update_insets) · [`ADVENTURE_MAP_UPDATE_POIS`](events-1.md#adventure_map_update_pois)

**Types:** [`AdventureMapQuestPortraitInfo`](#adventuremapquestportraitinfo)

## Functions

### C_AdventureMap.Close

```lua
C_AdventureMap.Close()
```

**Not in Blizzard's docs**

### C_AdventureMap.GetAdventureMapTextureKit

```lua
adventureMapTextureKit = C_AdventureMap.GetAdventureMapTextureKit()
```

| Returns | Type | Notes |
|---|---|---|
| `adventureMapTextureKit` | `textureKit` |  |

### C_AdventureMap.GetMapID

```lua
C_AdventureMap.GetMapID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_AdventureMap.GetMapInsetDetailTileInfo

```lua
C_AdventureMap.GetMapInsetDetailTileInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_AdventureMap.GetMapInsetInfo

```lua
C_AdventureMap.GetMapInsetInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_AdventureMap.GetNumMapInsets

```lua
numMapInsets = C_AdventureMap.GetNumMapInsets()
```

| Returns | Type | Notes |
|---|---|---|
| `numMapInsets` | `number` |  |

### C_AdventureMap.GetNumQuestOffers

```lua
numQuestOffers = C_AdventureMap.GetNumQuestOffers()
```

| Returns | Type | Notes |
|---|---|---|
| `numQuestOffers` | `number` |  |

### C_AdventureMap.GetNumZoneChoices

```lua
numZoneChoices = C_AdventureMap.GetNumZoneChoices()
```

| Returns | Type | Notes |
|---|---|---|
| `numZoneChoices` | `number` |  |

### C_AdventureMap.GetQuestInfo

```lua
C_AdventureMap.GetQuestInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_AdventureMap.GetQuestOfferInfo

```lua
C_AdventureMap.GetQuestOfferInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_AdventureMap.GetQuestPortraitInfo

```lua
info = C_AdventureMap.GetQuestPortraitInfo(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`AdventureMapQuestPortraitInfo`](#adventuremapquestportraitinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_AdventureMap.GetZoneChoiceInfo

```lua
C_AdventureMap.GetZoneChoiceInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_AdventureMap.StartQuest

```lua
C_AdventureMap.StartQuest(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

## Types

### AdventureMapQuestPortraitInfo

Structure · from [AdventureMap](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AdventureMapDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `portraitDisplayID` | `number` |  |
| `mountPortraitDisplayID` | `number` |  |
| `name` | `string` |  |
| `text` | `string` |  |
| `modelSceneID` | `number` | nilable |
