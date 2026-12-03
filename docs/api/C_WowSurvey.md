# C_WowSurvey

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [WowSurvey](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/WowSurveyDocumentation.lua)

**Functions:** [`OpenSurvey`](#c_wowsurveyopensurvey) · [`TriggerSurveyServe`](#c_wowsurveytriggersurveyserve)

**Events:** [`SURVEY_DELIVERED`](events-2.md#survey_delivered)

## Functions

### C_WowSurvey.OpenSurvey

```lua
C_WowSurvey.OpenSurvey()
```

Flags: `HasRestrictions`

### C_WowSurvey.TriggerSurveyServe

```lua
C_WowSurvey.TriggerSurveyServe(deliveryMoment)
```

| Argument | Type | Notes |
|---|---|---|
| `deliveryMoment` | [`SurveyDeliveryMoment`](types-2.md#enumsurveydeliverymoment) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
