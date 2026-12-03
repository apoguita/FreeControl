# C_Calendar

[API index](README.md)

Namespace · 90 functions on WoW Forever, 90 documented by Blizzard

Blizzard system [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

**Functions:** [`AddEvent`](#c_calendaraddevent) · [`AreNamesReady`](#c_calendararenamesready) · [`CanAddEvent`](#c_calendarcanaddevent) · [`CanSendInvite`](#c_calendarcansendinvite) · [`CloseEvent`](#c_calendarcloseevent) · [`ContextMenuEventCanComplain`](#c_calendarcontextmenueventcancomplain) · [`ContextMenuEventCanEdit`](#c_calendarcontextmenueventcanedit) · [`ContextMenuEventCanRemove`](#c_calendarcontextmenueventcanremove) · [`ContextMenuEventClipboard`](#c_calendarcontextmenueventclipboard) · [`ContextMenuEventCopy`](#c_calendarcontextmenueventcopy) · [`ContextMenuEventGetCalendarType`](#c_calendarcontextmenueventgetcalendartype) · [`ContextMenuEventPaste`](#c_calendarcontextmenueventpaste) · [`ContextMenuEventRemove`](#c_calendarcontextmenueventremove) · [`ContextMenuEventSignUp`](#c_calendarcontextmenueventsignup) · [`ContextMenuGetEventIndex`](#c_calendarcontextmenugeteventindex) · [`ContextMenuInviteAvailable`](#c_calendarcontextmenuinviteavailable) · [`ContextMenuInviteDecline`](#c_calendarcontextmenuinvitedecline) · [`ContextMenuInviteRemove`](#c_calendarcontextmenuinviteremove) · [`ContextMenuInviteTentative`](#c_calendarcontextmenuinvitetentative) · [`ContextMenuSelectEvent`](#c_calendarcontextmenuselectevent) · [`CreateCommunitySignUpEvent`](#c_calendarcreatecommunitysignupevent) · [`CreateGuildAnnouncementEvent`](#c_calendarcreateguildannouncementevent) · [`CreateGuildSignUpEvent`](#c_calendarcreateguildsignupevent) · [`CreatePlayerEvent`](#c_calendarcreateplayerevent) · [`EventAvailable`](#c_calendareventavailable) · [`EventCanEdit`](#c_calendareventcanedit) · [`EventClearAutoApprove`](#c_calendareventclearautoapprove) · [`EventClearLocked`](#c_calendareventclearlocked) · [`EventClearModerator`](#c_calendareventclearmoderator) · [`EventDecline`](#c_calendareventdecline) · [`EventGetCalendarType`](#c_calendareventgetcalendartype) · [`EventGetClubId`](#c_calendareventgetclubid) · [`EventGetInvite`](#c_calendareventgetinvite) · [`EventGetInviteResponseTime`](#c_calendareventgetinviteresponsetime) · [`EventGetInviteSortCriterion`](#c_calendareventgetinvitesortcriterion) · [`EventGetSelectedInvite`](#c_calendareventgetselectedinvite) · [`EventGetStatusOptions`](#c_calendareventgetstatusoptions) · [`EventGetTextures`](#c_calendareventgettextures) · [`EventGetTypes`](#c_calendareventgettypes) · [`EventGetTypesDisplayOrdered`](#c_calendareventgettypesdisplayordered) · [`EventHasPendingInvite`](#c_calendareventhaspendinginvite) · [`EventHaveSettingsChanged`](#c_calendareventhavesettingschanged) · [`EventInvite`](#c_calendareventinvite) · [`EventRemoveInvite`](#c_calendareventremoveinvite) · [`EventRemoveInviteByGuid`](#c_calendareventremoveinvitebyguid) · [`EventSelectInvite`](#c_calendareventselectinvite) · [`EventSetAutoApprove`](#c_calendareventsetautoapprove) · [`EventSetClubId`](#c_calendareventsetclubid) · [`EventSetDate`](#c_calendareventsetdate) · [`EventSetDescription`](#c_calendareventsetdescription) · [`EventSetInviteStatus`](#c_calendareventsetinvitestatus) · [`EventSetLocked`](#c_calendareventsetlocked) · [`EventSetModerator`](#c_calendareventsetmoderator) · [`EventSetTextureID`](#c_calendareventsettextureid) · [`EventSetTime`](#c_calendareventsettime) · [`EventSetTitle`](#c_calendareventsettitle) · [`EventSetType`](#c_calendareventsettype) · [`EventSignUp`](#c_calendareventsignup) · [`EventSortInvites`](#c_calendareventsortinvites) · [`EventTentative`](#c_calendareventtentative) · [`GetClubCalendarEvents`](#c_calendargetclubcalendarevents) · [`GetDayEvent`](#c_calendargetdayevent) · [`GetDefaultGuildFilter`](#c_calendargetdefaultguildfilter) · [`GetEventIndex`](#c_calendargeteventindex) · [`GetEventIndexInfo`](#c_calendargeteventindexinfo) · [`GetEventInfo`](#c_calendargeteventinfo) · [`GetFirstPendingInvite`](#c_calendargetfirstpendinginvite) · [`GetGuildEventInfo`](#c_calendargetguildeventinfo) · [`GetGuildEventSelectionInfo`](#c_calendargetguildeventselectioninfo) · [`GetHolidayInfo`](#c_calendargetholidayinfo) · [`GetMaxCreateDate`](#c_calendargetmaxcreatedate) · [`GetMinDate`](#c_calendargetmindate) · [`GetMonthInfo`](#c_calendargetmonthinfo) · [`GetNextClubId`](#c_calendargetnextclubid) · [`GetNumDayEvents`](#c_calendargetnumdayevents) · [`GetNumGuildEvents`](#c_calendargetnumguildevents) · [`GetNumInvites`](#c_calendargetnuminvites) · [`GetNumPendingInvites`](#c_calendargetnumpendinginvites) · [`GetRaidInfo`](#c_calendargetraidinfo) · [`IsActionPending`](#c_calendarisactionpending) · [`IsEventOpen`](#c_calendariseventopen) · [`MassInviteCommunity`](#c_calendarmassinvitecommunity) · [`MassInviteGuild`](#c_calendarmassinviteguild) · [`OpenCalendar`](#c_calendaropencalendar) · [`OpenEvent`](#c_calendaropenevent) · [`RemoveEvent`](#c_calendarremoveevent) · [`SetAbsMonth`](#c_calendarsetabsmonth) · [`SetMonth`](#c_calendarsetmonth) · [`SetNextClubId`](#c_calendarsetnextclubid) · [`UpdateEvent`](#c_calendarupdateevent)

**Events:** [`CALENDAR_ACTION_PENDING`](events-1.md#calendar_action_pending) · [`CALENDAR_CLOSE_EVENT`](events-1.md#calendar_close_event) · [`CALENDAR_EVENT_ALARM`](events-1.md#calendar_event_alarm) · [`CALENDAR_NEW_EVENT`](events-1.md#calendar_new_event) · [`CALENDAR_OPEN_EVENT`](events-1.md#calendar_open_event) · [`CALENDAR_UPDATE_ERROR`](events-1.md#calendar_update_error) · [`CALENDAR_UPDATE_ERROR_WITH_COUNT`](events-1.md#calendar_update_error_with_count) · [`CALENDAR_UPDATE_ERROR_WITH_PLAYER_NAME`](events-1.md#calendar_update_error_with_player_name) · [`CALENDAR_UPDATE_EVENT`](events-1.md#calendar_update_event) · [`CALENDAR_UPDATE_EVENT_LIST`](events-1.md#calendar_update_event_list) · [`CALENDAR_UPDATE_GUILD_EVENTS`](events-1.md#calendar_update_guild_events) · [`CALENDAR_UPDATE_INVITE_LIST`](events-1.md#calendar_update_invite_list) · [`CALENDAR_UPDATE_PENDING_INVITES`](events-1.md#calendar_update_pending_invites)

**Types:** [`CalendarDayEvent`](#calendardayevent) · [`CalendarEventIndexInfo`](#calendareventindexinfo) · [`CalendarEventInfo`](#calendareventinfo) · [`CalendarEventInviteInfo`](#calendareventinviteinfo) · [`CalendarEventStatusOption`](#calendareventstatusoption) · [`CalendarEventTextureInfo`](#calendareventtextureinfo) · [`CalendarEventTypeDisplayInfo`](#calendareventtypedisplayinfo) · [`CalendarGuildEventInfo`](#calendarguildeventinfo) · [`CalendarGuildFilterInfo`](#calendarguildfilterinfo) · [`CalendarHolidayInfo`](#calendarholidayinfo) · [`CalendarMonthInfo`](#calendarmonthinfo) · [`CalendarRaidInfo`](#calendarraidinfo)

## Functions

### C_Calendar.AddEvent

```lua
C_Calendar.AddEvent()
```

Flags: `HasRestrictions`

### C_Calendar.AreNamesReady

```lua
ready = C_Calendar.AreNamesReady()
```

| Returns | Type | Notes |
|---|---|---|
| `ready` | `bool` |  |

### C_Calendar.CanAddEvent

```lua
canAddEvent = C_Calendar.CanAddEvent()
```

| Returns | Type | Notes |
|---|---|---|
| `canAddEvent` | `bool` |  |

### C_Calendar.CanSendInvite

```lua
canSendInvite = C_Calendar.CanSendInvite()
```

| Returns | Type | Notes |
|---|---|---|
| `canSendInvite` | `bool` |  |

### C_Calendar.CloseEvent

```lua
C_Calendar.CloseEvent()
```

### C_Calendar.ContextMenuEventCanComplain

```lua
canComplain = C_Calendar.ContextMenuEventCanComplain(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `canComplain` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.ContextMenuEventCanEdit

```lua
canEdit = C_Calendar.ContextMenuEventCanEdit(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `canEdit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.ContextMenuEventCanRemove

```lua
canRemove = C_Calendar.ContextMenuEventCanRemove(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `canRemove` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.ContextMenuEventClipboard

```lua
exists = C_Calendar.ContextMenuEventClipboard()
```

| Returns | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

### C_Calendar.ContextMenuEventCopy

```lua
C_Calendar.ContextMenuEventCopy()
```

### C_Calendar.ContextMenuEventGetCalendarType

```lua
calendarType? = C_Calendar.ContextMenuEventGetCalendarType()
```

| Returns | Type | Notes |
|---|---|---|
| `calendarType` | `string` | nilable |

### C_Calendar.ContextMenuEventPaste

```lua
C_Calendar.ContextMenuEventPaste(offsetMonths, monthDay)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.ContextMenuEventRemove

```lua
C_Calendar.ContextMenuEventRemove()
```

### C_Calendar.ContextMenuEventSignUp

```lua
C_Calendar.ContextMenuEventSignUp()
```

### C_Calendar.ContextMenuGetEventIndex

```lua
info = C_Calendar.ContextMenuGetEventIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventIndexInfo`](#calendareventindexinfo) |  |

Flags: `MayReturnNothing`

### C_Calendar.ContextMenuInviteAvailable

```lua
C_Calendar.ContextMenuInviteAvailable()
```

### C_Calendar.ContextMenuInviteDecline

```lua
C_Calendar.ContextMenuInviteDecline()
```

### C_Calendar.ContextMenuInviteRemove

```lua
C_Calendar.ContextMenuInviteRemove()
```

### C_Calendar.ContextMenuInviteTentative

```lua
C_Calendar.ContextMenuInviteTentative()
```

### C_Calendar.ContextMenuSelectEvent

```lua
C_Calendar.ContextMenuSelectEvent(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.CreateCommunitySignUpEvent

```lua
C_Calendar.CreateCommunitySignUpEvent()
```

### C_Calendar.CreateGuildAnnouncementEvent

```lua
C_Calendar.CreateGuildAnnouncementEvent()
```

### C_Calendar.CreateGuildSignUpEvent

```lua
C_Calendar.CreateGuildSignUpEvent()
```

### C_Calendar.CreatePlayerEvent

```lua
C_Calendar.CreatePlayerEvent()
```

### C_Calendar.EventAvailable

```lua
C_Calendar.EventAvailable()
```

### C_Calendar.EventCanEdit

```lua
canEdit = C_Calendar.EventCanEdit()
```

| Returns | Type | Notes |
|---|---|---|
| `canEdit` | `bool` |  |

### C_Calendar.EventClearAutoApprove

```lua
C_Calendar.EventClearAutoApprove()
```

### C_Calendar.EventClearLocked

```lua
C_Calendar.EventClearLocked()
```

### C_Calendar.EventClearModerator

```lua
C_Calendar.EventClearModerator(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventDecline

```lua
C_Calendar.EventDecline()
```

### C_Calendar.EventGetCalendarType

```lua
calendarType? = C_Calendar.EventGetCalendarType()
```

| Returns | Type | Notes |
|---|---|---|
| `calendarType` | `string` | nilable |

### C_Calendar.EventGetClubId

```lua
info? = C_Calendar.EventGetClubId()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | `ClubId` | nilable |

### C_Calendar.EventGetInvite

```lua
info = C_Calendar.EventGetInvite(eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `eventIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventInviteInfo`](#calendareventinviteinfo) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventGetInviteResponseTime

```lua
time = C_Calendar.EventGetInviteResponseTime(eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `eventIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `time` | [`CalendarTime`](types.md#calendartime) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventGetInviteSortCriterion

```lua
criterion, reverse = C_Calendar.EventGetInviteSortCriterion()
```

| Returns | Type | Notes |
|---|---|---|
| `criterion` | `string` |  |
| `reverse` | `bool` |  |

### C_Calendar.EventGetSelectedInvite

```lua
inviteIndex? = C_Calendar.EventGetSelectedInvite()
```

| Returns | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` | nilable |

### C_Calendar.EventGetStatusOptions

```lua
options = C_Calendar.EventGetStatusOptions(eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `eventIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `options` | `table`&lt;[`CalendarEventStatusOption`](#calendareventstatusoption)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventGetTextures

```lua
textures = C_Calendar.EventGetTextures(eventType)
```

| Argument | Type | Notes |
|---|---|---|
| `eventType` | [`CalendarEventType`](types.md#enumcalendareventtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `textures` | `table`&lt;[`CalendarEventTextureInfo`](#calendareventtextureinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventGetTypes

```lua
types = C_Calendar.EventGetTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `types` | `table`&lt;`string`&gt; |  |

### C_Calendar.EventGetTypesDisplayOrdered

```lua
infos = C_Calendar.EventGetTypesDisplayOrdered()
```

| Returns | Type | Notes |
|---|---|---|
| `infos` | `table`&lt;[`CalendarEventTypeDisplayInfo`](#calendareventtypedisplayinfo)&gt; |  |

### C_Calendar.EventHasPendingInvite

```lua
hasPendingInvite = C_Calendar.EventHasPendingInvite()
```

| Returns | Type | Notes |
|---|---|---|
| `hasPendingInvite` | `bool` |  |

### C_Calendar.EventHaveSettingsChanged

```lua
haveSettingsChanged = C_Calendar.EventHaveSettingsChanged()
```

| Returns | Type | Notes |
|---|---|---|
| `haveSettingsChanged` | `bool` |  |

### C_Calendar.EventInvite

```lua
C_Calendar.EventInvite(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventRemoveInvite

```lua
C_Calendar.EventRemoveInvite(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventRemoveInviteByGuid

```lua
C_Calendar.EventRemoveInviteByGuid(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSelectInvite

```lua
C_Calendar.EventSelectInvite(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetAutoApprove

```lua
C_Calendar.EventSetAutoApprove()
```

### C_Calendar.EventSetClubId

```lua
C_Calendar.EventSetClubId(clubId?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetDate

```lua
C_Calendar.EventSetDate(month, monthDay, year)
```

| Argument | Type | Notes |
|---|---|---|
| `month` | `luaIndex` |  |
| `monthDay` | `luaIndex` |  |
| `year` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetDescription

```lua
C_Calendar.EventSetDescription(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetInviteStatus

```lua
C_Calendar.EventSetInviteStatus(eventIndex, status)
```

| Argument | Type | Notes |
|---|---|---|
| `eventIndex` | `luaIndex` |  |
| `status` | [`CalendarStatus`](types.md#enumcalendarstatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetLocked

```lua
C_Calendar.EventSetLocked()
```

### C_Calendar.EventSetModerator

```lua
C_Calendar.EventSetModerator(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetTextureID

```lua
C_Calendar.EventSetTextureID(textureIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `textureIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetTime

```lua
C_Calendar.EventSetTime(hour, minute)
```

| Argument | Type | Notes |
|---|---|---|
| `hour` | `number` |  |
| `minute` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetTitle

```lua
C_Calendar.EventSetTitle(title)
```

| Argument | Type | Notes |
|---|---|---|
| `title` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetType

```lua
C_Calendar.EventSetType(typeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `typeIndex` | [`CalendarEventType`](types.md#enumcalendareventtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSignUp

```lua
C_Calendar.EventSignUp()
```

### C_Calendar.EventSortInvites

```lua
C_Calendar.EventSortInvites(criterion, reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `criterion` | `cstring` |  |
| `reverse` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventTentative

```lua
C_Calendar.EventTentative()
```

### C_Calendar.GetClubCalendarEvents

```lua
events = C_Calendar.GetClubCalendarEvents(clubId, startTime, endTime)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `startTime` | [`CalendarTime`](types.md#calendartime) |  |
| `endTime` | [`CalendarTime`](types.md#calendartime) |  |

| Returns | Type | Notes |
|---|---|---|
| `events` | `table`&lt;[`CalendarDayEvent`](#calendardayevent)&gt; |  |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetDayEvent

```lua
event = C_Calendar.GetDayEvent(monthOffset, monthDay, index)
```

| Argument | Type | Notes |
|---|---|---|
| `monthOffset` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `event` | [`CalendarDayEvent`](#calendardayevent) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetDefaultGuildFilter

```lua
info = C_Calendar.GetDefaultGuildFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CalendarGuildFilterInfo`](#calendarguildfilterinfo) |  |

### C_Calendar.GetEventIndex

```lua
info = C_Calendar.GetEventIndex()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventIndexInfo`](#calendareventindexinfo) |  |

Flags: `MayReturnNothing`

### C_Calendar.GetEventIndexInfo

```lua
eventIndexInfo? = C_Calendar.GetEventIndexInfo(eventID, monthOffset?, monthDay?)
```

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `CalendarEventID` |  |
| `monthOffset` | `number` | optional |
| `monthDay` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `eventIndexInfo` | [`CalendarEventIndexInfo`](#calendareventindexinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetEventInfo

```lua
info = C_Calendar.GetEventInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventInfo`](#calendareventinfo) |  |

Flags: `MayReturnNothing`

### C_Calendar.GetFirstPendingInvite

```lua
firstPendingInvite? = C_Calendar.GetFirstPendingInvite(offsetMonths, monthDay)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `firstPendingInvite` | `luaIndex` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetGuildEventInfo

```lua
info = C_Calendar.GetGuildEventInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CalendarGuildEventInfo`](#calendarguildeventinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetGuildEventSelectionInfo

```lua
info = C_Calendar.GetGuildEventSelectionInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventIndexInfo`](#calendareventindexinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetHolidayInfo

```lua
event = C_Calendar.GetHolidayInfo(monthOffset, monthDay, index)
```

| Argument | Type | Notes |
|---|---|---|
| `monthOffset` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `event` | [`CalendarHolidayInfo`](#calendarholidayinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetMaxCreateDate

```lua
maxCreateDate = C_Calendar.GetMaxCreateDate()
```

| Returns | Type | Notes |
|---|---|---|
| `maxCreateDate` | [`CalendarTime`](types.md#calendartime) |  |

### C_Calendar.GetMinDate

```lua
minDate = C_Calendar.GetMinDate()
```

| Returns | Type | Notes |
|---|---|---|
| `minDate` | [`CalendarTime`](types.md#calendartime) |  |

### C_Calendar.GetMonthInfo

```lua
monthInfo = C_Calendar.GetMonthInfo(offsetMonths)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `monthInfo` | [`CalendarMonthInfo`](#calendarmonthinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetNextClubId

```lua
clubId? = C_Calendar.GetNextClubId()
```

| Returns | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` | nilable |

### C_Calendar.GetNumDayEvents

```lua
numDayEvents = C_Calendar.GetNumDayEvents(offsetMonths, monthDay)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `numDayEvents` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetNumGuildEvents

```lua
numGuildEvents = C_Calendar.GetNumGuildEvents()
```

| Returns | Type | Notes |
|---|---|---|
| `numGuildEvents` | `number` |  |

### C_Calendar.GetNumInvites

```lua
num = C_Calendar.GetNumInvites()
```

| Returns | Type | Notes |
|---|---|---|
| `num` | `number` |  |

### C_Calendar.GetNumPendingInvites

```lua
num = C_Calendar.GetNumPendingInvites()
```

| Returns | Type | Notes |
|---|---|---|
| `num` | `number` |  |

### C_Calendar.GetRaidInfo

```lua
info = C_Calendar.GetRaidInfo(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`CalendarRaidInfo`](#calendarraidinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_Calendar.IsActionPending

```lua
actionPending = C_Calendar.IsActionPending()
```

| Returns | Type | Notes |
|---|---|---|
| `actionPending` | `bool` |  |

### C_Calendar.IsEventOpen

```lua
isOpen = C_Calendar.IsEventOpen()
```

| Returns | Type | Notes |
|---|---|---|
| `isOpen` | `bool` |  |

### C_Calendar.MassInviteCommunity

```lua
C_Calendar.MassInviteCommunity(clubId, minLevel, maxLevel, maxRankOrder?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `maxRankOrder` | `luaIndex` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.MassInviteGuild

```lua
C_Calendar.MassInviteGuild(minLevel, maxLevel, maxRankOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `maxRankOrder` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.OpenCalendar

```lua
C_Calendar.OpenCalendar()
```

### C_Calendar.OpenEvent

```lua
success = C_Calendar.OpenEvent(offsetMonths, monthDay, index)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.RemoveEvent

```lua
C_Calendar.RemoveEvent()
```

### C_Calendar.SetAbsMonth

```lua
C_Calendar.SetAbsMonth(month, year)
```

| Argument | Type | Notes |
|---|---|---|
| `month` | `luaIndex` |  |
| `year` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.SetMonth

```lua
C_Calendar.SetMonth(offsetMonths)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.SetNextClubId

```lua
C_Calendar.SetNextClubId(clubId?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.UpdateEvent

```lua
C_Calendar.UpdateEvent()
```

Flags: `HasRestrictions`

## Types

### CalendarDayEvent

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `eventID` | `CalendarEventID` |  |
| `title` | `string` |  |
| `isCustomTitle` | `bool` |  |
| `startTime` | [`CalendarTime`](types.md#calendartime) |  |
| `endTime` | [`CalendarTime`](types.md#calendartime) |  |
| `calendarType` | `cstring` |  |
| `sequenceType` | `cstring` |  |
| `eventType` | [`CalendarEventType`](types.md#enumcalendareventtype) |  |
| `iconTexture` | `fileID` | nilable |
| `modStatus` | `cstring` |  |
| `inviteStatus` | [`CalendarStatus`](types.md#enumcalendarstatus) |  |
| `invitedBy` | `string` |  |
| `difficulty` | `number` |  |
| `inviteType` | [`CalendarInviteType`](types.md#enumcalendarinvitetype) |  |
| `sequenceIndex` | `luaIndex` |  |
| `numSequenceDays` | `number` |  |
| `difficultyName` | `cstring` |  |
| `dontDisplayBanner` | `bool` |  |
| `dontDisplayEnd` | `bool` |  |
| `clubID` | `ClubId` |  |
| `isLocked` | `bool` |  |

### CalendarEventIndexInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

### CalendarEventInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `description` | `string` |  |
| `creator` | `string` | nilable |
| `eventType` | [`CalendarEventType`](types.md#enumcalendareventtype) |  |
| `repeatOption` | [`CalendarEventRepeatOptions`](types.md#enumcalendareventrepeatoptions) |  |
| `maxSize` | `number` |  |
| `textureIndex` | `luaIndex` | nilable |
| `time` | [`CalendarTime`](types.md#calendartime) |  |
| `lockoutTime` | [`CalendarTime`](types.md#calendartime) |  |
| `isLocked` | `bool` |  |
| `isAutoApprove` | `bool` |  |
| `hasPendingInvite` | `bool` |  |
| `inviteStatus` | [`CalendarStatus`](types.md#enumcalendarstatus) | nilable |
| `inviteType` | [`CalendarInviteType`](types.md#enumcalendarinvitetype) | nilable |
| `calendarType` | `string` |  |
| `communityName` | `string` | nilable |

### CalendarEventInviteInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `level` | `number` |  |
| `className` | `string` | nilable |
| `classFilename` | `string` | nilable |
| `inviteStatus` | [`CalendarStatus`](types.md#enumcalendarstatus) | nilable |
| `modStatus` | `string` | nilable |
| `inviteIsMine` | `bool` |  |
| `type` | [`CalendarInviteType`](types.md#enumcalendarinvitetype) |  |
| `notes` | `string` |  |
| `classID` | `number` | nilable |
| `guid` | `WOWGUID` |  |

### CalendarEventStatusOption

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `status` | [`CalendarStatus`](types.md#enumcalendarstatus) |  |
| `statusString` | `string` |  |

### CalendarEventTextureInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `iconTexture` | `fileID` |  |
| `expansionLevel` | `number` |  |
| `difficultyId` | `number` | nilable |
| `mapId` | `number` | nilable |
| `isLfr` | `bool` | nilable |

### CalendarEventTypeDisplayInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `displayString` | `string` |  |
| `eventType` | [`CalendarEventType`](types.md#enumcalendareventtype) |  |

### CalendarGuildEventInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `eventID` | `CalendarEventID` |  |
| `year` | `number` |  |
| `month` | `luaIndex` |  |
| `monthDay` | `luaIndex` |  |
| `weekday` | `luaIndex` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |
| `eventType` | [`CalendarEventType`](types.md#enumcalendareventtype) |  |
| `title` | `string` |  |
| `calendarType` | `string` |  |
| `texture` | `fileID` |  |
| `inviteStatus` | [`CalendarStatus`](types.md#enumcalendarstatus) |  |
| `clubID` | `ClubId` |  |

### CalendarGuildFilterInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `rank` | `number` |  |

### CalendarHolidayInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `texture` | `fileID` |  |
| `startTime` | [`CalendarTime`](types.md#calendartime) | nilable |
| `endTime` | [`CalendarTime`](types.md#calendartime) | nilable |

### CalendarMonthInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `month` | `luaIndex` |  |
| `year` | `number` |  |
| `numDays` | `number` |  |
| `firstWeekday` | `luaIndex` |  |

### CalendarRaidInfo

Structure · from [Calendar](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/CalendarDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `calendarType` | `string` |  |
| `raidID` | `number` |  |
| `time` | [`CalendarTime`](types.md#calendartime) |  |
| `difficulty` | `number` |  |
| `difficultyName` | `string` | nilable |
