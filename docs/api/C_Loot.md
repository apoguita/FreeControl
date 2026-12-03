# C_Loot

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [Loot](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LootDocumentation.lua)

**Functions:** [`GetLootRollDuration`](#c_lootgetlootrollduration) · [`IsLegacyLootModeEnabled`](#c_lootislegacylootmodeenabled)

**Events:** [`AZERITE_EMPOWERED_ITEM_LOOTED`](events-1.md#azerite_empowered_item_looted) · [`BONUS_ROLL_ACTIVATE`](events-1.md#bonus_roll_activate) · [`BONUS_ROLL_DEACTIVATE`](events-1.md#bonus_roll_deactivate) · [`BONUS_ROLL_FAILED`](events-1.md#bonus_roll_failed) · [`BONUS_ROLL_RESULT`](events-1.md#bonus_roll_result) · [`BONUS_ROLL_STARTED`](events-1.md#bonus_roll_started) · [`CANCEL_ALL_LOOT_ROLLS`](events-1.md#cancel_all_loot_rolls) · [`CANCEL_LOOT_ROLL`](events-1.md#cancel_loot_roll) · [`CONFIRM_DISENCHANT_ROLL`](events-1.md#confirm_disenchant_roll) · [`CONFIRM_LOOT_ROLL`](events-1.md#confirm_loot_roll) · [`ENCOUNTER_LOOT_RECEIVED`](events-1.md#encounter_loot_received) · [`GARRISON_MISSION_BONUS_ROLL_LOOT`](events-1.md#garrison_mission_bonus_roll_loot) · [`ITEM_PUSH`](events-2.md#item_push) · [`LEGACY_LOOT_RULES_CHANGED`](events-2.md#legacy_loot_rules_changed) · [`LOOT_BIND_CONFIRM`](events-2.md#loot_bind_confirm) · [`LOOT_CLOSED`](events-2.md#loot_closed) · [`LOOT_ITEM_AVAILABLE`](events-2.md#loot_item_available) · [`LOOT_ITEM_ROLL_WON`](events-2.md#loot_item_roll_won) · [`LOOT_OPENED`](events-2.md#loot_opened) · [`LOOT_READY`](events-2.md#loot_ready) · [`LOOT_ROLLS_COMPLETE`](events-2.md#loot_rolls_complete) · [`LOOT_SLOT_CHANGED`](events-2.md#loot_slot_changed) · [`LOOT_SLOT_CLEARED`](events-2.md#loot_slot_cleared) · [`MAIN_SPEC_NEED_ROLL`](events-2.md#main_spec_need_roll) · [`OPEN_MASTER_LOOT_LIST`](events-2.md#open_master_loot_list) · [`PET_BATTLE_LOOT_RECEIVED`](events-2.md#pet_battle_loot_received) · [`PLAYER_LOOT_SPEC_UPDATED`](events-2.md#player_loot_spec_updated) · [`QUEST_CURRENCY_LOOT_RECEIVED`](events-2.md#quest_currency_loot_received) · [`QUEST_LOOT_RECEIVED`](events-2.md#quest_loot_received) · [`SHOW_LOOT_TOAST`](events-2.md#show_loot_toast) · [`SHOW_LOOT_TOAST_LEGENDARY_LOOTED`](events-2.md#show_loot_toast_legendary_looted) · [`SHOW_LOOT_TOAST_UPGRADE`](events-2.md#show_loot_toast_upgrade) · [`SHOW_PVP_FACTION_LOOT_TOAST`](events-2.md#show_pvp_faction_loot_toast) · [`SHOW_RATED_PVP_REWARD_TOAST`](events-2.md#show_rated_pvp_reward_toast) · [`START_LOOT_ROLL`](events-2.md#start_loot_roll) · [`TRIAL_CAP_REACHED_MONEY`](events-2.md#trial_cap_reached_money) · [`UPDATE_MASTER_LOOT_LIST`](events-2.md#update_master_loot_list)

## Functions

### C_Loot.GetLootRollDuration

```lua
duration? = C_Loot.GetLootRollDuration(rollID)
```

| Argument | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `duration` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Loot.IsLegacyLootModeEnabled

```lua
isLegacyLootModeEnabled = C_Loot.IsLegacyLootModeEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isLegacyLootModeEnabled` | `bool` |  |
