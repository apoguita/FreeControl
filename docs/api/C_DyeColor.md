# C_DyeColor

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [DyeColorInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DyeColorInfoDocumentation.lua)

**Functions:** [`GetAllDyeColorCategories`](#c_dyecolorgetalldyecolorcategories) · [`GetAllDyeColors`](#c_dyecolorgetalldyecolors) · [`GetDyeColorCategoryInfo`](#c_dyecolorgetdyecolorcategoryinfo) · [`GetDyeColorInfo`](#c_dyecolorgetdyecolorinfo) · [`GetDyeColorsForItem`](#c_dyecolorgetdyecolorsforitem) · [`GetDyeColorsForItemLocation`](#c_dyecolorgetdyecolorsforitemlocation) · [`GetDyeColorsInCategory`](#c_dyecolorgetdyecolorsincategory) · [`IsDyeColorOwned`](#c_dyecolorisdyecolorowned)

**Events:** [`DYE_COLOR_CATEGORY_UPDATED`](events-1.md#dye_color_category_updated) · [`DYE_COLOR_UPDATED`](events-1.md#dye_color_updated)

## Functions

### C_DyeColor.GetAllDyeColorCategories

```lua
dyeColorCategoryIDs = C_DyeColor.GetAllDyeColorCategories()
```

| Returns | Type | Notes |
|---|---|---|
| `dyeColorCategoryIDs` | `table`&lt;`number`&gt; |  |

### C_DyeColor.GetAllDyeColors

```lua
dyeColorIDs = C_DyeColor.GetAllDyeColors(ownedColorsOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedColorsOnly` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `dyeColorIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorCategoryInfo

```lua
dyeColorCategoryInfo? = C_DyeColor.GetDyeColorCategoryInfo(dyeColorCategoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `dyeColorCategoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `dyeColorCategoryInfo` | [`DyeColorCategoryDisplayInfo`](types.md#dyecolorcategorydisplayinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorInfo

```lua
dyeColorInfo? = C_DyeColor.GetDyeColorInfo(dyeColorID)
```

| Argument | Type | Notes |
|---|---|---|
| `dyeColorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `dyeColorInfo` | [`DyeColorDisplayInfo`](types.md#dyecolordisplayinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorsForItem

```lua
dyeColorIDs = C_DyeColor.GetDyeColorsForItem(itemLinkOrID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLinkOrID` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `dyeColorIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorsForItemLocation

```lua
dyeColorIDs = C_DyeColor.GetDyeColorsForItemLocation(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `dyeColorIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorsInCategory

```lua
dyeColorIDs = C_DyeColor.GetDyeColorsInCategory(dyeColorCategory, ownedColorsOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `dyeColorCategory` | `number` |  |
| `ownedColorsOnly` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `dyeColorIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.IsDyeColorOwned

```lua
isOwned = C_DyeColor.IsDyeColorOwned(dyeColorID)
```

True if the player owns any of the consumable item used to apply the specified dye

| Argument | Type | Notes |
|---|---|---|
| `dyeColorID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isOwned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
