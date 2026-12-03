# C_Club

[API index](README.md)

Namespace · 84 functions on WoW Forever, 84 documented by Blizzard

Blizzard system [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

**Functions:** [`AcceptInvitation`](#c_clubacceptinvitation) · [`AddClubStreamChatChannel`](#c_clubaddclubstreamchatchannel) · [`AdvanceStreamViewMarker`](#c_clubadvancestreamviewmarker) · [`AreMembersReady`](#c_clubaremembersready) · [`AssignMemberRole`](#c_clubassignmemberrole) · [`CanResolvePlayerLocationFromClubMessageData`](#c_clubcanresolveplayerlocationfromclubmessagedata) · [`ClearAutoAdvanceStreamViewMarker`](#c_clubclearautoadvancestreamviewmarker) · [`ClearClubPresenceSubscription`](#c_clubclearclubpresencesubscription) · [`CompareBattleNetDisplayName`](#c_clubcomparebattlenetdisplayname) · [`CreateClub`](#c_clubcreateclub) · [`CreateStream`](#c_clubcreatestream) · [`CreateTicket`](#c_clubcreateticket) · [`DeclineInvitation`](#c_clubdeclineinvitation) · [`DestroyClub`](#c_clubdestroyclub) · [`DestroyMessage`](#c_clubdestroymessage) · [`DestroyStream`](#c_clubdestroystream) · [`DestroyTicket`](#c_clubdestroyticket) · [`DoesAnyCommunityHaveUnreadMessages`](#c_clubdoesanycommunityhaveunreadmessages) · [`DoesCommunityHaveMembersOfTheOppositeFaction`](#c_clubdoescommunityhavemembersoftheoppositefaction) · [`EditClub`](#c_clubeditclub) · [`EditMessage`](#c_clubeditmessage) · [`EditStream`](#c_clubeditstream) · [`Flush`](#c_clubflush) · [`FocusCommunityStreams`](#c_clubfocuscommunitystreams) · [`FocusMembers`](#c_clubfocusmembers) · [`FocusStream`](#c_clubfocusstream) · [`GetAssignableRoles`](#c_clubgetassignableroles) · [`GetAvatarIdList`](#c_clubgetavataridlist) · [`GetClubCapacity`](#c_clubgetclubcapacity) · [`GetClubInfo`](#c_clubgetclubinfo) · [`GetClubLimits`](#c_clubgetclublimits) · [`GetClubMembers`](#c_clubgetclubmembers) · [`GetClubPrivileges`](#c_clubgetclubprivileges) · [`GetClubStreamNotificationSettings`](#c_clubgetclubstreamnotificationsettings) · [`GetCommunityNameResultText`](#c_clubgetcommunitynameresulttext) · [`GetGuildClubId`](#c_clubgetguildclubid) · [`GetInfoFromLastCommunityChatLine`](#c_clubgetinfofromlastcommunitychatline) · [`GetInvitationCandidates`](#c_clubgetinvitationcandidates) · [`GetInvitationInfo`](#c_clubgetinvitationinfo) · [`GetInvitationsForClub`](#c_clubgetinvitationsforclub) · [`GetInvitationsForSelf`](#c_clubgetinvitationsforself) · [`GetLastTicketResponse`](#c_clubgetlastticketresponse) · [`GetMemberInfo`](#c_clubgetmemberinfo) · [`GetMemberInfoForSelf`](#c_clubgetmemberinfoforself) · [`GetMessageInfo`](#c_clubgetmessageinfo) · [`GetMessageRanges`](#c_clubgetmessageranges) · [`GetMessagesBefore`](#c_clubgetmessagesbefore) · [`GetMessagesInRange`](#c_clubgetmessagesinrange) · [`GetStreamInfo`](#c_clubgetstreaminfo) · [`GetStreams`](#c_clubgetstreams) · [`GetStreamViewMarker`](#c_clubgetstreamviewmarker) · [`GetSubscribedClubs`](#c_clubgetsubscribedclubs) · [`GetTickets`](#c_clubgettickets) · [`IsAccountMuted`](#c_clubisaccountmuted) · [`IsBeginningOfStream`](#c_clubisbeginningofstream) · [`IsEnabled`](#c_clubisenabled) · [`IsRestricted`](#c_clubisrestricted) · [`IsSubscribedToStream`](#c_clubissubscribedtostream) · [`KickMember`](#c_clubkickmember) · [`LeaveClub`](#c_clubleaveclub) · [`RedeemTicket`](#c_clubredeemticket) · [`RequestInvitationsForClub`](#c_clubrequestinvitationsforclub) · [`RequestMoreMessagesBefore`](#c_clubrequestmoremessagesbefore) · [`RequestTicket`](#c_clubrequestticket) · [`RequestTickets`](#c_clubrequesttickets) · [`RevokeInvitation`](#c_clubrevokeinvitation) · [`SendBattleTagFriendRequest`](#c_clubsendbattletagfriendrequest) · [`SendCharacterInvitation`](#c_clubsendcharacterinvitation) · [`SendInvitation`](#c_clubsendinvitation) · [`SendMessage`](#c_clubsendmessage) · [`SendTitleFriendRequest`](#c_clubsendtitlefriendrequest) · [`SetAutoAdvanceStreamViewMarker`](#c_clubsetautoadvancestreamviewmarker) · [`SetAvatarTexture`](#c_clubsetavatartexture) · [`SetClubMemberNote`](#c_clubsetclubmembernote) · [`SetClubPresenceSubscription`](#c_clubsetclubpresencesubscription) · [`SetClubStreamNotificationSettings`](#c_clubsetclubstreamnotificationsettings) · [`SetCommunityID`](#c_clubsetcommunityid) · [`SetFavorite`](#c_clubsetfavorite) · [`SetSocialQueueingEnabled`](#c_clubsetsocialqueueingenabled) · [`ShouldAllowClubType`](#c_clubshouldallowclubtype) · [`UnfocusAllStreams`](#c_clubunfocusallstreams) · [`UnfocusMembers`](#c_clubunfocusmembers) · [`UnfocusStream`](#c_clubunfocusstream) · [`ValidateText`](#c_clubvalidatetext)

**Events:** [`AVATAR_LIST_UPDATED`](events-1.md#avatar_list_updated) · [`CLUB_ADDED`](events-1.md#club_added) · [`CLUB_ERROR`](events-1.md#club_error) · [`CLUB_INVITATIONS_RECEIVED_FOR_CLUB`](events-1.md#club_invitations_received_for_club) · [`CLUB_INVITATION_ADDED_FOR_SELF`](events-1.md#club_invitation_added_for_self) · [`CLUB_INVITATION_REMOVED_FOR_SELF`](events-1.md#club_invitation_removed_for_self) · [`CLUB_MEMBERS_UPDATED`](events-1.md#club_members_updated) · [`CLUB_MEMBER_ADDED`](events-1.md#club_member_added) · [`CLUB_MEMBER_PRESENCE_UPDATED`](events-1.md#club_member_presence_updated) · [`CLUB_MEMBER_REMOVED`](events-1.md#club_member_removed) · [`CLUB_MEMBER_ROLE_UPDATED`](events-1.md#club_member_role_updated) · [`CLUB_MEMBER_UPDATED`](events-1.md#club_member_updated) · [`CLUB_MESSAGE_ADDED`](events-1.md#club_message_added) · [`CLUB_MESSAGE_HISTORY_RECEIVED`](events-1.md#club_message_history_received) · [`CLUB_MESSAGE_UPDATED`](events-1.md#club_message_updated) · [`CLUB_REMOVED`](events-1.md#club_removed) · [`CLUB_REMOVED_MESSAGE`](events-1.md#club_removed_message) · [`CLUB_SELF_MEMBER_ROLE_UPDATED`](events-1.md#club_self_member_role_updated) · [`CLUB_STREAMS_LOADED`](events-1.md#club_streams_loaded) · [`CLUB_STREAM_ADDED`](events-1.md#club_stream_added) · [`CLUB_STREAM_REMOVED`](events-1.md#club_stream_removed) · [`CLUB_STREAM_SUBSCRIBED`](events-1.md#club_stream_subscribed) · [`CLUB_STREAM_UNSUBSCRIBED`](events-1.md#club_stream_unsubscribed) · [`CLUB_STREAM_UPDATED`](events-1.md#club_stream_updated) · [`CLUB_TICKETS_RECEIVED`](events-1.md#club_tickets_received) · [`CLUB_TICKET_CREATED`](events-1.md#club_ticket_created) · [`CLUB_TICKET_RECEIVED`](events-1.md#club_ticket_received) · [`CLUB_UPDATED`](events-1.md#club_updated) · [`INITIAL_CLUBS_LOADED`](events-2.md#initial_clubs_loaded) · [`STREAM_VIEW_MARKER_UPDATED`](events-2.md#stream_view_marker_updated)

**Types:** [`ClubInfo`](#clubinfo) · [`ClubInvitationCandidateInfo`](#clubinvitationcandidateinfo) · [`ClubInvitationInfo`](#clubinvitationinfo) · [`ClubLimits`](#clublimits) · [`ClubMemberInfo`](#clubmemberinfo) · [`ClubMessageIdentifier`](#clubmessageidentifier) · [`ClubMessageInfo`](#clubmessageinfo) · [`ClubMessageRange`](#clubmessagerange) · [`ClubPrivilegeInfo`](#clubprivilegeinfo) · [`ClubRoleInfo`](#clubroleinfo) · [`ClubSelfInvitationInfo`](#clubselfinvitationinfo) · [`ClubStreamInfo`](#clubstreaminfo) · [`ClubStreamNotificationSetting`](#clubstreamnotificationsetting) · [`ClubTicketInfo`](#clubticketinfo) · [`Enum.ClubActionType`](#enumclubactiontype) · [`Enum.ClubErrorType`](#enumcluberrortype) · [`Enum.ClubFieldType`](#enumclubfieldtype) · [`Enum.ClubInvitationCandidateStatus`](#enumclubinvitationcandidatestatus) · [`Enum.ClubMemberPresence`](#enumclubmemberpresence) · [`Enum.ClubRemovedReason`](#enumclubremovedreason) · [`Enum.ClubRestrictionReason`](#enumclubrestrictionreason) · [`Enum.ClubStreamNotificationFilter`](#enumclubstreamnotificationfilter) · [`Enum.ClubStreamType`](#enumclubstreamtype) · [`Enum.ClubType`](#enumclubtype)

## Functions

### C_Club.AcceptInvitation

```lua
C_Club.AcceptInvitation(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.AddClubStreamChatChannel

```lua
C_Club.AddClubStreamChatChannel(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.AdvanceStreamViewMarker

```lua
C_Club.AdvanceStreamViewMarker(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.AreMembersReady

```lua
membersReady = C_Club.AreMembersReady(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `membersReady` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.AssignMemberRole

```lua
C_Club.AssignMemberRole(clubId, memberId, roleId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `roleId` | [`ClubRoleIdentifier`](types.md#enumclubroleidentifier) |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.CanResolvePlayerLocationFromClubMessageData

```lua
canResolve = C_Club.CanResolvePlayerLocationFromClubMessageData(clubId, streamId, epoch, position)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `epoch` | `BigUInteger` |  |
| `position` | `BigUInteger` |  |

| Returns | Type | Notes |
|---|---|---|
| `canResolve` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.ClearAutoAdvanceStreamViewMarker

```lua
C_Club.ClearAutoAdvanceStreamViewMarker()
```

Flags: `RequiresClubsInitialized`

### C_Club.ClearClubPresenceSubscription

```lua
C_Club.ClearClubPresenceSubscription()
```

Flags: `RequiresClubsInitialized`

### C_Club.CompareBattleNetDisplayName

```lua
comparison = C_Club.CompareBattleNetDisplayName(clubId, lhsMemberId, rhsMemberId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `lhsMemberId` | `number` |  |
| `rhsMemberId` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `comparison` | `number` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.CreateClub

```lua
C_Club.CreateClub(name, shortName?, description, clubType, avatarId, isCrossFaction?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `shortName` | `string` | optional |
| `description` | `string` |  |
| `clubType` | [`ClubType`](#enumclubtype) | Valid types are BattleNet or Character |
| `avatarId` | `number` |  |
| `isCrossFaction` | `bool` | optional |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.CreateStream

```lua
C_Club.CreateStream(clubId, name, subject, leadersAndModeratorsOnly)
```

Check the canCreateStream privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `name` | `string` |  |
| `subject` | `string` |  |
| `leadersAndModeratorsOnly` | `bool` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.CreateTicket

```lua
C_Club.CreateTicket(clubId, allowedRedeemCount?, duration?, defaultStreamId?, isCrossFaction?)
```

Check canCreateTicket privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `allowedRedeemCount` | `number` | optional; Number of uses. nil means unlimited |
| `duration` | `number` | optional; Duration in seconds. nil never expires |
| `defaultStreamId` | `ClubStreamId` | optional |
| `isCrossFaction` | `bool` | optional |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.DeclineInvitation

```lua
C_Club.DeclineInvitation(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.DestroyClub

```lua
C_Club.DestroyClub(clubId)
```

Check the canDestroy privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.DestroyMessage

```lua
C_Club.DestroyMessage(clubId, streamId, messageId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.DestroyStream

```lua
C_Club.DestroyStream(clubId, streamId)
```

Check canDestroyStream privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.DestroyTicket

```lua
C_Club.DestroyTicket(clubId, ticketId)
```

Check canDestroyTicket privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `ticketId` | `string` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.DoesAnyCommunityHaveUnreadMessages

```lua
hasUnreadMessages = C_Club.DoesAnyCommunityHaveUnreadMessages()
```

| Returns | Type | Notes |
|---|---|---|
| `hasUnreadMessages` | `bool` |  |

Flags: `RequiresClubsInitialized`

### C_Club.DoesCommunityHaveMembersOfTheOppositeFaction

```lua
hasMembersOfOppositeFaction = C_Club.DoesCommunityHaveMembersOfTheOppositeFaction(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `hasMembersOfOppositeFaction` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.EditClub

```lua
C_Club.EditClub(clubId, name?, shortName?, description?, avatarId?, broadcast?, crossFaction?)
```

nil arguments will not change existing club data

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `name` | `string` | optional |
| `shortName` | `string` | optional |
| `description` | `string` | optional |
| `avatarId` | `number` | optional |
| `broadcast` | `string` | optional |
| `crossFaction` | `bool` | optional |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.EditMessage

```lua
C_Club.EditMessage(clubId, streamId, messageId, message)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `message` | `string` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.EditStream

```lua
C_Club.EditStream(clubId, streamId, name?, subject?, leadersAndModeratorsOnly?)
```

Check the canSetStreamName, canSetStreamSubject, canSetStreamAccess privileges. nil arguments will not change existing stream data.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `name` | `string` | optional |
| `subject` | `string` | optional |
| `leadersAndModeratorsOnly` | `bool` | optional |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.Flush

```lua
C_Club.Flush()
```

Flags: `RequiresClubsInitialized`

### C_Club.FocusCommunityStreams

```lua
C_Club.FocusCommunityStreams()
```

Flags: `RequiresClubsInitialized`

### C_Club.FocusMembers

```lua
C_Club.FocusMembers(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.FocusStream

```lua
focused = C_Club.FocusStream(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Returns | Type | Notes |
|---|---|---|
| `focused` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetAssignableRoles

```lua
assignableRoles = C_Club.GetAssignableRoles(clubId, memberId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

| Returns | Type | Notes |
|---|---|---|
| `assignableRoles` | `table`&lt;[`ClubRoleIdentifier`](types.md#enumclubroleidentifier)&gt; |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetAvatarIdList

```lua
avatarIds? = C_Club.GetAvatarIdList(clubType)
```

listen for AVATAR_LIST_UPDATED event. This can happen if we haven't downloaded the battle.net avatar list yet

| Argument | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#enumclubtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `avatarIds` | `table`&lt;`number`&gt; | nilable |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubCapacity

```lua
capacity = C_Club.GetClubCapacity()
```

| Returns | Type | Notes |
|---|---|---|
| `capacity` | `number` |  |

Flags: `RequiresClubsInitialized`

### C_Club.GetClubInfo

```lua
info? = C_Club.GetClubInfo(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ClubInfo`](#clubinfo) | nilable |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubLimits

```lua
clubLimits = C_Club.GetClubLimits(clubType)
```

| Argument | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#enumclubtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `clubLimits` | [`ClubLimits`](#clublimits) |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubMembers

```lua
members = C_Club.GetClubMembers(clubId, streamId?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` | optional |

| Returns | Type | Notes |
|---|---|---|
| `members` | `table`&lt;`ClubMemberOpaqueId`&gt; |  |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubPrivileges

```lua
privilegeInfo = C_Club.GetClubPrivileges(clubId)
```

The privileges for the logged in user for this club

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `privilegeInfo` | [`ClubPrivilegeInfo`](#clubprivilegeinfo) |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetClubStreamNotificationSettings

```lua
settings = C_Club.GetClubStreamNotificationSettings(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `settings` | `table`&lt;[`ClubStreamNotificationSetting`](#clubstreamnotificationsetting)&gt; |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetCommunityNameResultText

```lua
errorCode? = C_Club.GetCommunityNameResultText(result)
```

| Argument | Type | Notes |
|---|---|---|
| `result` | [`ValidateNameResult`](types-2.md#enumvalidatenameresult) |  |

| Returns | Type | Notes |
|---|---|---|
| `errorCode` | `cstring` | nilable |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetGuildClubId

```lua
guildClubId? = C_Club.GetGuildClubId()
```

| Returns | Type | Notes |
|---|---|---|
| `guildClubId` | `ClubId` | nilable |

Flags: `RequiresClubsInitialized`

### C_Club.GetInfoFromLastCommunityChatLine

```lua
messageInfo, clubId, streamId, clubType = C_Club.GetInfoFromLastCommunityChatLine()
```

| Returns | Type | Notes |
|---|---|---|
| `messageInfo` | [`ClubMessageInfo`](#clubmessageinfo) |  |
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `clubType` | [`ClubType`](#enumclubtype) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `RequiresClubsInitialized`

### C_Club.GetInvitationCandidates

```lua
candidates = C_Club.GetInvitationCandidates(filter?, maxResults?, cursorPosition?, allowFullMatch?, clubId)
```

Returns a list of players that you can send a request to a Battle.net club. Returns an empty list for Character based clubs

| Argument | Type | Notes |
|---|---|---|
| `filter` | `string` | optional |
| `maxResults` | `number` | optional |
| `cursorPosition` | `number` | optional |
| `allowFullMatch` | `bool` | optional |
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `candidates` | `table`&lt;[`ClubInvitationCandidateInfo`](#clubinvitationcandidateinfo)&gt; |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetInvitationInfo

```lua
invitation? = C_Club.GetInvitationInfo(clubId)
```

Get info about a specific club the active player has been invited to.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `invitation` | [`ClubSelfInvitationInfo`](#clubselfinvitationinfo) | nilable |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetInvitationsForClub

```lua
invitations = C_Club.GetInvitationsForClub(clubId)
```

Get the pending invitations for this club. Call RequestInvitationsForClub() to retrieve invitations from server.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `invitations` | `table`&lt;[`ClubInvitationInfo`](#clubinvitationinfo)&gt; |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetInvitationsForSelf

```lua
invitations = C_Club.GetInvitationsForSelf()
```

These are the clubs the active player has been invited to.

| Returns | Type | Notes |
|---|---|---|
| `invitations` | `table`&lt;[`ClubSelfInvitationInfo`](#clubselfinvitationinfo)&gt; |  |

Flags: `RequiresClubsInitialized`

### C_Club.GetLastTicketResponse

```lua
error, info?, showError = C_Club.GetLastTicketResponse(ticket)
```

| Argument | Type | Notes |
|---|---|---|
| `ticket` | `string` |  |

| Returns | Type | Notes |
|---|---|---|
| `error` | [`ClubErrorType`](#enumcluberrortype) |  |
| `info` | [`ClubInfo`](#clubinfo) | nilable |
| `showError` | `bool` |  |

Flags: `MayReturnNothing` `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMemberInfo

```lua
info? = C_Club.GetMemberInfo(clubId, memberId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ClubMemberInfo`](#clubmemberinfo) | nilable |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMemberInfoForSelf

```lua
info? = C_Club.GetMemberInfoForSelf(clubId)
```

Info for the logged in user for this club

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `info` | [`ClubMemberInfo`](#clubmemberinfo) | nilable |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMessageInfo

```lua
message? = C_Club.GetMessageInfo(clubId, streamId, messageId)
```

Get info about a particular message.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

| Returns | Type | Notes |
|---|---|---|
| `message` | [`ClubMessageInfo`](#clubmessageinfo) | nilable |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMessageRanges

```lua
ranges = C_Club.GetMessageRanges(clubId, streamId)
```

Get the ranges of the messages currently downloaded.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Returns | Type | Notes |
|---|---|---|
| `ranges` | `table`&lt;[`ClubMessageRange`](#clubmessagerange)&gt; |  |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMessagesBefore

```lua
messages = C_Club.GetMessagesBefore(clubId, streamId, newest, count)
```

Get downloaded messages before (and including) the specified messageId limited by count. These are filtered by ignored players

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `newest` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `count` | `number` |  |

| Returns | Type | Notes |
|---|---|---|
| `messages` | `table`&lt;[`ClubMessageInfo`](#clubmessageinfo)&gt; |  |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetMessagesInRange

```lua
messages = C_Club.GetMessagesInRange(clubId, streamId, oldest, newest)
```

Get downloaded messages in the given range. These are filtered by ignored players

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `oldest` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `newest` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

| Returns | Type | Notes |
|---|---|---|
| `messages` | `table`&lt;[`ClubMessageInfo`](#clubmessageinfo)&gt; |  |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetStreamInfo

```lua
streamInfo? = C_Club.GetStreamInfo(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Returns | Type | Notes |
|---|---|---|
| `streamInfo` | [`ClubStreamInfo`](#clubstreaminfo) | nilable |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetStreams

```lua
streams = C_Club.GetStreams(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `streams` | `table`&lt;[`ClubStreamInfo`](#clubstreaminfo)&gt; |  |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetStreamViewMarker

```lua
lastReadTime? = C_Club.GetStreamViewMarker(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Returns | Type | Notes |
|---|---|---|
| `lastReadTime` | `BigUInteger` | nilable; nil if stream view is at current |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.GetSubscribedClubs

```lua
clubs = C_Club.GetSubscribedClubs()
```

| Returns | Type | Notes |
|---|---|---|
| `clubs` | `table`&lt;[`ClubInfo`](#clubinfo)&gt; |  |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized`

### C_Club.GetTickets

```lua
tickets = C_Club.GetTickets(clubId)
```

Get the existing tickets for this club. Call RequestTickets() to retrieve tickets from server.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `tickets` | `table`&lt;[`ClubTicketInfo`](#clubticketinfo)&gt; |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.IsAccountMuted

```lua
accountMuted = C_Club.IsAccountMuted(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `accountMuted` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.IsBeginningOfStream

```lua
isBeginningOfStream = C_Club.IsBeginningOfStream(clubId, streamId, messageId)
```

Returns whether the given message is the first message in the stream, taking into account ignored messages

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

| Returns | Type | Notes |
|---|---|---|
| `isBeginningOfStream` | `bool` |  |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.IsEnabled

```lua
clubsEnabled = C_Club.IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `clubsEnabled` | `bool` |  |

Flags: `RequiresClubsInitialized`

### C_Club.IsRestricted

```lua
restrictionReason = C_Club.IsRestricted()
```

| Returns | Type | Notes |
|---|---|---|
| `restrictionReason` | [`ClubRestrictionReason`](#enumclubrestrictionreason) |  |

Flags: `RequiresClubsInitialized`

### C_Club.IsSubscribedToStream

```lua
subscribed = C_Club.IsSubscribedToStream(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Returns | Type | Notes |
|---|---|---|
| `subscribed` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.KickMember

```lua
C_Club.KickMember(clubId, memberId)
```

Check kickableRoleIds privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.LeaveClub

```lua
C_Club.LeaveClub(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.RedeemTicket

```lua
C_Club.RedeemTicket(ticketId)
```

| Argument | Type | Notes |
|---|---|---|
| `ticketId` | `string` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.RequestInvitationsForClub

```lua
C_Club.RequestInvitationsForClub(clubId)
```

Request invitations for this club from server. Check canGetInvitation privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.RequestMoreMessagesBefore

```lua
alreadyHasMessages = C_Club.RequestMoreMessagesBefore(clubId, streamId, messageId?, count?)
```

Call this when the user scrolls near the top of the message view, and more need to be displayed. The history will be downloaded backwards (newest to oldest).

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) | optional |
| `count` | `number` | optional |

| Returns | Type | Notes |
|---|---|---|
| `alreadyHasMessages` | `bool` |  |

Flags: `SecretInChatMessagingLockdown` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.RequestTicket

```lua
C_Club.RequestTicket(ticketId)
```

| Argument | Type | Notes |
|---|---|---|
| `ticketId` | `string` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.RequestTickets

```lua
C_Club.RequestTickets(clubId)
```

Request tickets from server. Check canGetTicket privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.RevokeInvitation

```lua
C_Club.RevokeInvitation(clubId, memberId)
```

Check canRevokeOwnInvitation or canRevokeOtherInvitation

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SendBattleTagFriendRequest

```lua
C_Club.SendBattleTagFriendRequest(guildClubId, memberId)
```

| Argument | Type | Notes |
|---|---|---|
| `guildClubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SendCharacterInvitation

```lua
C_Club.SendCharacterInvitation(clubId, character)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `character` | `string` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SendInvitation

```lua
C_Club.SendInvitation(clubId, memberId)
```

Check the canSendInvitation privilege.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SendMessage

```lua
C_Club.SendMessage(clubId, streamId, message)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |
| `message` | `string` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SendTitleFriendRequest

```lua
C_Club.SendTitleFriendRequest(guildClubId, memberId)
```

| Argument | Type | Notes |
|---|---|---|
| `guildClubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SetAutoAdvanceStreamViewMarker

```lua
C_Club.SetAutoAdvanceStreamViewMarker(clubId, streamId)
```

Only one stream can be set for auto-advance at a time. Focused streams will have their view times advanced automatically.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SetAvatarTexture

```lua
C_Club.SetAvatarTexture(texture, avatarId, clubType)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `avatarId` | `number` |  |
| `clubType` | [`ClubType`](#enumclubtype) |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SetClubMemberNote

```lua
C_Club.SetClubMemberNote(clubId, memberId, note)
```

Check the canSetOwnMemberNote and canSetOtherMemberNote privileges.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `memberId` | `ClubMemberOpaqueId` |  |
| `note` | `string` |  |

Flags: `HasRestrictions` `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SetClubPresenceSubscription

```lua
C_Club.SetClubPresenceSubscription(clubId)
```

You can only be subscribed to 0 or 1 clubs for presence.  Subscribing to a new club automatically unsuscribes you to existing subscription.

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SetClubStreamNotificationSettings

```lua
C_Club.SetClubStreamNotificationSettings(clubId, settings)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `settings` | `table`&lt;[`ClubStreamNotificationSetting`](#clubstreamnotificationsetting)&gt; |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SetCommunityID

```lua
C_Club.SetCommunityID(communityID)
```

| Argument | Type | Notes |
|---|---|---|
| `communityID` | `BigUInteger` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SetFavorite

```lua
C_Club.SetFavorite(clubId, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `isFavorite` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.SetSocialQueueingEnabled

```lua
C_Club.SetSocialQueueingEnabled(clubId, enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `enabled` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.ShouldAllowClubType

```lua
clubTypeIsAllowed = C_Club.ShouldAllowClubType(clubType)
```

| Argument | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#enumclubtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `clubTypeIsAllowed` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.UnfocusAllStreams

```lua
C_Club.UnfocusAllStreams(unsubscribe)
```

| Argument | Type | Notes |
|---|---|---|
| `unsubscribe` | `bool` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.UnfocusMembers

```lua
C_Club.UnfocusMembers(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.UnfocusStream

```lua
C_Club.UnfocusStream(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

### C_Club.ValidateText

```lua
result = C_Club.ValidateText(clubType, text, clubFieldType)
```

| Argument | Type | Notes |
|---|---|---|
| `clubType` | [`ClubType`](#enumclubtype) |  |
| `text` | `string` |  |
| `clubFieldType` | [`ClubFieldType`](#enumclubfieldtype) |  |

| Returns | Type | Notes |
|---|---|---|
| `result` | [`ValidateNameResult`](types-2.md#enumvalidatenameresult) |  |

Flags: `RequiresClubsInitialized` `SecretArguments=AllowedWhenUntainted`

## Types

### ClubInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` | `NeverSecret` |
| `name` | `string` |  |
| `shortName` | `string` | nilable |
| `description` | `string` |  |
| `broadcast` | `string` |  |
| `clubType` | [`ClubType`](#enumclubtype) | `NeverSecret` |
| `avatarId` | `number` |  |
| `memberCount` | `number` | nilable; `NeverSecret` |
| `favoriteTimeStamp` | `BigUInteger` | nilable |
| `joinTime` | `BigUInteger` | nilable |
| `socialQueueingEnabled` | `bool` | nilable |
| `crossFaction` | `bool` | nilable |

### ClubInvitationCandidateInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `memberId` | `ClubMemberOpaqueId` |  |
| `name` | `string` |  |
| `priority` | `luaIndex` |  |
| `status` | [`ClubInvitationCandidateStatus`](#enumclubinvitationcandidatestatus) |  |

### ClubInvitationInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `invitationId` | `ClubInvitationId` |  |
| `isMyInvitation` | `bool` |  |
| `invitee` | [`ClubMemberInfo`](#clubmemberinfo) |  |

### ClubLimits

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `maximumNumberOfStreams` | `number` |  |

### ClubMemberInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `isSelf` | `bool` | `NeverSecret` |
| `memberId` | `ClubMemberOpaqueId` |  |
| `name` | `string` | nilable; name may be encoded as a Kstring |
| `role` | [`ClubRoleIdentifier`](types.md#enumclubroleidentifier) | nilable |
| `presence` | [`ClubMemberPresence`](#enumclubmemberpresence) |  |
| `clubType` | [`ClubType`](#enumclubtype) | nilable |
| `guid` | `WOWGUID` | nilable |
| `bnetAccountId` | `number` | nilable |
| `memberNote` | `string` | nilable |
| `officerNote` | `string` | nilable |
| `classID` | `number` | nilable |
| `race` | `number` | nilable |
| `level` | `number` | nilable |
| `zone` | `string` | nilable |
| `achievementPoints` | `number` | nilable |
| `profession1ID` | `number` | nilable |
| `profession1Rank` | `number` | nilable |
| `profession1Name` | `string` | nilable |
| `profession2ID` | `number` | nilable |
| `profession2Rank` | `number` | nilable |
| `profession2Name` | `string` | nilable |
| `lastOnlineYear` | `number` | nilable |
| `lastOnlineMonth` | `number` | nilable |
| `lastOnlineDay` | `number` | nilable |
| `lastOnlineHour` | `number` | nilable |
| `guildRank` | `string` | nilable |
| `guildRankOrder` | `luaIndex` | nilable |
| `isRemoteChat` | `bool` | nilable |
| `overallDungeonScore` | `number` | nilable |
| `faction` | [`PvPFaction`](types.md#enumpvpfaction) | nilable; `NeverSecret` |
| `timerunningSeasonID` | `number` | nilable |
| `discordInfo` | [`DiscordChatInfo`](types.md#discordchatinfo) | nilable |

### ClubMessageIdentifier

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `epoch` | `BigUInteger` | number of microseconds since the UNIX epoch. |
| `position` | `BigUInteger` | sort order for messages at the same time |

### ClubMessageInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `messageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `content` | `kstringClubMessage` |  |
| `author` | [`ClubMemberInfo`](#clubmemberinfo) |  |
| `destroyer` | [`ClubMemberInfo`](#clubmemberinfo) | nilable; May be nil even if the message has been destroyed |
| `destroyed` | `bool` |  |
| `edited` | `bool` |  |

### ClubMessageRange

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `oldestMessageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |
| `newestMessageId` | [`ClubMessageIdentifier`](#clubmessageidentifier) |  |

### ClubPrivilegeInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `canDestroy` | `bool` |  |
| `canSetAttribute` | `bool` |  |
| `canSetName` | `bool` |  |
| `canSetDescription` | `bool` |  |
| `canSetAvatar` | `bool` |  |
| `canSetBroadcast` | `bool` |  |
| `canSetPrivacyLevel` | `bool` |  |
| `canSetOwnMemberAttribute` | `bool` |  |
| `canSetOtherMemberAttribute` | `bool` |  |
| `canSetOwnMemberNote` | `bool` |  |
| `canSetOtherMemberNote` | `bool` |  |
| `canSetOwnVoiceState` | `bool` |  |
| `canSetOwnPresenceLevel` | `bool` |  |
| `canUseVoice` | `bool` |  |
| `canVoiceMuteMemberForAll` | `bool` |  |
| `canGetInvitation` | `bool` |  |
| `canSendInvitation` | `bool` |  |
| `canSendGuestInvitation` | `bool` |  |
| `canRevokeOwnInvitation` | `bool` |  |
| `canRevokeOtherInvitation` | `bool` |  |
| `canGetBan` | `bool` |  |
| `canGetSuggestion` | `bool` |  |
| `canSuggestMember` | `bool` |  |
| `canGetTicket` | `bool` |  |
| `canCreateTicket` | `bool` |  |
| `canDestroyTicket` | `bool` |  |
| `canAddBan` | `bool` |  |
| `canRemoveBan` | `bool` |  |
| `canCreateStream` | `bool` |  |
| `canDestroyStream` | `bool` |  |
| `canSetStreamPosition` | `bool` |  |
| `canSetStreamAttribute` | `bool` |  |
| `canSetStreamName` | `bool` |  |
| `canSetStreamSubject` | `bool` |  |
| `canSetStreamAccess` | `bool` |  |
| `canSetStreamVoiceLevel` | `bool` |  |
| `canCreateMessage` | `bool` |  |
| `canDestroyOwnMessage` | `bool` |  |
| `canDestroyOtherMessage` | `bool` |  |
| `canEditOwnMessage` | `bool` |  |
| `canPinMessage` | `bool` |  |
| `kickableRoleIds` | `table`&lt;`number`&gt; | Roles that can be kicked and banned |

### ClubRoleInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `roleId` | `number` |  |
| `name` | `string` |  |
| `required` | `bool` | At least one user must be in this role |
| `unique` | `bool` | At most one user can be in this role |

### ClubSelfInvitationInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `invitationId` | `ClubInvitationId` |  |
| `club` | [`ClubInfo`](#clubinfo) |  |
| `inviter` | [`ClubMemberInfo`](#clubmemberinfo) |  |
| `leaders` | `table`&lt;[`ClubMemberInfo`](#clubmemberinfo)&gt; |  |

### ClubStreamInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `streamId` | `ClubStreamId` |  |
| `name` | `string` |  |
| `subject` | `string` |  |
| `leadersAndModeratorsOnly` | `bool` |  |
| `streamType` | [`ClubStreamType`](#enumclubstreamtype) | `NeverSecret` |
| `creationTime` | `BigUInteger` |  |

### ClubStreamNotificationSetting

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `streamId` | `ClubStreamId` |  |
| `filter` | [`ClubStreamNotificationFilter`](#enumclubstreamnotificationfilter) |  |

### ClubTicketInfo

Structure · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `ticketId` | `string` |  |
| `allowedRedeemCount` | `number` |  |
| `currentRedeemCount` | `number` |  |
| `creationTime` | `BigUInteger` | Creation time in microseconds since the UNIX epoch. |
| `expirationTime` | `BigUInteger` | Expiration time in microseconds since the UNIX epoch. |
| `defaultStreamId` | `ClubStreamId` | nilable |
| `creator` | [`ClubMemberInfo`](#clubmemberinfo) |  |

### Enum.ClubActionType

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ErrorClubActionSubscribe` | `0` |  |
| `ErrorClubActionCreate` | `1` |  |
| `ErrorClubActionEdit` | `2` |  |
| `ErrorClubActionDestroy` | `3` |  |
| `ErrorClubActionLeave` | `4` |  |
| `ErrorClubActionCreateTicket` | `5` |  |
| `ErrorClubActionDestroyTicket` | `6` |  |
| `ErrorClubActionRedeemTicket` | `7` |  |
| `ErrorClubActionGetTicket` | `8` |  |
| `ErrorClubActionGetTickets` | `9` |  |
| `ErrorClubActionGetBans` | `10` |  |
| `ErrorClubActionGetInvitations` | `11` |  |
| `ErrorClubActionRevokeInvitation` | `12` |  |
| `ErrorClubActionAcceptInvitation` | `13` |  |
| `ErrorClubActionDeclineInvitation` | `14` |  |
| `ErrorClubActionCreateStream` | `15` |  |
| `ErrorClubActionEditStream` | `16` |  |
| `ErrorClubActionDestroyStream` | `17` |  |
| `ErrorClubActionInviteMember` | `18` |  |
| `ErrorClubActionEditMember` | `19` |  |
| `ErrorClubActionEditMemberNote` | `20` |  |
| `ErrorClubActionKickMember` | `21` |  |
| `ErrorClubActionAddBan` | `22` |  |
| `ErrorClubActionRemoveBan` | `23` |  |
| `ErrorClubActionCreateMessage` | `24` |  |
| `ErrorClubActionEditMessage` | `25` |  |
| `ErrorClubActionDestroyMessage` | `26` |  |

NumValues 27, MinValue 0, MaxValue 26

### Enum.ClubErrorType

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ErrorCommunitiesNone` | `0` |  |
| `ErrorCommunitiesUnknown` | `1` |  |
| `ErrorCommunitiesNeutralFaction` | `2` |  |
| `ErrorCommunitiesUnknownRealm` | `3` |  |
| `ErrorCommunitiesBadTarget` | `4` |  |
| `ErrorCommunitiesWrongFaction` | `5` |  |
| `ErrorCommunitiesRestricted` | `6` |  |
| `ErrorCommunitiesIgnored` | `7` |  |
| `ErrorCommunitiesGuild` | `8` |  |
| `ErrorCommunitiesWrongRegion` | `9` |  |
| `ErrorCommunitiesUnknownTicket` | `10` |  |
| `ErrorCommunitiesMissingShortName` | `11` |  |
| `ErrorCommunitiesProfanity` | `12` |  |
| `ErrorCommunitiesTrial` | `13` |  |
| `ErrorCommunitiesVeteranTrial` | `14` |  |
| `ErrorCommunitiesChatMute` | `15` |  |
| `ErrorClubFull` | `16` |  |
| `ErrorClubNoClub` | `17` |  |
| `ErrorClubNotMember` | `18` |  |
| `ErrorClubAlreadyMember` | `19` |  |
| `ErrorClubNoSuchMember` | `20` |  |
| `ErrorClubNoSuchInvitation` | `21` |  |
| `ErrorClubInvitationAlreadyExists` | `22` |  |
| `ErrorClubInvalidRoleID` | `23` |  |
| `ErrorClubInsufficientPrivileges` | `24` |  |
| `ErrorClubTooManyClubsJoined` | `25` |  |
| `ErrorClubVoiceFull` | `26` |  |
| `ErrorClubStreamNoStream` | `27` |  |
| `ErrorClubStreamInvalidName` | `28` |  |
| `ErrorClubStreamCountAtMin` | `29` |  |
| `ErrorClubStreamCountAtMax` | `30` |  |
| `ErrorClubMemberHasRequiredRole` | `31` |  |
| `ErrorClubSentInvitationCountAtMax` | `32` |  |
| `ErrorClubReceivedInvitationCountAtMax` | `33` |  |
| `ErrorClubTargetIsBanned` | `34` |  |
| `ErrorClubBanAlreadyExists` | `35` |  |
| `ErrorClubBanCountAtMax` | `36` |  |
| `ErrorClubTicketCountAtMax` | `37` |  |
| `ErrorClubTicketNoSuchTicket` | `38` |  |
| `ErrorClubTicketHasConsumedAllowedRedeemCount` | `39` |  |
| `ErrorClubDoesntAllowCrossFaction` | `40` |  |
| `ErrorClubEditHasCrossFactionMembers` | `41` |  |

NumValues 42, MinValue 0, MaxValue 41

### Enum.ClubFieldType

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `ClubName` | `0` |  |
| `ClubShortName` | `1` |  |
| `ClubDescription` | `2` |  |
| `ClubBroadcast` | `3` |  |
| `ClubStreamName` | `4` |  |
| `ClubStreamSubject` | `5` |  |
| `NumTypes` | `6` |  |

NumValues 7, MinValue 0, MaxValue 6

### Enum.ClubInvitationCandidateStatus

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Available` | `0` |  |
| `InvitePending` | `1` |  |
| `AlreadyMember` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ClubMemberPresence

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unknown` | `0` |  |
| `Online` | `1` |  |
| `OnlineMobile` | `2` |  |
| `Offline` | `3` |  |
| `Away` | `4` |  |
| `Busy` | `5` |  |

NumValues 6, MinValue 0, MaxValue 5

### Enum.ClubRemovedReason

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Banned` | `1` |  |
| `Removed` | `2` |  |
| `ClubDestroyed` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3

### Enum.ClubRestrictionReason

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Unavailable` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.ClubStreamNotificationFilter

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `None` | `0` |  |
| `Mention` | `1` |  |
| `All` | `2` |  |

NumValues 3, MinValue 0, MaxValue 2

### Enum.ClubStreamType

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `General` | `0` |  |
| `Guild` | `1` |  |
| `Officer` | `2` |  |
| `Discord` | `3` |  |
| `Other` | `4` |  |

NumValues 5, MinValue 0, MaxValue 4

### Enum.ClubType

Enumeration · from [Club](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/ClubDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `BattleNet` | `0` |  |
| `Character` | `1` |  |
| `Guild` | `2` |  |
| `Other` | `3` |  |

NumValues 4, MinValue 0, MaxValue 3
