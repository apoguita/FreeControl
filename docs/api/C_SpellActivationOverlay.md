# C_SpellActivationOverlay

[API index](README.md)

Namespace · 1 functions on WoW Forever, 1 documented by Blizzard

Blizzard system [SpellActivationOverlay](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/SpellActivationOverlayDocumentation.lua)

**Functions:** [`IsSpellOverlayed`](#c_spellactivationoverlayisspelloverlayed)

**Events:** [`SPELL_ACTIVATION_OVERLAY_GLOW_HIDE`](events-2.md#spell_activation_overlay_glow_hide) · [`SPELL_ACTIVATION_OVERLAY_GLOW_SHOW`](events-2.md#spell_activation_overlay_glow_show) · [`SPELL_ACTIVATION_OVERLAY_HIDE`](events-2.md#spell_activation_overlay_hide) · [`SPELL_ACTIVATION_OVERLAY_SHOW`](events-2.md#spell_activation_overlay_show)

## Functions

### C_SpellActivationOverlay.IsSpellOverlayed

```lua
isSpellOverlayed = C_SpellActivationOverlay.IsSpellOverlayed(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSpellOverlayed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
