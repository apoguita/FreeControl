# C_SplashScreen

[API index](README.md)

Namespace · 5 functions on WoW Forever, 5 documented by Blizzard

Blizzard system [SplashScreen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SplashScreenDocumentation.lua)

**Functions:** [`AcknowledgeSplash`](#c_splashscreenacknowledgesplash) · [`CanViewSplashScreen`](#c_splashscreencanviewsplashscreen) · [`RequestLatestSplashScreen`](#c_splashscreenrequestlatestsplashscreen) · [`SendSplashScreenActionLaunchedTelem`](#c_splashscreensendsplashscreenactionlaunchedtelem) · [`SendSplashScreenCloseTelem`](#c_splashscreensendsplashscreenclosetelem)

**Events:** [`OPEN_SPLASH_SCREEN`](events-2.md#open_splash_screen)

**Types:** [`SplashScreenInfo`](#splashscreeninfo)

## Functions

### C_SplashScreen.AcknowledgeSplash

```lua
C_SplashScreen.AcknowledgeSplash()
```

### C_SplashScreen.CanViewSplashScreen

```lua
canView = C_SplashScreen.CanViewSplashScreen()
```

| Returns | Type | Notes |
|---|---|---|
| `canView` | `bool` |  |

### C_SplashScreen.RequestLatestSplashScreen

```lua
C_SplashScreen.RequestLatestSplashScreen(fromGameMenu)
```

| Argument | Type | Notes |
|---|---|---|
| `fromGameMenu` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SplashScreen.SendSplashScreenActionLaunchedTelem

```lua
C_SplashScreen.SendSplashScreenActionLaunchedTelem()
```

Flags: `HasRestrictions`

### C_SplashScreen.SendSplashScreenCloseTelem

```lua
C_SplashScreen.SendSplashScreenCloseTelem()
```

Flags: `HasRestrictions`

## Types

### SplashScreenInfo

Structure · from [SplashScreen](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SplashScreenDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `minDisplayCharLevel` | `number` |  |
| `minQuestDisplayLevel` | `number` |  |
| `soundKitID` | `number` |  |
| `allianceQuestID` | `number` | nilable |
| `hordeQuestID` | `number` | nilable |
| `header` | `string` |  |
| `topLeftFeatureTitle` | `string` |  |
| `topLeftFeatureDesc` | `string` |  |
| `bottomLeftFeatureTitle` | `string` |  |
| `bottomLeftFeatureDesc` | `string` |  |
| `rightFeatureTitle` | `string` |  |
| `rightFeatureDesc` | `string` |  |
| `shouldShowQuest` | `bool` |  |
| `screenType` | [`SplashScreenType`](types-2.md#enumsplashscreentype) |  |
| `gameMenuRequest` | `bool` |  |
