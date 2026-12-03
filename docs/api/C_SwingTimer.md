# C_SwingTimer

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [SwingTimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SwingTimerDocumentation.lua)

**Functions:** [`EnableRangeCheck`](#c_swingtimerenablerangecheck) · [`IsTargetWithinSwingRange`](#c_swingtimeristargetwithinswingrange)

**Events:** [`PLAYER_SWING`](events-2.md#player_swing) · [`PLAYER_SWING_RANGE_UPDATE`](events-2.md#player_swing_range_update)

**Types:** [`Enum.PlayerSwingType`](#enumplayerswingtype)

## Functions

### C_SwingTimer.EnableRangeCheck

```lua
C_SwingTimer.EnableRangeCheck(swingType, enable)
```

Used in conjunction with PlayerSwingRangeUpdate to inform the UI when the current target goes in or out of auto attack range.

| Argument | Type | Notes |
|---|---|---|
| `swingType` | [`PlayerSwingType`](#enumplayerswingtype) |  |
| `enable` | `bool` | True if changes in range for the swing type should dispatch PlayerSwingRangeUpdate. False if the swing type no longer needs the event. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SwingTimer.IsTargetWithinSwingRange

```lua
isInRange? = C_SwingTimer.IsTargetWithinSwingRange(swingType)
```

Whether the current target is within range of the player's auto attack for the given swing type. Auto attacks only ever apply to the current target, so no other unit can be queried.

| Argument | Type | Notes |
|---|---|---|
| `swingType` | [`PlayerSwingType`](#enumplayerswingtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `isInRange` | `bool` | nilable; Nil when no range check could be made, for example there is no target, the target cannot be attacked, or no weapon is equipped for the swing type. Nil must not be treated as out of range. |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### Enum.PlayerSwingType

Enumeration · from [SwingTimer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SwingTimerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `MainHand` | `0` |  |
| `OffHand` | `1` |  |
| `Ranged` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2
