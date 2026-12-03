# C_CombatText

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [CombatText](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatTextDocumentation.lua)

**Functions:** [`GetActiveUnit`](#c_combattextgetactiveunit) · [`GetCurrentEventInfo`](#c_combattextgetcurrenteventinfo) · [`SetActiveUnit`](#c_combattextsetactiveunit)

**Events:** [`COMBAT_TEXT_UPDATE`](events-1.md#combat_text_update)

## Functions

### C_CombatText.GetActiveUnit

```lua
unitTarget = C_CombatText.GetActiveUnit()
```

| Returns | Type | Notes |
|---|---|---|
| `unitTarget` | `string` |  |

Flags: `MayReturnNothing`

### C_CombatText.GetCurrentEventInfo

```lua
C_CombatText.GetCurrentEventInfo()
```

Flags: `SecretReturns`

### C_CombatText.SetActiveUnit

```lua
C_CombatText.SetActiveUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

Flags: `RequiresDeclassifiedUnitIdentity` `SecretArguments=AllowedWhenUntainted`
