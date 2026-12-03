# C_RestrictedActions

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [RestrictedActions](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/RestrictedActionsDocumentation.lua)

**Functions:** [`CheckAllowProtectedFunctions`](#c_restrictedactionscheckallowprotectedfunctions) · [`GetAddOnRestrictionState`](#c_restrictedactionsgetaddonrestrictionstate) · [`IsAddOnRestrictionActive`](#c_restrictedactionsisaddonrestrictionactive)

**Events:** [`ADDON_ACTION_BLOCKED`](events-1.md#addon_action_blocked) · [`ADDON_ACTION_FORBIDDEN`](events-1.md#addon_action_forbidden) · [`ADDON_RESTRICTION_STATE_CHANGED`](events-1.md#addon_restriction_state_changed) · [`MACRO_ACTION_BLOCKED`](events-2.md#macro_action_blocked) · [`MACRO_ACTION_FORBIDDEN`](events-2.md#macro_action_forbidden)

## Functions

### C_RestrictedActions.CheckAllowProtectedFunctions

```lua
protectedFunctionsAllowed = C_RestrictedActions.CheckAllowProtectedFunctions(object, silent)
```

Returns true if the calling context has permissions to call protected functions on the supplied object.

| Argument | Type | Notes |
|---|---|---|
| `object` | `FrameScriptObject` |  |
| `silent` | `bool` | default `false`; If true, don't signal blocked action errors if protected function calls are disallowed. |

| Returns | Type | Notes |
|---|---|---|
| `protectedFunctionsAllowed` | `bool` |  |

Flags: `SecureHooksAllowed=false` `SecretArguments=AllowedWhenUntainted`

### C_RestrictedActions.GetAddOnRestrictionState

```lua
state = C_RestrictedActions.GetAddOnRestrictionState(type)
```

Returns the current state of an addon restriction type.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`AddOnRestrictionType`](types.md#enumaddonrestrictiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `state` | [`AddOnRestrictionState`](types.md#enumaddonrestrictionstate) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RestrictedActions.IsAddOnRestrictionActive

```lua
active = C_RestrictedActions.IsAddOnRestrictionActive(type)
```

Returns true if an addon restriction type is in an active state. Will always return false during dispatch of ADDON_RESTRICTION_STATE_CHANGED.

| Argument | Type | Notes |
|---|---|---|
| `type` | [`AddOnRestrictionType`](types.md#enumaddonrestrictiontype) |  |

| Returns | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
