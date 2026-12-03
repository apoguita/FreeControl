# C_CooldownViewer

[API index](README.md)

Namespace · 7 functions on WoW Forever, 7 documented by Blizzard

Blizzard system [CooldownViewer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerDocumentation.lua)

**Functions:** [`GetCooldownViewerCategorySet`](#c_cooldownviewergetcooldownviewercategoryset) · [`GetCooldownViewerCooldownInfo`](#c_cooldownviewergetcooldownviewercooldowninfo) · [`GetGroupBuffItems`](#c_cooldownviewergetgroupbuffitems) · [`GetLayoutData`](#c_cooldownviewergetlayoutdata) · [`GetValidAlertTypes`](#c_cooldownviewergetvalidalerttypes) · [`IsCooldownViewerAvailable`](#c_cooldownvieweriscooldownvieweravailable) · [`SetLayoutData`](#c_cooldownviewersetlayoutdata)

**Events:** [`COOLDOWN_VIEWER_DATA_LOADED`](events-1.md#cooldown_viewer_data_loaded) · [`COOLDOWN_VIEWER_SPELL_OVERRIDE_UPDATED`](events-1.md#cooldown_viewer_spell_override_updated) · [`COOLDOWN_VIEWER_TABLE_HOTFIXED`](events-1.md#cooldown_viewer_table_hotfixed)

**Types:** [`CooldownViewerCooldown`](#cooldownviewercooldown) · [`GroupBuffItem`](#groupbuffitem)

## Functions

### C_CooldownViewer.GetCooldownViewerCategorySet

```lua
cooldownIDs = C_CooldownViewer.GetCooldownViewerCategorySet(category, allowUnlearned)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CooldownViewerCategory`](types.md#enumcooldownviewercategory) |  |
| `allowUnlearned` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `cooldownIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CooldownViewer.GetCooldownViewerCooldownInfo

```lua
cooldownInfo = C_CooldownViewer.GetCooldownViewerCooldownInfo(cooldownID)
```

| Argument | Type | Notes |
|---|---|---|
| `cooldownID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `cooldownInfo` | [`CooldownViewerCooldown`](#cooldownviewercooldown) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_CooldownViewer.GetGroupBuffItems

```lua
groupBuffItems = C_CooldownViewer.GetGroupBuffItems()
```

| Returns | Type | Notes |
|---|---|---|
| `groupBuffItems` | `table`&lt;[`GroupBuffItem`](#groupbuffitem)&gt; |  |

### C_CooldownViewer.GetLayoutData

```lua
data = C_CooldownViewer.GetLayoutData()
```

| Returns | Type | Notes |
|---|---|---|
| `data` | `cstring` |  |

### C_CooldownViewer.GetValidAlertTypes

```lua
validAlertTypes = C_CooldownViewer.GetValidAlertTypes(cooldownID)
```

| Argument | Type | Notes |
|---|---|---|
| `cooldownID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `validAlertTypes` | `table`&lt;[`CooldownViewerAlertEventType`](types.md#enumcooldownvieweralerteventtype)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CooldownViewer.IsCooldownViewerAvailable

```lua
isAvailable, failureReason = C_CooldownViewer.IsCooldownViewerAvailable()
```

| Returns | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |
| `failureReason` | `string` |  |

### C_CooldownViewer.SetLayoutData

```lua
C_CooldownViewer.SetLayoutData(data)
```

| Argument | Type | Notes |
|---|---|---|
| `data` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### CooldownViewerCooldown

Structure · from [CooldownViewer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `cooldownID` | `number` |  |
| `spellID` | `number` | nilable |
| `spellCategoryID` | `number` | nilable |
| `overrideSpellID` | `number` | nilable |
| `overrideTooltipSpellID` | `number` | nilable |
| `equipSlot` | `luaIndex` | nilable |
| `buffSlot` | `luaIndex` | nilable |
| `linkedSpellIDs` | `table`&lt;`number`&gt; |  |
| `selfAura` | `bool` |  |
| `hasAura` | `bool` |  |
| `charges` | `bool` |  |
| `isKnown` | `bool` |  |
| `isInvisible` | `bool` |  |
| `flags` | [`CooldownSetSpellFlags`](types.md#enumcooldownsetspellflags) |  |
| `category` | [`CooldownViewerCategory`](types.md#enumcooldownviewercategory) |  |

### GroupBuffItem

Structure · from [CooldownViewer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CooldownViewerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` | The persisted key for this item, shared by every rank of the spell. |
| `displaySpellID` | `number` | The spell used for name, icon and tooltip: the highest known rank, or the lowest rank if none are known. |
| `name` | `cstring` |  |
| `iconID` | `fileID` |  |
| `flags` | [`GroupBuffItemFlags`](types.md#enumgroupbuffitemflags) |  |
| `isKnown` | `bool` |  |
