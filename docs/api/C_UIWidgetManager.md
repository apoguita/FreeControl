# C_UIWidgetManager

[API index](README.md)

Namespace · 42 functions on WoW Forever, 42 documented by Blizzard

Blizzard system [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

**Functions:** [`GetAllWidgetsBySetID`](#c_uiwidgetmanagergetallwidgetsbysetid) · [`GetBelowMinimapWidgetSetID`](#c_uiwidgetmanagergetbelowminimapwidgetsetid) · [`GetBulletTextListWidgetVisualizationInfo`](#c_uiwidgetmanagergetbullettextlistwidgetvisualizationinfo) · [`GetButtonHeaderWidgetVisualizationInfo`](#c_uiwidgetmanagergetbuttonheaderwidgetvisualizationinfo) · [`GetCaptureBarWidgetVisualizationInfo`](#c_uiwidgetmanagergetcapturebarwidgetvisualizationinfo) · [`GetCaptureZoneVisualizationInfo`](#c_uiwidgetmanagergetcapturezonevisualizationinfo) · [`GetDiscreteProgressStepsVisualizationInfo`](#c_uiwidgetmanagergetdiscreteprogressstepsvisualizationinfo) · [`GetDoubleIconAndTextWidgetVisualizationInfo`](#c_uiwidgetmanagergetdoubleiconandtextwidgetvisualizationinfo) · [`GetDoubleStateIconRowVisualizationInfo`](#c_uiwidgetmanagergetdoublestateiconrowvisualizationinfo) · [`GetDoubleStatusBarWidgetVisualizationInfo`](#c_uiwidgetmanagergetdoublestatusbarwidgetvisualizationinfo) · [`GetFillUpFramesWidgetVisualizationInfo`](#c_uiwidgetmanagergetfillupframeswidgetvisualizationinfo) · [`GetHorizontalCurrenciesWidgetVisualizationInfo`](#c_uiwidgetmanagergethorizontalcurrencieswidgetvisualizationinfo) · [`GetIconAndTextWidgetVisualizationInfo`](#c_uiwidgetmanagergeticonandtextwidgetvisualizationinfo) · [`GetIconTextAndBackgroundWidgetVisualizationInfo`](#c_uiwidgetmanagergeticontextandbackgroundwidgetvisualizationinfo) · [`GetIconTextAndCurrenciesWidgetVisualizationInfo`](#c_uiwidgetmanagergeticontextandcurrencieswidgetvisualizationinfo) · [`GetItemDisplayVisualizationInfo`](#c_uiwidgetmanagergetitemdisplayvisualizationinfo) · [`GetMapPinAnimationWidgetVisualizationInfo`](#c_uiwidgetmanagergetmappinanimationwidgetvisualizationinfo) · [`GetObjectiveTrackerWidgetSetID`](#c_uiwidgetmanagergetobjectivetrackerwidgetsetid) · [`GetPowerBarWidgetSetID`](#c_uiwidgetmanagergetpowerbarwidgetsetid) · [`GetPreyHuntProgressWidgetVisualizationInfo`](#c_uiwidgetmanagergetpreyhuntprogresswidgetvisualizationinfo) · [`GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo`](#c_uiwidgetmanagergetscenarioheadercurrenciesandbackgroundwidgetvisualizationinfo) · [`GetScenarioHeaderDelvesWidgetVisualizationInfo`](#c_uiwidgetmanagergetscenarioheaderdelveswidgetvisualizationinfo) · [`GetScenarioHeaderTimerWidgetVisualizationInfo`](#c_uiwidgetmanagergetscenarioheadertimerwidgetvisualizationinfo) · [`GetSpacerVisualizationInfo`](#c_uiwidgetmanagergetspacervisualizationinfo) · [`GetSpellDisplayVisualizationInfo`](#c_uiwidgetmanagergetspelldisplayvisualizationinfo) · [`GetStackedResourceTrackerWidgetVisualizationInfo`](#c_uiwidgetmanagergetstackedresourcetrackerwidgetvisualizationinfo) · [`GetStatusBarWidgetVisualizationInfo`](#c_uiwidgetmanagergetstatusbarwidgetvisualizationinfo) · [`GetTextColumnRowVisualizationInfo`](#c_uiwidgetmanagergettextcolumnrowvisualizationinfo) · [`GetTextureAndTextRowVisualizationInfo`](#c_uiwidgetmanagergettextureandtextrowvisualizationinfo) · [`GetTextureAndTextVisualizationInfo`](#c_uiwidgetmanagergettextureandtextvisualizationinfo) · [`GetTextureWithAnimationVisualizationInfo`](#c_uiwidgetmanagergettexturewithanimationvisualizationinfo) · [`GetTextWithStateWidgetVisualizationInfo`](#c_uiwidgetmanagergettextwithstatewidgetvisualizationinfo) · [`GetTextWithSubtextWidgetVisualizationInfo`](#c_uiwidgetmanagergettextwithsubtextwidgetvisualizationinfo) · [`GetTopCenterWidgetSetID`](#c_uiwidgetmanagergettopcenterwidgetsetid) · [`GetTugOfWarWidgetVisualizationInfo`](#c_uiwidgetmanagergettugofwarwidgetvisualizationinfo) · [`GetUnitPowerBarWidgetVisualizationInfo`](#c_uiwidgetmanagergetunitpowerbarwidgetvisualizationinfo) · [`GetWidgetSetInfo`](#c_uiwidgetmanagergetwidgetsetinfo) · [`GetZoneControlVisualizationInfo`](#c_uiwidgetmanagergetzonecontrolvisualizationinfo) · [`RegisterUnitForWidgetUpdates`](#c_uiwidgetmanagerregisterunitforwidgetupdates) · [`SetProcessingUnit`](#c_uiwidgetmanagersetprocessingunit) · [`SetProcessingUnitGuid`](#c_uiwidgetmanagersetprocessingunitguid) · [`UnregisterUnitForWidgetUpdates`](#c_uiwidgetmanagerunregisterunitforwidgetupdates)

**Events:** [`UPDATE_ALL_UI_WIDGETS`](events-2.md#update_all_ui_widgets) · [`UPDATE_UI_WIDGET`](events-2.md#update_ui_widget)

**Types:** [`BulletTextListWidgetVisualizationInfo`](#bullettextlistwidgetvisualizationinfo) · [`ButtonHeaderWidgetVisualizationInfo`](#buttonheaderwidgetvisualizationinfo) · [`CaptureBarWidgetVisualizationInfo`](#capturebarwidgetvisualizationinfo) · [`CaptureZoneVisualizationInfo`](#capturezonevisualizationinfo) · [`DiscreteProgressStepsVisualizationInfo`](#discreteprogressstepsvisualizationinfo) · [`DoubleIconAndTextWidgetVisualizationInfo`](#doubleiconandtextwidgetvisualizationinfo) · [`DoubleStateIconRowVisualizationInfo`](#doublestateiconrowvisualizationinfo) · [`DoubleStatusBarWidgetVisualizationInfo`](#doublestatusbarwidgetvisualizationinfo) · [`Enum.CaptureBarWidgetFillDirectionType`](#enumcapturebarwidgetfilldirectiontype) · [`Enum.IconAndTextShiftTextType`](#enumiconandtextshifttexttype) · [`Enum.IconAndTextWidgetState`](#enumiconandtextwidgetstate) · [`Enum.IconState`](#enumiconstate) · [`Enum.ItemDisplayTextDisplayStyle`](#enumitemdisplaytextdisplaystyle) · [`Enum.ItemDisplayTooltipEnabledType`](#enumitemdisplaytooltipenabledtype) · [`Enum.MapPinAnimationType`](#enummappinanimationtype) · [`Enum.PreyHuntProgressState`](#enumpreyhuntprogressstate) · [`Enum.SpellDisplayIconDisplayType`](#enumspelldisplayicondisplaytype) · [`Enum.SpellDisplayTextShownStateType`](#enumspelldisplaytextshownstatetype) · [`Enum.SpellDisplayTint`](#enumspelldisplaytint) · [`Enum.StatusBarColorTintValue`](#enumstatusbarcolortintvalue) · [`Enum.StatusBarOverrideBarTextShownType`](#enumstatusbaroverridebartextshowntype) · [`Enum.StatusBarValueTextType`](#enumstatusbarvaluetexttype) · [`Enum.TugOfWarMarkerArrowShownState`](#enumtugofwarmarkerarrowshownstate) · [`Enum.TugOfWarStyleValue`](#enumtugofwarstylevalue) · [`Enum.UIWidgetBlendModeType`](#enumuiwidgetblendmodetype) · [`Enum.UIWidgetButtonEnabledState`](#enumuiwidgetbuttonenabledstate) · [`Enum.UIWidgetButtonIconType`](#enumuiwidgetbuttonicontype) · [`Enum.UIWidgetFontType`](#enumuiwidgetfonttype) · [`Enum.UIWidgetMotionType`](#enumuiwidgetmotiontype) · [`Enum.UIWidgetOverrideState`](#enumuiwidgetoverridestate) · [`Enum.UIWidgetRewardShownState`](#enumuiwidgetrewardshownstate) · [`Enum.UIWidgetSpellButtonCooldownType`](#enumuiwidgetspellbuttoncooldowntype) · [`Enum.UIWidgetTextFormatType`](#enumuiwidgettextformattype) · [`Enum.UIWidgetTextSizeType`](#enumuiwidgettextsizetype) · [`Enum.UIWidgetTextureAndTextSizeType`](#enumuiwidgettextureandtextsizetype) · [`Enum.UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) · [`Enum.UIWidgetUpdateAnimType`](#enumuiwidgetupdateanimtype) · [`Enum.WidgetAnimationType`](#enumwidgetanimationtype) · [`Enum.WidgetCurrencyClass`](#enumwidgetcurrencyclass) · [`Enum.WidgetEnabledState`](#enumwidgetenabledstate) · [`Enum.WidgetGlowAnimType`](#enumwidgetglowanimtype) · [`Enum.WidgetIconSizeType`](#enumwidgeticonsizetype) · [`Enum.WidgetIconSourceType`](#enumwidgeticonsourcetype) · [`Enum.WidgetOpacityType`](#enumwidgetopacitytype) · [`Enum.WidgetShowGlowState`](#enumwidgetshowglowstate) · [`Enum.WidgetShownState`](#enumwidgetshownstate) · [`Enum.WidgetTextHorizontalAlignmentType`](#enumwidgettexthorizontalalignmenttype) · [`Enum.WidgetUnitPowerBarFlashMomentType`](#enumwidgetunitpowerbarflashmomenttype) · [`Enum.ZoneControlActiveState`](#enumzonecontrolactivestate) · [`Enum.ZoneControlDangerFlashType`](#enumzonecontroldangerflashtype) · [`Enum.ZoneControlFillType`](#enumzonecontrolfilltype) · [`Enum.ZoneControlLeadingEdgeType`](#enumzonecontrolleadingedgetype) · [`Enum.ZoneControlMode`](#enumzonecontrolmode) · [`Enum.ZoneControlState`](#enumzonecontrolstate) · [`FillUpFramesWidgetVisualizationInfo`](#fillupframeswidgetvisualizationinfo) · [`HorizontalCurrenciesWidgetVisualizationInfo`](#horizontalcurrencieswidgetvisualizationinfo) · [`IconAndTextWidgetVisualizationInfo`](#iconandtextwidgetvisualizationinfo) · [`IconTextAndBackgroundWidgetVisualizationInfo`](#icontextandbackgroundwidgetvisualizationinfo) · [`IconTextAndCurrenciesWidgetVisualizationInfo`](#icontextandcurrencieswidgetvisualizationinfo) · [`ItemDisplayVisualizationInfo`](#itemdisplayvisualizationinfo) · [`MapPinAnimationWidgetVisualizationInfo`](#mappinanimationwidgetvisualizationinfo) · [`PreyHuntProgressWidgetVisualizationInfo`](#preyhuntprogresswidgetvisualizationinfo) · [`ScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo`](#scenarioheadercurrenciesandbackgroundwidgetvisualizationinfo) · [`ScenarioHeaderDelvesWidgetVisualizationInfo`](#scenarioheaderdelveswidgetvisualizationinfo) · [`ScenarioHeaderTimerWidgetVisualizationInfo`](#scenarioheadertimerwidgetvisualizationinfo) · [`SpacerVisualizationInfo`](#spacervisualizationinfo) · [`SpellDisplayVisualizationInfo`](#spelldisplayvisualizationinfo) · [`StackedResourceTrackerWidgetVisualizationInfo`](#stackedresourcetrackerwidgetvisualizationinfo) · [`StatusBarWidgetVisualizationInfo`](#statusbarwidgetvisualizationinfo) · [`TextColumnRowEntryInfo`](#textcolumnrowentryinfo) · [`TextColumnRowVisualizationInfo`](#textcolumnrowvisualizationinfo) · [`TextureAndTextEntryInfo`](#textureandtextentryinfo) · [`TextureAndTextRowVisualizationInfo`](#textureandtextrowvisualizationinfo) · [`TextureAndTextVisualizationInfo`](#textureandtextvisualizationinfo) · [`TextureWithAnimationVisualizationInfo`](#texturewithanimationvisualizationinfo) · [`TextWithStateWidgetVisualizationInfo`](#textwithstatewidgetvisualizationinfo) · [`TextWithSubtextWidgetVisualizationInfo`](#textwithsubtextwidgetvisualizationinfo) · [`TugOfWarWidgetVisualizationInfo`](#tugofwarwidgetvisualizationinfo) · [`UIWidgetCurrencyInfo`](#uiwidgetcurrencyinfo) · [`UIWidgetIconInfo`](#uiwidgeticoninfo) · [`UIWidgetInfo`](#uiwidgetinfo) · [`UIWidgetItemInfo`](#uiwidgetiteminfo) · [`UIWidgetRewardInfo`](#uiwidgetrewardinfo) · [`UIWidgetSetInfo`](#uiwidgetsetinfo) · [`UIWidgetSpellButtonInfo`](#uiwidgetspellbuttoninfo) · [`UIWidgetSpellInfo`](#uiwidgetspellinfo) · [`UIWidgetStateIconInfo`](#uiwidgetstateiconinfo) · [`UIWidgetTextTooltipPair`](#uiwidgettexttooltippair) · [`UnitPowerBarWidgetVisualizationInfo`](#unitpowerbarwidgetvisualizationinfo) · [`ZoneControlVisualizationInfo`](#zonecontrolvisualizationinfo) · [`ZoneEntry`](#zoneentry)

## Functions

### C_UIWidgetManager.GetAllWidgetsBySetID

```lua
widgets = C_UIWidgetManager.GetAllWidgetsBySetID(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgets` | `table`&lt;[`UIWidgetInfo`](#uiwidgetinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetBelowMinimapWidgetSetID

```lua
setID = C_UIWidgetManager.GetBelowMinimapWidgetSetID()
```

| Returns | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

### C_UIWidgetManager.GetBulletTextListWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetBulletTextListWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`BulletTextListWidgetVisualizationInfo`](#bullettextlistwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetButtonHeaderWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetButtonHeaderWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ButtonHeaderWidgetVisualizationInfo`](#buttonheaderwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetCaptureBarWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetCaptureBarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`CaptureBarWidgetVisualizationInfo`](#capturebarwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetCaptureZoneVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetCaptureZoneVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`CaptureZoneVisualizationInfo`](#capturezonevisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetDiscreteProgressStepsVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetDiscreteProgressStepsVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`DiscreteProgressStepsVisualizationInfo`](#discreteprogressstepsvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetDoubleIconAndTextWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetDoubleIconAndTextWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`DoubleIconAndTextWidgetVisualizationInfo`](#doubleiconandtextwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetDoubleStateIconRowVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetDoubleStateIconRowVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`DoubleStateIconRowVisualizationInfo`](#doublestateiconrowvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetDoubleStatusBarWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetDoubleStatusBarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`DoubleStatusBarWidgetVisualizationInfo`](#doublestatusbarwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetFillUpFramesWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetFillUpFramesWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`FillUpFramesWidgetVisualizationInfo`](#fillupframeswidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetHorizontalCurrenciesWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetHorizontalCurrenciesWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`HorizontalCurrenciesWidgetVisualizationInfo`](#horizontalcurrencieswidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetIconAndTextWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetIconAndTextWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`IconAndTextWidgetVisualizationInfo`](#iconandtextwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetIconTextAndBackgroundWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetIconTextAndBackgroundWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`IconTextAndBackgroundWidgetVisualizationInfo`](#icontextandbackgroundwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetIconTextAndCurrenciesWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetIconTextAndCurrenciesWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`IconTextAndCurrenciesWidgetVisualizationInfo`](#icontextandcurrencieswidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetItemDisplayVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetItemDisplayVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ItemDisplayVisualizationInfo`](#itemdisplayvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetMapPinAnimationWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetMapPinAnimationWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`MapPinAnimationWidgetVisualizationInfo`](#mappinanimationwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetObjectiveTrackerWidgetSetID

```lua
setID = C_UIWidgetManager.GetObjectiveTrackerWidgetSetID()
```

| Returns | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

### C_UIWidgetManager.GetPowerBarWidgetSetID

```lua
setID = C_UIWidgetManager.GetPowerBarWidgetSetID()
```

| Returns | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

### C_UIWidgetManager.GetPreyHuntProgressWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetPreyHuntProgressWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`PreyHuntProgressWidgetVisualizationInfo`](#preyhuntprogresswidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo`](#scenarioheadercurrenciesandbackgroundwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetScenarioHeaderDelvesWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetScenarioHeaderDelvesWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ScenarioHeaderDelvesWidgetVisualizationInfo`](#scenarioheaderdelveswidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetScenarioHeaderTimerWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetScenarioHeaderTimerWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ScenarioHeaderTimerWidgetVisualizationInfo`](#scenarioheadertimerwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetSpacerVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetSpacerVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`SpacerVisualizationInfo`](#spacervisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetSpellDisplayVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetSpellDisplayVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`SpellDisplayVisualizationInfo`](#spelldisplayvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetStackedResourceTrackerWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetStackedResourceTrackerWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`StackedResourceTrackerWidgetVisualizationInfo`](#stackedresourcetrackerwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetStatusBarWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetStatusBarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`StatusBarWidgetVisualizationInfo`](#statusbarwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextColumnRowVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetTextColumnRowVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextColumnRowVisualizationInfo`](#textcolumnrowvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextureAndTextRowVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetTextureAndTextRowVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextureAndTextRowVisualizationInfo`](#textureandtextrowvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextureAndTextVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetTextureAndTextVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextureAndTextVisualizationInfo`](#textureandtextvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextureWithAnimationVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetTextureWithAnimationVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextureWithAnimationVisualizationInfo`](#texturewithanimationvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextWithStateWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetTextWithStateWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextWithStateWidgetVisualizationInfo`](#textwithstatewidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextWithSubtextWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetTextWithSubtextWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextWithSubtextWidgetVisualizationInfo`](#textwithsubtextwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTopCenterWidgetSetID

```lua
setID = C_UIWidgetManager.GetTopCenterWidgetSetID()
```

| Returns | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

### C_UIWidgetManager.GetTugOfWarWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetTugOfWarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TugOfWarWidgetVisualizationInfo`](#tugofwarwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetUnitPowerBarWidgetVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetUnitPowerBarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`UnitPowerBarWidgetVisualizationInfo`](#unitpowerbarwidgetvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetWidgetSetInfo

```lua
widgetSetInfo = C_UIWidgetManager.GetWidgetSetInfo(widgetSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetSetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetSetInfo` | [`UIWidgetSetInfo`](#uiwidgetsetinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetZoneControlVisualizationInfo

```lua
widgetInfo? = C_UIWidgetManager.GetZoneControlVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ZoneControlVisualizationInfo`](#zonecontrolvisualizationinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.RegisterUnitForWidgetUpdates

```lua
C_UIWidgetManager.RegisterUnitForWidgetUpdates(unitToken, isGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `isGuid` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.SetProcessingUnit

```lua
C_UIWidgetManager.SetProcessingUnit(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.SetProcessingUnitGuid

```lua
C_UIWidgetManager.SetProcessingUnitGuid(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `WOWGUID` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.UnregisterUnitForWidgetUpdates

```lua
C_UIWidgetManager.UnregisterUnitForWidgetUpdates(unitToken, isGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `isGuid` | `bool` | default `false` |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### BulletTextListWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `lines` | `table`&lt;`string`&gt; |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ButtonHeaderWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `headerText` | `string` |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `buttons` | `table`&lt;[`UIWidgetSpellButtonInfo`](#uiwidgetspellbuttoninfo)&gt; |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### CaptureBarWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `barValue` | `number` |  |
| `barMinValue` | `number` |  |
| `barMaxValue` | `number` |  |
| `neutralZoneSize` | `number` |  |
| `neutralZoneCenter` | `number` |  |
| `tooltip` | `string` |  |
| `glowAnimType` | [`WidgetGlowAnimType`](#enumwidgetglowanimtype) |  |
| `fillDirectionType` | [`CaptureBarWidgetFillDirectionType`](#enumcapturebarwidgetfilldirectiontype) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### CaptureZoneVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `mode` | [`ZoneControlMode`](#enumzonecontrolmode) |  |
| `leadingEdgeType` | [`ZoneControlLeadingEdgeType`](#enumzonecontrolleadingedgetype) |  |
| `dangerFlashType` | [`ZoneControlDangerFlashType`](#enumzonecontroldangerflashtype) |  |
| `zoneInfo` | [`ZoneEntry`](#zoneentry) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### DiscreteProgressStepsVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `tooltip` | `string` |  |
| `progressMin` | `number` |  |
| `progressMax` | `number` |  |
| `progressVal` | `number` |  |
| `numSteps` | `number` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### DoubleIconAndTextWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `label` | `string` |  |
| `leftText` | `string` |  |
| `leftTooltip` | `string` |  |
| `rightText` | `string` |  |
| `rightTooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### DoubleStateIconRowVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `leftIcons` | `table`&lt;[`UIWidgetStateIconInfo`](#uiwidgetstateiconinfo)&gt; |  |
| `rightIcons` | `table`&lt;[`UIWidgetStateIconInfo`](#uiwidgetstateiconinfo)&gt; |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### DoubleStatusBarWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `leftBarMin` | `number` |  |
| `leftBarMax` | `number` |  |
| `leftBarValue` | `number` |  |
| `leftBarTooltip` | `string` |  |
| `rightBarMin` | `number` |  |
| `rightBarMax` | `number` |  |
| `rightBarValue` | `number` |  |
| `rightBarTooltip` | `string` |  |
| `barValueTextType` | [`StatusBarValueTextType`](#enumstatusbarvaluetexttype) |  |
| `text` | `string` |  |
| `leftBarTooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `rightBarTooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `fillMotionType` | [`UIWidgetMotionType`](#enumuiwidgetmotiontype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### Enum.CaptureBarWidgetFillDirectionType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `RightToLeft` | `0` |  |
| `LeftToRight` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.IconAndTextShiftTextType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `ShiftText` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.IconAndTextWidgetState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Hidden` | `0` |  |
| `Shown` | `1` |  |
| `ShownWithDynamicIconFlashing` | `2` |  |
| `ShownWithDynamicIconNotFlashing` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.IconState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Hidden` | `0` |  |
| `ShowState1` | `1` |  |
| `ShowState2` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ItemDisplayTextDisplayStyle

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `WorldQuestReward` | `0` |  |
| `ItemNameAndInfoText` | `1` |  |
| `ItemNameOnlyCentered` | `2` |  |
| `PlayerChoiceReward` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ItemDisplayTooltipEnabledType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Enabled` | `0` |  |
| `Disabled` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.MapPinAnimationType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Pulse` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.PreyHuntProgressState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Cold` | `0` |  |
| `Warm` | `1` |  |
| `Hot` | `2` |  |
| `Final` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.SpellDisplayIconDisplayType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Buff` | `0` |  |
| `Debuff` | `1` |  |
| `Circular` | `2` |  |
| `NoBorder` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.SpellDisplayTextShownStateType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Shown` | `0` |  |
| `Hidden` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.SpellDisplayTint

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Red` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.StatusBarColorTintValue

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Black` | `1` |  |
| `White` | `2` |  |
| `Red` | `3` |  |
| `Yellow` | `4` |  |
| `Orange` | `5` |  |
| `Purple` | `6` |  |
| `Green` | `7` |  |
| `Blue` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.StatusBarOverrideBarTextShownType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Never` | `0` |  |
| `Always` | `1` |  |
| `OnlyOnMouseover` | `2` |  |
| `OnlyNotOnMouseover` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.StatusBarValueTextType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Hidden` | `0` |  |
| `Percentage` | `1` |  |
| `Value` | `2` |  |
| `Time` | `3` |  |
| `TimeShowOneLevelOnly` | `4` |  |
| `ValueOverMax` | `5` |  |
| `ValueOverMaxNormalized` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.TugOfWarMarkerArrowShownState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Never` | `0` |  |
| `Always` | `1` |  |
| `FlashOnMove` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.TugOfWarStyleValue

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `DefaultYellow` | `0` |  |
| `ArchaeologyBrown` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.UIWidgetBlendModeType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Opaque` | `0` |  |
| `Additive` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.UIWidgetButtonEnabledState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `0` |  |
| `Enabled` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.UIWidgetButtonIconType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Exit` | `0` |  |
| `Speak` | `1` |  |
| `Undo` | `2` |  |
| `Checkmark` | `3` |  |
| `RedX` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.UIWidgetFontType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Normal` | `0` |  |
| `Shadow` | `1` |  |
| `Outline` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.UIWidgetMotionType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Instant` | `0` |  |
| `Smooth` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.UIWidgetOverrideState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Inactive` | `0` |  |
| `Active` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.UIWidgetRewardShownState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Hidden` | `0` |  |
| `ShownEarned` | `1` |  |
| `ShownUnearned` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.UIWidgetSpellButtonCooldownType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HideCooldown` | `0` |  |
| `ShowCooldown` | `1` |  |
| `ShowCooldownAndDisableOnCooldown` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.UIWidgetTextFormatType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `TimeOneLevel` | `1` |  |
| `TimeTwoLevel` | `2` |  |
| `LeadingZeroesWithSixDigits` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.UIWidgetTextSizeType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Small12Pt` | `0` |  |
| `Medium16Pt` | `1` |  |
| `Large24Pt` | `2` |  |
| `Huge27Pt` | `3` |  |
| `Standard14Pt` | `4` |  |
| `Small10Pt` | `5` |  |
| `Small11Pt` | `6` |  |
| `Medium18Pt` | `7` |  |
| `Large20Pt` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.UIWidgetTextureAndTextSizeType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Small` | `0` |  |
| `Medium` | `1` |  |
| `Large` | `2` |  |
| `Huge` | `3` |  |
| `Standard` | `4` |  |
| `Medium2` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.UIWidgetTooltipLocation

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Default` | `0` |  |
| `BottomLeft` | `1` |  |
| `Left` | `2` |  |
| `TopLeft` | `3` |  |
| `Top` | `4` |  |
| `TopRight` | `5` |  |
| `Right` | `6` |  |
| `BottomRight` | `7` |  |
| `Bottom` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.UIWidgetUpdateAnimType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Flash` | `1` |  |
| `FlashAndAnimateNumber` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.WidgetAnimationType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Fade` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.WidgetCurrencyClass

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Currency` | `0` |  |
| `Item` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.WidgetEnabledState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Disabled` | `0` |  |
| `Yellow` | `1` |  |
| `Red` | `2` |  |
| `White` | `3` |  |
| `Green` | `4` |  |
| `Artifact` | `5` |  |
| `Black` | `6` |  |
| `BrightBlue` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### Enum.WidgetGlowAnimType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Pulse` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.WidgetIconSizeType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Small` | `0` |  |
| `Medium` | `1` |  |
| `Large` | `2` |  |
| `Standard` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.WidgetIconSourceType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Spell` | `0` |  |
| `Item` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.WidgetOpacityType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `OneHundred` | `0` |  |
| `Ninety` | `1` |  |
| `Eighty` | `2` |  |
| `Seventy` | `3` |  |
| `Sixty` | `4` |  |
| `Fifty` | `5` |  |
| `Forty` | `6` |  |
| `Thirty` | `7` |  |
| `Twenty` | `8` |  |
| `Ten` | `9` |  |
| `Zero` | `10` |  |

NumValues 11, MinValue 0, MaxValue 10

### Enum.WidgetShowGlowState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `HideGlow` | `0` |  |
| `ShowGlow` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.WidgetShownState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Hidden` | `0` |  |
| `Shown` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.WidgetTextHorizontalAlignmentType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Left` | `0` |  |
| `Center` | `1` |  |
| `Right` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.WidgetUnitPowerBarFlashMomentType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `FlashWhenMax` | `0` |  |
| `FlashWhenMin` | `1` |  |
| `NeverFlash` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ZoneControlActiveState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Inactive` | `0` |  |
| `Active` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ZoneControlDangerFlashType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ShowOnGoodStates` | `0` |  |
| `ShowOnBadStates` | `1` |  |
| `ShowOnBoth` | `2` |  |
| `ShowOnNeither` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ZoneControlFillType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `SingleFillClockwise` | `0` |  |
| `SingleFillCounterClockwise` | `1` |  |
| `DoubleFillClockwise` | `2` |  |
| `DoubleFillCounterClockwise` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ZoneControlLeadingEdgeType

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `NoLeadingEdge` | `0` |  |
| `UseLeadingEdge` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ZoneControlMode

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `BothStatesAreGood` | `0` |  |
| `State1IsGood` | `1` |  |
| `State2IsGood` | `2` |  |
| `NeitherStateIsGood` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ZoneControlState

Enumeration · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `State1` | `0` |  |
| `State2` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### FillUpFramesWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `fillMin` | `number` |  |
| `fillMax` | `number` |  |
| `fillValue` | `number` |  |
| `numTotalFrames` | `number` |  |
| `numFullFrames` | `number` |  |
| `pulseFillingFrame` | `bool` |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### HorizontalCurrenciesWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `currencies` | `table`&lt;[`UIWidgetCurrencyInfo`](#uiwidgetcurrencyinfo)&gt; |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### IconAndTextWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `state` | [`IconAndTextWidgetState`](#enumiconandtextwidgetstate) |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `dynamicTooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `shiftTextType` | [`IconAndTextShiftTextType`](#enumiconandtextshifttexttype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### IconTextAndBackgroundWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `text` | `string` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### IconTextAndCurrenciesWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `descriptionShownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `descriptionEnabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `text` | `string` |  |
| `description` | `string` |  |
| `currencies` | `table`&lt;[`UIWidgetCurrencyInfo`](#uiwidgetcurrencyinfo)&gt; |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ItemDisplayVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `itemInfo` | [`UIWidgetItemInfo`](#uiwidgetiteminfo) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### MapPinAnimationWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `animType` | [`MapPinAnimationType`](#enummappinanimationtype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### PreyHuntProgressWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `progressState` | [`PreyHuntProgressState`](#enumpreyhuntprogressstate) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `currencies` | `table`&lt;[`UIWidgetCurrencyInfo`](#uiwidgetcurrencyinfo)&gt; |  |
| `headerText` | `string` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ScenarioHeaderDelvesWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `headerText` | `string` |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `tierText` | `string` |  |
| `tierTooltipSpellID` | `number` | nilable |
| `currencies` | `table`&lt;[`UIWidgetCurrencyInfo`](#uiwidgetcurrencyinfo)&gt; |  |
| `spells` | `table`&lt;[`UIWidgetSpellInfo`](#uiwidgetspellinfo)&gt; |  |
| `rewardInfo` | [`UIWidgetRewardInfo`](#uiwidgetrewardinfo) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ScenarioHeaderTimerWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `timerMin` | `number` |  |
| `timerMax` | `number` |  |
| `timerValue` | `number` |  |
| `headerText` | `string` |  |
| `timerTooltip` | `string` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### SpacerVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `widgetWidth` | `number` |  |
| `widgetHeight` | `number` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### SpellDisplayVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellInfo` | [`UIWidgetSpellInfo`](#uiwidgetspellinfo) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### StackedResourceTrackerWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `resources` | `table`&lt;[`UIWidgetCurrencyInfo`](#uiwidgetcurrencyinfo)&gt; |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### StatusBarWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `barMin` | `number` |  |
| `barMax` | `number` |  |
| `barValue` | `number` |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `barValueTextType` | [`StatusBarValueTextType`](#enumstatusbarvaluetexttype) |  |
| `overrideBarText` | `string` |  |
| `overrideBarTextShownType` | [`StatusBarOverrideBarTextShownType`](#enumstatusbaroverridebartextshowntype) |  |
| `colorTint` | [`StatusBarColorTintValue`](#enumstatusbarcolortintvalue) |  |
| `partitionValues` | `table`&lt;`number`&gt; |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `fillMotionType` | [`UIWidgetMotionType`](#enumuiwidgetmotiontype) |  |
| `barTextEnabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `barTextFontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `barTextSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `textEnabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `textFontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `glowAnimType` | [`WidgetGlowAnimType`](#enumwidgetglowanimtype) |  |
| `showGlowState` | [`WidgetShowGlowState`](#enumwidgetshowglowstate) |  |
| `fillMinOpacity` | [`WidgetOpacityType`](#enumwidgetopacitytype) |  |
| `fillMaxOpacity` | [`WidgetOpacityType`](#enumwidgetopacitytype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextColumnRowEntryInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `enabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `hAlign` | [`WidgetTextHorizontalAlignmentType`](#enumwidgettexthorizontalalignmenttype) |  |
| `columnWidth` | `number` |  |

### TextColumnRowVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `entries` | `table`&lt;[`TextColumnRowEntryInfo`](#textcolumnrowentryinfo)&gt; |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `fontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `bottomPadding` | `number` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextureAndTextEntryInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `tooltip` | `string` |  |

### TextureAndTextRowVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `entries` | `table`&lt;[`TextureAndTextEntryInfo`](#textureandtextentryinfo)&gt; |  |
| `textSizeType` | [`UIWidgetTextureAndTextSizeType`](#enumuiwidgettextureandtextsizetype) |  |
| `groupAlignment` | [`UIWidgetHorizontalDirection`](types-2.md#enumuiwidgethorizontaldirection) |  |
| `fixedWidth` | `number` | nilable |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextureAndTextVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `textSizeType` | [`UIWidgetTextureAndTextSizeType`](#enumuiwidgettextureandtextsizetype) |  |
| `textFormatType` | [`UIWidgetTextFormatType`](#enumuiwidgettextformattype) |  |
| `updateAnimType` | [`UIWidgetUpdateAnimType`](#enumuiwidgetupdateanimtype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextureWithAnimationVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextWithStateWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `fontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `bottomPadding` | `number` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `hAlign` | [`WidgetTextHorizontalAlignmentType`](#enumwidgettexthorizontalalignmenttype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextWithSubtextWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `text` | `string` |  |
| `widgetWidth` | `number` |  |
| `tooltip` | `string` |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `fontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `hAlign` | [`WidgetTextHorizontalAlignmentType`](#enumwidgettexthorizontalalignmenttype) |  |
| `subText` | `string` |  |
| `subTextSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `subTextFontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `subTextHAlign` | [`WidgetTextHorizontalAlignmentType`](#enumwidgettexthorizontalalignmenttype) |  |
| `subTextEnabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |
| `spacing` | `number` |  |

### TugOfWarWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `minValue` | `number` |  |
| `maxValue` | `number` |  |
| `currentValue` | `number` |  |
| `neutralZoneCenter` | `number` |  |
| `neutralZoneSize` | `number` |  |
| `leftIconInfo` | [`UIWidgetIconInfo`](#uiwidgeticoninfo) |  |
| `rightIconInfo` | [`UIWidgetIconInfo`](#uiwidgeticoninfo) |  |
| `glowAnimType` | [`WidgetGlowAnimType`](#enumwidgetglowanimtype) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `neutralFillStyle` | [`TugOfWarStyleValue`](#enumtugofwarstylevalue) |  |
| `markerArrowShownState` | [`TugOfWarMarkerArrowShownState`](#enumtugofwarmarkerarrowshownstate) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### UIWidgetCurrencyInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `iconFileID` | `fileID` |  |
| `leadingText` | `string` |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `isCurrencyMaxed` | `bool` |  |
| `textFontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `textEnabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `iconSizeType` | [`WidgetIconSizeType`](#enumwidgeticonsizetype) |  |
| `updateAnimType` | [`UIWidgetUpdateAnimType`](#enumuiwidgetupdateanimtype) |  |

### UIWidgetIconInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `sourceType` | [`WidgetIconSourceType`](#enumwidgeticonsourcetype) |  |
| `sourceID` | `number` |  |
| `sizeType` | [`WidgetIconSizeType`](#enumwidgeticonsizetype) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |

### UIWidgetInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |
| `widgetSetID` | `number` |  |
| `widgetType` | [`UIWidgetVisualizationType`](types-2.md#enumuiwidgetvisualizationtype) |  |
| `unitToken` | `string` | nilable |

### UIWidgetItemInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `stackCount` | `number` | nilable |
| `overrideItemName` | `string` | nilable |
| `infoText` | `string` | nilable |
| `overrideTooltip` | `string` | nilable |
| `textDisplayStyle` | [`ItemDisplayTextDisplayStyle`](#enumitemdisplaytextdisplaystyle) |  |
| `tooltipEnabled` | `bool` |  |
| `iconSizeType` | [`WidgetIconSizeType`](#enumwidgeticonsizetype) |  |
| `infoTextEnabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `showAsEarned` | `bool` |  |
| `itemNameTextFontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `itemNameTextSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `infoTextFontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `infoTextSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `itemNameCustomColor` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `itemNameCustomColorOverrideState` | [`UIWidgetOverrideState`](#enumuiwidgetoverridestate) |  |

### UIWidgetRewardInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`UIWidgetRewardShownState`](#enumuiwidgetrewardshownstate) |  |
| `earnedTooltip` | `string` |  |
| `unearnedTooltip` | `string` |  |

### UIWidgetSetInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `layoutDirection` | [`UIWidgetSetLayoutDirection`](types-2.md#enumuiwidgetsetlayoutdirection) |  |
| `verticalPadding` | `number` |  |

### UIWidgetSpellButtonInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `tooltip` | `string` |  |
| `icon` | [`UIWidgetButtonIconType`](#enumuiwidgetbuttonicontype) |  |
| `enabledState` | [`UIWidgetButtonEnabledState`](#enumuiwidgetbuttonenabledstate) |  |
| `cooldownType` | [`UIWidgetSpellButtonCooldownType`](#enumuiwidgetspellbuttoncooldowntype) |  |

### UIWidgetSpellInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#enumwidgetenabledstate) |  |
| `tooltip` | `string` |  |
| `text` | `string` |  |
| `stackDisplay` | `number` |  |
| `iconSizeType` | [`WidgetIconSizeType`](#enumwidgeticonsizetype) |  |
| `iconDisplayType` | [`SpellDisplayIconDisplayType`](#enumspelldisplayicondisplaytype) |  |
| `textShownState` | [`SpellDisplayTextShownStateType`](#enumspelldisplaytextshownstatetype) |  |
| `borderColor` | [`SpellDisplayBorderColor`](types-2.md#enumspelldisplaybordercolor) |  |
| `textFontType` | [`UIWidgetFontType`](#enumuiwidgetfonttype) |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#enumuiwidgettextsizetype) |  |
| `hAlignType` | [`WidgetTextHorizontalAlignmentType`](#enumwidgettexthorizontalalignmenttype) |  |
| `tint` | [`SpellDisplayTint`](#enumspelldisplaytint) |  |
| `showGlowState` | [`WidgetShowGlowState`](#enumwidgetshowglowstate) |  |
| `showAsEarned` | `bool` |  |

### UIWidgetStateIconInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `iconState` | [`IconState`](#enumiconstate) |  |
| `state1Tooltip` | `string` |  |
| `state2Tooltip` | `string` |  |

### UIWidgetTextTooltipPair

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `tooltip` | `string` |  |

### UnitPowerBarWidgetVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `barMin` | `number` |  |
| `barMax` | `number` |  |
| `barValue` | `number` |  |
| `tooltip` | `string` |  |
| `barValueTextType` | [`StatusBarValueTextType`](#enumstatusbarvaluetexttype) |  |
| `overrideBarText` | `string` |  |
| `overrideBarTextShownType` | [`StatusBarOverrideBarTextShownType`](#enumstatusbaroverridebartextshowntype) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `fillMotionType` | [`UIWidgetMotionType`](#enumuiwidgetmotiontype) |  |
| `flashBlendModeType` | [`UIWidgetBlendModeType`](#enumuiwidgetblendmodetype) |  |
| `sparkBlendModeType` | [`UIWidgetBlendModeType`](#enumuiwidgetblendmodetype) |  |
| `flashMomentType` | [`WidgetUnitPowerBarFlashMomentType`](#enumwidgetunitpowerbarflashmomenttype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ZoneControlVisualizationInfo

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#enumwidgetshownstate) |  |
| `mode` | [`ZoneControlMode`](#enumzonecontrolmode) |  |
| `leadingEdgeType` | [`ZoneControlLeadingEdgeType`](#enumzonecontrolleadingedgetype) |  |
| `dangerFlashType` | [`ZoneControlDangerFlashType`](#enumzonecontroldangerflashtype) |  |
| `zoneEntries` | `table`&lt;[`ZoneEntry`](#zoneentry)&gt; |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#enumuiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#enumwidgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](types-2.md#enumuiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](types-2.md#enumuiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](types-2.md#enumuiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ZoneEntry

Structure · from [UIWidgetManager](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/UIWidgetManagerDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `state` | [`ZoneControlState`](#enumzonecontrolstate) |  |
| `activeState` | [`ZoneControlActiveState`](#enumzonecontrolactivestate) |  |
| `fillType` | [`ZoneControlFillType`](#enumzonecontrolfilltype) |  |
| `min` | `number` |  |
| `max` | `number` |  |
| `current` | `number` |  |
| `capturePoint` | `number` |  |
| `tooltip` | `string` |  |
