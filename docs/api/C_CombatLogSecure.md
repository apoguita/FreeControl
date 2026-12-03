# C_CombatLogSecure

[API index](README.md)

Namespace · 9 functions on WoW Forever, 9 documented by Blizzard

Blizzard system [CombatLogSecure](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CombatLogSecureDocumentation.lua) · Environment `SecureOnly`

**Functions:** [`AddEventFilter`](#c_combatlogsecureaddeventfilter) · [`ClearEventFilters`](#c_combatlogsecurecleareventfilters) · [`CreateCombatLogMessage`](#c_combatlogsecurecreatecombatlogmessage) · [`GetCurrentEntryInfo`](#c_combatlogsecuregetcurrententryinfo) · [`GetCurrentEventInfo`](#c_combatlogsecuregetcurrenteventinfo) · [`GetEntryCount`](#c_combatlogsecuregetentrycount) · [`SeekToNewestEntry`](#c_combatlogsecureseektonewestentry) · [`SeekToPreviousEntry`](#c_combatlogsecureseektopreviousentry) · [`ShouldShowCurrentEntry`](#c_combatlogsecureshouldshowcurrententry)

**Events:** [`COMBAT_LOG_APPLY_FILTER_SETTINGS`](events-1.md#combat_log_apply_filter_settings) · [`COMBAT_LOG_MESSAGE`](events-1.md#combat_log_message) · [`COMBAT_LOG_REFILTER_ENTRIES`](events-1.md#combat_log_refilter_entries)

## Functions

### C_CombatLogSecure.AddEventFilter

```lua
C_CombatLogSecure.AddEventFilter()
```

Flags: `HasRestrictions` · Forever (wowless): `secureonly`

### C_CombatLogSecure.ClearEventFilters

```lua
C_CombatLogSecure.ClearEventFilters()
```

Flags: `HasRestrictions` · Forever (wowless): `secureonly`

### C_CombatLogSecure.CreateCombatLogMessage

```lua
C_CombatLogSecure.CreateCombatLogMessage(message, colorR, colorG, colorB, order)
```

| Argument | Type | Notes |
|---|---|---|
| `message` | `string` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `order` | [`CombatLogMessageOrder`](types.md#enumcombatlogmessageorder) |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_CombatLogSecure.GetCurrentEntryInfo

```lua
C_CombatLogSecure.GetCurrentEntryInfo()
```

Flags: `HasRestrictions` · Forever (wowless): `secureonly`

### C_CombatLogSecure.GetCurrentEventInfo

```lua
C_CombatLogSecure.GetCurrentEventInfo()
```

Flags: `HasRestrictions` · Forever (wowless): `secureonly`

### C_CombatLogSecure.GetEntryCount

```lua
count = C_CombatLogSecure.GetEntryCount(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_CombatLogSecure.SeekToNewestEntry

```lua
isValidEntry = C_CombatLogSecure.SeekToNewestEntry(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `isValidEntry` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_CombatLogSecure.SeekToPreviousEntry

```lua
isValidEntry = C_CombatLogSecure.SeekToPreviousEntry(ignoreFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `ignoreFilter` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `isValidEntry` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `secureonly`

### C_CombatLogSecure.ShouldShowCurrentEntry

```lua
shouldShow = C_CombatLogSecure.ShouldShowCurrentEntry()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `HasRestrictions` · Forever (wowless): `secureonly`
