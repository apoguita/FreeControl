# C_ClubFinder

[API index](README.md)

Namespace · 55 functions on WoW Forever, 55 documented by Blizzard

Blizzard system [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

**Functions:** [`ApplicantAcceptClubInvite`](#c_clubfinderapplicantacceptclubinvite) · [`ApplicantDeclineClubInvite`](#c_clubfinderapplicantdeclineclubinvite) · [`CancelMembershipRequest`](#c_clubfindercancelmembershiprequest) · [`CheckAllPlayerApplicantSettings`](#c_clubfindercheckallplayerapplicantsettings) · [`ClearAllFinderCache`](#c_clubfinderclearallfindercache) · [`ClearClubApplicantsCache`](#c_clubfinderclearclubapplicantscache) · [`ClearClubFinderPostingsCache`](#c_clubfinderclearclubfinderpostingscache) · [`DoesPlayerBelongToClubFromClubGUID`](#c_clubfinderdoesplayerbelongtoclubfromclubguid) · [`GetClubFinderDisableReason`](#c_clubfindergetclubfinderdisablereason) · [`GetClubRecruitmentSettings`](#c_clubfindergetclubrecruitmentsettings) · [`GetClubTypeFromFinderGUID`](#c_clubfindergetclubtypefromfinderguid) · [`GetFocusIndexFromFlag`](#c_clubfindergetfocusindexfromflag) · [`GetPlayerApplicantLocaleFlags`](#c_clubfindergetplayerapplicantlocaleflags) · [`GetPlayerApplicantSettings`](#c_clubfindergetplayerapplicantsettings) · [`GetPlayerClubApplicationStatus`](#c_clubfindergetplayerclubapplicationstatus) · [`GetPlayerSettingsFocusFlagsSelectedCount`](#c_clubfindergetplayersettingsfocusflagsselectedcount) · [`GetPostingIDFromClubFinderGUID`](#c_clubfindergetpostingidfromclubfinderguid) · [`GetRecruitingClubInfoFromClubID`](#c_clubfindergetrecruitingclubinfofromclubid) · [`GetRecruitingClubInfoFromFinderGUID`](#c_clubfindergetrecruitingclubinfofromfinderguid) · [`GetStatusOfPostingFromClubId`](#c_clubfindergetstatusofpostingfromclubid) · [`GetTotalMatchingCommunityListSize`](#c_clubfindergettotalmatchingcommunitylistsize) · [`GetTotalMatchingGuildListSize`](#c_clubfindergettotalmatchingguildlistsize) · [`HasAlreadyAppliedToLinkedPosting`](#c_clubfinderhasalreadyappliedtolinkedposting) · [`HasPostingBeenDelisted`](#c_clubfinderhaspostingbeendelisted) · [`IsCommunityFinderEnabled`](#c_clubfinderiscommunityfinderenabled) · [`IsEnabled`](#c_clubfinderisenabled) · [`IsListingEnabledFromFlags`](#c_clubfinderislistingenabledfromflags) · [`IsPostingBanned`](#c_clubfinderispostingbanned) · [`IsValidSearchString`](#c_clubfinderisvalidsearchstring) · [`LookupClubPostingFromClubFinderGUID`](#c_clubfinderlookupclubpostingfromclubfinderguid) · [`PlayerGetClubInvitationList`](#c_clubfinderplayergetclubinvitationlist) · [`PlayerRequestPendingClubsList`](#c_clubfinderplayerrequestpendingclubslist) · [`PlayerReturnPendingCommunitiesList`](#c_clubfinderplayerreturnpendingcommunitieslist) · [`PlayerReturnPendingGuildsList`](#c_clubfinderplayerreturnpendingguildslist) · [`PostClub`](#c_clubfinderpostclub) · [`RequestApplicantList`](#c_clubfinderrequestapplicantlist) · [`RequestClubsList`](#c_clubfinderrequestclubslist) · [`RequestMembershipToClub`](#c_clubfinderrequestmembershiptoclub) · [`RequestNextCommunityPage`](#c_clubfinderrequestnextcommunitypage) · [`RequestNextGuildPage`](#c_clubfinderrequestnextguildpage) · [`RequestPostingInformationFromClubId`](#c_clubfinderrequestpostinginformationfromclubid) · [`RequestSubscribedClubPostingIDs`](#c_clubfinderrequestsubscribedclubpostingids) · [`ResetClubPostingMapCache`](#c_clubfinderresetclubpostingmapcache) · [`RespondToApplicant`](#c_clubfinderrespondtoapplicant) · [`ReturnClubApplicantList`](#c_clubfinderreturnclubapplicantlist) · [`ReturnMatchingCommunityList`](#c_clubfinderreturnmatchingcommunitylist) · [`ReturnMatchingGuildList`](#c_clubfinderreturnmatchingguildlist) · [`ReturnPendingClubApplicantList`](#c_clubfinderreturnpendingclubapplicantlist) · [`SendChatWhisper`](#c_clubfindersendchatwhisper) · [`SetAllRecruitmentSettings`](#c_clubfindersetallrecruitmentsettings) · [`SetPlayerApplicantLocaleFlags`](#c_clubfindersetplayerapplicantlocaleflags) · [`SetPlayerApplicantSettings`](#c_clubfindersetplayerapplicantsettings) · [`SetRecruitmentLocale`](#c_clubfindersetrecruitmentlocale) · [`SetRecruitmentSettings`](#c_clubfindersetrecruitmentsettings) · [`ShouldShowClubFinder`](#c_clubfindershouldshowclubfinder)

**Events:** [`CLUB_FINDER_APPLICANT_INVITE_RECIEVED`](events-1.md#club_finder_applicant_invite_recieved) · [`CLUB_FINDER_APPLICATIONS_UPDATED`](events-1.md#club_finder_applications_updated) · [`CLUB_FINDER_CAN_WHISPER_APPLICANT`](events-1.md#club_finder_can_whisper_applicant) · [`CLUB_FINDER_CLUB_LIST_RETURNED`](events-1.md#club_finder_club_list_returned) · [`CLUB_FINDER_CLUB_REPORTED`](events-1.md#club_finder_club_reported) · [`CLUB_FINDER_COMMUNITY_OFFLINE_JOIN`](events-1.md#club_finder_community_offline_join) · [`CLUB_FINDER_ENABLED_OR_DISABLED`](events-1.md#club_finder_enabled_or_disabled) · [`CLUB_FINDER_GUILD_REALM_NAME_UPDATED`](events-1.md#club_finder_guild_realm_name_updated) · [`CLUB_FINDER_LINKED_CLUB_RETURNED`](events-1.md#club_finder_linked_club_returned) · [`CLUB_FINDER_MEMBERSHIP_LIST_CHANGED`](events-1.md#club_finder_membership_list_changed) · [`CLUB_FINDER_PLAYER_PENDING_LIST_RECIEVED`](events-1.md#club_finder_player_pending_list_recieved) · [`CLUB_FINDER_POST_UPDATED`](events-1.md#club_finder_post_updated) · [`CLUB_FINDER_RECRUITMENT_POST_RETURNED`](events-1.md#club_finder_recruitment_post_returned) · [`CLUB_FINDER_RECRUITS_UPDATED`](events-1.md#club_finder_recruits_updated) · [`CLUB_FINDER_RECRUIT_LIST_CHANGED`](events-1.md#club_finder_recruit_list_changed)

**Types:** [`ClubFinderApplicantInfo`](#clubfinderapplicantinfo) · [`ClubSettingsInfo`](#clubsettingsinfo) · [`Enum.ClubFinderApplicationUpdateType`](#enumclubfinderapplicationupdatetype) · [`Enum.ClubFinderClubPostingStatusFlags`](#enumclubfinderclubpostingstatusflags) · [`Enum.ClubFinderDisableReason`](#enumclubfinderdisablereason) · [`Enum.ClubFinderPostingReportType`](#enumclubfinderpostingreporttype) · [`Enum.ClubFinderRequestType`](#enumclubfinderrequesttype) · [`Enum.ClubFinderSettingFlags`](#enumclubfindersettingflags) · [`Enum.PlayerClubRequestStatus`](#enumplayerclubrequeststatus) · [`RecruitingClubInfo`](#recruitingclubinfo)

## Functions

### C_ClubFinder.ApplicantAcceptClubInvite

```lua
C_ClubFinder.ApplicantAcceptClubInvite(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.ApplicantDeclineClubInvite

```lua
C_ClubFinder.ApplicantDeclineClubInvite(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.CancelMembershipRequest

```lua
C_ClubFinder.CancelMembershipRequest(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.CheckAllPlayerApplicantSettings

```lua
C_ClubFinder.CheckAllPlayerApplicantSettings()
```

### C_ClubFinder.ClearAllFinderCache

```lua
C_ClubFinder.ClearAllFinderCache()
```

### C_ClubFinder.ClearClubApplicantsCache

```lua
C_ClubFinder.ClearClubApplicantsCache()
```

### C_ClubFinder.ClearClubFinderPostingsCache

```lua
C_ClubFinder.ClearClubFinderPostingsCache()
```

### C_ClubFinder.DoesPlayerBelongToClubFromClubGUID

```lua
belongsToClub = C_ClubFinder.DoesPlayerBelongToClubFromClubGUID(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `belongsToClub` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetClubFinderDisableReason

```lua
disableReason? = C_ClubFinder.GetClubFinderDisableReason()
```

| Returns | Type | Notes |
|---|---|---|
| `disableReason` | [`ClubFinderDisableReason`](#enumclubfinderdisablereason) | nilable |

### C_ClubFinder.GetClubRecruitmentSettings

```lua
settings = C_ClubFinder.GetClubRecruitmentSettings()
```

| Returns | Type | Notes |
|---|---|---|
| `settings` | [`ClubSettingsInfo`](#clubsettingsinfo) |  |

### C_ClubFinder.GetClubTypeFromFinderGUID

```lua
clubType = C_ClubFinder.GetClubTypeFromFinderGUID(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `clubType` | [`ClubFinderRequestType`](#enumclubfinderrequesttype) |  |

Flags: `MayReturnNothing` `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetFocusIndexFromFlag

```lua
index = C_ClubFinder.GetFocusIndexFromFlag(flags)
```

| Argument | Type | Notes |
|---|---|---|
| `flags` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `index` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetPlayerApplicantLocaleFlags

```lua
localeFlags = C_ClubFinder.GetPlayerApplicantLocaleFlags()
```

| Returns | Type | Notes |
|---|---|---|
| `localeFlags` | `number` |  |

### C_ClubFinder.GetPlayerApplicantSettings

```lua
settings = C_ClubFinder.GetPlayerApplicantSettings()
```

| Returns | Type | Notes |
|---|---|---|
| `settings` | [`ClubSettingsInfo`](#clubsettingsinfo) |  |

### C_ClubFinder.GetPlayerClubApplicationStatus

```lua
clubStatus = C_ClubFinder.GetPlayerClubApplicationStatus(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `clubStatus` | [`PlayerClubRequestStatus`](#enumplayerclubrequeststatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetPlayerSettingsFocusFlagsSelectedCount

```lua
focusCount = C_ClubFinder.GetPlayerSettingsFocusFlagsSelectedCount()
```

| Returns | Type | Notes |
|---|---|---|
| `focusCount` | `number` |  |

### C_ClubFinder.GetPostingIDFromClubFinderGUID

```lua
postingID? = C_ClubFinder.GetPostingIDFromClubFinderGUID(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `postingID` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetRecruitingClubInfoFromClubID

```lua
clubInfo? = C_ClubFinder.GetRecruitingClubInfoFromClubID(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `clubInfo` | [`RecruitingClubInfo`](#recruitingclubinfo) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetRecruitingClubInfoFromFinderGUID

```lua
clubInfo = C_ClubFinder.GetRecruitingClubInfoFromFinderGUID(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `clubInfo` | [`RecruitingClubInfo`](#recruitingclubinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetStatusOfPostingFromClubId

```lua
postingFlags = C_ClubFinder.GetStatusOfPostingFromClubId(postingID)
```

| Argument | Type | Notes |
|---|---|---|
| `postingID` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `postingFlags` | `table`&lt;[`ClubFinderClubPostingStatusFlags`](#enumclubfinderclubpostingstatusflags)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.GetTotalMatchingCommunityListSize

```lua
totalSize = C_ClubFinder.GetTotalMatchingCommunityListSize()
```

| Returns | Type | Notes |
|---|---|---|
| `totalSize` | `number` |  |

### C_ClubFinder.GetTotalMatchingGuildListSize

```lua
totalSize = C_ClubFinder.GetTotalMatchingGuildListSize()
```

| Returns | Type | Notes |
|---|---|---|
| `totalSize` | `number` |  |

### C_ClubFinder.HasAlreadyAppliedToLinkedPosting

```lua
hasAlreadyApplied = C_ClubFinder.HasAlreadyAppliedToLinkedPosting(clubFinderGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasAlreadyApplied` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.HasPostingBeenDelisted

```lua
postingDelisted = C_ClubFinder.HasPostingBeenDelisted(postingID)
```

| Argument | Type | Notes |
|---|---|---|
| `postingID` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `postingDelisted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.IsCommunityFinderEnabled

```lua
isEnabled = C_ClubFinder.IsCommunityFinderEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_ClubFinder.IsEnabled

```lua
isEnabled = C_ClubFinder.IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_ClubFinder.IsListingEnabledFromFlags

```lua
isListed = C_ClubFinder.IsListingEnabledFromFlags(flags)
```

| Argument | Type | Notes |
|---|---|---|
| `flags` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `isListed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.IsPostingBanned

```lua
postingBanned = C_ClubFinder.IsPostingBanned(postingID)
```

| Argument | Type | Notes |
|---|---|---|
| `postingID` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `postingBanned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.IsValidSearchString

```lua
isApproved = C_ClubFinder.IsValidSearchString(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.LookupClubPostingFromClubFinderGUID

```lua
C_ClubFinder.LookupClubPostingFromClubFinderGUID(clubFinderGUID, isLinkedPosting)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `isLinkedPosting` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.PlayerGetClubInvitationList

```lua
inviteList = C_ClubFinder.PlayerGetClubInvitationList()
```

| Returns | Type | Notes |
|---|---|---|
| `inviteList` | `table`&lt;[`RecruitingClubInfo`](#recruitingclubinfo)&gt; |  |

Flags: `MayReturnNothing`

### C_ClubFinder.PlayerRequestPendingClubsList

```lua
C_ClubFinder.PlayerRequestPendingClubsList(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#enumclubfinderrequesttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.PlayerReturnPendingCommunitiesList

```lua
info = C_ClubFinder.PlayerReturnPendingCommunitiesList()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`RecruitingClubInfo`](#recruitingclubinfo)&gt; |  |

### C_ClubFinder.PlayerReturnPendingGuildsList

```lua
info = C_ClubFinder.PlayerReturnPendingGuildsList()
```

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`RecruitingClubInfo`](#recruitingclubinfo)&gt; |  |

### C_ClubFinder.PostClub

```lua
succesful = C_ClubFinder.PostClub(clubId, itemLevelRequirement, name, description, avatarId, specs, type, crossFaction)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `itemLevelRequirement` | `number` |  |
| `name` | `string` |  |
| `description` | `string` |  |
| `avatarId` | `number` |  |
| `specs` | `table`&lt;`number`&gt; |  |
| `type` | [`ClubFinderRequestType`](#enumclubfinderrequesttype) |  |
| `crossFaction` | `bool` | default `false` |

| Returns | Type | Notes |
|---|---|---|
| `succesful` | `bool` |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestApplicantList

```lua
C_ClubFinder.RequestApplicantList(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ClubFinderRequestType`](#enumclubfinderrequesttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestClubsList

```lua
C_ClubFinder.RequestClubsList(guildListRequested, searchString, specIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `guildListRequested` | `bool` |  |
| `searchString` | `string` |  |
| `specIDs` | `table`&lt;`number`&gt; |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestMembershipToClub

```lua
C_ClubFinder.RequestMembershipToClub(clubFinderGUID, comment, specIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `comment` | `string` |  |
| `specIDs` | `table`&lt;`number`&gt; |  |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestNextCommunityPage

```lua
C_ClubFinder.RequestNextCommunityPage(startingIndex, pageSize)
```

| Argument | Type | Notes |
|---|---|---|
| `startingIndex` | `number` |  |
| `pageSize` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestNextGuildPage

```lua
C_ClubFinder.RequestNextGuildPage(startingIndex, pageSize)
```

| Argument | Type | Notes |
|---|---|---|
| `startingIndex` | `number` |  |
| `pageSize` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestPostingInformationFromClubId

```lua
success = C_ClubFinder.RequestPostingInformationFromClubId(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.RequestSubscribedClubPostingIDs

```lua
C_ClubFinder.RequestSubscribedClubPostingIDs()
```

### C_ClubFinder.ResetClubPostingMapCache

```lua
C_ClubFinder.ResetClubPostingMapCache()
```

### C_ClubFinder.RespondToApplicant

```lua
C_ClubFinder.RespondToApplicant(clubFinderGUID, playerGUID, shouldAccept, requestType, playerName, forceAccept, reported?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `playerGUID` | `WOWGUID` |  |
| `shouldAccept` | `bool` |  |
| `requestType` | [`ClubFinderRequestType`](#enumclubfinderrequesttype) |  |
| `playerName` | `string` |  |
| `forceAccept` | `bool` |  |
| `reported` | `bool` | optional |

Flags: `HasRestrictions` `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.ReturnClubApplicantList

```lua
info = C_ClubFinder.ReturnClubApplicantList(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`ClubFinderApplicantInfo`](#clubfinderapplicantinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.ReturnMatchingCommunityList

```lua
recruitingClubs = C_ClubFinder.ReturnMatchingCommunityList()
```

| Returns | Type | Notes |
|---|---|---|
| `recruitingClubs` | `table`&lt;[`RecruitingClubInfo`](#recruitingclubinfo)&gt; |  |

### C_ClubFinder.ReturnMatchingGuildList

```lua
recruitingClubs = C_ClubFinder.ReturnMatchingGuildList()
```

| Returns | Type | Notes |
|---|---|---|
| `recruitingClubs` | `table`&lt;[`RecruitingClubInfo`](#recruitingclubinfo)&gt; |  |

### C_ClubFinder.ReturnPendingClubApplicantList

```lua
info = C_ClubFinder.ReturnPendingClubApplicantList(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | `table`&lt;[`ClubFinderApplicantInfo`](#clubfinderapplicantinfo)&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SendChatWhisper

```lua
C_ClubFinder.SendChatWhisper(clubFinderGUID, playerGUID, applicantType, name)
```

| Argument | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `playerGUID` | `WOWGUID` |  |
| `applicantType` | [`ClubFinderRequestType`](#enumclubfinderrequesttype) |  |
| `name` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetAllRecruitmentSettings

```lua
C_ClubFinder.SetAllRecruitmentSettings(value)
```

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetPlayerApplicantLocaleFlags

```lua
C_ClubFinder.SetPlayerApplicantLocaleFlags(localeFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `localeFlags` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetPlayerApplicantSettings

```lua
C_ClubFinder.SetPlayerApplicantSettings(index, checked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetRecruitmentLocale

```lua
C_ClubFinder.SetRecruitmentLocale(locale)
```

| Argument | Type | Notes |
|---|---|---|
| `locale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.SetRecruitmentSettings

```lua
C_ClubFinder.SetRecruitmentSettings(index, checked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClubFinder.ShouldShowClubFinder

```lua
shouldShow = C_ClubFinder.ShouldShowClubFinder()
```

| Returns | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

## Types

### ClubFinderApplicantInfo

Structure · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `playerGUID` | `WOWGUID` |  |
| `closed` | `number` |  |
| `name` | `string` |  |
| `message` | `string` |  |
| `level` | `number` |  |
| `classID` | `number` |  |
| `ilvl` | `number` |  |
| `specIds` | `table`&lt;`number`&gt; |  |
| `requestStatus` | [`PlayerClubRequestStatus`](#enumplayerclubrequeststatus) |  |
| `lookupSuccess` | `bool` |  |
| `lastUpdatedTime` | `BigInteger` |  |
| `faction` | `number` |  |

### ClubSettingsInfo

Structure · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `playStyleDungeon` | `bool` |  |
| `playStyleRaids` | `bool` |  |
| `playStylePvp` | `bool` |  |
| `playStyleRP` | `bool` |  |
| `playStyleSocial` | `bool` |  |
| `roleTank` | `bool` |  |
| `roleHealer` | `bool` |  |
| `roleDps` | `bool` |  |
| `sizeSmall` | `bool` |  |
| `sizeMedium` | `bool` |  |
| `sizeLarge` | `bool` |  |
| `maxLevelOnly` | `bool` |  |
| `enableListing` | `bool` |  |
| `sortRelevance` | `bool` |  |
| `sortMembers` | `bool` |  |
| `sortNewest` | `bool` |  |
| `autoAccept` | `bool` |  |
| `crossFaction` | `bool` |  |

### Enum.ClubFinderApplicationUpdateType

Enumeration · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `AcceptInvite` | `1` |  |
| `DeclineInvite` | `2` |  |
| `Cancel` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ClubFinderClubPostingStatusFlags

Enumeration · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `NeedsCacheUpdate` | `1` |  |
| `ForceDescriptionChange` | `2` |  |
| `ForceNameChange` | `3` |  |
| `UnderReview` | `4` |  |
| `Banned` | `5` |  |
| `FakePost` | `6` |  |
| `PendingDelete` | `7` |  |
| `PostDelisted` | `8` |  |

NumValues 9, MinValue 0, MaxValue 8

### Enum.ClubFinderDisableReason

Enumeration · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Muted` | `0` |  |
| `Silenced` | `1` |  |
| `VeteranTrial` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ClubFinderPostingReportType

Enumeration · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `PostersName` | `0` |  |
| `ClubName` | `1` |  |
| `PostingDescription` | `2` |  |
| `ApplicantsName` | `3` |  |
| `JoinNote` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.ClubFinderRequestType

Enumeration · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Guild` | `1` |  |
| `Community` | `2` |  |
| `All` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ClubFinderSettingFlags

Enumeration · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Dungeons` | `1` |  |
| `Raids` | `2` |  |
| `PvP` | `3` |  |
| `RP` | `4` |  |
| `Social` | `5` |  |
| `Small` | `6` |  |
| `Medium` | `7` |  |
| `Large` | `8` |  |
| `Tank` | `9` |  |
| `Healer` | `10` |  |
| `Damage` | `11` |  |
| `EnableListing` | `12` |  |
| `MaxLevelOnly` | `13` |  |
| `AutoAccept` | `14` |  |
| `FactionHorde` | `15` |  |
| `FactionAlliance` | `16` |  |
| `FactionNeutral` | `17` |  |
| `SortRelevance` | `18` |  |
| `SortMemberCount` | `19` |  |
| `SortNewest` | `20` |  |
| `LanguageReserved1` | `21` |  |
| `LanguageReserved2` | `22` |  |
| `LanguageReserved3` | `23` |  |
| `LanguageReserved4` | `24` |  |
| `LanguageReserved5` | `25` |  |

NumValues 26, MinValue 0, MaxValue 25

### Enum.PlayerClubRequestStatus

Enumeration · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Pending` | `1` |  |
| `AutoApproved` | `2` |  |
| `Declined` | `3` |  |
| `Approved` | `4` |  |
| `Joined` | `5` |  |
| `JoinedAnother` | `6` |  |
| `Canceled` | `7` |  |

NumValues 8, MinValue 0, MaxValue 7

### RecruitingClubInfo

Structure · from [ClubFinderInfo](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubFinderDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `clubFinderGUID` | `WOWGUID` |  |
| `numActiveMembers` | `number` |  |
| `name` | `string` |  |
| `comment` | `string` |  |
| `guildLeader` | `string` |  |
| `isGuild` | `bool` |  |
| `emblemInfo` | `number` |  |
| `tabardInfo` | [`GuildTabardInfo`](types-2.md#guildtabardinfo) | nilable |
| `recruitingSpecIds` | `table`&lt;`number`&gt; |  |
| `recruitmentFlags` | `number` |  |
| `localeSet` | `bool` |  |
| `recruitmentLocale` | `number` |  |
| `minILvl` | `number` |  |
| `cached` | `number` |  |
| `cacheRequested` | `number` |  |
| `lastPosterGUID` | `WOWGUID` |  |
| `clubId` | `ClubId` |  |
| `lastUpdatedTime` | `BigInteger` |  |
| `isCrossFaction` | `bool` |  |
| `realmName` | `string` | nilable |
