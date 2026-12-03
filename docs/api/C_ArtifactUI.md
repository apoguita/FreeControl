# C_ArtifactUI

[API index](README.md)

Namespace · 62 functions on WoW Forever, 62 documented by Blizzard

Blizzard system [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua)

**Functions:** [`AddPower`](#c_artifactuiaddpower) · [`ApplyCursorRelicToSlot`](#c_artifactuiapplycursorrelictoslot) · [`CanApplyArtifactRelic`](#c_artifactuicanapplyartifactrelic) · [`CanApplyCursorRelicToSlot`](#c_artifactuicanapplycursorrelictoslot) · [`CanApplyRelicItemIDToEquippedArtifactSlot`](#c_artifactuicanapplyrelicitemidtoequippedartifactslot) · [`CanApplyRelicItemIDToSlot`](#c_artifactuicanapplyrelicitemidtoslot) · [`CheckRespecNPC`](#c_artifactuicheckrespecnpc) · [`Clear`](#c_artifactuiclear) · [`ClearForgeCamera`](#c_artifactuiclearforgecamera) · [`ConfirmRespec`](#c_artifactuiconfirmrespec) · [`DoesEquippedArtifactHaveAnyRelicsSlotted`](#c_artifactuidoesequippedartifacthaveanyrelicsslotted) · [`GetAppearanceInfo`](#c_artifactuigetappearanceinfo) · [`GetAppearanceInfoByID`](#c_artifactuigetappearanceinfobyid) · [`GetAppearanceSetInfo`](#c_artifactuigetappearancesetinfo) · [`GetArtifactArtInfo`](#c_artifactuigetartifactartinfo) · [`GetArtifactInfo`](#c_artifactuigetartifactinfo) · [`GetArtifactItemID`](#c_artifactuigetartifactitemid) · [`GetArtifactTier`](#c_artifactuigetartifacttier) · [`GetArtifactXPRewardTargetInfo`](#c_artifactuigetartifactxprewardtargetinfo) · [`GetCostForPointAtRank`](#c_artifactuigetcostforpointatrank) · [`GetEquippedArtifactArtInfo`](#c_artifactuigetequippedartifactartinfo) · [`GetEquippedArtifactInfo`](#c_artifactuigetequippedartifactinfo) · [`GetEquippedArtifactItemID`](#c_artifactuigetequippedartifactitemid) · [`GetEquippedArtifactNumRelicSlots`](#c_artifactuigetequippedartifactnumrelicslots) · [`GetEquippedArtifactRelicInfo`](#c_artifactuigetequippedartifactrelicinfo) · [`GetEquippedRelicLockedReason`](#c_artifactuigetequippedreliclockedreason) · [`GetForgeRotation`](#c_artifactuigetforgerotation) · [`GetItemLevelIncreaseProvidedByRelic`](#c_artifactuigetitemlevelincreaseprovidedbyrelic) · [`GetMetaPowerInfo`](#c_artifactuigetmetapowerinfo) · [`GetNumAppearanceSets`](#c_artifactuigetnumappearancesets) · [`GetNumObtainedArtifacts`](#c_artifactuigetnumobtainedartifacts) · [`GetNumRelicSlots`](#c_artifactuigetnumrelicslots) · [`GetPointsRemaining`](#c_artifactuigetpointsremaining) · [`GetPowerHyperlink`](#c_artifactuigetpowerhyperlink) · [`GetPowerInfo`](#c_artifactuigetpowerinfo) · [`GetPowerLinks`](#c_artifactuigetpowerlinks) · [`GetPowers`](#c_artifactuigetpowers) · [`GetPowersAffectedByRelic`](#c_artifactuigetpowersaffectedbyrelic) · [`GetPowersAffectedByRelicItemLink`](#c_artifactuigetpowersaffectedbyrelicitemlink) · [`GetPreviewAppearance`](#c_artifactuigetpreviewappearance) · [`GetRelicInfo`](#c_artifactuigetrelicinfo) · [`GetRelicInfoByItemID`](#c_artifactuigetrelicinfobyitemid) · [`GetRelicLockedReason`](#c_artifactuigetreliclockedreason) · [`GetRelicSlotType`](#c_artifactuigetrelicslottype) · [`GetRespecArtifactArtInfo`](#c_artifactuigetrespecartifactartinfo) · [`GetRespecArtifactInfo`](#c_artifactuigetrespecartifactinfo) · [`GetRespecCost`](#c_artifactuigetrespeccost) · [`GetTotalPowerCost`](#c_artifactuigettotalpowercost) · [`GetTotalPurchasedRanks`](#c_artifactuigettotalpurchasedranks) · [`IsArtifactDisabled`](#c_artifactuiisartifactdisabled) · [`IsArtifactItem`](#c_artifactuiisartifactitem) · [`IsAtForge`](#c_artifactuiisatforge) · [`IsEquippedArtifactDisabled`](#c_artifactuiisequippedartifactdisabled) · [`IsEquippedArtifactMaxed`](#c_artifactuiisequippedartifactmaxed) · [`IsMaxedByRulesOrEffect`](#c_artifactuiismaxedbyrulesoreffect) · [`IsPowerKnown`](#c_artifactuiispowerknown) · [`IsViewedArtifactEquipped`](#c_artifactuiisviewedartifactequipped) · [`SetAppearance`](#c_artifactuisetappearance) · [`SetForgeCamera`](#c_artifactuisetforgecamera) · [`SetForgeRotation`](#c_artifactuisetforgerotation) · [`SetPreviewAppearance`](#c_artifactuisetpreviewappearance) · [`ShouldSuppressForgeRotation`](#c_artifactuishouldsuppressforgerotation)

**Events:** [`ARTIFACT_CLOSE`](events-1.md#artifact_close) · [`ARTIFACT_ENDGAME_REFUND`](events-1.md#artifact_endgame_refund) · [`ARTIFACT_RELIC_FORGE_CLOSE`](events-1.md#artifact_relic_forge_close) · [`ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED`](events-1.md#artifact_relic_forge_preview_relic_changed) · [`ARTIFACT_RELIC_FORGE_UPDATE`](events-1.md#artifact_relic_forge_update) · [`ARTIFACT_RELIC_INFO_RECEIVED`](events-1.md#artifact_relic_info_received) · [`ARTIFACT_RESPEC_PROMPT`](events-1.md#artifact_respec_prompt) · [`ARTIFACT_TIER_CHANGED`](events-1.md#artifact_tier_changed) · [`ARTIFACT_UPDATE`](events-1.md#artifact_update) · [`ARTIFACT_XP_UPDATE`](events-1.md#artifact_xp_update)

**Types:** [`ArtifactAppearanceInfo`](#artifactappearanceinfo) · [`ArtifactAppearanceSetInfo`](#artifactappearancesetinfo) · [`ArtifactArtInfo`](#artifactartinfo) · [`ArtifactInfo`](#artifactinfo) · [`ArtifactMetaPowerInfo`](#artifactmetapowerinfo) · [`ArtifactPowerInfo`](#artifactpowerinfo) · [`ArtifactRelicInfo`](#artifactrelicinfo)

## Functions

### C_ArtifactUI.AddPower

```lua
success = C_ArtifactUI.AddPower(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.ApplyCursorRelicToSlot

```lua
C_ArtifactUI.ApplyCursorRelicToSlot(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyArtifactRelic

```lua
canApply = C_ArtifactUI.CanApplyArtifactRelic(relicItemID, onlyUnlocked)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemID` | `number` |  |
| `onlyUnlocked` | `bool` |  |

| Returns | Type | Notes |
|---|---|---|
| `canApply` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyCursorRelicToSlot

```lua
canApply = C_ArtifactUI.CanApplyCursorRelicToSlot(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `canApply` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyRelicItemIDToEquippedArtifactSlot

```lua
canApply = C_ArtifactUI.CanApplyRelicItemIDToEquippedArtifactSlot(relicItemID, relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemID` | `number` |  |
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `canApply` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyRelicItemIDToSlot

```lua
canApply = C_ArtifactUI.CanApplyRelicItemIDToSlot(relicItemID, relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemID` | `number` |  |
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `canApply` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CheckRespecNPC

```lua
canRespec = C_ArtifactUI.CheckRespecNPC()
```

| Returns | Type | Notes |
|---|---|---|
| `canRespec` | `bool` |  |

### C_ArtifactUI.Clear

```lua
C_ArtifactUI.Clear()
```

### C_ArtifactUI.ClearForgeCamera

```lua
C_ArtifactUI.ClearForgeCamera()
```

### C_ArtifactUI.ConfirmRespec

```lua
C_ArtifactUI.ConfirmRespec()
```

### C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted

```lua
hasAnyRelicsSlotted = C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted()
```

| Returns | Type | Notes |
|---|---|---|
| `hasAnyRelicsSlotted` | `bool` |  |

### C_ArtifactUI.GetAppearanceInfo

```lua
artifactAppearanceID, appearanceName, displayIndex, unlocked, failureDescription?, uiCameraID, altHandCameraID?, swatchColorR, swatchColorG, swatchColorB, modelOpacity, modelSaturation, obtainable = C_ArtifactUI.GetAppearanceInfo(appearanceSetIndex, appearanceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceSetIndex` | `number` |  |
| `appearanceIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |
| `appearanceName` | `string` |  |
| `displayIndex` | `number` |  |
| `unlocked` | `bool` |  |
| `failureDescription` | `string` | nilable |
| `uiCameraID` | `number` |  |
| `altHandCameraID` | `number` | nilable |
| `swatchColorR` | `number` |  |
| `swatchColorG` | `number` |  |
| `swatchColorB` | `number` |  |
| `modelOpacity` | `number` |  |
| `modelSaturation` | `number` |  |
| `obtainable` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetAppearanceInfoByID

```lua
artifactAppearanceSetID, artifactAppearanceID, appearanceName, displayIndex, unlocked, failureDescription?, uiCameraID, altHandCameraID?, swatchColorR, swatchColorG, swatchColorB, modelOpacity, modelSaturation, obtainable = C_ArtifactUI.GetAppearanceInfoByID(artifactAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `artifactAppearanceSetID` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceName` | `string` |  |
| `displayIndex` | `number` |  |
| `unlocked` | `bool` |  |
| `failureDescription` | `string` | nilable |
| `uiCameraID` | `number` |  |
| `altHandCameraID` | `number` | nilable |
| `swatchColorR` | `number` |  |
| `swatchColorG` | `number` |  |
| `swatchColorB` | `number` |  |
| `modelOpacity` | `number` |  |
| `modelSaturation` | `number` |  |
| `obtainable` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetAppearanceSetInfo

```lua
artifactAppearanceSetID, appearanceSetName, appearanceSetDescription, numAppearances = C_ArtifactUI.GetAppearanceSetInfo(appearanceSetIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceSetIndex` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `artifactAppearanceSetID` | `number` |  |
| `appearanceSetName` | `string` |  |
| `appearanceSetDescription` | `string` |  |
| `numAppearances` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetArtifactArtInfo

```lua
artifactArtInfo = C_ArtifactUI.GetArtifactArtInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetArtifactInfo

```lua
itemID, altItemID?, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID?, altItemAppearanceID?, altOnTop, tier = C_ArtifactUI.GetArtifactInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number` | nilable |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `xp` | `number` |  |
| `pointsSpent` | `number` |  |
| `quality` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number` | nilable |
| `altItemAppearanceID` | `number` | nilable |
| `altOnTop` | `bool` |  |
| `tier` | `ArtifactTiers` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetArtifactItemID

```lua
itemID = C_ArtifactUI.GetArtifactItemID()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetArtifactTier

```lua
tier? = C_ArtifactUI.GetArtifactTier()
```

| Returns | Type | Notes |
|---|---|---|
| `tier` | `ArtifactTiers` | nilable |

### C_ArtifactUI.GetArtifactXPRewardTargetInfo

```lua
name, icon = C_ArtifactUI.GetArtifactXPRewardTargetInfo(artifactCategoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactCategoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetCostForPointAtRank

```lua
cost = C_ArtifactUI.GetCostForPointAtRank(rank, tier)
```

| Argument | Type | Notes |
|---|---|---|
| `rank` | `number` |  |
| `tier` | `ArtifactTiers` |  |

| Returns | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetEquippedArtifactArtInfo

```lua
artifactArtInfo = C_ArtifactUI.GetEquippedArtifactArtInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetEquippedArtifactInfo

```lua
itemID, altItemID?, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID?, altItemAppearanceID?, altOnTop, tier = C_ArtifactUI.GetEquippedArtifactInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number` | nilable |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `xp` | `number` |  |
| `pointsSpent` | `number` |  |
| `quality` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number` | nilable |
| `altItemAppearanceID` | `number` | nilable |
| `altOnTop` | `bool` |  |
| `tier` | `ArtifactTiers` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetEquippedArtifactItemID

```lua
itemID = C_ArtifactUI.GetEquippedArtifactItemID()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetEquippedArtifactNumRelicSlots

```lua
numRelicSlots = C_ArtifactUI.GetEquippedArtifactNumRelicSlots(onlyUnlocked)
```

| Argument | Type | Notes |
|---|---|---|
| `onlyUnlocked` | `bool` | default `false`; If true then only the relic slots that are unlocked will be considered. |

| Returns | Type | Notes |
|---|---|---|
| `numRelicSlots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetEquippedArtifactRelicInfo

```lua
name, icon, slotTypeName, link = C_ArtifactUI.GetEquippedArtifactRelicInfo(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetEquippedRelicLockedReason

```lua
lockedReason? = C_ArtifactUI.GetEquippedRelicLockedReason(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `lockedReason` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetForgeRotation

```lua
forgeRotationX, forgeRotationY, forgeRotationZ = C_ArtifactUI.GetForgeRotation()
```

| Returns | Type | Notes |
|---|---|---|
| `forgeRotationX` | `number` |  |
| `forgeRotationY` | `number` |  |
| `forgeRotationZ` | `number` |  |

### C_ArtifactUI.GetItemLevelIncreaseProvidedByRelic

```lua
itemIevelIncrease = C_ArtifactUI.GetItemLevelIncreaseProvidedByRelic(itemLinkOrID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLinkOrID` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `itemIevelIncrease` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetMetaPowerInfo

```lua
spellID, powerCost, currentRank, ... = C_ArtifactUI.GetMetaPowerInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `spellID` | `number` | repeats (stride index 1) |
| `powerCost` | `number` | repeats (stride index 2) |
| `currentRank` | `number` | repeats (stride index 3) |

Forever (wowless): `outstride=3`

### C_ArtifactUI.GetNumAppearanceSets

```lua
numAppearanceSets = C_ArtifactUI.GetNumAppearanceSets()
```

| Returns | Type | Notes |
|---|---|---|
| `numAppearanceSets` | `number` |  |

### C_ArtifactUI.GetNumObtainedArtifacts

```lua
numObtainedArtifacts = C_ArtifactUI.GetNumObtainedArtifacts()
```

| Returns | Type | Notes |
|---|---|---|
| `numObtainedArtifacts` | `number` |  |

### C_ArtifactUI.GetNumRelicSlots

```lua
numRelicSlots = C_ArtifactUI.GetNumRelicSlots(onlyUnlocked)
```

| Argument | Type | Notes |
|---|---|---|
| `onlyUnlocked` | `bool` | default `false`; If true then only the relic slots that are unlocked will be considered. |

| Returns | Type | Notes |
|---|---|---|
| `numRelicSlots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPointsRemaining

```lua
pointsRemaining = C_ArtifactUI.GetPointsRemaining()
```

| Returns | Type | Notes |
|---|---|---|
| `pointsRemaining` | `number` |  |

### C_ArtifactUI.GetPowerHyperlink

```lua
link = C_ArtifactUI.GetPowerHyperlink(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPowerInfo

```lua
powerInfo = C_ArtifactUI.GetPowerInfo(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `powerInfo` | [`ArtifactPowerInfo`](#artifactpowerinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPowerLinks

```lua
linkingPowerID = C_ArtifactUI.GetPowerLinks(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `linkingPowerID` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPowers

```lua
powerID = C_ArtifactUI.GetPowers()
```

| Returns | Type | Notes |
|---|---|---|
| `powerID` | `table`&lt;`number`&gt; |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetPowersAffectedByRelic

```lua
powerIDs, ... = C_ArtifactUI.GetPowersAffectedByRelic(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `powerIDs` | `number` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1`

### C_ArtifactUI.GetPowersAffectedByRelicItemLink

```lua
powerIDs, ... = C_ArtifactUI.GetPowersAffectedByRelicItemLink(relicItemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemInfo` | `ItemInfo` |  |

| Returns | Type | Notes |
|---|---|---|
| `powerIDs` | `number` | repeats (stride index 1) |

Flags: `SecretArguments=AllowedWhenUntainted` · Forever (wowless): `outstride=1`

### C_ArtifactUI.GetPreviewAppearance

```lua
artifactAppearanceID? = C_ArtifactUI.GetPreviewAppearance()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` | nilable |

### C_ArtifactUI.GetRelicInfo

```lua
name, icon, slotTypeName, link = C_ArtifactUI.GetRelicInfo(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetRelicInfoByItemID

```lua
name, icon, slotTypeName, link = C_ArtifactUI.GetRelicInfoByItemID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetRelicLockedReason

```lua
lockedReason? = C_ArtifactUI.GetRelicLockedReason(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `lockedReason` | `string` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetRelicSlotType

```lua
slotTypeName = C_ArtifactUI.GetRelicSlotType(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `slotTypeName` | `cstring` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetRespecArtifactArtInfo

```lua
artifactArtInfo = C_ArtifactUI.GetRespecArtifactArtInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetRespecArtifactInfo

```lua
itemID, altItemID?, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID?, altItemAppearanceID?, altOnTop, tier = C_ArtifactUI.GetRespecArtifactInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number` | nilable |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `xp` | `number` |  |
| `pointsSpent` | `number` |  |
| `quality` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number` | nilable |
| `altItemAppearanceID` | `number` | nilable |
| `altOnTop` | `bool` |  |
| `tier` | `ArtifactTiers` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetRespecCost

```lua
cost = C_ArtifactUI.GetRespecCost()
```

| Returns | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_ArtifactUI.GetTotalPowerCost

```lua
totalArtifactPowerCost = C_ArtifactUI.GetTotalPowerCost(startingTrait, numTraits, artifactTier)
```

| Argument | Type | Notes |
|---|---|---|
| `startingTrait` | `luaIndex` |  |
| `numTraits` | `number` |  |
| `artifactTier` | `ArtifactTiers` |  |

| Returns | Type | Notes |
|---|---|---|
| `totalArtifactPowerCost` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetTotalPurchasedRanks

```lua
totalPurchasedRanks = C_ArtifactUI.GetTotalPurchasedRanks()
```

| Returns | Type | Notes |
|---|---|---|
| `totalPurchasedRanks` | `number` |  |

### C_ArtifactUI.IsArtifactDisabled

```lua
artifactDisabled = C_ArtifactUI.IsArtifactDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactDisabled` | `bool` |  |

### C_ArtifactUI.IsArtifactItem

```lua
isArtifact = C_ArtifactUI.IsArtifactItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation` (`ItemLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isArtifact` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.IsAtForge

```lua
isAtForge = C_ArtifactUI.IsAtForge()
```

| Returns | Type | Notes |
|---|---|---|
| `isAtForge` | `bool` |  |

### C_ArtifactUI.IsEquippedArtifactDisabled

```lua
artifactDisabled = C_ArtifactUI.IsEquippedArtifactDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactDisabled` | `bool` |  |

### C_ArtifactUI.IsEquippedArtifactMaxed

```lua
artifactMaxed = C_ArtifactUI.IsEquippedArtifactMaxed()
```

| Returns | Type | Notes |
|---|---|---|
| `artifactMaxed` | `bool` |  |

### C_ArtifactUI.IsMaxedByRulesOrEffect

```lua
isEffectivelyMaxed = C_ArtifactUI.IsMaxedByRulesOrEffect()
```

| Returns | Type | Notes |
|---|---|---|
| `isEffectivelyMaxed` | `bool` |  |

### C_ArtifactUI.IsPowerKnown

```lua
known = C_ArtifactUI.IsPowerKnown(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `known` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.IsViewedArtifactEquipped

```lua
isViewedArtifactEquipped = C_ArtifactUI.IsViewedArtifactEquipped()
```

| Returns | Type | Notes |
|---|---|---|
| `isViewedArtifactEquipped` | `bool` |  |

### C_ArtifactUI.SetAppearance

```lua
C_ArtifactUI.SetAppearance(artifactAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.SetForgeCamera

```lua
C_ArtifactUI.SetForgeCamera()
```

### C_ArtifactUI.SetForgeRotation

```lua
C_ArtifactUI.SetForgeRotation(forgeRotationX, forgeRotationY, forgeRotationZ)
```

| Argument | Type | Notes |
|---|---|---|
| `forgeRotationX` | `number` |  |
| `forgeRotationY` | `number` |  |
| `forgeRotationZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.SetPreviewAppearance

```lua
C_ArtifactUI.SetPreviewAppearance(artifactAppearanceID)
```

Call without an argument to clear the preview.

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.ShouldSuppressForgeRotation

```lua
shouldSuppressForgeRotation = C_ArtifactUI.ShouldSuppressForgeRotation()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldSuppressForgeRotation` | `bool` |  |

## Types

### ArtifactAppearanceInfo

Structure · from [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |
| `appearanceName` | `string` |  |
| `displayIndex` | `number` |  |
| `unlocked` | `bool` |  |
| `failureDescription` | `string` | nilable |
| `uiCameraID` | `number` |  |
| `altHandCameraID` | `number` | nilable |
| `swatchColor` | `colorRGB` (`ColorMixin`) |  |
| `modelOpacity` | `number` |  |
| `modelSaturation` | `number` |  |
| `obtainable` | `bool` |  |

### ArtifactAppearanceSetInfo

Structure · from [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `artifactAppearanceSetID` | `number` |  |
| `appearanceSetName` | `string` |  |
| `appearanceSetDescription` | `string` |  |
| `numAppearances` | `number` |  |

### ArtifactArtInfo

Structure · from [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `titleName` | `string` |  |
| `titleColor` | `colorRGB` (`ColorMixin`) |  |
| `barConnectedColor` | `colorRGB` (`ColorMixin`) |  |
| `barDisconnectedColor` | `colorRGB` (`ColorMixin`) |  |
| `uiModelSceneID` | `number` |  |
| `spellVisualKitID` | `number` |  |

### ArtifactInfo

Structure · from [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number` | nilable |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `xp` | `number` |  |
| `pointsSpent` | `number` |  |
| `quality` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number` | nilable |
| `altItemAppearanceID` | `number` | nilable |
| `altOnTop` | `bool` |  |
| `tier` | `ArtifactTiers` |  |

### ArtifactMetaPowerInfo

Structure · from [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `powerCost` | `number` |  |
| `currentRank` | `number` |  |

### ArtifactPowerInfo

Structure · from [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `cost` | `number` |  |
| `currentRank` | `number` |  |
| `maxRank` | `number` |  |
| `bonusRanks` | `number` |  |
| `numMaxRankBonusFromTier` | `number` |  |
| `prereqsMet` | `bool` |  |
| `isStart` | `bool` |  |
| `isGoldMedal` | `bool` |  |
| `isFinal` | `bool` |  |
| `tier` | `luaIndex` |  |
| `position` | `vector2` (`Vector2DMixin`) |  |
| `offset` | `vector2` (`Vector2DMixin`) | nilable |
| `linearIndex` | `luaIndex` | nilable |

### ArtifactRelicInfo

Structure · from [ArtifactUI](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ArtifactUIDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |
