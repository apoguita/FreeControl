# C_AssistedCombat

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [AssistedCombat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/AssistedCombatDocumentation.lua)

**Functions:** [`GetActionSpell`](#c_assistedcombatgetactionspell) · [`GetNextCastSpell`](#c_assistedcombatgetnextcastspell) · [`GetRotationSpells`](#c_assistedcombatgetrotationspells) · [`IsAvailable`](#c_assistedcombatisavailable)

**Events:** [`ASSISTED_COMBAT_ACTION_SPELL_CAST`](events-1.md#assisted_combat_action_spell_cast)

## Functions

### C_AssistedCombat.GetActionSpell

```lua
spellID? = C_AssistedCombat.GetActionSpell()
```

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable |

### C_AssistedCombat.GetNextCastSpell

```lua
spellID? = C_AssistedCombat.GetNextCastSpell(checkForVisibleButton)
```

| Argument | Type | Notes |
|---|---|---|
| `checkForVisibleButton` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AssistedCombat.GetRotationSpells

```lua
spellIDs = C_AssistedCombat.GetRotationSpells()
```

| Returns | Type | Notes |
|---|---|---|
| `spellIDs` | `table`&lt;`number`&gt; |  |

### C_AssistedCombat.IsAvailable

```lua
isAvailable, failureReason = C_AssistedCombat.IsAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |
| `failureReason` | `string` |  |
