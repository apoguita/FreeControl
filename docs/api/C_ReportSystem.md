# C_ReportSystem

[API index](README.md)

Namespace · 12 functions on WoW Forever, 12 documented by Blizzard

Blizzard system [ReportSystem](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ReportSystemDocumentation.lua)

**Functions:** [`CanReportPlayer`](#c_reportsystemcanreportplayer) · [`CanReportPlayerForLanguage`](#c_reportsystemcanreportplayerforlanguage) · [`GetMajorCategoriesForReportType`](#c_reportsystemgetmajorcategoriesforreporttype) · [`GetMajorCategoryString`](#c_reportsystemgetmajorcategorystring) · [`GetMinorCategoriesForReportTypeAndMajorCategory`](#c_reportsystemgetminorcategoriesforreporttypeandmajorcategory) · [`GetMinorCategoryString`](#c_reportsystemgetminorcategorystring) · [`ReportServerLag`](#c_reportsystemreportserverlag) · [`ReportStuckInCombat`](#c_reportsystemreportstuckincombat) · [`RequiresScreenshotForReportType`](#c_reportsystemrequiresscreenshotforreporttype) · [`SendReport`](#c_reportsystemsendreport) · [`SetScreenshotPreviewTexture`](#c_reportsystemsetscreenshotpreviewtexture) · [`TakeReportScreenshot`](#c_reportsystemtakereportscreenshot)

**Events:** [`REPORT_PLAYER_RESULT`](events-2.md#report_player_result) · [`REPORT_SCREENSHOT_READY`](events-2.md#report_screenshot_ready)

## Functions

### C_ReportSystem.CanReportPlayer

```lua
canReport = C_ReportSystem.CanReportPlayer(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `canReport` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.CanReportPlayerForLanguage

```lua
canReport = C_ReportSystem.CanReportPlayerForLanguage(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `canReport` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.GetMajorCategoriesForReportType

```lua
majorCategories = C_ReportSystem.GetMajorCategoriesForReportType(reportType)
```

| Argument | Type | Notes |
|---|---|---|
| `reportType` | [`ReportType`](types-2.md#enumreporttype) |  |

| Returns | Type | Notes |
|---|---|---|
| `majorCategories` | `table`&lt;[`ReportMajorCategory`](types.md#enumreportmajorcategory)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.GetMajorCategoryString

```lua
majorCategoryString = C_ReportSystem.GetMajorCategoryString(majorCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `majorCategory` | [`ReportMajorCategory`](types.md#enumreportmajorcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `majorCategoryString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.GetMinorCategoriesForReportTypeAndMajorCategory

```lua
minorCategories = C_ReportSystem.GetMinorCategoriesForReportTypeAndMajorCategory(reportType, majorCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `reportType` | [`ReportType`](types-2.md#enumreporttype) |  |
| `majorCategory` | [`ReportMajorCategory`](types.md#enumreportmajorcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `minorCategories` | `table`&lt;[`ReportMinorCategory`](types.md#enumreportminorcategory)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.GetMinorCategoryString

```lua
minorCategoryString = C_ReportSystem.GetMinorCategoryString(minorCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `minorCategory` | [`ReportMinorCategory`](types.md#enumreportminorcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `minorCategoryString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.ReportServerLag

```lua
C_ReportSystem.ReportServerLag()
```

### C_ReportSystem.ReportStuckInCombat

```lua
C_ReportSystem.ReportStuckInCombat()
```

### C_ReportSystem.RequiresScreenshotForReportType

```lua
requiresScreenshot = C_ReportSystem.RequiresScreenshotForReportType(reportType, majorCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `reportType` | [`ReportType`](types-2.md#enumreporttype) |  |
| `majorCategory` | [`ReportMajorCategory`](types.md#enumreportmajorcategory) |  |

| Returns | Type | Notes |
|---|---|---|
| `requiresScreenshot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.SendReport

```lua
C_ReportSystem.SendReport(reportInfo, playerLocation?)
```

Not allowed to be called by addons

| Argument | Type | Notes |
|---|---|---|
| `reportInfo` | `ReportInfo` (`ReportInfoMixin`) |  |
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.SetScreenshotPreviewTexture

```lua
C_ReportSystem.SetScreenshotPreviewTexture(textureObject)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.TakeReportScreenshot

```lua
C_ReportSystem.TakeReportScreenshot()
```
