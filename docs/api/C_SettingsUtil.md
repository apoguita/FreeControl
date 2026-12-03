# C_SettingsUtil

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [SettingsUtil](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SettingsUtilDocumentation.lua)

**Functions:** [`NotifySettingsLoaded`](#c_settingsutilnotifysettingsloaded) · [`OpenSettingsPanel`](#c_settingsutilopensettingspanel)

**Events:** [`SETTINGS_LOADED`](events-2.md#settings_loaded) · [`SETTINGS_PANEL_OPEN`](events-2.md#settings_panel_open)

## Functions

### C_SettingsUtil.NotifySettingsLoaded

```lua
C_SettingsUtil.NotifySettingsLoaded()
```

### C_SettingsUtil.OpenSettingsPanel

```lua
C_SettingsUtil.OpenSettingsPanel(openToCategoryID?, scrollToElementName?)
```

| Argument | Type | Notes |
|---|---|---|
| `openToCategoryID` | `number` | optional |
| `scrollToElementName` | `stringView` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`
