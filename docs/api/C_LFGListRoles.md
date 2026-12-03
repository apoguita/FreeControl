# C_LFGListRoles

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [LFGListRoles](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListRolesDocumentation.lua)

**Functions:** [`GetRoles`](#c_lfglistrolesgetroles) · [`GetSavedRoles`](#c_lfglistrolesgetsavedroles) · [`SetRoles`](#c_lfglistrolessetroles)

**Events:** [`LFG_LIST_ROLE_UPDATE`](events-2.md#lfg_list_role_update)

## Functions

### C_LFGListRoles.GetRoles

```lua
roles = C_LFGListRoles.GetRoles()
```

| Returns | Type | Notes |
|---|---|---|
| `roles` | [`LFGRoles`](types-2.md#lfgroles) |  |

Flags: `MayReturnNothing`

### C_LFGListRoles.GetSavedRoles

```lua
roles = C_LFGListRoles.GetSavedRoles()
```

| Returns | Type | Notes |
|---|---|---|
| `roles` | [`LFGRoles`](types-2.md#lfgroles) |  |

Flags: `MayReturnNothing`

### C_LFGListRoles.SetRoles

```lua
success = C_LFGListRoles.SetRoles(roles, limitToClassRoles)
```

| Argument | Type | Notes |
|---|---|---|
| `roles` | [`LFGRoles`](types-2.md#lfgroles) |  |
| `limitToClassRoles` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
