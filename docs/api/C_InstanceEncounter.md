# C_InstanceEncounter

[API index](README.md)

Namespace · 4 functions on WoW Forever, 4 documented by Blizzard

Blizzard system [InstanceEncounter](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/InstanceEncounterDocumentation.lua)

**Functions:** [`IsEncounterInProgress`](#c_instanceencounterisencounterinprogress) · [`IsEncounterLimitingResurrections`](#c_instanceencounterisencounterlimitingresurrections) · [`IsEncounterSuppressingRelease`](#c_instanceencounterisencountersuppressingrelease) · [`ShouldShowTimelineForEncounter`](#c_instanceencountershouldshowtimelineforencounter)

**Events:** [`ENCOUNTER_STATE_CHANGED`](events-1.md#encounter_state_changed) · [`INSTANCE_ENCOUNTER_ADD_TIMER`](events-2.md#instance_encounter_add_timer) · [`INSTANCE_ENCOUNTER_ENGAGE_UNIT`](events-2.md#instance_encounter_engage_unit) · [`INSTANCE_ENCOUNTER_OBJECTIVE_COMPLETE`](events-2.md#instance_encounter_objective_complete) · [`INSTANCE_ENCOUNTER_OBJECTIVE_START`](events-2.md#instance_encounter_objective_start) · [`INSTANCE_ENCOUNTER_OBJECTIVE_UPDATE`](events-2.md#instance_encounter_objective_update)

## Functions

### C_InstanceEncounter.IsEncounterInProgress

```lua
isInProgress = C_InstanceEncounter.IsEncounterInProgress()
```

| Returns | Type | Notes |
|---|---|---|
| `isInProgress` | `bool` |  |

### C_InstanceEncounter.IsEncounterLimitingResurrections

```lua
isLimitingResurrections = C_InstanceEncounter.IsEncounterLimitingResurrections()
```

| Returns | Type | Notes |
|---|---|---|
| `isLimitingResurrections` | `bool` |  |

### C_InstanceEncounter.IsEncounterSuppressingRelease

```lua
isSuppressingRelease = C_InstanceEncounter.IsEncounterSuppressingRelease()
```

| Returns | Type | Notes |
|---|---|---|
| `isSuppressingRelease` | `bool` |  |

### C_InstanceEncounter.ShouldShowTimelineForEncounter

```lua
shouldShow = C_InstanceEncounter.ShouldShowTimelineForEncounter()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |
