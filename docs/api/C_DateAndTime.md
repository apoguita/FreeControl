# C_DateAndTime

[API index](README.md)

Namespace · 11 functions on WoW Forever, 11 documented by Blizzard

Blizzard system [DateAndTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DateAndTimeDocumentation.lua)

**Functions:** [`AdjustTimeByDays`](#c_dateandtimeadjusttimebydays) · [`AdjustTimeByMinutes`](#c_dateandtimeadjusttimebyminutes) · [`AdjustTimeByMonths`](#c_dateandtimeadjusttimebymonths) · [`CompareCalendarTime`](#c_dateandtimecomparecalendartime) · [`GetCalendarTimeFromEpoch`](#c_dateandtimegetcalendartimefromepoch) · [`GetCurrentCalendarTime`](#c_dateandtimegetcurrentcalendartime) · [`GetSecondsUntilDailyReset`](#c_dateandtimegetsecondsuntildailyreset) · [`GetSecondsUntilWeeklyReset`](#c_dateandtimegetsecondsuntilweeklyreset) · [`GetServerTimeLocal`](#c_dateandtimegetservertimelocal) · [`GetWeeklyResetStartTime`](#c_dateandtimegetweeklyresetstarttime) · [`IsDayTime`](#c_dateandtimeisdaytime)

**Events:** [`DIEL_CYCLE_CHANGED`](events-1.md#diel_cycle_changed)

**Types:** [`Enum.TimeEventFlag`](#enumtimeeventflag)

## Functions

### C_DateAndTime.AdjustTimeByDays

```lua
newDate = C_DateAndTime.AdjustTimeByDays(date, days)
```

| Argument | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](types.md#calendartime) |  |
| `days` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `newDate` | [`CalendarTime`](types.md#calendartime) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.AdjustTimeByMinutes

```lua
newDate = C_DateAndTime.AdjustTimeByMinutes(date, minutes)
```

| Argument | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](types.md#calendartime) |  |
| `minutes` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `newDate` | [`CalendarTime`](types.md#calendartime) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.AdjustTimeByMonths

```lua
newDate = C_DateAndTime.AdjustTimeByMonths(date, months)
```

| Argument | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](types.md#calendartime) |  |
| `months` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `newDate` | [`CalendarTime`](types.md#calendartime) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.CompareCalendarTime

```lua
comparison = C_DateAndTime.CompareCalendarTime(lhsCalendarTime, rhsCalendarTime)
```

| Argument | Type | Notes |
|---|---|---|
| `lhsCalendarTime` | [`CalendarTime`](types.md#calendartime) |  |
| `rhsCalendarTime` | [`CalendarTime`](types.md#calendartime) |  |

| Returns | Type | Notes |
|---|---|---|
| `comparison` | `number` | -1 if rhsCalendarTime &lt; lhsCalendarTime, 0 if rhsCalendarTime == lhsCalendarTime, 1 if rhsCalendarTime &gt; lhsCalendarTime |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.GetCalendarTimeFromEpoch

```lua
date = C_DateAndTime.GetCalendarTimeFromEpoch(epoch)
```

| Argument | Type | Notes |
|---|---|---|
| `epoch` | `BigUInteger` |  |

| Returns | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](types.md#calendartime) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.GetCurrentCalendarTime

```lua
date = C_DateAndTime.GetCurrentCalendarTime()
```

| Returns | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](types.md#calendartime) |  |

### C_DateAndTime.GetSecondsUntilDailyReset

```lua
seconds = C_DateAndTime.GetSecondsUntilDailyReset()
```

| Returns | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_DateAndTime.GetSecondsUntilWeeklyReset

```lua
seconds = C_DateAndTime.GetSecondsUntilWeeklyReset()
```

| Returns | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_DateAndTime.GetServerTimeLocal

```lua
serverTimeLocal = C_DateAndTime.GetServerTimeLocal()
```

| Returns | Type | Notes |
|---|---|---|
| `serverTimeLocal` | `time_t` |  |

### C_DateAndTime.GetWeeklyResetStartTime

```lua
seconds = C_DateAndTime.GetWeeklyResetStartTime()
```

| Returns | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_DateAndTime.IsDayTime

```lua
isDayTime = C_DateAndTime.IsDayTime()
```

| Returns | Type | Notes |
|---|---|---|
| `isDayTime` | `bool` |  |

## Types

### Enum.TimeEventFlag

Enumeration · from [DateAndTime](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/DateAndTimeDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `GlueScreenShortcut` | `1` |  |
| `WeeklyReset` | `2` |  |
| `GlobalLaunch` | `4` |  |

NumValues 3, MinValue 1, MaxValue 4
