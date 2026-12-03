# C_PaperDollInfo

[API index](README.md)

Namespace · 21 functions on WoW Forever, 21 documented by Blizzard

Blizzard system [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua)

**Functions:** [`AmmoNeeded`](#c_paperdollinfoammoneeded) · [`CanAutoEquipCursorItem`](#c_paperdollinfocanautoequipcursoritem) · [`CancelTemporaryEnchantment`](#c_paperdollinfocanceltemporaryenchantment) · [`CursorCanGoInSlot`](#c_paperdollinfocursorcangoinslot) · [`GetArmorEffectiveness`](#c_paperdollinfogetarmoreffectiveness) · [`GetArmorEffectivenessAgainstTarget`](#c_paperdollinfogetarmoreffectivenessagainsttarget) · [`GetInspectAzeriteItemEmpoweredChoices`](#c_paperdollinfogetinspectazeriteitemempoweredchoices) · [`GetInspectGuildInfo`](#c_paperdollinfogetinspectguildinfo) · [`GetInspectItemLevel`](#c_paperdollinfogetinspectitemlevel) · [`GetInspectRatedBGBlitzData`](#c_paperdollinfogetinspectratedbgblitzdata) · [`GetInspectRatedBGData`](#c_paperdollinfogetinspectratedbgdata) · [`GetInspectRatedSoloShuffleData`](#c_paperdollinfogetinspectratedsoloshuffledata) · [`GetInventorySlotInfo`](#c_paperdollinfogetinventoryslotinfo) · [`GetInventorySlotInfoForInvSlot`](#c_paperdollinfogetinventoryslotinfoforinvslot) · [`GetMinItemLevel`](#c_paperdollinfogetminitemlevel) · [`GetStaggerPercentage`](#c_paperdollinfogetstaggerpercentage) · [`GetTemporaryEnchantmentInfo`](#c_paperdollinfogettemporaryenchantmentinfo) · [`IsInventorySlotEnabled`](#c_paperdollinfoisinventoryslotenabled) · [`IsRangedSlotShown`](#c_paperdollinfoisrangedslotshown) · [`OffhandHasShield`](#c_paperdollinfooffhandhasshield) · [`OffhandHasWeapon`](#c_paperdollinfooffhandhasweapon)

**Events:** [`AVOIDANCE_UPDATE`](events-1.md#avoidance_update) · [`CHARACTER_POINTS_CHANGED`](events-1.md#character_points_changed) · [`CHARACTER_UPGRADE_SPELL_TIER_SET`](events-1.md#character_upgrade_spell_tier_set) · [`COMBAT_RATING_UPDATE`](events-1.md#combat_rating_update) · [`DISABLE_XP_GAIN`](events-1.md#disable_xp_gain) · [`ENABLE_XP_GAIN`](events-1.md#enable_xp_gain) · [`EQUIP_BIND_CONFIRM`](events-1.md#equip_bind_confirm) · [`INSPECT_HONOR_UPDATE`](events-2.md#inspect_honor_update) · [`INSPECT_READY`](events-2.md#inspect_ready) · [`LIFESTEAL_UPDATE`](events-2.md#lifesteal_update) · [`MASTERY_UPDATE`](events-2.md#mastery_update) · [`PET_STATS_UPDATE`](events-2.md#pet_stats_update) · [`PLAYER_AVG_ITEM_LEVEL_UPDATE`](events-2.md#player_avg_item_level_update) · [`PLAYER_EQUIPMENT_CHANGED`](events-2.md#player_equipment_changed) · [`PROFESSION_EQUIPMENT_CHANGED`](events-2.md#profession_equipment_changed) · [`PVP_POWER_UPDATE`](events-2.md#pvp_power_update) · [`SPEED_UPDATE`](events-2.md#speed_update) · [`SPELL_POWER_CHANGED`](events-2.md#spell_power_changed) · [`STURDINESS_UPDATE`](events-2.md#sturdiness_update) · [`UPDATE_FACTION`](events-2.md#update_faction) · [`UPDATE_INVENTORY_ALERTS`](events-2.md#update_inventory_alerts) · [`UPDATE_INVENTORY_DURABILITY`](events-2.md#update_inventory_durability) · [`WEAPON_SLOT_CHANGED`](events-2.md#weapon_slot_changed)

**Types:** [`InspectGuildInfo`](#inspectguildinfo) · [`InspectPVPData`](#inspectpvpdata) · [`InspectRatedBGData`](#inspectratedbgdata) · [`TemporaryItemEnchantInfo`](#temporaryitemenchantinfo)

## Functions

### C_PaperDollInfo.AmmoNeeded

```lua
ammoNeeded = C_PaperDollInfo.AmmoNeeded()
```

| Returns | Type | Notes |
|---|---|---|
| `ammoNeeded` | `bool` |  |

### C_PaperDollInfo.CanAutoEquipCursorItem

```lua
canAutoEquip = C_PaperDollInfo.CanAutoEquipCursorItem()
```

| Returns | Type | Notes |
|---|---|---|
| `canAutoEquip` | `bool` |  |

### C_PaperDollInfo.CancelTemporaryEnchantment

```lua
C_PaperDollInfo.CancelTemporaryEnchantment(slot)
```

Cancels active temporary enchantments on inventory slot items.

| Argument | Type | Notes |
|---|---|---|
| `slot` | `LuaInventorySlot` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.CursorCanGoInSlot

```lua
canOccupySlot = C_PaperDollInfo.CursorCanGoInSlot(slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `canOccupySlot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetArmorEffectiveness

```lua
effectiveness = C_PaperDollInfo.GetArmorEffectiveness(armor, attackerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `armor` | `number` |  |
| `attackerLevel` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `effectiveness` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetArmorEffectivenessAgainstTarget

```lua
effectiveness? = C_PaperDollInfo.GetArmorEffectivenessAgainstTarget(armor)
```

| Argument | Type | Notes |
|---|---|---|
| `armor` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `effectiveness` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInspectAzeriteItemEmpoweredChoices

```lua
azeritePowerIDs = C_PaperDollInfo.GetInspectAzeriteItemEmpoweredChoices(unit, equipmentSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `equipmentSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `azeritePowerIDs` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInspectGuildInfo

```lua
achievementPoints, numMembers, guildName, realmName = C_PaperDollInfo.GetInspectGuildInfo(unitString)
```

| Argument | Type | Notes |
|---|---|---|
| `unitString` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `achievementPoints` | `number` |  |
| `numMembers` | `number` |  |
| `guildName` | `string` |  |
| `realmName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInspectItemLevel

```lua
equippedItemLevel = C_PaperDollInfo.GetInspectItemLevel(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `equippedItemLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInspectRatedBGBlitzData

```lua
ratedBGBlitzData = C_PaperDollInfo.GetInspectRatedBGBlitzData()
```

| Returns | Type | Notes |
|---|---|---|
| `ratedBGBlitzData` | [`InspectPVPData`](#inspectpvpdata) |  |

### C_PaperDollInfo.GetInspectRatedBGData

```lua
ratedBGData = C_PaperDollInfo.GetInspectRatedBGData()
```

| Returns | Type | Notes |
|---|---|---|
| `ratedBGData` | [`InspectRatedBGData`](#inspectratedbgdata) |  |

### C_PaperDollInfo.GetInspectRatedSoloShuffleData

```lua
ratedSoloShuffleData = C_PaperDollInfo.GetInspectRatedSoloShuffleData()
```

| Returns | Type | Notes |
|---|---|---|
| `ratedSoloShuffleData` | [`InspectPVPData`](#inspectpvpdata) |  |

### C_PaperDollInfo.GetInventorySlotInfo

```lua
invSlot, slotTexture, checkRelic = C_PaperDollInfo.GetInventorySlotInfo(slotName)
```

| Argument | Type | Notes |
|---|---|---|
| `slotName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `invSlot` | `number` |  |
| `slotTexture` | `fileID` |  |
| `checkRelic` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInventorySlotInfoForInvSlot

```lua
invSlot, slotTexture, checkRelic, slotName = C_PaperDollInfo.GetInventorySlotInfoForInvSlot(invSlotValue)
```

| Argument | Type | Notes |
|---|---|---|
| `invSlotValue` | `number` | This is the Lua version of the INVSLOT enum, not a luaIndex |

| Returns | Type | Notes |
|---|---|---|
| `invSlot` | `number` |  |
| `slotTexture` | `fileID` |  |
| `checkRelic` | `bool` |  |
| `slotName` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetMinItemLevel

```lua
minItemLevel? = C_PaperDollInfo.GetMinItemLevel()
```

| Returns | Type | Notes |
|---|---|---|
| `minItemLevel` | `number` | nilable |

### C_PaperDollInfo.GetStaggerPercentage

```lua
stagger, staggerAgainstTarget? = C_PaperDollInfo.GetStaggerPercentage(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Returns | Type | Notes |
|---|---|---|
| `stagger` | `number` |  |
| `staggerAgainstTarget` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetTemporaryEnchantmentInfo

```lua
enchantInfo = C_PaperDollInfo.GetTemporaryEnchantmentInfo(slot)
```

Queries information about active temporary enchants on inventory slot items.

| Argument | Type | Notes |
|---|---|---|
| `slot` | `LuaInventorySlot` | An appropriate INVSLOT_ constant. |

| Returns | Type | Notes |
|---|---|---|
| `enchantInfo` | [`TemporaryItemEnchantInfo`](#temporaryitemenchantinfo) | Returns nothing if no temporary enchantment is active for this slot. |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.IsInventorySlotEnabled

```lua
isEnabled = C_PaperDollInfo.IsInventorySlotEnabled(slotName)
```

| Argument | Type | Notes |
|---|---|---|
| `slotName` | `stringView` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.IsRangedSlotShown

```lua
isShown = C_PaperDollInfo.IsRangedSlotShown()
```

| Returns | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

### C_PaperDollInfo.OffhandHasShield

```lua
offhandHasShield = C_PaperDollInfo.OffhandHasShield()
```

| Returns | Type | Notes |
|---|---|---|
| `offhandHasShield` | `bool` |  |

### C_PaperDollInfo.OffhandHasWeapon

```lua
offhandHasWeapon = C_PaperDollInfo.OffhandHasWeapon()
```

| Returns | Type | Notes |
|---|---|---|
| `offhandHasWeapon` | `bool` |  |

## Types

### InspectGuildInfo

Structure · from [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `achievementPoints` | `number` |  |
| `numMembers` | `number` |  |
| `guildName` | `string` |  |
| `realmName` | `string` |  |

### InspectPVPData

Structure · from [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `rating` | `number` |  |
| `gamesWon` | `number` |  |
| `gamesPlayed` | `number` |  |
| `roundsWon` | `number` |  |
| `roundsPlayed` | `number` |  |

### InspectRatedBGData

Structure · from [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `rating` | `number` |  |
| `played` | `number` |  |
| `won` | `number` |  |

### TemporaryItemEnchantInfo

Structure · from [PaperDollInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PaperDollInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `enchantID` | `number` |  |
| `remainingTimeMs` | `number` |  |
| `chargesRemaining` | `number` |  |
| `hasExpirationTime` | `bool` |  |
