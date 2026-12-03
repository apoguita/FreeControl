# C_EncounterEvents

[API index](README.md)

Namespace · 8 functions on WoW Forever, 8 documented by Blizzard

Blizzard system [EncounterEvents](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/EncounterEventsDocumentation.lua)

**Functions:** [`GetEventColor`](#c_encountereventsgeteventcolor) · [`GetEventInfo`](#c_encountereventsgeteventinfo) · [`GetEventList`](#c_encountereventsgeteventlist) · [`GetEventSound`](#c_encountereventsgeteventsound) · [`HasEventInfo`](#c_encountereventshaseventinfo) · [`PlayEventSound`](#c_encountereventsplayeventsound) · [`SetEventColor`](#c_encountereventsseteventcolor) · [`SetEventSound`](#c_encountereventsseteventsound)

## Functions

### C_EncounterEvents.GetEventColor

```lua
color? = C_EncounterEvents.GetEventColor(encounterEventID, trigger)
```

Returns any custom color override applied for an encounter event.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventColorTrigger`](types.md#enumencountereventcolortrigger) |  |

| Returns | Type | Notes |
|---|---|---|
| `color` | `colorRGBA` (`ColorMixin`) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.GetEventInfo

```lua
encounterEventInfo = C_EncounterEvents.GetEventInfo(encounterEventID)
```

Returns information about an encounter event.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `encounterEventInfo` | [`EncounterEventInfo`](types.md#encountereventinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.GetEventList

```lua
encounterEventIDs = C_EncounterEvents.GetEventList()
```

Returns a list of all encounter event IDs.

| Returns | Type | Notes |
|---|---|---|
| `encounterEventIDs` | `table`&lt;`number`&gt; |  |

### C_EncounterEvents.GetEventSound

```lua
sound = C_EncounterEvents.GetEventSound(encounterEventID, trigger)
```

Returns information on a custom sound file to be played when an encounter event trigger occurs.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventSoundTrigger`](types.md#enumencountereventsoundtrigger) |  |

| Returns | Type | Notes |
|---|---|---|
| `sound` | [`EncounterEventSoundInfo`](types.md#encountereventsoundinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.HasEventInfo

```lua
exists = C_EncounterEvents.HasEventInfo(encounterEventID)
```

Returns true if an encounter event record with a specified ID exists.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.PlayEventSound

```lua
handle = C_EncounterEvents.PlayEventSound(encounterEventID, trigger)
```

Plays any registered custom sound file for a given encounter event trigger.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventSoundTrigger`](types.md#enumencountereventsoundtrigger) |  |

| Returns | Type | Notes |
|---|---|---|
| `handle` | `SoundHandle` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.SetEventColor

```lua
C_EncounterEvents.SetEventColor(encounterEventID, trigger, color?)
```

Sets a custom color override for an encounter event. This can be used to colorize text or timer bars individually.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventColorTrigger`](types.md#enumencountereventcolortrigger) |  |
| `color` | `colorRGBA` (`ColorMixin`) | optional |

Flags: `SecretArguments=NotAllowed`

### C_EncounterEvents.SetEventSound

```lua
C_EncounterEvents.SetEventSound(encounterEventID, trigger, sound?)
```

Sets a custom sound file to be played when an encounter event trigger occurs.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventSoundTrigger`](types.md#enumencountereventsoundtrigger) |  |
| `sound` | [`EncounterEventSoundInfo`](types.md#encountereventsoundinfo) | optional |

Flags: `SecretArguments=NotAllowed`
