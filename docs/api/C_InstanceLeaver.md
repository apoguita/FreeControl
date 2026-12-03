# C_InstanceLeaver

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [InstanceLeaverInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceLeaverInfoDocumentation.lua)

**Functions:** [`IsPlayerLeaver`](#c_instanceleaverisplayerleaver)

**Events:** [`INSTANCE_LEAVER_STATUS_CHANGED`](events-2.md#instance_leaver_status_changed)

## Functions

### C_InstanceLeaver.IsPlayerLeaver

```lua
isLeaver = C_InstanceLeaver.IsPlayerLeaver()
```

Returns whether the player is considered a leaver for repeatedly abandoning mythic+ groups.

| Returns | Type | Notes |
|---|---|---|
| `isLeaver` | `bool` |  |
