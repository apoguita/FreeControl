# C_ZoneAbility

[API index](README.md)

Namespace · 2 functions on WoW Forever, 2 documented by Blizzard

Blizzard system [ZoneAbility](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ZoneAbilityDocumentation.lua)

**Functions:** [`GetActiveAbilities`](#c_zoneabilitygetactiveabilities) · [`GetZoneAbilityIcon`](#c_zoneabilitygetzoneabilityicon)

**Types:** [`ZoneAbilityInfo`](#zoneabilityinfo)

## Functions

### C_ZoneAbility.GetActiveAbilities

```lua
zoneAbilities = C_ZoneAbility.GetActiveAbilities()
```

| Returns | Type | Notes |
|---|---|---|
| `zoneAbilities` | `table`&lt;[`ZoneAbilityInfo`](#zoneabilityinfo)&gt; |  |

### C_ZoneAbility.GetZoneAbilityIcon

```lua
zoneAbilityIconID? = C_ZoneAbility.GetZoneAbilityIcon(zoneAbilitySpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `zoneAbilitySpellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `zoneAbilityIconID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### ZoneAbilityInfo

Structure · from [ZoneAbility](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ZoneAbilityDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `zoneAbilityID` | `number` |  |
| `uiPriority` | `number` |  |
| `spellID` | `number` |  |
| `textureKit` | `textureKit` |  |
| `tutorialText` | `cstring` | nilable |
