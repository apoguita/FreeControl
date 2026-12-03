# C_SpellDiminish

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [SpellDiminishUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDiminishUIDocumentation.lua)

**Functions:** [`GetAllSpellDiminishCategories`](#c_spelldiminishgetallspelldiminishcategories) · [`GetSpellDiminishCategoryInfo`](#c_spelldiminishgetspelldiminishcategoryinfo) · [`IsSystemSupported`](#c_spelldiminishissystemsupported) · [`ShouldTrackSpellDiminishCategory`](#c_spelldiminishshouldtrackspelldiminishcategory)

**Events:** [`UNIT_SPELL_DIMINISH_CATEGORY_STATE_UPDATED`](events-2.md#unit_spell_diminish_category_state_updated)

**Types:** [`SpellDiminishCategoryInfo`](#spelldiminishcategoryinfo) · [`SpellDiminishTrackerInfo`](#spelldiminishtrackerinfo)

## Functions

### C_SpellDiminish.GetAllSpellDiminishCategories

```lua
categories = C_SpellDiminish.GetAllSpellDiminishCategories(ruleset?)
```

| Argument | Type | Notes |
|---|---|---|
| `ruleset` | [`SpellDiminishRuleset`](types-2.md#enumspelldiminishruleset) | optional |

| Returns | Type | Notes |
|---|---|---|
| `categories` | `table`&lt;[`SpellDiminishCategoryInfo`](#spelldiminishcategoryinfo)&gt; |  |

Flags: `RequiresSpellDiminishUI` `SecretArguments=AllowedWhenUntainted`

### C_SpellDiminish.GetSpellDiminishCategoryInfo

```lua
categoryInfo? = C_SpellDiminish.GetSpellDiminishCategoryInfo(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`SpellDiminishCategory`](types-2.md#enumspelldiminishcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryInfo` | [`SpellDiminishCategoryInfo`](#spelldiminishcategoryinfo) | nilable |

Flags: `RequiresSpellDiminishUI` `SecretArguments=AllowedWhenUntainted`

### C_SpellDiminish.IsSystemSupported

```lua
isSystemSupported = C_SpellDiminish.IsSystemSupported()
```

| Returns | Type | Notes |
|---|---|---|
| `isSystemSupported` | `bool` |  |

### C_SpellDiminish.ShouldTrackSpellDiminishCategory

```lua
isTracked = C_SpellDiminish.ShouldTrackSpellDiminishCategory(category, ruleset)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`SpellDiminishCategory`](types-2.md#enumspelldiminishcategory) |  |
| `ruleset` | [`SpellDiminishRuleset`](types-2.md#enumspelldiminishruleset) |  |

| Returns | Type | Notes |
|---|---|---|
| `isTracked` | `bool` |  |

Flags: `RequiresSpellDiminishUI` `SecretReturns` `SecretArguments=AllowedWhenUntainted`

## Types

### SpellDiminishCategoryInfo

Structure · from [SpellDiminishUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDiminishUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `category` | [`SpellDiminishCategory`](types-2.md#enumspelldiminishcategory) |  |
| `name` | `cstring` |  |
| `icon` | `fileID` | nilable |

### SpellDiminishTrackerInfo

Structure · from [SpellDiminishUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellDiminishUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `category` | [`SpellDiminishCategory`](types-2.md#enumspelldiminishcategory) |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `showCountdown` | `bool` |  |
| `isImmune` | `bool` |  |
