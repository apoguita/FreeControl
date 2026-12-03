# C_CombatLog

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [CombatLog](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogDocumentation.lua)

**Functions:** [`ApplyFilterSettings`](#c_combatlogapplyfiltersettings) · [`AreFilteredEventsEnabled`](#c_combatlogarefilteredeventsenabled) · [`ClearEntries`](#c_combatlogclearentries) · [`DoesObjectMatchFilter`](#c_combatlogdoesobjectmatchfilter) · [`GetEntryRetentionTime`](#c_combatloggetentryretentiontime) · [`GetMessageLimit`](#c_combatloggetmessagelimit) · [`IsCombatLogRestricted`](#c_combatlogiscombatlogrestricted) · [`RefilterEntries`](#c_combatlogrefilterentries) · [`SetEntryRetentionTime`](#c_combatlogsetentryretentiontime) · [`SetFilteredEventsEnabled`](#c_combatlogsetfilteredeventsenabled) · [`SetMessageLimit`](#c_combatlogsetmessagelimit)

**Events:** [`COMBAT_LOG_ENTRIES_CLEARED`](events-1.md#combat_log_entries_cleared) · [`COMBAT_LOG_EVENT`](events-1.md#combat_log_event) · [`COMBAT_LOG_EVENT_UNFILTERED`](events-1.md#combat_log_event_unfiltered) · [`COMBAT_LOG_MESSAGE_LIMIT_CHANGED`](events-1.md#combat_log_message_limit_changed)

## Functions

### C_CombatLog.ApplyFilterSettings

```lua
C_CombatLog.ApplyFilterSettings(filterSettings)
```

| Argument | Type | Notes |
|---|---|---|
| `filterSettings` | `LuaValueVariant` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.AreFilteredEventsEnabled

```lua
enabled = C_CombatLog.AreFilteredEventsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_CombatLog.ClearEntries

```lua
C_CombatLog.ClearEntries()
```

### C_CombatLog.DoesObjectMatchFilter

```lua
matches = C_CombatLog.DoesObjectMatchFilter(mask, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `mask` | [`CombatLogObject`](types.md#enumcombatlogobject) |  |
| `flags` | [`CombatLogObject`](types.md#enumcombatlogobject) |  |

| Returns | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.GetEntryRetentionTime

```lua
retentionTime = C_CombatLog.GetEntryRetentionTime()
```

| Returns | Type | Notes |
|---|---|---|
| `retentionTime` | `number` |  |

### C_CombatLog.GetMessageLimit

```lua
messageLimit = C_CombatLog.GetMessageLimit()
```

| Returns | Type | Notes |
|---|---|---|
| `messageLimit` | `number` |  |

### C_CombatLog.IsCombatLogRestricted

```lua
restricted = C_CombatLog.IsCombatLogRestricted()
```

| Returns | Type | Notes |
|---|---|---|
| `restricted` | `bool` |  |

### C_CombatLog.RefilterEntries

```lua
C_CombatLog.RefilterEntries()
```

### C_CombatLog.SetEntryRetentionTime

```lua
C_CombatLog.SetEntryRetentionTime(retentionTime)
```

| Argument | Type | Notes |
|---|---|---|
| `retentionTime` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.SetFilteredEventsEnabled

```lua
C_CombatLog.SetFilteredEventsEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CombatLog.SetMessageLimit

```lua
C_CombatLog.SetMessageLimit(messageLimit)
```

| Argument | Type | Notes |
|---|---|---|
| `messageLimit` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
