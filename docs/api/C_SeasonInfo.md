# C_SeasonInfo

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [SeasonInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SeasonInfoDocumentation.lua)

**Functions:** [`GetCurrentDisplaySeasonExpansion`](#c_seasoninfogetcurrentdisplayseasonexpansion) · [`GetCurrentDisplaySeasonID`](#c_seasoninfogetcurrentdisplayseasonid) · [`GetTimeUntilCurrentPVPSeasonEnd`](#c_seasoninfogettimeuntilcurrentpvpseasonend)

## Functions

### C_SeasonInfo.GetCurrentDisplaySeasonExpansion

```lua
expansionID? = C_SeasonInfo.GetCurrentDisplaySeasonExpansion()
```

| Returns | Type | Notes |
|---|---|---|
| `expansionID` | `number` | nilable |

### C_SeasonInfo.GetCurrentDisplaySeasonID

```lua
seasonID = C_SeasonInfo.GetCurrentDisplaySeasonID()
```

| Returns | Type | Notes |
|---|---|---|
| `seasonID` | `number` |  |

### C_SeasonInfo.GetTimeUntilCurrentPVPSeasonEnd

```lua
timeInSeconds = C_SeasonInfo.GetTimeUntilCurrentPVPSeasonEnd()
```

| Returns | Type | Notes |
|---|---|---|
| `timeInSeconds` | `number` |  |
