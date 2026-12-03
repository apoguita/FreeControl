# C_Trainer

[API index](README.md)

Namespace · 3 functions on WoW Forever, 3 documented by Blizzard

Blizzard system [Trainer](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/TrainerDocumentation.lua)

**Functions:** [`GetCategorizeTrainerUI`](#c_trainergetcategorizetrainerui) · [`GetTrainerType`](#c_trainergettrainertype) · [`SetCategorizeTrainerUI`](#c_trainersetcategorizetrainerui)

**Events:** [`TRAINER_CLOSED`](events-2.md#trainer_closed) · [`TRAINER_DESCRIPTION_UPDATE`](events-2.md#trainer_description_update) · [`TRAINER_SERVICE_INFO_NAME_UPDATE`](events-2.md#trainer_service_info_name_update) · [`TRAINER_SHOW`](events-2.md#trainer_show) · [`TRAINER_UPDATE`](events-2.md#trainer_update)

## Functions

### C_Trainer.GetCategorizeTrainerUI

```lua
value = C_Trainer.GetCategorizeTrainerUI()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `bool` |  |

### C_Trainer.GetTrainerType

```lua
trainerType = C_Trainer.GetTrainerType()
```

| Returns | Type | Notes |
|---|---|---|
| `trainerType` | [`TrainerType`](types-2.md#enumtrainertype) |  |

### C_Trainer.SetCategorizeTrainerUI

```lua
C_Trainer.SetCategorizeTrainerUI(value)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
