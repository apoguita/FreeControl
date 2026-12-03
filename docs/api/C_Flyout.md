# C_Flyout

[API index](README.md)

Namespace · 6 functions on WoW Forever, 6 documented by Blizzard

Blizzard system [Flyout](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FlyoutDocumentation.lua)

**Functions:** [`FlyoutHasSpell`](#c_flyoutflyouthasspell) · [`GetFlyoutID`](#c_flyoutgetflyoutid) · [`GetFlyoutInfo`](#c_flyoutgetflyoutinfo) · [`GetFlyoutSlotInfo`](#c_flyoutgetflyoutslotinfo) · [`GetFlyoutTexture`](#c_flyoutgetflyouttexture) · [`GetNumFlyouts`](#c_flyoutgetnumflyouts)

**Types:** [`FlyoutInfo`](#flyoutinfo) · [`FlyoutSlotInfo`](#flyoutslotinfo)

## Functions

### C_Flyout.FlyoutHasSpell

```lua
hasSpell = C_Flyout.FlyoutHasSpell(flyoutID, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSpell` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetFlyoutID

```lua
flyoutID = C_Flyout.GetFlyoutID(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetFlyoutInfo

```lua
info = C_Flyout.GetFlyoutInfo(flyoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`FlyoutInfo`](#flyoutinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetFlyoutSlotInfo

```lua
slotInfo = C_Flyout.GetFlyoutSlotInfo(flyoutID, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |
| `slotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `slotInfo` | [`FlyoutSlotInfo`](#flyoutslotinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetFlyoutTexture

```lua
textureID = C_Flyout.GetFlyoutTexture(flyoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `textureID` | `fileID` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetNumFlyouts

```lua
numFlyouts = C_Flyout.GetNumFlyouts()
```

| Returns | Type | Notes |
|---|---|---|
| `numFlyouts` | `number` |  |

## Types

### FlyoutInfo

Structure · from [Flyout](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FlyoutDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
| `numSlots` | `number` |  |
| `isKnown` | `bool` |  |

### FlyoutSlotInfo

Structure · from [Flyout](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/FlyoutDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `overrideSpellID` | `number` |  |
| `isKnown` | `bool` |  |
| `name` | `string` | nilable |
| `specID` | `number` | nilable |
