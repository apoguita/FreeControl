# C_Roleset

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [RolesetSystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RolesetSystemDocumentation.lua)

**Functions:** [`ApplyRolesetFilters`](#c_rolesetapplyrolesetfilters) · [`GetActiveAllowedRolesets`](#c_rolesetgetactiveallowedrolesets) · [`GetActiveBlockedRolesets`](#c_rolesetgetactiveblockedrolesets)

## Functions

### C_Roleset.ApplyRolesetFilters

```lua
C_Roleset.ApplyRolesetFilters(blockedRolesets, allowedRolesets)
```

Sets or clears both blocklist and allowlist filters atomically with a single visibility reevaluation. Pass an empty table to clear the corresponding filter.

| Argument | Type | Notes |
|---|---|---|
| `blockedRolesets` | `table`&lt;`string`&gt; |  |
| `allowedRolesets` | `table`&lt;`string`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Roleset.GetActiveAllowedRolesets

```lua
allowedRolesets = C_Roleset.GetActiveAllowedRolesets()
```

Returns the rolesets in the currently active allowlist.

| Returns | Type | Notes |
|---|---|---|
| `allowedRolesets` | `table`&lt;`string`&gt; |  |

### C_Roleset.GetActiveBlockedRolesets

```lua
blockedRolesets = C_Roleset.GetActiveBlockedRolesets()
```

Returns the rolesets in the currently active blocklist.

| Returns | Type | Notes |
|---|---|---|
| `blockedRolesets` | `table`&lt;`string`&gt; |  |
