# C_GamepadUI

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [GamepadUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamepadUIDocumentation.lua)

**Functions:** [`GetFirstGamepadActionBarStorageSlotIndexForActiveStance`](#c_gamepaduigetfirstgamepadactionbarstorageslotindexforactivestance) · [`GetFirstGamepadActionStorageSlotIndex`](#c_gamepaduigetfirstgamepadactionstorageslotindex) · [`GetFirstGamepadPetActionStorageSlotIndex`](#c_gamepaduigetfirstgamepadpetactionstorageslotindex) · [`IsValidGamepadActionStorageSlotIndex`](#c_gamepaduiisvalidgamepadactionstorageslotindex) · [`IsValidGamepadPossessBarStorageSlotIndex`](#c_gamepaduiisvalidgamepadpossessbarstorageslotindex)

**Events:** [`GAMEPAD_POSSESS_BAR_OVERRIDE_CHANGED`](events-1.md#gamepad_possess_bar_override_changed) · [`GAMEPAD_STANCE_BAR_OVERRIDE_CHANGED`](events-1.md#gamepad_stance_bar_override_changed)

**Types:** [`Constants.GamepadActionBarConstants`](#constantsgamepadactionbarconstants) · [`Enum.GamepadPossessBarOverride`](#enumgamepadpossessbaroverride) · [`Enum.GamepadStanceBarOverride`](#enumgamepadstancebaroverride)

## Functions

### C_GamepadUI.GetFirstGamepadActionBarStorageSlotIndexForActiveStance

```lua
activeStanceFirstGamepadStorageSlotIndex? = C_GamepadUI.GetFirstGamepadActionBarStorageSlotIndexForActiveStance()
```

| Returns | Type | Notes |
|---|---|---|
| `activeStanceFirstGamepadStorageSlotIndex` | `luaIndex` | nilable |

### C_GamepadUI.GetFirstGamepadActionStorageSlotIndex

```lua
firstGamepadActionStorageSlotIndex = C_GamepadUI.GetFirstGamepadActionStorageSlotIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `firstGamepadActionStorageSlotIndex` | `luaIndex` |  |

### C_GamepadUI.GetFirstGamepadPetActionStorageSlotIndex

```lua
firstGamepadPetActionStorageSlotID = C_GamepadUI.GetFirstGamepadPetActionStorageSlotIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `firstGamepadPetActionStorageSlotID` | `luaIndex` |  |

### C_GamepadUI.IsValidGamepadActionStorageSlotIndex

```lua
isValid = C_GamepadUI.IsValidGamepadActionStorageSlotIndex(gamepadActionStorageSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `gamepadActionStorageSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GamepadUI.IsValidGamepadPossessBarStorageSlotIndex

```lua
isValid = C_GamepadUI.IsValidGamepadPossessBarStorageSlotIndex(gamepadPossessBarStorageSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `gamepadPossessBarStorageSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Constants.GamepadActionBarConstants

Constants · from [GamepadUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamepadUIDocumentation.lua)

| Name | Type | Value |
|---|---|---|
| `NUM_SLOTS_PER_GAMEPAD_ACTION_BAR_GROUP` | `number` | `4` |
| `NUM_GROUPS_PER_GAMEPAD_ACTION_BAR` | `number` | `2` |
| `NUM_SLOTS_PER_GAMEPAD_ACTION_BAR` | `number` | `Constants.GamepadActionBarConstants.NUM_SLOTS_PER_GAMEPAD_ACTION_BAR_GROUP * Constants.GamepadActionBarConstants.NUM_GROUPS_PER_GAMEPAD_ACTION_BAR` |
| `NUM_PAGEABLE_BARS_IN_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `4` |
| `NUM_PAGEABLE_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT_STANDARD_PAGE` | `number` | `Constants.GamepadActionBarConstants.NUM_PAGEABLE_BARS_IN_GAMEPAD_ACTION_BAR_PAGE_UNIT * Constants.GamepadActionBarConstants.NUM_SLOTS_PER_GAMEPAD_ACTION_BAR` |
| `NUM_RESERVED_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `4` |
| `NUM_PAGES_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `4` |
| `NUM_STANDARD_PAGES_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `3` |
| `GAMEPAD_ACTION_BAR_PAGE_UNIT_SPECIAL_PAGE_INDEX` | `number` | `4` |
| `NUM_PAGEABLE_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` | `number` | `Constants.GamepadActionBarConstants.NUM_PAGEABLE_SLOTS_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT_STANDARD_PAGE * Constants.GamepadActionBarConstants.NUM_STANDARD_PAGES_PER_GAMEPAD_ACTION_BAR_PAGE_UNIT` |
| `NUM_GAMEPAD_STANCE_ACTION_BARS` | `number` | `5` |

### Enum.GamepadPossessBarOverride

Enumeration · from [GamepadUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamepadUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SpecialPageTopBar` | `1` |  |
| `Page1LeftBar` | `2` |  |
| `Page1RightBar` | `3` |  |
| `Page1BottomBar` | `4` |  |
| `Page2TopBar` | `5` |  |
| `Page2LeftBar` | `6` |  |
| `Page2RightBar` | `7` |  |
| `Page2BottomBar` | `8` |  |
| `Page3TopBar` | `9` |  |
| `Page3LeftBar` | `10` |  |
| `Page3RightBar` | `11` |  |
| `Page3BottomBar` | `12` |  |

NumValues 12, MinValue 1, MaxValue 12

### Enum.GamepadStanceBarOverride

Enumeration · from [GamepadUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/GamepadUIDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `1` |  |
| `Page1LeftBar` | `2` |  |
| `Page1RightBar` | `3` |  |
| `Page1BottomBar` | `4` |  |
| `Page2TopBar` | `5` |  |
| `Page2LeftBar` | `6` |  |
| `Page2RightBar` | `7` |  |
| `Page2BottomBar` | `8` |  |
| `Page3TopBar` | `9` |  |
| `Page3LeftBar` | `10` |  |
| `Page3RightBar` | `11` |  |
| `Page3BottomBar` | `12` |  |

NumValues 12, MinValue 1, MaxValue 12
