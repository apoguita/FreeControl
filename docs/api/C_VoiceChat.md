# C_VoiceChat

[API index](README.md)

Namespace · 82 functions on WoW Forever, 82 documented by Blizzard

Blizzard system [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

**Functions:** [`ActivateChannel`](#c_voicechatactivatechannel) · [`ActivateChannelTranscription`](#c_voicechatactivatechanneltranscription) · [`BeginLocalCapture`](#c_voicechatbeginlocalcapture) · [`CanAccessSettings`](#c_voicechatcanaccesssettings) · [`CanPlayerUseVoiceChat`](#c_voicechatcanplayerusevoicechat) · [`CreateChannel`](#c_voicechatcreatechannel) · [`DeactivateChannel`](#c_voicechatdeactivatechannel) · [`DeactivateChannelTranscription`](#c_voicechatdeactivatechanneltranscription) · [`EndLocalCapture`](#c_voicechatendlocalcapture) · [`GetActiveChannelID`](#c_voicechatgetactivechannelid) · [`GetActiveChannelType`](#c_voicechatgetactivechanneltype) · [`GetActiveVoiceProviderID`](#c_voicechatgetactivevoiceproviderid) · [`GetAvailableInputDevices`](#c_voicechatgetavailableinputdevices) · [`GetAvailableOutputDevices`](#c_voicechatgetavailableoutputdevices) · [`GetChannel`](#c_voicechatgetchannel) · [`GetChannelForChannelType`](#c_voicechatgetchannelforchanneltype) · [`GetChannelForCommunityStream`](#c_voicechatgetchannelforcommunitystream) · [`GetCommunicationMode`](#c_voicechatgetcommunicationmode) · [`GetCurrentVoiceChatConnectionStatusCode`](#c_voicechatgetcurrentvoicechatconnectionstatuscode) · [`GetInputVolume`](#c_voicechatgetinputvolume) · [`GetJoinClubVoiceChannelError`](#c_voicechatgetjoinclubvoicechannelerror) · [`GetLocalPlayerActiveChannelMemberInfo`](#c_voicechatgetlocalplayeractivechannelmemberinfo) · [`GetLocalPlayerMemberID`](#c_voicechatgetlocalplayermemberid) · [`GetMasterVolumeScale`](#c_voicechatgetmastervolumescale) · [`GetMemberGUID`](#c_voicechatgetmemberguid) · [`GetMemberID`](#c_voicechatgetmemberid) · [`GetMemberInfo`](#c_voicechatgetmemberinfo) · [`GetMemberName`](#c_voicechatgetmembername) · [`GetMemberVolume`](#c_voicechatgetmembervolume) · [`GetOutputVolume`](#c_voicechatgetoutputvolume) · [`GetProcesses`](#c_voicechatgetprocesses) · [`GetPTTButtonPressedState`](#c_voicechatgetpttbuttonpressedstate) · [`GetPushToTalkBinding`](#c_voicechatgetpushtotalkbinding) · [`GetRemoteTtsVoices`](#c_voicechatgetremotettsvoices) · [`GetTtsVoices`](#c_voicechatgetttsvoices) · [`GetVADSensitivity`](#c_voicechatgetvadsensitivity) · [`IsChannelJoinPending`](#c_voicechatischanneljoinpending) · [`IsDeafened`](#c_voicechatisdeafened) · [`IsEnabled`](#c_voicechatisenabled) · [`IsLoggedIn`](#c_voicechatisloggedin) · [`IsMemberLocalPlayer`](#c_voicechatismemberlocalplayer) · [`IsMemberMuted`](#c_voicechatismembermuted) · [`IsMemberMutedForAll`](#c_voicechatismembermutedforall) · [`IsMemberSilenced`](#c_voicechatismembersilenced) · [`IsMuted`](#c_voicechatismuted) · [`IsParentalDisabled`](#c_voicechatisparentaldisabled) · [`IsParentalMuted`](#c_voicechatisparentalmuted) · [`IsPlayerUsingVoice`](#c_voicechatisplayerusingvoice) · [`IsSilenced`](#c_voicechatissilenced) · [`IsSpeakForMeActive`](#c_voicechatisspeakformeactive) · [`IsSpeakForMeAllowed`](#c_voicechatisspeakformeallowed) · [`IsTranscribing`](#c_voicechatistranscribing) · [`IsTranscriptionAllowed`](#c_voicechatistranscriptionallowed) · [`IsVoiceChatConnected`](#c_voicechatisvoicechatconnected) · [`LeaveChannel`](#c_voicechatleavechannel) · [`Login`](#c_voicechatlogin) · [`Logout`](#c_voicechatlogout) · [`MarkChannelsDiscovered`](#c_voicechatmarkchannelsdiscovered) · [`RequestJoinAndActivateCommunityStreamChannel`](#c_voicechatrequestjoinandactivatecommunitystreamchannel) · [`RequestJoinChannelByChannelType`](#c_voicechatrequestjoinchannelbychanneltype) · [`RestoreActiveVoiceProvider`](#c_voicechatrestoreactivevoiceprovider) · [`SetActiveVoiceProvider`](#c_voicechatsetactivevoiceprovider) · [`SetCommunicationMode`](#c_voicechatsetcommunicationmode) · [`SetDeafened`](#c_voicechatsetdeafened) · [`SetInputDevice`](#c_voicechatsetinputdevice) · [`SetInputVolume`](#c_voicechatsetinputvolume) · [`SetMasterVolumeScale`](#c_voicechatsetmastervolumescale) · [`SetMemberMuted`](#c_voicechatsetmembermuted) · [`SetMemberVolume`](#c_voicechatsetmembervolume) · [`SetMuted`](#c_voicechatsetmuted) · [`SetOutputDevice`](#c_voicechatsetoutputdevice) · [`SetOutputVolume`](#c_voicechatsetoutputvolume) · [`SetPortraitTexture`](#c_voicechatsetportraittexture) · [`SetPushToTalkBinding`](#c_voicechatsetpushtotalkbinding) · [`SetVADSensitivity`](#c_voicechatsetvadsensitivity) · [`ShouldDiscoverChannels`](#c_voicechatshoulddiscoverchannels) · [`SpeakRemoteTextSample`](#c_voicechatspeakremotetextsample) · [`SpeakText`](#c_voicechatspeaktext) · [`StopSpeakingText`](#c_voicechatstopspeakingtext) · [`ToggleDeafened`](#c_voicechattoggledeafened) · [`ToggleMemberMuted`](#c_voicechattogglemembermuted) · [`ToggleMuted`](#c_voicechattogglemuted)

**Events:** [`VOICE_CHAT_ACTIVE_INPUT_DEVICE_UPDATED`](events-2.md#voice_chat_active_input_device_updated) · [`VOICE_CHAT_ACTIVE_OUTPUT_DEVICE_UPDATED`](events-2.md#voice_chat_active_output_device_updated) · [`VOICE_CHAT_ACTIVE_VOICE_PROVIDER_CHANGED`](events-2.md#voice_chat_active_voice_provider_changed) · [`VOICE_CHAT_AUDIO_CAPTURE_ENERGY`](events-2.md#voice_chat_audio_capture_energy) · [`VOICE_CHAT_AUDIO_CAPTURE_STARTED`](events-2.md#voice_chat_audio_capture_started) · [`VOICE_CHAT_AUDIO_CAPTURE_STOPPED`](events-2.md#voice_chat_audio_capture_stopped) · [`VOICE_CHAT_CHANNEL_ACTIVATED`](events-2.md#voice_chat_channel_activated) · [`VOICE_CHAT_CHANNEL_DEACTIVATED`](events-2.md#voice_chat_channel_deactivated) · [`VOICE_CHAT_CHANNEL_DISPLAY_NAME_CHANGED`](events-2.md#voice_chat_channel_display_name_changed) · [`VOICE_CHAT_CHANNEL_JOINED`](events-2.md#voice_chat_channel_joined) · [`VOICE_CHAT_CHANNEL_MEMBER_ACTIVE_STATE_CHANGED`](events-2.md#voice_chat_channel_member_active_state_changed) · [`VOICE_CHAT_CHANNEL_MEMBER_ADDED`](events-2.md#voice_chat_channel_member_added) · [`VOICE_CHAT_CHANNEL_MEMBER_ENERGY_CHANGED`](events-2.md#voice_chat_channel_member_energy_changed) · [`VOICE_CHAT_CHANNEL_MEMBER_GUID_UPDATED`](events-2.md#voice_chat_channel_member_guid_updated) · [`VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ALL_CHANGED`](events-2.md#voice_chat_channel_member_mute_for_all_changed) · [`VOICE_CHAT_CHANNEL_MEMBER_MUTE_FOR_ME_CHANGED`](events-2.md#voice_chat_channel_member_mute_for_me_changed) · [`VOICE_CHAT_CHANNEL_MEMBER_REMOVED`](events-2.md#voice_chat_channel_member_removed) · [`VOICE_CHAT_CHANNEL_MEMBER_SILENCED_CHANGED`](events-2.md#voice_chat_channel_member_silenced_changed) · [`VOICE_CHAT_CHANNEL_MEMBER_SPEAKING_STATE_CHANGED`](events-2.md#voice_chat_channel_member_speaking_state_changed) · [`VOICE_CHAT_CHANNEL_MEMBER_STT_MESSAGE`](events-2.md#voice_chat_channel_member_stt_message) · [`VOICE_CHAT_CHANNEL_MEMBER_VOLUME_CHANGED`](events-2.md#voice_chat_channel_member_volume_changed) · [`VOICE_CHAT_CHANNEL_MUTE_STATE_CHANGED`](events-2.md#voice_chat_channel_mute_state_changed) · [`VOICE_CHAT_CHANNEL_PTT_CHANGED`](events-2.md#voice_chat_channel_ptt_changed) · [`VOICE_CHAT_CHANNEL_REMOVED`](events-2.md#voice_chat_channel_removed) · [`VOICE_CHAT_CHANNEL_TRANSCRIBING_CHANGED`](events-2.md#voice_chat_channel_transcribing_changed) · [`VOICE_CHAT_CHANNEL_TRANSMIT_CHANGED`](events-2.md#voice_chat_channel_transmit_changed) · [`VOICE_CHAT_CHANNEL_VOLUME_CHANGED`](events-2.md#voice_chat_channel_volume_changed) · [`VOICE_CHAT_COMMUNICATION_MODE_CHANGED`](events-2.md#voice_chat_communication_mode_changed) · [`VOICE_CHAT_CONNECTION_SUCCESS`](events-2.md#voice_chat_connection_success) · [`VOICE_CHAT_DEAFENED_CHANGED`](events-2.md#voice_chat_deafened_changed) · [`VOICE_CHAT_DISCORD_SETTINGS_UPDATED`](events-2.md#voice_chat_discord_settings_updated) · [`VOICE_CHAT_ERROR`](events-2.md#voice_chat_error) · [`VOICE_CHAT_INPUT_DEVICES_UPDATED`](events-2.md#voice_chat_input_devices_updated) · [`VOICE_CHAT_LOGIN`](events-2.md#voice_chat_login) · [`VOICE_CHAT_LOGOUT`](events-2.md#voice_chat_logout) · [`VOICE_CHAT_MUTED_CHANGED`](events-2.md#voice_chat_muted_changed) · [`VOICE_CHAT_OUTPUT_DEVICES_UPDATED`](events-2.md#voice_chat_output_devices_updated) · [`VOICE_CHAT_PENDING_CHANNEL_JOIN_STATE`](events-2.md#voice_chat_pending_channel_join_state) · [`VOICE_CHAT_PTT_BUTTON_PRESSED_STATE_CHANGED`](events-2.md#voice_chat_ptt_button_pressed_state_changed) · [`VOICE_CHAT_SILENCED_CHANGED`](events-2.md#voice_chat_silenced_changed) · [`VOICE_CHAT_SPEAK_FOR_ME_ACTIVE_STATUS_UPDATED`](events-2.md#voice_chat_speak_for_me_active_status_updated) · [`VOICE_CHAT_SPEAK_FOR_ME_FEATURE_STATUS_UPDATED`](events-2.md#voice_chat_speak_for_me_feature_status_updated) · [`VOICE_CHAT_TTS_PLAYBACK_BOOKMARK`](events-2.md#voice_chat_tts_playback_bookmark) · [`VOICE_CHAT_TTS_PLAYBACK_FAILED`](events-2.md#voice_chat_tts_playback_failed) · [`VOICE_CHAT_TTS_PLAYBACK_FINISHED`](events-2.md#voice_chat_tts_playback_finished) · [`VOICE_CHAT_TTS_PLAYBACK_STARTED`](events-2.md#voice_chat_tts_playback_started) · [`VOICE_CHAT_TTS_SPEAK_TEXT_UPDATE`](events-2.md#voice_chat_tts_speak_text_update) · [`VOICE_CHAT_TTS_VOICES_UPDATE`](events-2.md#voice_chat_tts_voices_update) · [`VOICE_CHAT_VAD_SETTINGS_UPDATED`](events-2.md#voice_chat_vad_settings_updated) · [`VOICE_CHAT_VOICE_PROVIDERS_AVAILABLE_CHANGED`](events-2.md#voice_chat_voice_providers_available_changed) · [`VOICE_CHAT_VOICE_PROVIDER_CHANGED`](events-2.md#voice_chat_voice_provider_changed)

**Types:** [`Enum.CommunicationMode`](#enumcommunicationmode) · [`Enum.VoiceChannelErrorReason`](#enumvoicechannelerrorreason) · [`Enum.VoiceChatStatusCode`](#enumvoicechatstatuscode) · [`Enum.VoiceProviderID`](#enumvoiceproviderid) · [`Enum.VoiceTtsStatusCode`](#enumvoicettsstatuscode) · [`VoiceAudioDevice`](#voiceaudiodevice) · [`VoiceChatChannel`](#voicechatchannel) · [`VoiceChatMember`](#voicechatmember) · [`VoiceChatProcess`](#voicechatprocess) · [`VoiceTtsVoiceType`](#voicettsvoicetype)

## Functions

### C_VoiceChat.ActivateChannel

```lua
C_VoiceChat.ActivateChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.ActivateChannelTranscription

```lua
C_VoiceChat.ActivateChannelTranscription(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.BeginLocalCapture

```lua
C_VoiceChat.BeginLocalCapture(listenToLocalUser)
```

| Argument | Type | Notes |
|---|---|---|
| `listenToLocalUser` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.CanAccessSettings

```lua
canAccess = C_VoiceChat.CanAccessSettings()
```

| Returns | Type | Notes |
|---|---|---|
| `canAccess` | `bool` |  |

### C_VoiceChat.CanPlayerUseVoiceChat

```lua
canUseVoiceChat = C_VoiceChat.CanPlayerUseVoiceChat()
```

| Returns | Type | Notes |
|---|---|---|
| `canUseVoiceChat` | `bool` |  |

### C_VoiceChat.CreateChannel

```lua
status = C_VoiceChat.CreateChannel(channelDisplayName)
```

| Argument | Type | Notes |
|---|---|---|
| `channelDisplayName` | `cstring` |  |

| Returns | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#enumvoicechatstatuscode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.DeactivateChannel

```lua
C_VoiceChat.DeactivateChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.DeactivateChannelTranscription

```lua
C_VoiceChat.DeactivateChannelTranscription(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.EndLocalCapture

```lua
C_VoiceChat.EndLocalCapture()
```

### C_VoiceChat.GetActiveChannelID

```lua
channelID? = C_VoiceChat.GetActiveChannelID()
```

| Returns | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` | nilable |

### C_VoiceChat.GetActiveChannelType

```lua
channelType? = C_VoiceChat.GetActiveChannelType()
```

| Returns | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) | nilable |

### C_VoiceChat.GetActiveVoiceProviderID

```lua
activeVoiceProviderID = C_VoiceChat.GetActiveVoiceProviderID()
```

| Returns | Type | Notes |
|---|---|---|
| `activeVoiceProviderID` | [`VoiceProviderID`](#enumvoiceproviderid) |  |

### C_VoiceChat.GetAvailableInputDevices

```lua
inputDevices? = C_VoiceChat.GetAvailableInputDevices()
```

| Returns | Type | Notes |
|---|---|---|
| `inputDevices` | `table`&lt;[`VoiceAudioDevice`](#voiceaudiodevice)&gt; | nilable |

### C_VoiceChat.GetAvailableOutputDevices

```lua
outputDevices? = C_VoiceChat.GetAvailableOutputDevices()
```

| Returns | Type | Notes |
|---|---|---|
| `outputDevices` | `table`&lt;[`VoiceAudioDevice`](#voiceaudiodevice)&gt; | nilable |

### C_VoiceChat.GetChannel

```lua
channel = C_VoiceChat.GetChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

| Returns | Type | Notes |
|---|---|---|
| `channel` | [`VoiceChatChannel`](#voicechatchannel) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetChannelForChannelType

```lua
channel = C_VoiceChat.GetChannelForChannelType(channelType)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) |  |

| Returns | Type | Notes |
|---|---|---|
| `channel` | [`VoiceChatChannel`](#voicechatchannel) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetChannelForCommunityStream

```lua
channel = C_VoiceChat.GetChannelForCommunityStream(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

| Returns | Type | Notes |
|---|---|---|
| `channel` | [`VoiceChatChannel`](#voicechatchannel) |  |

Flags: `MayReturnNothing` `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetCommunicationMode

```lua
communicationMode? = C_VoiceChat.GetCommunicationMode()
```

| Returns | Type | Notes |
|---|---|---|
| `communicationMode` | [`CommunicationMode`](#enumcommunicationmode) | nilable |

### C_VoiceChat.GetCurrentVoiceChatConnectionStatusCode

```lua
statusCode? = C_VoiceChat.GetCurrentVoiceChatConnectionStatusCode()
```

| Returns | Type | Notes |
|---|---|---|
| `statusCode` | [`VoiceChatStatusCode`](#enumvoicechatstatuscode) | nilable |

### C_VoiceChat.GetInputVolume

```lua
volume? = C_VoiceChat.GetInputVolume()
```

| Returns | Type | Notes |
|---|---|---|
| `volume` | `number` | nilable |

### C_VoiceChat.GetJoinClubVoiceChannelError

```lua
errorReason? = C_VoiceChat.GetJoinClubVoiceChannelError(clubId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |

| Returns | Type | Notes |
|---|---|---|
| `errorReason` | [`VoiceChannelErrorReason`](#enumvoicechannelerrorreason) | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetLocalPlayerActiveChannelMemberInfo

```lua
memberInfo? = C_VoiceChat.GetLocalPlayerActiveChannelMemberInfo()
```

| Returns | Type | Notes |
|---|---|---|
| `memberInfo` | [`VoiceChatMember`](#voicechatmember) | nilable |

### C_VoiceChat.GetLocalPlayerMemberID

```lua
memberID? = C_VoiceChat.GetLocalPlayerMemberID(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

| Returns | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMasterVolumeScale

```lua
scale = C_VoiceChat.GetMasterVolumeScale()
```

| Returns | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### C_VoiceChat.GetMemberGUID

```lua
memberGUID = C_VoiceChat.GetMemberGUID(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Returns | Type | Notes |
|---|---|---|
| `memberGUID` | `WOWGUID` |  |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMemberID

```lua
memberID? = C_VoiceChat.GetMemberID(channelID, memberGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |
| `memberGUID` | `WOWGUID` |  |

| Returns | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` | nilable |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMemberInfo

```lua
memberInfo? = C_VoiceChat.GetMemberInfo(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Returns | Type | Notes |
|---|---|---|
| `memberInfo` | [`VoiceChatMember`](#voicechatmember) | nilable |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMemberName

```lua
memberName? = C_VoiceChat.GetMemberName(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Returns | Type | Notes |
|---|---|---|
| `memberName` | `string` | nilable |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetMemberVolume

```lua
volume? = C_VoiceChat.GetMemberVolume(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `volume` | `number` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.GetOutputVolume

```lua
volume? = C_VoiceChat.GetOutputVolume()
```

| Returns | Type | Notes |
|---|---|---|
| `volume` | `number` | nilable |

### C_VoiceChat.GetProcesses

```lua
processes = C_VoiceChat.GetProcesses()
```

| Returns | Type | Notes |
|---|---|---|
| `processes` | `table`&lt;[`VoiceChatProcess`](#voicechatprocess)&gt; |  |

Flags: `MayReturnNothing`

### C_VoiceChat.GetPTTButtonPressedState

```lua
isPressed? = C_VoiceChat.GetPTTButtonPressedState()
```

| Returns | Type | Notes |
|---|---|---|
| `isPressed` | `bool` | nilable |

### C_VoiceChat.GetPushToTalkBinding

```lua
keys? = C_VoiceChat.GetPushToTalkBinding()
```

| Returns | Type | Notes |
|---|---|---|
| `keys` | `table`&lt;`string`&gt; | nilable |

### C_VoiceChat.GetRemoteTtsVoices

```lua
ttsVoices = C_VoiceChat.GetRemoteTtsVoices()
```

| Returns | Type | Notes |
|---|---|---|
| `ttsVoices` | `table`&lt;[`VoiceTtsVoiceType`](#voicettsvoicetype)&gt; |  |

### C_VoiceChat.GetTtsVoices

```lua
ttsVoices = C_VoiceChat.GetTtsVoices()
```

| Returns | Type | Notes |
|---|---|---|
| `ttsVoices` | `table`&lt;[`VoiceTtsVoiceType`](#voicettsvoicetype)&gt; |  |

### C_VoiceChat.GetVADSensitivity

```lua
sensitivity? = C_VoiceChat.GetVADSensitivity()
```

| Returns | Type | Notes |
|---|---|---|
| `sensitivity` | `number` | nilable |

### C_VoiceChat.IsChannelJoinPending

```lua
isPending = C_VoiceChat.IsChannelJoinPending(channelType, clubId?, streamId?)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) |  |
| `clubId` | `ClubId` | optional |
| `streamId` | `ClubStreamId` | optional |

| Returns | Type | Notes |
|---|---|---|
| `isPending` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsDeafened

```lua
isDeafened? = C_VoiceChat.IsDeafened()
```

| Returns | Type | Notes |
|---|---|---|
| `isDeafened` | `bool` | nilable |

### C_VoiceChat.IsEnabled

```lua
isEnabled = C_VoiceChat.IsEnabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_VoiceChat.IsLoggedIn

```lua
isLoggedIn = C_VoiceChat.IsLoggedIn()
```

| Returns | Type | Notes |
|---|---|---|
| `isLoggedIn` | `bool` |  |

### C_VoiceChat.IsMemberLocalPlayer

```lua
isLocalPlayer = C_VoiceChat.IsMemberLocalPlayer(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Returns | Type | Notes |
|---|---|---|
| `isLocalPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsMemberMuted

```lua
mutedForMe? = C_VoiceChat.IsMemberMuted(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `mutedForMe` | `bool` | nilable |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsMemberMutedForAll

```lua
mutedForAll? = C_VoiceChat.IsMemberMutedForAll(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Returns | Type | Notes |
|---|---|---|
| `mutedForAll` | `bool` | nilable |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsMemberSilenced

```lua
silenced? = C_VoiceChat.IsMemberSilenced(memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

| Returns | Type | Notes |
|---|---|---|
| `silenced` | `bool` | nilable |

Flags: `SecretInChatMessagingLockdown` `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsMuted

```lua
isMuted? = C_VoiceChat.IsMuted()
```

| Returns | Type | Notes |
|---|---|---|
| `isMuted` | `bool` | nilable |

### C_VoiceChat.IsParentalDisabled

```lua
isParentalDisabled = C_VoiceChat.IsParentalDisabled()
```

| Returns | Type | Notes |
|---|---|---|
| `isParentalDisabled` | `bool` |  |

### C_VoiceChat.IsParentalMuted

```lua
isParentalMuted = C_VoiceChat.IsParentalMuted()
```

| Returns | Type | Notes |
|---|---|---|
| `isParentalMuted` | `bool` |  |

### C_VoiceChat.IsPlayerUsingVoice

```lua
isUsingVoice = C_VoiceChat.IsPlayerUsingVoice(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

| Returns | Type | Notes |
|---|---|---|
| `isUsingVoice` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.IsSilenced

```lua
isSilenced? = C_VoiceChat.IsSilenced()
```

| Returns | Type | Notes |
|---|---|---|
| `isSilenced` | `bool` | nilable |

### C_VoiceChat.IsSpeakForMeActive

```lua
isActive = C_VoiceChat.IsSpeakForMeActive()
```

| Returns | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### C_VoiceChat.IsSpeakForMeAllowed

```lua
isAllowed = C_VoiceChat.IsSpeakForMeAllowed()
```

| Returns | Type | Notes |
|---|---|---|
| `isAllowed` | `bool` |  |

### C_VoiceChat.IsTranscribing

```lua
isTranscribing = C_VoiceChat.IsTranscribing()
```

| Returns | Type | Notes |
|---|---|---|
| `isTranscribing` | `bool` |  |

### C_VoiceChat.IsTranscriptionAllowed

```lua
isAllowed = C_VoiceChat.IsTranscriptionAllowed()
```

| Returns | Type | Notes |
|---|---|---|
| `isAllowed` | `bool` |  |

### C_VoiceChat.IsVoiceChatConnected

```lua
connected = C_VoiceChat.IsVoiceChatConnected()
```

| Returns | Type | Notes |
|---|---|---|
| `connected` | `bool` |  |

### C_VoiceChat.LeaveChannel

```lua
C_VoiceChat.LeaveChannel(channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.Login

```lua
status = C_VoiceChat.Login(channelType?)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) | optional |

| Returns | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#enumvoicechatstatuscode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.Logout

```lua
status = C_VoiceChat.Logout()
```

| Returns | Type | Notes |
|---|---|---|
| `status` | [`VoiceChatStatusCode`](#enumvoicechatstatuscode) |  |

### C_VoiceChat.MarkChannelsDiscovered

```lua
C_VoiceChat.MarkChannelsDiscovered()
```

Once the UI has enumerated all channels, use this to reset the channel discovery state, it will be updated again if appropriate

### C_VoiceChat.RequestJoinAndActivateCommunityStreamChannel

```lua
C_VoiceChat.RequestJoinAndActivateCommunityStreamChannel(clubId, streamId)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `streamId` | `ClubStreamId` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.RequestJoinChannelByChannelType

```lua
C_VoiceChat.RequestJoinChannelByChannelType(channelType, autoActivate?)
```

| Argument | Type | Notes |
|---|---|---|
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) |  |
| `autoActivate` | `bool` | optional |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.RestoreActiveVoiceProvider

```lua
changed = C_VoiceChat.RestoreActiveVoiceProvider()
```

Changes the active voice provider to the party voice provider, or to the preferred voice provider when the party has none.

| Returns | Type | Notes |
|---|---|---|
| `changed` | `bool` |  |

### C_VoiceChat.SetActiveVoiceProvider

```lua
success = C_VoiceChat.SetActiveVoiceProvider(voiceProviderID)
```

Changes the active voice provider without changing the preferred voice provider.

| Argument | Type | Notes |
|---|---|---|
| `voiceProviderID` | [`VoiceProviderID`](#enumvoiceproviderid) |  |

| Returns | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetCommunicationMode

```lua
C_VoiceChat.SetCommunicationMode(communicationMode)
```

| Argument | Type | Notes |
|---|---|---|
| `communicationMode` | [`CommunicationMode`](#enumcommunicationmode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetDeafened

```lua
C_VoiceChat.SetDeafened(isDeafened)
```

| Argument | Type | Notes |
|---|---|---|
| `isDeafened` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetInputDevice

```lua
C_VoiceChat.SetInputDevice(deviceID)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetInputVolume

```lua
C_VoiceChat.SetInputVolume(volume)
```

| Argument | Type | Notes |
|---|---|---|
| `volume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetMasterVolumeScale

```lua
C_VoiceChat.SetMasterVolumeScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetMemberMuted

```lua
C_VoiceChat.SetMemberMuted(playerLocation, muted)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |
| `muted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetMemberVolume

```lua
C_VoiceChat.SetMemberVolume(playerLocation, volume)
```

Adjusts member volume across all channels

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |
| `volume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetMuted

```lua
C_VoiceChat.SetMuted(isMuted)
```

| Argument | Type | Notes |
|---|---|---|
| `isMuted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetOutputDevice

```lua
C_VoiceChat.SetOutputDevice(deviceID)
```

| Argument | Type | Notes |
|---|---|---|
| `deviceID` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetOutputVolume

```lua
C_VoiceChat.SetOutputVolume(volume)
```

| Argument | Type | Notes |
|---|---|---|
| `volume` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetPortraitTexture

```lua
C_VoiceChat.SetPortraitTexture(textureObject, memberID, channelID)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |
| `memberID` | `VoiceChatID` |  |
| `channelID` | `VoiceChatID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetPushToTalkBinding

```lua
C_VoiceChat.SetPushToTalkBinding(keys)
```

| Argument | Type | Notes |
|---|---|---|
| `keys` | `table`&lt;`string`&gt; |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SetVADSensitivity

```lua
C_VoiceChat.SetVADSensitivity(sensitivity)
```

| Argument | Type | Notes |
|---|---|---|
| `sensitivity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.ShouldDiscoverChannels

```lua
shouldDiscoverChannels = C_VoiceChat.ShouldDiscoverChannels()
```

Use this while loading to determine if the UI should attempt to rediscover the previously joined/active voice channels

| Returns | Type | Notes |
|---|---|---|
| `shouldDiscoverChannels` | `bool` |  |

### C_VoiceChat.SpeakRemoteTextSample

```lua
C_VoiceChat.SpeakRemoteTextSample(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.SpeakText

```lua
C_VoiceChat.SpeakText(voiceID, text, rate, volume, overlap)
```

SpeakText also supports XML TTS tags on Windows including bookmarks - see SAPI XML TTS Tutorial in Microsoft's online documentation for more information.

| Argument | Type | Notes |
|---|---|---|
| `voiceID` | `number` | `NeverSecret` |
| `text` | `cstring` | `ConditionalSecret` |
| `rate` | `number` | `NeverSecret` |
| `volume` | `number` | `NeverSecret` |
| `overlap` | `bool` | default `false`; `NeverSecret` |

Flags: `SecretArguments=AllowedWhenTainted`

### C_VoiceChat.StopSpeakingText

```lua
C_VoiceChat.StopSpeakingText()
```

### C_VoiceChat.ToggleDeafened

```lua
C_VoiceChat.ToggleDeafened()
```

### C_VoiceChat.ToggleMemberMuted

```lua
C_VoiceChat.ToggleMemberMuted(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation` (`PlayerLocationMixin`) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VoiceChat.ToggleMuted

```lua
C_VoiceChat.ToggleMuted()
```

## Types

### Enum.CommunicationMode

Enumeration · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `PushToTalk` | `0` |  |
| `OpenMic` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.VoiceChannelErrorReason

Enumeration · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Unknown` | `0` |  |
| `IsBattleNetChannel` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.VoiceChatStatusCode

Enumeration · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `OperationPending` | `1` |  |
| `TooManyRequests` | `2` |  |
| `LoginProhibited` | `3` |  |
| `ClientNotInitialized` | `4` |  |
| `ClientNotLoggedIn` | `5` |  |
| `ClientAlreadyLoggedIn` | `6` |  |
| `ChannelNameTooShort` | `7` |  |
| `ChannelNameTooLong` | `8` |  |
| `ChannelAlreadyExists` | `9` |  |
| `AlreadyInChannel` | `10` |  |
| `TargetNotFound` | `11` |  |
| `Failure` | `12` |  |
| `ServiceLost` | `13` |  |
| `UnableToLaunchProxy` | `14` |  |
| `ProxyConnectionTimeOut` | `15` |  |
| `ProxyConnectionUnableToConnect` | `16` |  |
| `ProxyConnectionUnexpectedDisconnect` | `17` |  |
| `Disabled` | `18` |  |
| `UnsupportedChatChannelType` | `19` |  |
| `InvalidCommunityStream` | `20` |  |
| `PlayerSilenced` | `21` |  |
| `PlayerVoiceChatParentalDisabled` | `22` |  |
| `InvalidInputDevice` | `23` |  |
| `InvalidOutputDevice` | `24` |  |
| `PlayerVoiceChatAgeVerificationRestricted` | `25` |  |

NumValues 26, MinValue 0, MaxValue 25

### Enum.VoiceProviderID

Enumeration · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Legacy` | `0` |  |
| `Discord` | `1` |  |

NumValues 2, MinValue 0, MaxValue 1

### Enum.VoiceTtsStatusCode

Enumeration · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Name | Value | Notes |
|---|---|---|
| `Success` | `0` |  |
| `InvalidEngineType` | `1` |  |
| `EngineAllocationFailed` | `2` |  |
| `NotSupported` | `3` |  |
| `MaxCharactersExceeded` | `4` |  |
| `UtteranceBelowMinimumDuration` | `5` |  |
| `InputTextEnqueued` | `6` |  |
| `SdkNotInitialized` | `7` |  |
| `DestinationQueueFull` | `8` |  |
| `EnqueueNotNecessary` | `9` |  |
| `UtteranceNotFound` | `10` |  |
| `ManagerNotFound` | `11` |  |
| `InvalidArgument` | `12` |  |
| `InternalError` | `13` |  |

NumValues 14, MinValue 0, MaxValue 13

### VoiceAudioDevice

Structure · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `deviceID` | `string` |  |
| `displayName` | `string` |  |
| `isActive` | `bool` |  |
| `isSystemDefault` | `bool` |  |
| `isCommsDefault` | `bool` |  |

### VoiceChatChannel

Structure · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `channelID` | `VoiceChatID` | `NeverSecret` |
| `channelType` | [`ChatChannelType`](types.md#enumchatchanneltype) | `NeverSecret` |
| `clubId` | `ClubId` | `NeverSecret` |
| `streamId` | `ClubStreamId` | `NeverSecret` |
| `volume` | `number` | `NeverSecret` |
| `isActive` | `bool` | `NeverSecret` |
| `isMuted` | `bool` | `NeverSecret` |
| `isTransmitting` | `bool` | `NeverSecret` |
| `isTranscribing` | `bool` | `NeverSecret` |
| `members` | `table`&lt;[`VoiceChatMember`](#voicechatmember)&gt; |  |

### VoiceChatMember

Structure · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `energy` | `number` |  |
| `memberID` | `VoiceChatID` |  |
| `isActive` | `bool` |  |
| `isSpeaking` | `bool` |  |
| `isMutedForAll` | `bool` |  |
| `isSilenced` | `bool` |  |

### VoiceChatProcess

Structure · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `channels` | `table`&lt;[`VoiceChatChannel`](#voicechatchannel)&gt; |  |

### VoiceTtsVoiceType

Structure · from [VoiceChat](https://github.com/Gethe/wow-ui-source/blob/aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16/Interface/AddOns/Blizzard_APIDocumentationGenerated/VoiceChatDocumentation.lua)

| Field | Type | Notes |
|---|---|---|
| `voiceID` | `number` |  |
| `name` | `string` |  |
