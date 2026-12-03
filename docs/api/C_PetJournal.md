# C_PetJournal

[API index](README.md)

Namespace · 80 functions on WoW Forever, 25 documented by Blizzard

Blizzard system [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua)

**Functions:** [`CagePetByID`](#c_petjournalcagepetbyid) · [`ClearFanfare`](#c_petjournalclearfanfare) · [`ClearHoveredBattlePet`](#c_petjournalclearhoveredbattlepet) · [`ClearRecentFanfares`](#c_petjournalclearrecentfanfares) · [`ClearSearchFilter`](#c_petjournalclearsearchfilter) · [`DismissSummonedPet`](#c_petjournaldismisssummonedpet) · [`FindPetIDByName`](#c_petjournalfindpetidbyname) · [`GetBattlePetLink`](#c_petjournalgetbattlepetlink) · [`GetDisplayIDByIndex`](#c_petjournalgetdisplayidbyindex) · [`GetDisplayProbabilityByIndex`](#c_petjournalgetdisplayprobabilitybyindex) · [`GetNonBattlePetLinkByIndex`](#c_petjournalgetnonbattlepetlinkbyindex) · [`GetNumCollectedInfo`](#c_petjournalgetnumcollectedinfo) · [`GetNumDisplays`](#c_petjournalgetnumdisplays) · [`GetNumPets`](#c_petjournalgetnumpets) · [`GetNumPetsInJournal`](#c_petjournalgetnumpetsinjournal) · [`GetNumPetsNeedingFanfare`](#c_petjournalgetnumpetsneedingfanfare) · [`GetNumPetSources`](#c_petjournalgetnumpetsources) · [`GetNumPetTypes`](#c_petjournalgetnumpettypes) · [`GetOwnedBattlePetString`](#c_petjournalgetownedbattlepetstring) · [`GetOwnedPetIDs`](#c_petjournalgetownedpetids) · [`GetPetAbilityInfo`](#c_petjournalgetpetabilityinfo) · [`GetPetAbilityList`](#c_petjournalgetpetabilitylist) · [`GetPetAbilityListTable`](#c_petjournalgetpetabilitylisttable) · [`GetPetCooldownByGUID`](#c_petjournalgetpetcooldownbyguid) · [`GetPetInfoByIndex`](#c_petjournalgetpetinfobyindex) · [`GetPetInfoByItemID`](#c_petjournalgetpetinfobyitemid) · [`GetPetInfoByPetID`](#c_petjournalgetpetinfobypetid) · [`GetPetInfoBySpeciesID`](#c_petjournalgetpetinfobyspeciesid) · [`GetPetInfoTableByPetID`](#c_petjournalgetpetinfotablebypetid) · [`GetPetInfoTableBySpeciesID`](#c_petjournalgetpetinfotablebyspeciesid) · [`GetPetLoadOutInfo`](#c_petjournalgetpetloadoutinfo) · [`GetPetModelSceneInfoBySpeciesID`](#c_petjournalgetpetmodelsceneinfobyspeciesid) · [`GetPetSortParameter`](#c_petjournalgetpetsortparameter) · [`GetPetStats`](#c_petjournalgetpetstats) · [`GetPetSummonInfo`](#c_petjournalgetpetsummoninfo) · [`GetPetTeamAverageLevel`](#c_petjournalgetpetteamaveragelevel) · [`GetSearchFilter`](#c_petjournalgetsearchfilter) · [`GetSummonBattlePetCooldown`](#c_petjournalgetsummonbattlepetcooldown) · [`GetSummonedPetGUID`](#c_petjournalgetsummonedpetguid) · [`GetSummonRandomFavoritePetGUID`](#c_petjournalgetsummonrandomfavoritepetguid) · [`HasFavoritePets`](#c_petjournalhasfavoritepets) · [`IsCurrentlySummoned`](#c_petjournaliscurrentlysummoned) · [`IsFilterChecked`](#c_petjournalisfilterchecked) · [`IsFindBattleEnabled`](#c_petjournalisfindbattleenabled) · [`IsJournalReadOnly`](#c_petjournalisjournalreadonly) · [`IsJournalUnlocked`](#c_petjournalisjournalunlocked) · [`IsPetSourceChecked`](#c_petjournalispetsourcechecked) · [`IsPetTypeChecked`](#c_petjournalispettypechecked) · [`IsUsingDefaultFilters`](#c_petjournalisusingdefaultfilters) · [`PetCanBeReleased`](#c_petjournalpetcanbereleased) · [`PetIsCapturable`](#c_petjournalpetiscapturable) · [`PetIsFavorite`](#c_petjournalpetisfavorite) · [`PetIsHurt`](#c_petjournalpetishurt) · [`PetIsLockedForConvert`](#c_petjournalpetislockedforconvert) · [`PetIsRevoked`](#c_petjournalpetisrevoked) · [`PetIsSlotted`](#c_petjournalpetisslotted) · [`PetIsSummonable`](#c_petjournalpetissummonable) · [`PetIsTradable`](#c_petjournalpetistradable) · [`PetIsUsable`](#c_petjournalpetisusable) · [`PetNeedsFanfare`](#c_petjournalpetneedsfanfare) · [`PetUsesRandomDisplay`](#c_petjournalpetusesrandomdisplay) · [`PickupPet`](#c_petjournalpickuppet) · [`PickupSummonRandomPet`](#c_petjournalpickupsummonrandompet) · [`ReleasePetByID`](#c_petjournalreleasepetbyid) · [`SetAbility`](#c_petjournalsetability) · [`SetAllPetSourcesChecked`](#c_petjournalsetallpetsourceschecked) · [`SetAllPetTypesChecked`](#c_petjournalsetallpettypeschecked) · [`SetCustomName`](#c_petjournalsetcustomname) · [`SetDefaultFilters`](#c_petjournalsetdefaultfilters) · [`SetFavorite`](#c_petjournalsetfavorite) · [`SetFilterChecked`](#c_petjournalsetfilterchecked) · [`SetHoveredBattlePet`](#c_petjournalsethoveredbattlepet) · [`SetPetLoadOutInfo`](#c_petjournalsetpetloadoutinfo) · [`SetPetSortParameter`](#c_petjournalsetpetsortparameter) · [`SetPetSourceChecked`](#c_petjournalsetpetsourcechecked) · [`SetPetTypeFilter`](#c_petjournalsetpettypefilter) · [`SetSearchFilter`](#c_petjournalsetsearchfilter) · [`SpellTargetBattlePet`](#c_petjournalspelltargetbattlepet) · [`SummonPetByGUID`](#c_petjournalsummonpetbyguid) · [`SummonRandomPet`](#c_petjournalsummonrandompet)

**Events:** [`BATTLEPET_FORCE_NAME_DECLENSION`](events-1.md#battlepet_force_name_declension) · [`COMPANION_LEARNED`](events-1.md#companion_learned) · [`COMPANION_UNLEARNED`](events-1.md#companion_unlearned) · [`COMPANION_UPDATE`](events-1.md#companion_update) · [`NEW_PET_ADDED`](events-2.md#new_pet_added) · [`PET_JOURNAL_AUTO_SLOTTED_PET`](events-2.md#pet_journal_auto_slotted_pet) · [`PET_JOURNAL_CAGE_FAILED`](events-2.md#pet_journal_cage_failed) · [`PET_JOURNAL_LIST_UPDATE`](events-2.md#pet_journal_list_update) · [`PET_JOURNAL_NEW_BATTLE_SLOT`](events-2.md#pet_journal_new_battle_slot) · [`PET_JOURNAL_PETS_HEALED`](events-2.md#pet_journal_pets_healed) · [`PET_JOURNAL_PET_DELETED`](events-2.md#pet_journal_pet_deleted) · [`PET_JOURNAL_PET_RESTORED`](events-2.md#pet_journal_pet_restored) · [`PET_JOURNAL_PET_REVOKED`](events-2.md#pet_journal_pet_revoked) · [`PET_JOURNAL_TRAP_LEVEL_SET`](events-2.md#pet_journal_trap_level_set) · [`UPDATE_SUMMONPETS_ACTION`](events-2.md#update_summonpets_action)

**Types:** [`Enum.PetJournalError`](#enumpetjournalerror) · [`PetAbilityLevelInfo`](#petabilitylevelinfo) · [`PetJournalPetInfo`](#petjournalpetinfo)

## Functions

### C_PetJournal.CagePetByID

```lua
C_PetJournal.CagePetByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.ClearFanfare

```lua
C_PetJournal.ClearFanfare(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.ClearHoveredBattlePet

```lua
C_PetJournal.ClearHoveredBattlePet()
```

### C_PetJournal.ClearRecentFanfares

```lua
C_PetJournal.ClearRecentFanfares()
```

**Not in Blizzard's docs**

### C_PetJournal.ClearSearchFilter

```lua
C_PetJournal.ClearSearchFilter()
```

### C_PetJournal.DismissSummonedPet

```lua
C_PetJournal.DismissSummonedPet(petID)
```

| Argument | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.FindPetIDByName

```lua
C_PetJournal.FindPetIDByName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetBattlePetLink

```lua
C_PetJournal.GetBattlePetLink(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetDisplayIDByIndex

```lua
displayID? = C_PetJournal.GetDisplayIDByIndex(speciesID, index)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `displayID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetDisplayProbabilityByIndex

```lua
displayProbability? = C_PetJournal.GetDisplayProbabilityByIndex(speciesID, index)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `displayProbability` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetNonBattlePetLinkByIndex

```lua
link = C_PetJournal.GetNonBattlePetLinkByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetNumCollectedInfo

```lua
C_PetJournal.GetNumCollectedInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetNumDisplays

```lua
numDisplays? = C_PetJournal.GetNumDisplays(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `numDisplays` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetNumPets

```lua
numPets, numOwned = C_PetJournal.GetNumPets()
```

| Returns | Type | Notes |
|---|---|---|
| `numPets` | `number` |  |
| `numOwned` | `number` |  |

**Not in Blizzard's docs**

### C_PetJournal.GetNumPetsInJournal

```lua
maxAllowed, numPets = C_PetJournal.GetNumPetsInJournal(creatureID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `maxAllowed` | `number` |  |
| `numPets` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetNumPetsNeedingFanfare

```lua
ret1 = C_PetJournal.GetNumPetsNeedingFanfare()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_PetJournal.GetNumPetSources

```lua
ret1 = C_PetJournal.GetNumPetSources()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_PetJournal.GetNumPetTypes

```lua
ret1 = C_PetJournal.GetNumPetTypes()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_PetJournal.GetOwnedBattlePetString

```lua
C_PetJournal.GetOwnedBattlePetString(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetOwnedPetIDs

```lua
ownedPetIDs = C_PetJournal.GetOwnedPetIDs()
```

| Returns | Type | Notes |
|---|---|---|
| `ownedPetIDs` | `table`&lt;`WOWGUID`&gt; |  |

### C_PetJournal.GetPetAbilityInfo

```lua
name, icon, petType = C_PetJournal.GetPetAbilityInfo(abilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `abilityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `petType` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetAbilityList

```lua
C_PetJournal.GetPetAbilityList(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetPetAbilityListTable

```lua
info = C_PetJournal.GetPetAbilityListTable(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`PetAbilityLevelInfo`](#petabilitylevelinfo)&gt; |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetCooldownByGUID

```lua
C_PetJournal.GetPetCooldownByGUID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetPetInfoByIndex

```lua
C_PetJournal.GetPetInfoByIndex(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetPetInfoByItemID

```lua
C_PetJournal.GetPetInfoByItemID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetPetInfoByPetID

```lua
C_PetJournal.GetPetInfoByPetID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetPetInfoBySpeciesID

```lua
ret1, ret2, ret3, ret4, ret5, ret6, ret7, ret8, ret9, ret10, ret11, ret12 = C_PetJournal.GetPetInfoBySpeciesID(arg1)
```

| Argument | Type | Notes |
|---|---|---|
| `arg1` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `string` |  |
| `ret2` | `string` |  |
| `ret3` | `number` |  |
| `ret4` | `number` |  |
| `ret5` | `string` |  |
| `ret6` | `string` |  |
| `ret7` | `boolean` |  |
| `ret8` | `boolean` |  |
| `ret9` | `boolean` |  |
| `ret10` | `boolean` |  |
| `ret11` | `boolean` |  |
| `ret12` | `number` |  |

**Not in Blizzard's docs**

### C_PetJournal.GetPetInfoTableByPetID

```lua
info = C_PetJournal.GetPetInfoTableByPetID(petID)
```

| Argument | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`PetJournalPetInfo`](#petjournalpetinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetInfoTableBySpeciesID

```lua
petInfo = C_PetJournal.GetPetInfoTableBySpeciesID(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `petInfo` | [`PetJournalPetInfo`](#petjournalpetinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetLoadOutInfo

```lua
petID?, ability1ID, ability2ID, ability3ID, locked = C_PetJournal.GetPetLoadOutInfo(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` | nilable |
| `ability1ID` | `number` |  |
| `ability2ID` | `number` |  |
| `ability3ID` | `number` |  |
| `locked` | `bool` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetModelSceneInfoBySpeciesID

```lua
cardModelSceneID, loadoutModelSceneID = C_PetJournal.GetPetModelSceneInfoBySpeciesID(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `cardModelSceneID` | `number` |  |
| `loadoutModelSceneID` | `number` |  |

**Not in Blizzard's docs**

### C_PetJournal.GetPetSortParameter

```lua
C_PetJournal.GetPetSortParameter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetPetStats

```lua
C_PetJournal.GetPetStats(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetPetSummonInfo

```lua
isSummonable, error, errorText = C_PetJournal.GetPetSummonInfo(battlePetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSummonable` | `bool` |  |
| `error` | [`PetJournalError`](#enumpetjournalerror) |  |
| `errorText` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetTeamAverageLevel

```lua
C_PetJournal.GetPetTeamAverageLevel(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetSearchFilter

```lua
filterText = C_PetJournal.GetSearchFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `filterText` | `cstring` |  |

### C_PetJournal.GetSummonBattlePetCooldown

```lua
start, duration, enable = C_PetJournal.GetSummonBattlePetCooldown()
```

| Returns | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `duration` | `number` |  |
| `enable` | `boolean` |  |

**Not in Blizzard's docs**

### C_PetJournal.GetSummonedPetGUID

```lua
C_PetJournal.GetSummonedPetGUID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.GetSummonRandomFavoritePetGUID

```lua
C_PetJournal.GetSummonRandomFavoritePetGUID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.HasFavoritePets

```lua
hasFavorites = C_PetJournal.HasFavoritePets()
```

| Returns | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_PetJournal.IsCurrentlySummoned

```lua
isSummoned = C_PetJournal.IsCurrentlySummoned(petID)
```

| Argument | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSummoned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.IsFilterChecked

```lua
C_PetJournal.IsFilterChecked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.IsFindBattleEnabled

```lua
value = C_PetJournal.IsFindBattleEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `value` | `boolean` |  |

**Not in Blizzard's docs**

### C_PetJournal.IsJournalReadOnly

```lua
C_PetJournal.IsJournalReadOnly(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.IsJournalUnlocked

```lua
C_PetJournal.IsJournalUnlocked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.IsPetSourceChecked

```lua
C_PetJournal.IsPetSourceChecked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.IsPetTypeChecked

```lua
C_PetJournal.IsPetTypeChecked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.IsUsingDefaultFilters

```lua
isUsingDefaultFilters = C_PetJournal.IsUsingDefaultFilters()
```

| Returns | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_PetJournal.PetCanBeReleased

```lua
C_PetJournal.PetCanBeReleased(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetIsCapturable

```lua
C_PetJournal.PetIsCapturable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetIsFavorite

```lua
C_PetJournal.PetIsFavorite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetIsHurt

```lua
C_PetJournal.PetIsHurt(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetIsLockedForConvert

```lua
C_PetJournal.PetIsLockedForConvert(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetIsRevoked

```lua
C_PetJournal.PetIsRevoked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetIsSlotted

```lua
C_PetJournal.PetIsSlotted(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetIsSummonable

```lua
isSummonable = C_PetJournal.PetIsSummonable(battlePetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isSummonable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.PetIsTradable

```lua
C_PetJournal.PetIsTradable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetIsUsable

```lua
C_PetJournal.PetIsUsable(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetNeedsFanfare

```lua
C_PetJournal.PetNeedsFanfare(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PetUsesRandomDisplay

```lua
usesRandomDisplay? = C_PetJournal.PetUsesRandomDisplay(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `usesRandomDisplay` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.PickupPet

```lua
C_PetJournal.PickupPet(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.PickupSummonRandomPet

```lua
C_PetJournal.PickupSummonRandomPet(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.ReleasePetByID

```lua
C_PetJournal.ReleasePetByID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetAbility

```lua
C_PetJournal.SetAbility(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetAllPetSourcesChecked

```lua
C_PetJournal.SetAllPetSourcesChecked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetAllPetTypesChecked

```lua
C_PetJournal.SetAllPetTypesChecked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetCustomName

```lua
C_PetJournal.SetCustomName(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetDefaultFilters

```lua
C_PetJournal.SetDefaultFilters()
```

### C_PetJournal.SetFavorite

```lua
C_PetJournal.SetFavorite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetFilterChecked

```lua
C_PetJournal.SetFilterChecked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetHoveredBattlePet

```lua
C_PetJournal.SetHoveredBattlePet(battlePetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.SetPetLoadOutInfo

```lua
C_PetJournal.SetPetLoadOutInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetPetSortParameter

```lua
C_PetJournal.SetPetSortParameter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetPetSourceChecked

```lua
C_PetJournal.SetPetSourceChecked(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetPetTypeFilter

```lua
C_PetJournal.SetPetTypeFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SetSearchFilter

```lua
C_PetJournal.SetSearchFilter(filterText)
```

| Argument | Type | Notes |
|---|---|---|
| `filterText` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.SpellTargetBattlePet

```lua
C_PetJournal.SpellTargetBattlePet(battlePetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.SummonPetByGUID

```lua
C_PetJournal.SummonPetByGUID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_PetJournal.SummonRandomPet

```lua
C_PetJournal.SummonRandomPet(onlyFavorites)
```

| Argument | Type | Notes |
|---|---|---|
| `onlyFavorites` | `boolean` |  |

**Not in Blizzard's docs**

## Types

### Enum.PetJournalError

Enumeration · from [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `PetIsDead` | `1` |  |
| `JournalIsLocked` | `2` |  |
| `InvalidFaction` | `3` |  |
| `NoFavoritesToSummon` | `4` |  |
| `NoValidRandomSummon` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### PetAbilityLevelInfo

Structure · from [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `abilityID` | `number` |  |
| `level` | `number` |  |

### PetJournalPetInfo

Structure · from [PetJournalInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/PetJournalInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |
| `customName` | `cstring` | nilable |
| `petLevel` | `number` | nilable |
| `xp` | `number` | nilable |
| `maxXP` | `number` | nilable |
| `displayID` | `number` | nilable |
| `isFavorite` | `bool` | nilable |
| `icon` | `fileID` |  |
| `petType` | `luaIndex` |  |
| `creatureID` | `number` |  |
| `name` | `cstring` | nilable |
| `sourceText` | `cstring` |  |
| `description` | `cstring` |  |
| `isWild` | `bool` | nilable |
| `canBattle` | `bool` |  |
| `tradable` | `bool` |  |
| `unique` | `bool` |  |
| `obtainable` | `bool` |  |
| `canAttachToDecor` | `bool` |  |
| `creatureModelScale` | `number` | nilable |
