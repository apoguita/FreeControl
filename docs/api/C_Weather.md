# C_Weather

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [WeatherScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeatherScriptDocumentation.lua): Cloudy, with a chance of documentation.

**Functions:** [`GetCurrentWeather`](#c_weathergetcurrentweather)

**Events:** [`WEATHER_CHANGED`](events-2.md#weather_changed)

**Types:** [`WeatherInfo`](#weatherinfo)

## Functions

### C_Weather.GetCurrentWeather

```lua
info = C_Weather.GetCurrentWeather()
```

C_Weather the outlook is favorable.

| Returns | Type | Notes |
|---|---|---|
| `info` | [`WeatherInfo`](#weatherinfo) |  |

## Types

### WeatherInfo

Structure · from [WeatherScript](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WeatherScriptDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `type` | [`WeatherType`](types-2.md#enumweathertype) | default `"Clear"` |
| `intensity` | `number` |  |
