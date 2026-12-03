# C_LFGList

[API index](README.md)

Namespace · 88 functions on WoW Forever, 52 documented by Blizzard

Blizzard system [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

**Functions:** [`AcceptInvite`](#c_lfglistacceptinvite) · [`ApplyToGroup`](#c_lfglistapplytogroup) · [`CanActiveEntryUseAutoAccept`](#c_lfglistcanactiveentryuseautoaccept) · [`CancelApplication`](#c_lfglistcancelapplication) · [`CanCreateQuestGroup`](#c_lfglistcancreatequestgroup) · [`CanCreateScenarioGroup`](#c_lfglistcancreatescenariogroup) · [`ClearApplicationTextFields`](#c_lfglistclearapplicationtextfields) · [`ClearCreationTextFields`](#c_lfglistclearcreationtextfields) · [`ClearSearchResults`](#c_lfglistclearsearchresults) · [`ClearSearchTextFields`](#c_lfglistclearsearchtextfields) · [`ConfirmCensoredActiveEntry`](#c_lfglistconfirmcensoredactiveentry) · [`CopyActiveEntryInfoToCreationFields`](#c_lfglistcopyactiveentryinfotocreationfields) · [`CreateListing`](#c_lfglistcreatelisting) · [`CreateScenarioListing`](#c_lfglistcreatescenariolisting) · [`DeclineApplicant`](#c_lfglistdeclineapplicant) · [`DeclineInvite`](#c_lfglistdeclineinvite) · [`DoesCensoredTextMatch`](#c_lfglistdoescensoredtextmatch) · [`DoesEntryTitleMatchPrebuiltTitle`](#c_lfglistdoesentrytitlematchprebuilttitle) · [`GetActiveEntryInfo`](#c_lfglistgetactiveentryinfo) · [`GetActivityFullName`](#c_lfglistgetactivityfullname) · [`GetActivityGroupInfo`](#c_lfglistgetactivitygroupinfo) · [`GetActivityIDForQuestID`](#c_lfglistgetactivityidforquestid) · [`GetActivityInfoExpensive`](#c_lfglistgetactivityinfoexpensive) · [`GetActivityInfoTable`](#c_lfglistgetactivityinfotable) · [`GetAdvancedFilter`](#c_lfglistgetadvancedfilter) · [`GetApplicantBestDungeonScore`](#c_lfglistgetapplicantbestdungeonscore) · [`GetApplicantDungeonScoreForListing`](#c_lfglistgetapplicantdungeonscoreforlisting) · [`GetApplicantInfo`](#c_lfglistgetapplicantinfo) · [`GetApplicantMemberInfo`](#c_lfglistgetapplicantmemberinfo) · [`GetApplicantMemberStats`](#c_lfglistgetapplicantmemberstats) · [`GetApplicantPvpRatingInfoForListing`](#c_lfglistgetapplicantpvpratinginfoforlisting) · [`GetApplicants`](#c_lfglistgetapplicants) · [`GetApplicationInfo`](#c_lfglistgetapplicationinfo) · [`GetApplications`](#c_lfglistgetapplications) · [`GetAvailableActivities`](#c_lfglistgetavailableactivities) · [`GetAvailableActivityGroups`](#c_lfglistgetavailableactivitygroups) · [`GetAvailableCategories`](#c_lfglistgetavailablecategories) · [`GetAvailableLanguageSearchFilter`](#c_lfglistgetavailablelanguagesearchfilter) · [`GetAvailableRoles`](#c_lfglistgetavailableroles) · [`GetDefaultLanguageSearchFilter`](#c_lfglistgetdefaultlanguagesearchfilter) · [`GetFilteredSearchResults`](#c_lfglistgetfilteredsearchresults) · [`GetGroupLeaverCountsByRole`](#c_lfglistgetgroupleavercountsbyrole) · [`GetKeystoneForActivity`](#c_lfglistgetkeystoneforactivity) · [`GetLanguageSearchFilter`](#c_lfglistgetlanguagesearchfilter) · [`GetLfgCategoryInfo`](#c_lfglistgetlfgcategoryinfo) · [`GetNumApplicants`](#c_lfglistgetnumapplicants) · [`GetNumApplications`](#c_lfglistgetnumapplications) · [`GetNumInvitedApplicantMembers`](#c_lfglistgetnuminvitedapplicantmembers) · [`GetNumPendingApplicantMembers`](#c_lfglistgetnumpendingapplicantmembers) · [`GetOwnedKeystoneActivityAndGroupAndLevel`](#c_lfglistgetownedkeystoneactivityandgroupandlevel) · [`GetPlaystyleString`](#c_lfglistgetplaystylestring) · [`GetPremadeGroupFinderStyle`](#c_lfglistgetpremadegroupfinderstyle) · [`GetRoleCheckInfo`](#c_lfglistgetrolecheckinfo) · [`GetSearchResultEncounterInfo`](#c_lfglistgetsearchresultencounterinfo) · [`GetSearchResultFriends`](#c_lfglistgetsearchresultfriends) · [`GetSearchResultInfo`](#c_lfglistgetsearchresultinfo) · [`GetSearchResultLeaderInfo`](#c_lfglistgetsearchresultleaderinfo) · [`GetSearchResultMemberCounts`](#c_lfglistgetsearchresultmembercounts) · [`GetSearchResultPlayerInfo`](#c_lfglistgetsearchresultplayerinfo) · [`GetSearchResults`](#c_lfglistgetsearchresults) · [`HasActiveEntryInfo`](#c_lfglisthasactiveentryinfo) · [`HasActivityList`](#c_lfglisthasactivitylist) · [`HasSearchResultInfo`](#c_lfglisthassearchresultinfo) · [`InviteApplicant`](#c_lfglistinviteapplicant) · [`IsCensoredActiveEntryUnresolved`](#c_lfglistiscensoredactiveentryunresolved) · [`IsCurrentlyApplying`](#c_lfglistiscurrentlyapplying) · [`IsPlayerAuthenticatedForLFG`](#c_lfglistisplayerauthenticatedforlfg) · [`IsPlayerValidForEndgameFieldEdits`](#c_lfglistisplayervalidforendgamefieldedits) · [`IsPremadeGroupFinderEnabled`](#c_lfglistispremadegroupfinderenabled) · [`ListingUsesEndgameEditRestrictions`](#c_lfglistlistingusesendgameeditrestrictions) · [`RefreshApplicants`](#c_lfglistrefreshapplicants) · [`RemoveApplicant`](#c_lfglistremoveapplicant) · [`RemoveListing`](#c_lfglistremovelisting) · [`ReportGroupAsAdvertisement`](#c_lfglistreportgroupasadvertisement) · [`RequestAvailableActivities`](#c_lfglistrequestavailableactivities) · [`RevealCensoredActiveEntry`](#c_lfglistrevealcensoredactiveentry) · [`RevealCensoredSearchResult`](#c_lfglistrevealcensoredsearchresult) · [`SaveAdvancedFilter`](#c_lfglistsaveadvancedfilter) · [`SaveLanguageSearchFilter`](#c_lfglistsavelanguagesearchfilter) · [`Search`](#c_lfglistsearch) · [`SetApplicantMemberRole`](#c_lfglistsetapplicantmemberrole) · [`SetEntryTitle`](#c_lfglistsetentrytitle) · [`SetSearchToActivity`](#c_lfglistsetsearchtoactivity) · [`SetSearchToQuestID`](#c_lfglistsetsearchtoquestid) · [`SetSearchToScenarioID`](#c_lfglistsetsearchtoscenarioid) · [`UpdateListing`](#c_lfglistupdatelisting) · [`ValidateRequiredDungeonScore`](#c_lfglistvalidaterequireddungeonscore) · [`ValidateRequiredPvpRatingForActivity`](#c_lfglistvalidaterequiredpvpratingforactivity)

**Events:** [`LFG_GROUP_DELISTED_LEADERSHIP_CHANGE`](events-2.md#lfg_group_delisted_leadership_change) · [`LFG_LIST_ACTIVE_ENTRY_UPDATE`](events-2.md#lfg_list_active_entry_update) · [`LFG_LIST_APPLICANT_LIST_UPDATED`](events-2.md#lfg_list_applicant_list_updated) · [`LFG_LIST_APPLICANT_UPDATED`](events-2.md#lfg_list_applicant_updated) · [`LFG_LIST_APPLICATION_STATUS_UPDATED`](events-2.md#lfg_list_application_status_updated) · [`LFG_LIST_AVAILABILITY_UPDATE`](events-2.md#lfg_list_availability_update) · [`LFG_LIST_CENSORED_ACTIVE_ENTRY_UPDATE`](events-2.md#lfg_list_censored_active_entry_update) · [`LFG_LIST_ENTRY_CREATION_FAILED`](events-2.md#lfg_list_entry_creation_failed) · [`LFG_LIST_ENTRY_EXPIRED_TIMEOUT`](events-2.md#lfg_list_entry_expired_timeout) · [`LFG_LIST_ENTRY_EXPIRED_TOO_MANY_PLAYERS`](events-2.md#lfg_list_entry_expired_too_many_players) · [`LFG_LIST_JOINED_GROUP`](events-2.md#lfg_list_joined_group) · [`LFG_LIST_REVEALED_CENSORED_ACTIVE_ENTRY`](events-2.md#lfg_list_revealed_censored_active_entry) · [`LFG_LIST_SEARCH_FAILED`](events-2.md#lfg_list_search_failed) · [`LFG_LIST_SEARCH_RESULTS_RECEIVED`](events-2.md#lfg_list_search_results_received) · [`LFG_LIST_SEARCH_RESULT_UPDATED`](events-2.md#lfg_list_search_result_updated) · [`LFG_LIST_SHOW_SEARCH`](events-2.md#lfg_list_show_search) · [`LFG_LIST_UPDATE_SEARCH_RESULTS`](events-2.md#lfg_list_update_search_results)

**Types:** [`AdvancedFilterOptions`](#advancedfilteroptions) · [`BestDungeonScoreMapInfo`](#bestdungeonscoremapinfo) · [`GroupFinderActivityInfo`](#groupfinderactivityinfo) · [`LfgApplicantData`](#lfgapplicantdata) · [`LfgCategoryData`](#lfgcategorydata) · [`LfgEntryData`](#lfgentrydata) · [`LfgListingCreateData`](#lfglistingcreatedata) · [`LfgSearchResultData`](#lfgsearchresultdata) · [`LfgSearchResultPlayerInfo`](#lfgsearchresultplayerinfo) · [`PvpRatingInfo`](#pvpratinginfo) · [`WowLocale`](#wowlocale)

## Functions

### C_LFGList.AcceptInvite

```lua
C_LFGList.AcceptInvite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.ApplyToGroup

```lua
C_LFGList.ApplyToGroup(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.CanActiveEntryUseAutoAccept

```lua
canUseAutoAccept = C_LFGList.CanActiveEntryUseAutoAccept()
```

| Returns | Type | Notes |
|---|---|---|
| `canUseAutoAccept` | `bool` |  |

### C_LFGList.CancelApplication

```lua
C_LFGList.CancelApplication(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.CanCreateQuestGroup

```lua
canCreate = C_LFGList.CanCreateQuestGroup(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canCreate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.CanCreateScenarioGroup

```lua
canCreate = C_LFGList.CanCreateScenarioGroup(scenarioID)
```

| Argument | Type | Notes |
|---|---|---|
| `scenarioID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canCreate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.ClearApplicationTextFields

```lua
C_LFGList.ClearApplicationTextFields()
```

### C_LFGList.ClearCreationTextFields

```lua
C_LFGList.ClearCreationTextFields()
```

### C_LFGList.ClearSearchResults

```lua
C_LFGList.ClearSearchResults(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.ClearSearchTextFields

```lua
C_LFGList.ClearSearchTextFields()
```

### C_LFGList.ConfirmCensoredActiveEntry

```lua
C_LFGList.ConfirmCensoredActiveEntry()
```

### C_LFGList.CopyActiveEntryInfoToCreationFields

```lua
C_LFGList.CopyActiveEntryInfoToCreationFields()
```

### C_LFGList.CreateListing

```lua
success = C_LFGList.CreateListing(createData)
```

| Argument | Type | Notes |
|---|---|---|
| `createData` | [`LfgListingCreateData`](#lfglistingcreatedata) |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.CreateScenarioListing

```lua
canCreate = C_LFGList.CreateScenarioListing(activityID, itemLevel, autoAccept, privateGroup, scenarioID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `itemLevel` | `number` |  |
| `autoAccept` | `bool` |  |
| `privateGroup` | `bool` |  |
| `scenarioID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `canCreate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.DeclineApplicant

```lua
C_LFGList.DeclineApplicant(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.DeclineInvite

```lua
C_LFGList.DeclineInvite(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.DoesCensoredTextMatch

```lua
isMatch = C_LFGList.DoesCensoredTextMatch(name, comment)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `comment` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isMatch` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.DoesEntryTitleMatchPrebuiltTitle

```lua
matches = C_LFGList.DoesEntryTitleMatchPrebuiltTitle(activityID, groupID, playstyle?, generalPlaystyle?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `groupID` | `number` |  |
| `playstyle` | [`LFGEntryPlaystyle`](types.md#enumlfgentryplaystyle) | optional |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](types.md#enumlfgentrygeneralplaystyle) | optional |

| Returns | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetActiveEntryInfo

```lua
entryData = C_LFGList.GetActiveEntryInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `entryData` | [`LfgEntryData`](#lfgentrydata) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown`

### C_LFGList.GetActivityFullName

```lua
fullName = C_LFGList.GetActivityFullName(activityID, questID?, showWarmode?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `questID` | `number` | optional |
| `showWarmode` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `fullName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetActivityGroupInfo

```lua
name, orderIndex = C_LFGList.GetActivityGroupInfo(groupID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `orderIndex` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetActivityIDForQuestID

```lua
C_LFGList.GetActivityIDForQuestID(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetActivityInfoExpensive

```lua
C_LFGList.GetActivityInfoExpensive(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetActivityInfoTable

```lua
activityInfo = C_LFGList.GetActivityInfoTable(activityID, questID?, showWarmode?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `questID` | `number` | optional |
| `showWarmode` | `bool` | optional |

| Returns | Type | Notes |
|---|---|---|
| `activityInfo` | [`GroupFinderActivityInfo`](#groupfinderactivityinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetAdvancedFilter

```lua
options = C_LFGList.GetAdvancedFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `options` | [`AdvancedFilterOptions`](#advancedfilteroptions) |  |

### C_LFGList.GetApplicantBestDungeonScore

```lua
bestDungeonScoreForListing = C_LFGList.GetApplicantBestDungeonScore(localID, applicantIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `localID` | `number` |  |
| `applicantIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `bestDungeonScoreForListing` | [`BestDungeonScoreMapInfo`](#bestdungeonscoremapinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetApplicantDungeonScoreForListing

```lua
bestDungeonScoreForListing = C_LFGList.GetApplicantDungeonScoreForListing(localID, applicantIndex, activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `localID` | `number` |  |
| `applicantIndex` | `luaIndex` |  |
| `activityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `bestDungeonScoreForListing` | [`BestDungeonScoreMapInfo`](#bestdungeonscoremapinfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetApplicantInfo

```lua
applicantData = C_LFGList.GetApplicantInfo(applicantID)
```

| Argument | Type | Notes |
|---|---|---|
| `applicantID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `applicantData` | [`LfgApplicantData`](#lfgapplicantdata) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetApplicantMemberInfo

```lua
C_LFGList.GetApplicantMemberInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetApplicantMemberStats

```lua
C_LFGList.GetApplicantMemberStats(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetApplicantPvpRatingInfoForListing

```lua
pvpRatingInfo = C_LFGList.GetApplicantPvpRatingInfoForListing(localID, applicantIndex, activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `localID` | `number` |  |
| `applicantIndex` | `luaIndex` |  |
| `activityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `pvpRatingInfo` | [`PvpRatingInfo`](#pvpratinginfo) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetApplicants

```lua
C_LFGList.GetApplicants(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetApplicationInfo

```lua
C_LFGList.GetApplicationInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetApplications

```lua
ret1 = C_LFGList.GetApplications()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### C_LFGList.GetAvailableActivities

```lua
activities = C_LFGList.GetAvailableActivities(categoryID?, groupID?, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` | optional |
| `groupID` | `number` | optional |
| `filter` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `activities` | `table` |  |

**Not in Blizzard's docs**

### C_LFGList.GetAvailableActivityGroups

```lua
activityIDs = C_LFGList.GetAvailableActivityGroups(categoryID, filter)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `filter` | `number` | default `0` |

| Returns | Type | Notes |
|---|---|---|
| `activityIDs` | `table`&lt;`number`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetAvailableCategories

```lua
ret1 = C_LFGList.GetAvailableCategories()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### C_LFGList.GetAvailableLanguageSearchFilter

```lua
ret1 = C_LFGList.GetAvailableLanguageSearchFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `table` |  |

**Not in Blizzard's docs**

### C_LFGList.GetAvailableRoles

```lua
C_LFGList.GetAvailableRoles(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetDefaultLanguageSearchFilter

```lua
ret1 = C_LFGList.GetDefaultLanguageSearchFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_LFGList.GetFilteredSearchResults

```lua
totalResultsFound, filteredResults = C_LFGList.GetFilteredSearchResults()
```

| Returns | Type | Notes |
|---|---|---|
| `totalResultsFound` | `number` | default `0` |
| `filteredResults` | `table`&lt;`number`&gt; |  |

### C_LFGList.GetGroupLeaverCountsByRole

```lua
tankLeavers, healerLeavers, damageLeavers = C_LFGList.GetGroupLeaverCountsByRole()
```

| Returns | Type | Notes |
|---|---|---|
| `tankLeavers` | `number` |  |
| `healerLeavers` | `number` |  |
| `damageLeavers` | `number` |  |

### C_LFGList.GetKeystoneForActivity

```lua
level = C_LFGList.GetKeystoneForActivity(activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetLanguageSearchFilter

```lua
ret1 = C_LFGList.GetLanguageSearchFilter()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `number` |  |

**Not in Blizzard's docs**

### C_LFGList.GetLfgCategoryInfo

```lua
categoryData = C_LFGList.GetLfgCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `categoryData` | [`LfgCategoryData`](#lfgcategorydata) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetNumApplicants

```lua
C_LFGList.GetNumApplicants(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetNumApplications

```lua
numApplications, numActiveApplications = C_LFGList.GetNumApplications()
```

| Returns | Type | Notes |
|---|---|---|
| `numApplications` | `number` |  |
| `numActiveApplications` | `number` |  |

**Not in Blizzard's docs**

### C_LFGList.GetNumInvitedApplicantMembers

```lua
C_LFGList.GetNumInvitedApplicantMembers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetNumPendingApplicantMembers

```lua
C_LFGList.GetNumPendingApplicantMembers(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetOwnedKeystoneActivityAndGroupAndLevel

```lua
activityID, groupID, keystoneLevel = C_LFGList.GetOwnedKeystoneActivityAndGroupAndLevel(getTimewalking)
```

| Argument | Type | Notes |
|---|---|---|
| `getTimewalking` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `groupID` | `number` |  |
| `keystoneLevel` | `number` |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetPlaystyleString

```lua
playstyleString = C_LFGList.GetPlaystyleString(playstyle, generalPlaystyle, activityInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `playstyle` | [`LFGEntryPlaystyle`](types.md#enumlfgentryplaystyle) |  |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](types.md#enumlfgentrygeneralplaystyle) |  |
| `activityInfo` | [`GroupFinderActivityInfo`](#groupfinderactivityinfo) |  |

| Returns | Type | Notes |
|---|---|---|
| `playstyleString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetPremadeGroupFinderStyle

```lua
style = C_LFGList.GetPremadeGroupFinderStyle()
```

| Returns | Type | Notes |
|---|---|---|
| `style` | [`PremadeGroupFinderStyle`](types.md#enumpremadegroupfinderstyle) |  |

### C_LFGList.GetRoleCheckInfo

```lua
C_LFGList.GetRoleCheckInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetSearchResultEncounterInfo

```lua
C_LFGList.GetSearchResultEncounterInfo(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetSearchResultFriends

```lua
C_LFGList.GetSearchResultFriends(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetSearchResultInfo

```lua
searchResultData = C_LFGList.GetSearchResultInfo(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `searchResultData` | [`LfgSearchResultData`](#lfgsearchresultdata) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetSearchResultLeaderInfo

```lua
leaderInfo = C_LFGList.GetSearchResultLeaderInfo(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `leaderInfo` | [`LfgSearchResultPlayerInfo`](#lfgsearchresultplayerinfo) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetSearchResultMemberCounts

```lua
C_LFGList.GetSearchResultMemberCounts(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.GetSearchResultPlayerInfo

```lua
playerInfo = C_LFGList.GetSearchResultPlayerInfo(searchResultID, memberIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `memberIndex` | `luaIndex` |  |

| Returns | Type | Notes |
|---|---|---|
| `playerInfo` | [`LfgSearchResultPlayerInfo`](#lfgsearchresultplayerinfo) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.GetSearchResults

```lua
totalResultsFound, results = C_LFGList.GetSearchResults()
```

| Returns | Type | Notes |
|---|---|---|
| `totalResultsFound` | `number` | default `0` |
| `results` | `table`&lt;`number`&gt; |  |

### C_LFGList.HasActiveEntryInfo

```lua
hasActiveEntryInfo = C_LFGList.HasActiveEntryInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `hasActiveEntryInfo` | `bool` |  |

### C_LFGList.HasActivityList

```lua
ret1 = C_LFGList.HasActivityList()
```

| Returns | Type | Notes |
|---|---|---|
| `ret1` | `boolean` |  |

**Not in Blizzard's docs**

### C_LFGList.HasSearchResultInfo

```lua
hasSearchResultInfo = C_LFGList.HasSearchResultInfo(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasSearchResultInfo` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.InviteApplicant

```lua
C_LFGList.InviteApplicant(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.IsCensoredActiveEntryUnresolved

```lua
isUnresolved = C_LFGList.IsCensoredActiveEntryUnresolved()
```

| Returns | Type | Notes |
|---|---|---|
| `isUnresolved` | `bool` |  |

### C_LFGList.IsCurrentlyApplying

```lua
C_LFGList.IsCurrentlyApplying(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.IsPlayerAuthenticatedForLFG

```lua
isAuthenticated = C_LFGList.IsPlayerAuthenticatedForLFG(activityCategoryID?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityCategoryID` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `isAuthenticated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.IsPlayerValidForEndgameFieldEdits

```lua
isValid = C_LFGList.IsPlayerValidForEndgameFieldEdits()
```

| Returns | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

### C_LFGList.IsPremadeGroupFinderEnabled

```lua
enabled = C_LFGList.IsPremadeGroupFinderEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_LFGList.ListingUsesEndgameEditRestrictions

```lua
isEndgameListing = C_LFGList.ListingUsesEndgameEditRestrictions(activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isEndgameListing` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.RefreshApplicants

```lua
C_LFGList.RefreshApplicants(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.RemoveApplicant

```lua
C_LFGList.RemoveApplicant(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.RemoveListing

```lua
C_LFGList.RemoveListing(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.ReportGroupAsAdvertisement

```lua
C_LFGList.ReportGroupAsAdvertisement(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.RequestAvailableActivities

```lua
C_LFGList.RequestAvailableActivities()
```

**Not in Blizzard's docs**

### C_LFGList.RevealCensoredActiveEntry

```lua
C_LFGList.RevealCensoredActiveEntry()
```

### C_LFGList.RevealCensoredSearchResult

```lua
C_LFGList.RevealCensoredSearchResult(searchResultID)
```

| Argument | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SaveAdvancedFilter

```lua
C_LFGList.SaveAdvancedFilter(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`AdvancedFilterOptions`](#advancedfilteroptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SaveLanguageSearchFilter

```lua
C_LFGList.SaveLanguageSearchFilter(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.Search

```lua
C_LFGList.Search(categoryID, filter, preferredFilters, languageFilter?, searchCrossFactionListings?, advancedFilter?, activityIDsFilter?)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `filter` | `number` | default `0` |
| `preferredFilters` | `number` | default `0` |
| `languageFilter` | [`WowLocale`](#wowlocale) | optional |
| `searchCrossFactionListings` | `bool` | optional; default `false` |
| `advancedFilter` | [`AdvancedFilterOptions`](#advancedfilteroptions) | optional |
| `activityIDsFilter` | `table`&lt;`number`&gt; | optional; Activity IDs to filter by. |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SetApplicantMemberRole

```lua
C_LFGList.SetApplicantMemberRole(...)
```

_Signature unknown: neither Blizzard's docs nor wowless describe it._

**Not in Blizzard's docs**

### C_LFGList.SetEntryTitle

```lua
C_LFGList.SetEntryTitle(activityID, groupID, playstyle?, generalPlaystyle?)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `groupID` | `number` |  |
| `playstyle` | [`LFGEntryPlaystyle`](types.md#enumlfgentryplaystyle) | optional |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](types.md#enumlfgentrygeneralplaystyle) | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SetSearchToActivity

```lua
C_LFGList.SetSearchToActivity(activityID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SetSearchToQuestID

```lua
C_LFGList.SetSearchToQuestID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.SetSearchToScenarioID

```lua
C_LFGList.SetSearchToScenarioID(scenarioID)
```

| Argument | Type | Notes |
|---|---|---|
| `scenarioID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.UpdateListing

```lua
success = C_LFGList.UpdateListing(createData)
```

| Argument | Type | Notes |
|---|---|---|
| `createData` | [`LfgListingCreateData`](#lfglistingcreatedata) |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_LFGList.ValidateRequiredDungeonScore

```lua
passes = C_LFGList.ValidateRequiredDungeonScore(dungeonScore)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonScore` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `passes` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGList.ValidateRequiredPvpRatingForActivity

```lua
passes = C_LFGList.ValidateRequiredPvpRatingForActivity(activityID, rating)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `rating` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `passes` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types

### AdvancedFilterOptions

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `needsTank` | `bool` | default `false` |
| `needsHealer` | `bool` | default `false` |
| `needsDamage` | `bool` | default `false` |
| `needsMyClass` | `bool` | default `false` |
| `hasTank` | `bool` | default `false` |
| `hasHealer` | `bool` | default `false` |
| `activities` | `table`&lt;`number`&gt; | Activity group IDs to filter by. |
| `minimumRating` | `number` | default `0` |
| `difficultyNormal` | `bool` | default `false` |
| `difficultyHeroic` | `bool` | default `false` |
| `difficultyMythic` | `bool` | default `false` |
| `difficultyMythicPlus` | `bool` | default `false` |
| `generalPlaystyle1` | `bool` | default `false` |
| `generalPlaystyle2` | `bool` | default `false` |
| `generalPlaystyle3` | `bool` | default `false` |
| `generalPlaystyle4` | `bool` | default `false` |

### BestDungeonScoreMapInfo

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `mapScore` | `number` |  |
| `mapName` | `string` |  |
| `bestRunLevel` | `number` |  |
| `finishedSuccess` | `bool` |  |
| `bestRunDurationMs` | `number` |  |
| `bestLevelIncrement` | `number` |  |

### GroupFinderActivityInfo

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `fullName` | `string` |  |
| `shortName` | `string` |  |
| `categoryID` | `number` |  |
| `groupFinderActivityGroupID` | `number` |  |
| `ilvlSuggestion` | `number` |  |
| `filters` | `number` |  |
| `minLevel` | `number` |  |
| `minLevelSuggestion` | `number` |  |
| `maxLevelSuggestion` | `number` |  |
| `maxNumPlayers` | `number` |  |
| `displayType` | [`LFGListDisplayType`](types.md#enumlfglistdisplaytype) |  |
| `orderIndex` | `number` |  |
| `useHonorLevel` | `bool` |  |
| `showQuickJoinToast` | `bool` |  |
| `isMythicPlusActivity` | `bool` |  |
| `isRatedPvpActivity` | `bool` |  |
| `isCurrentRaidActivity` | `bool` |  |
| `isPvpActivity` | `bool` |  |
| `isMythicActivity` | `bool` |  |
| `allowCrossFaction` | `bool` |  |
| `isHeroicActivity` | `bool` |  |
| `isNormalActivity` | `bool` |  |
| `mapID` | `number` |  |
| `difficultyID` | `number` |  |
| `redirectedDifficultyID` | `number` |  |
| `useDungeonRoleExpectations` | `bool` |  |

### LfgApplicantData

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `applicantID` | `number` |  |
| `applicationStatus` | `cstring` | `NeverSecret` |
| `pendingApplicationStatus` | `cstring` | nilable; `NeverSecret` |
| `numMembers` | `number` | `NeverSecret` |
| `isNew` | `bool` |  |
| `comment` | `kstringLfgListApplicant` |  |
| `displayOrderID` | `number` |  |

### LfgCategoryData

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `searchPromptOverride` | `cstring` | nilable |
| `separateRecommended` | `bool` |  |
| `autoChooseActivity` | `bool` |  |
| `preferCurrentArea` | `bool` |  |
| `showPlaystyleDropdown` | `bool` |  |
| `allowCrossFaction` | `bool` |  |

### LfgEntryData

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `activityIDs` | `table`&lt;`number`&gt; | `NeverSecret` |
| `requiredItemLevel` | `number` |  |
| `requiredHonorLevel` | `number` |  |
| `name` | `kstringLfgListApplicant` |  |
| `comment` | `kstringLfgListApplicant` |  |
| `voiceChat` | `kstringLfgListApplicant` |  |
| `voiceMode` | [`LFGEntryVoiceMode`](types.md#enumlfgentryvoicemode) |  |
| `censored` | `bool` |  |
| `duration` | `time_t` |  |
| `autoAccept` | `bool` |  |
| `privateGroup` | `bool` |  |
| `questID` | `number` | nilable |
| `requiredDungeonScore` | `number` | nilable |
| `requiredPvpRating` | `number` | nilable |
| `playstyle` | [`LFGEntryPlaystyle`](types.md#enumlfgentryplaystyle) | nilable |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](types.md#enumlfgentrygeneralplaystyle) | nilable |
| `isCrossFactionListing` | `bool` |  |
| `newPlayerFriendly` | `bool` |  |

### LfgListingCreateData

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `activityIDs` | `table`&lt;`number`&gt; |  |
| `questID` | `number` | nilable |
| `isAutoAccept` | `bool` | default `false` |
| `isCrossFactionListing` | `bool` | default `false` |
| `isPrivateGroup` | `bool` | default `false` |
| `newPlayerFriendly` | `bool` | default `false` |
| `playstyle` | [`LFGEntryPlaystyle`](types.md#enumlfgentryplaystyle) | default `"None"` |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](types.md#enumlfgentrygeneralplaystyle) | default `"None"` |
| `requiredDungeonScore` | `number` | default `0` |
| `requiredItemLevel` | `number` | default `0` |
| `requiredPvpRating` | `number` | default `0` |
| `voiceMode` | [`LFGEntryVoiceMode`](types.md#enumlfgentryvoicemode) | default `"None"` |

### LfgSearchResultData

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `searchResultID` | `number` |  |
| `activityIDs` | `table`&lt;`number`&gt; |  |
| `leaderName` | `string` | nilable |
| `name` | `kstringLfgListSearch` |  |
| `comment` | `kstringLfgListSearch` |  |
| `voiceChat` | `kstringLfgListSearch` |  |
| `voiceMode` | [`LFGEntryVoiceMode`](types.md#enumlfgentryvoicemode) |  |
| `censored` | `bool` |  |
| `requiredItemLevel` | `number` |  |
| `requiredHonorLevel` | `number` |  |
| `hasSelf` | `bool` |  |
| `numMembers` | `number` |  |
| `numBNetFriends` | `number` |  |
| `numCharFriends` | `number` |  |
| `numGuildMates` | `number` |  |
| `isDelisted` | `bool` |  |
| `autoAccept` | `bool` |  |
| `isWarMode` | `bool` |  |
| `age` | `time_t` |  |
| `questID` | `number` | nilable |
| `leaderOverallDungeonScore` | `number` | nilable |
| `leaderDungeonScoreInfo` | `table`&lt;[`BestDungeonScoreMapInfo`](#bestdungeonscoremapinfo)&gt; |  |
| `leaderBestDungeonScoreInfo` | [`BestDungeonScoreMapInfo`](#bestdungeonscoremapinfo) | nilable |
| `leaderPvpRatingInfo` | `table`&lt;[`PvpRatingInfo`](#pvpratinginfo)&gt; |  |
| `requiredDungeonScore` | `number` | nilable |
| `requiredPvpRating` | `number` | nilable |
| `playstyle` | [`LFGEntryPlaystyle`](types.md#enumlfgentryplaystyle) | nilable |
| `generalPlaystyle` | [`LFGEntryGeneralPlaystyle`](types.md#enumlfgentrygeneralplaystyle) | nilable |
| `crossFactionListing` | `bool` | nilable |
| `leaderFactionGroup` | `number` |  |
| `newPlayerFriendly` | `bool` | nilable |
| `partyGUID` | `WOWGUID` | `NeverSecret` |

### LfgSearchResultPlayerInfo

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | nilable |
| `level` | `number` | nilable |
| `areaName` | `cstring` | nilable |
| `className` | `cstring` |  |
| `classFilename` | `cstring` |  |
| `specName` | `cstring` | nilable |
| `assignedRole` | `cstring` |  |
| `lfgRoles` | [`LFGRoles`](types-2.md#lfgroles) |  |
| `isLeader` | `bool` |  |
| `isLeaver` | `bool` | default `false` |

### PvpRatingInfo

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `bracket` | `number` |  |
| `rating` | `number` |  |
| `activityName` | `string` |  |
| `tier` | `number` |  |

### WowLocale

Structure · from [LFGList](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/LFGListInfoDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `enUS` | `bool` | default `false` |
| `koKR` | `bool` | default `false` |
| `frFR` | `bool` | default `false` |
| `deDE` | `bool` | default `false` |
| `zhCN` | `bool` | default `false` |
| `zhTW` | `bool` | default `false` |
| `esES` | `bool` | default `false` |
| `esMX` | `bool` | default `false` |
| `ruRU` | `bool` | default `false` |
| `ptBR` | `bool` | default `false` |
| `itIT` | `bool` | default `false` |
