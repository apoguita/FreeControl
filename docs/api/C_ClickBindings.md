# C_ClickBindings

[API index](README.md)

Namespace · 9 functions on WoW Forever, 9 documented by Blizzard

Blizzard system [ClickBindings](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClickBindingsDocumentation.lua)

**Functions:** [`CanSpellBeClickBound`](#c_clickbindingscanspellbeclickbound) · [`ExecuteBinding`](#c_clickbindingsexecutebinding) · [`GetBindingType`](#c_clickbindingsgetbindingtype) · [`GetEffectiveInteractionButton`](#c_clickbindingsgeteffectiveinteractionbutton) · [`GetProfileInfo`](#c_clickbindingsgetprofileinfo) · [`GetTutorialShown`](#c_clickbindingsgettutorialshown) · [`ResetCurrentProfile`](#c_clickbindingsresetcurrentprofile) · [`SetProfileByInfo`](#c_clickbindingssetprofilebyinfo) · [`SetTutorialShown`](#c_clickbindingssettutorialshown)

**Events:** [`CLICKBINDINGS_SET_HIGHLIGHTS_SHOWN`](events-1.md#clickbindings_set_highlights_shown)

## Functions

### C_ClickBindings.CanSpellBeClickBound

```lua
canBeBound = C_ClickBindings.CanSpellBeClickBound(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` | Base spellID for spell, spellID for PetAction |

| Returns | Type | Notes |
|---|---|---|
| `canBeBound` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ClickBindings.ExecuteBinding

```lua
C_ClickBindings.ExecuteBinding(targetToken, button, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `targetToken` | `cstring` |  |
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.GetBindingType

```lua
type = C_ClickBindings.GetBindingType(button, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `type` | [`ClickBindingType`](types.md#enumclickbindingtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.GetEffectiveInteractionButton

```lua
effectiveButton = C_ClickBindings.GetEffectiveInteractionButton(button, modifiers)
```

| Argument | Type | Notes |
|---|---|---|
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `effectiveButton` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.GetProfileInfo

```lua
infoVec = C_ClickBindings.GetProfileInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `infoVec` | `table`&lt;[`ClickBindingInfo`](types.md#clickbindinginfo)&gt; |  |

### C_ClickBindings.GetTutorialShown

```lua
tutorialShown = C_ClickBindings.GetTutorialShown()
```

| Returns | Type | Notes |
|---|---|---|
| `tutorialShown` | `bool` |  |

### C_ClickBindings.ResetCurrentProfile

```lua
C_ClickBindings.ResetCurrentProfile()
```

Flags: `HasRestrictions`

### C_ClickBindings.SetProfileByInfo

```lua
C_ClickBindings.SetProfileByInfo(infoVec)
```

| Argument | Type | Notes |
|---|---|---|
| `infoVec` | `table`&lt;[`ClickBindingInfo`](types.md#clickbindinginfo)&gt; |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClickBindings.SetTutorialShown

```lua
C_ClickBindings.SetTutorialShown()
```
