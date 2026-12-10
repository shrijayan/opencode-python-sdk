# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from .shared import (
    Pty as Pty,
    Event as Event,
    PtyID as PtyID,
    BlobID as BlobID,
    FormID as FormID,
    AgentID as AgentID,
    EventID as EventID,
    JobInfo as JobInfo,
    JobKind as JobKind,
    JobTime as JobTime,
    Project as Project,
    ShellID as ShellID,
    SkillID as SkillID,
    VcsBase as VcsBase,
    VcsInfo as VcsInfo,
    VcsMode as VcsMode,
    BlobFile as BlobFile,
    BlobInfo as BlobInfo,
    BlobSize as BlobSize,
    EventSeq as EventSeq,
    FormInfo as FormInfo,
    FormWhen as FormWhen,
    JobImage as JobImage,
    JobShell as JobShell,
    JobVideo as JobVideo,
    ModelRef as ModelRef,
    MoneyUSD as MoneyUSD,
    PluginID as PluginID,
    PushBell as PushBell,
    PushInfo as PushInfo,
    RpcEvent as RpcEvent,
    SpaceKey as SpaceKey,
    AgentInfo as AgentInfo,
    BlobAudio as BlobAudio,
    BlobImage as BlobImage,
    BlobVideo as BlobVideo,
    FormField as FormField,
    FormState as FormState,
    FormValue as FormValue,
    JobStatus as JobStatus,
    McpServer as McpServer,
    MediaHash as MediaHash,
    ModelCost as ModelCost,
    ModelInfo as ModelInfo,
    ModelType as ModelType,
    ProjectID as ProjectID,
    PushLevel as PushLevel,
    RpcOutput as RpcOutput,
    SessionID as SessionID,
    ShellInfo as ShellInfo,
    SkillInfo as SkillInfo,
    SkillName as SkillName,
    SpaceName as SpaceName,
    SpacePage as SpacePage,
    VcsBranch as VcsBranch,
    AgentColor as AgentColor,
    ArtifactID as ArtifactID,
    ConfigInfo as ConfigInfo,
    FormAnswer as FormAnswer,
    FormDetail as FormDetail,
    FormFields as FormFields,
    FormOption as FormOption,
    ModelSpeed as ModelSpeed,
    PluginInfo as PluginInfo,
    ProjectVcs as ProjectVcs,
    ProviderID as ProviderID,
    PushDevice as PushDevice,
    ServerInfo as ServerInfo,
    SnapshotID as SnapshotID,
    SpaceDelta as SpaceDelta,
    SpaceEntry as SpaceEntry,
    SpaceEpoch as SpaceEpoch,
    SpaceValue as SpaceValue,
    VoiceModel as VoiceModel,
    CommandInfo as CommandInfo,
    ConfigAgent as ConfigAgent,
    ConfigEntry as ConfigEntry,
    ConfigModel as ConfigModel,
    EnvSecretID as EnvSecretID,
    JobCodeMode as JobCodeMode,
    JobSubagent as JobSubagent,
    LocationRef as LocationRef,
    MachineInfo as MachineInfo,
    McpProtocol as McpProtocol,
    McpResource as McpResource,
    PairingCode as PairingCode,
    PluginState as PluginState,
    ProjectIcon as ProjectIcon,
    ProjectTime as ProjectTime,
    ProviderTls as ProviderTls,
    SessionInfo as SessionInfo,
    SpaceChange as SpaceChange,
    SpaceCursor as SpaceCursor,
    ToolContent as ToolContent,
    WebSearchID as WebSearchID,
    WorkspaceID as WorkspaceID,
    AbsolutePath as AbsolutePath,
    ArtifactInfo as ArtifactInfo,
    ArtifactTime as ArtifactTime,
    AutomationID as AutomationID,
    BlobMetadata as BlobMetadata,
    CredentialID as CredentialID,
    EventVersion as EventVersion,
    FileDiffInfo as FileDiffInfo,
    FormMetadata as FormMetadata,
    GenerateFile as GenerateFile,
    MachineReach as MachineReach,
    ModelVariant as ModelVariant,
    PermissionID as PermissionID,
    PluginSource as PluginSource,
    PromptBase64 as PromptBase64,
    ProviderInfo as ProviderInfo,
    PushDeviceID as PushDeviceID,
    PushPlatform as PushPlatform,
    PushSettings as PushSettings,
    RelativePath as RelativePath,
    SpaceCursor1 as SpaceCursor1,
    SpaceCursor2 as SpaceCursor2,
    VcsUntracked as VcsUntracked,
    WorktreeInfo as WorktreeInfo,
    WorktreeList as WorktreeList,
    ConfigCommand as ConfigCommand,
    ConfigWarming as ConfigWarming,
    CredentialKey as CredentialKey,
    EnvSecretName as EnvSecretName,
    GenerateUsage as GenerateUsage,
    IntegrationID as IntegrationID,
    MachineInvite as MachineInvite,
    MachineStatus as MachineStatus,
    ModelSettings as ModelSettings,
    PromptMention as PromptMention,
    ProviderCache as ProviderCache,
    ReferenceInfo as ReferenceInfo,
    SessionRevert as SessionRevert,
    SessionStatus as SessionStatus,
    SpaceRevision as SpaceRevision,
    SpaceSnapshot as SpaceSnapshot,
    UsageLimitsGo as UsageLimitsGo,
    VcsBranchList as VcsBranchList,
    VcsFileStatus as VcsFileStatus,
    AutomationInfo as AutomationInfo,
    BlobListCursor as BlobListCursor,
    ConfigDocument as ConfigDocument,
    ConfigProvider as ConfigProvider,
    ConfigWorktree as ConfigWorktree,
    ConnectionInfo as ConnectionInfo,
    EnvSecretScope as EnvSecretScope,
    EventVersion10 as EventVersion10,
    GenerateNative as GenerateNative,
    MachineRefusal as MachineRefusal,
    MachineVersion as MachineVersion,
    McpLocalConfig as McpLocalConfig,
    McpOAuthConfig as McpOAuthConfig,
    ModelPromotion as ModelPromotion,
    PairingSession as PairingSession,
    PermissionRule as PermissionRule,
    PluginFeatures as PluginFeatures,
    PtyExitedEvent as PtyExitedEvent,
    PushRegistered as PushRegistered,
    SessionsCursor as SessionsCursor,
    TokenUsageInfo as TokenUsageInfo,
    VoiceTransport as VoiceTransport,
    ArtifactContent as ArtifactContent,
    ConfigDirectory as ConfigDirectory,
    ConfigLSPServer as ConfigLSPServer,
    ConfigModelCost as ConfigModelCost,
    CredentialEntry as CredentialEntry,
    CredentialOAuth as CredentialOAuth,
    CredentialValue as CredentialValue,
    FileSystemEntry as FileSystemEntry,
    FileSystemWrite as FileSystemWrite,
    FormNumberField as FormNumberField,
    FormStringField as FormStringField,
    GenerateVideoID as GenerateVideoID,
    InstructionHash as InstructionHash,
    IntegrationInfo as IntegrationInfo,
    McpRemoteConfig as McpRemoteConfig,
    McpStatusFailed as McpStatusFailed,
    ModelMediaInput as ModelMediaInput,
    PermissionReply as PermissionReply,
    PluginGuiBundle as PluginGuiBundle,
    ProjectCommands as ProjectCommands,
    ProviderRequest as ProviderRequest,
    PtyCreatedEvent as PtyCreatedEvent,
    PtyDeletedEvent as PtyDeletedEvent,
    PtyUpdatedEvent as PtyUpdatedEvent,
    ReferenceSource as ReferenceSource,
    SessionMetadata as SessionMetadata,
    ToolFileContent as ToolFileContent,
    ToolTextContent as ToolTextContent,
    UsageLimitsInfo as UsageLimitsInfo,
    WebSearchResult as WebSearchResult,
    ArtifactProvider as ArtifactProvider,
    AutomationAction as AutomationAction,
    AutomationStatus as AutomationStatus,
    AutomationTarget as AutomationTarget,
    BlobListResponse as BlobListResponse,
    ConfigModelShort as ConfigModelShort,
    ConnectionStatus as ConnectionStatus,
    EnvSecretSummary as EnvSecretSummary,
    FormBooleanField as FormBooleanField,
    FormCreatedEvent as FormCreatedEvent,
    FormIntegerField as FormIntegerField,
    FormRepliedEvent as FormRepliedEvent,
    GenerateVideoJob as GenerateVideoJob,
    MachineFileEntry as MachineFileEntry,
    MachineTransport as MachineTransport,
    McpAppCallResult as McpAppCallResult,
    McpStatusPending as McpStatusPending,
    ModelCacheFormat as ModelCacheFormat,
    PermissionEffect as PermissionEffect,
    PermissionSource as PermissionSource,
    PromptFileSource as PromptFileSource,
    ProviderCacheTTL as ProviderCacheTTL,
    ProviderEncoding as ProviderEncoding,
    ProviderSettings as ProviderSettings,
    SessionIdleEvent as SessionIdleEvent,
    SessionInboxInfo as SessionInboxInfo,
    SessionInboxItem as SessionInboxItem,
    SessionInboxMove as SessionInboxMove,
    SessionInboxUser as SessionInboxUser,
    SessionMessageID as SessionMessageID,
    SessionsResponse as SessionsResponse,
    SessionStatsInfo as SessionStatsInfo,
    ShellExitedEvent as ShellExitedEvent,
    UsageLimitsMeter as UsageLimitsMeter,
    AgentUpdatedEvent as AgentUpdatedEvent,
    AutomationOutcome as AutomationOutcome,
    AutomationTrigger as AutomationTrigger,
    ConfigPluginEntry as ConfigPluginEntry,
    ConfigShellOption as ConfigShellOption,
    ConnectionEnvInfo as ConnectionEnvInfo,
    FormExternalField as FormExternalField,
    GenerateImageFile as GenerateImageFile,
    IntegrationMethod as IntegrationMethod,
    LocationPublicRef as LocationPublicRef,
    MachineFileTicket as MachineFileTicket,
    MachineUpdateMode as MachineUpdateMode,
    McpStatusDisabled as McpStatusDisabled,
    ModelCapabilities as ModelCapabilities,
    ModelUpdatedEvent as ModelUpdatedEvent,
    PermissionRequest as PermissionRequest,
    PermissionRuleset as PermissionRuleset,
    PermissionSavedID as PermissionSavedID,
    PersistentPtyInfo as PersistentPtyInfo,
    ProviderTransport as ProviderTransport,
    SessionMovedEvent as SessionMovedEvent,
    SessionStatsTools as SessionStatsTools,
    ShellCreatedEvent as ShellCreatedEvent,
    ShellDeletedEvent as ShellDeletedEvent,
    SkillUpdatedEvent as SkillUpdatedEvent,
    TuiToastShowEvent as TuiToastShowEvent,
    UsageLimitsBudget as UsageLimitsBudget,
    WebSearchProvider as WebSearchProvider,
    WebSearchResponse as WebSearchResponse,
    WorktreeDirectory as WorktreeDirectory,
    ArtifactCapability as ArtifactCapability,
    ArtifactProviderID as ArtifactProviderID,
    ArtifactVisibility as ArtifactVisibility,
    AutomationDuration as AutomationDuration,
    AutomationTrigger1 as AutomationTrigger1,
    ConfigIdentityOidc as ConfigIdentityOidc,
    ConfigReferenceGit as ConfigReferenceGit,
    ConfigUpdatedEvent as ConfigUpdatedEvent,
    CredentialExternal as CredentialExternal,
    FormCancelledEvent as FormCancelledEvent,
    GenerateVideoError as GenerateVideoError,
    IntegrationAttempt as IntegrationAttempt,
    LocationPublicInfo as LocationPublicInfo,
    MachineUpdateState as MachineUpdateState,
    McpResourceCatalog as McpResourceCatalog,
    McpResourceContent as McpResourceContent,
    McpStatusConnected as McpStatusConnected,
    McpStatusNeedsAuth as McpStatusNeedsAuth,
    ModelCompatibility as ModelCompatibility,
    PluginUpdatedEvent as PluginUpdatedEvent,
    ProviderCompaction as ProviderCompaction,
    PushDeviceSettings as PushDeviceSettings,
    ReferenceGitSource as ReferenceGitSource,
    SessionForkedEvent as SessionForkedEvent,
    SessionMessageIdle as SessionMessageIdle,
    SessionMessageInfo as SessionMessageInfo,
    SessionMessageUser as SessionMessageUser,
    SessionViewedEvent as SessionViewedEvent,
    ToolFreeformFormat as ToolFreeformFormat,
    VoiceTransportType as VoiceTransportType,
    AutomationTriggerAt as AutomationTriggerAt,
    CommandUpdatedEvent as CommandUpdatedEvent,
    ConfigIdentityToken as ConfigIdentityToken,
    ConfigModelSettings as ConfigModelSettings,
    ConfigWebSearchInfo as ConfigWebSearchInfo,
    GenerateChoiceValue as GenerateChoiceValue,
    GenerateErrorAnswer as GenerateErrorAnswer,
    GenerateImageAspect as GenerateImageAspect,
    GenerateImageOutput as GenerateImageOutput,
    GenerateImageResult as GenerateImageResult,
    GenerateScoreAnswer as GenerateScoreAnswer,
    GenerateVideoAspect as GenerateVideoAspect,
    InstructionEntryKey as InstructionEntryKey,
    IntegrationMethodID as IntegrationMethodID,
    MachineUpdateResult as MachineUpdateResult,
    McpResourceTemplate as McpResourceTemplate,
    ModelMaxTokensField as ModelMaxTokensField,
    ModelReasoningField as ModelReasoningField,
    PermissionSavedInfo as PermissionSavedInfo,
    ProjectUpdatedEvent as ProjectUpdatedEvent,
    SessionCreatedEvent as SessionCreatedEvent,
    SessionDeletedEvent as SessionDeletedEvent,
    SessionForkBoundary as SessionForkBoundary,
    SessionMessageShell as SessionMessageShell,
    SessionMessageSkill as SessionMessageSkill,
    SessionRenamedEvent as SessionRenamedEvent,
    SessionTransferData as SessionTransferData,
    VoiceTransportInput as VoiceTransportInput,
    ArtifactUpdatedEvent as ArtifactUpdatedEvent,
    AutomationActionCode as AutomationActionCode,
    ConfigFormatterEntry as ConfigFormatterEntry,
    ConfigModelReasoning as ConfigModelReasoning,
    ConfigReferenceLocal as ConfigReferenceLocal,
    FormMultiselectField as FormMultiselectField,
    GenerateChoiceAnswer as GenerateChoiceAnswer,
    GenerateDecisionPart as GenerateDecisionPart,
    GenerateVideoRunning as GenerateVideoRunning,
    InstructionEntryInfo as InstructionEntryInfo,
    IntegrationAttemptID as IntegrationAttemptID,
    IntegrationEnvMethod as IntegrationEnvMethod,
    IntegrationKeyMethod as IntegrationKeyMethod,
    ModelVariantSettings as ModelVariantSettings,
    PermissionAskedEvent as PermissionAskedEvent,
    PersistentPtyHandoff as PersistentPtyHandoff,
    PromptFileAttachment as PromptFileAttachment,
    ProviderCacheWarming as ProviderCacheWarming,
    ProviderUpdatedEvent as ProviderUpdatedEvent,
    ReferenceLocalSource as ReferenceLocalSource,
    ServerConnectedEvent as ServerConnectedEvent,
    SessionArchivedEvent as SessionArchivedEvent,
    SessionInboxDelivery as SessionInboxDelivery,
    SessionMessageNative as SessionMessageNative,
    SessionMessageSystem as SessionMessageSystem,
    SessionStatsActivity as SessionStatsActivity,
    SessionStatusUpdated as SessionStatusUpdated,
    TuiPromptAppendEvent as TuiPromptAppendEvent,
    VoiceWebRTCTransport as VoiceWebRTCTransport,
    WorktreeUpdatedEvent as WorktreeUpdatedEvent,
    AutomationActionInput as AutomationActionInput,
    AutomationActionShell as AutomationActionShell,
    AutomationTriggerCron as AutomationTriggerCron,
    ConfigIdentityCommand as ConfigIdentityCommand,
    EnvSecretUpdatedEvent as EnvSecretUpdatedEvent,
    GenerateScoreQuestion as GenerateScoreQuestion,
    LocationShutdownEvent as LocationShutdownEvent,
    McpStatusChangedEvent as McpStatusChangedEvent,
    PersistentPtySnapshot as PersistentPtySnapshot,
    PromptAgentAttachment as PromptAgentAttachment,
    PromptSkillAttachment as PromptSkillAttachment,
    ProviderCompatibility as ProviderCompatibility,
    PtyTicketConnectToken as PtyTicketConnectToken,
    ReferenceUpdatedEvent as ReferenceUpdatedEvent,
    SessionInboxSynthetic as SessionInboxSynthetic,
    SessionStatsToolUsage as SessionStatsToolUsage,
    SessionStepEndedEvent as SessionStepEndedEvent,
    SessionSyntheticEvent as SessionSyntheticEvent,
    SessionTextDeltaEvent as SessionTextDeltaEvent,
    SessionTextEndedEvent as SessionTextEndedEvent,
    TuiSessionSelectEvent as TuiSessionSelectEvent,
    VcsBranchUpdatedEvent as VcsBranchUpdatedEvent,
    WebsearchUpdatedEvent as WebsearchUpdatedEvent,
    WorktreeResolvedEvent as WorktreeResolvedEvent,
    AutomationActionPrompt as AutomationActionPrompt,
    AutomationTriggerEvent as AutomationTriggerEvent,
    AutomationTriggerEvery as AutomationTriggerEvery,
    ConfigProviderSettings as ConfigProviderSettings,
    CredentialUpdatedEvent as CredentialUpdatedEvent,
    FilesystemChangedEvent as FilesystemChangedEvent,
    GenerateChoiceQuestion as GenerateChoiceQuestion,
    GenerateDecisionAnswer as GenerateDecisionAnswer,
    GenerateDecisionResult as GenerateDecisionResult,
    GenerateVideoCompleted as GenerateVideoCompleted,
    IntegrationOAuthMethod as IntegrationOAuthMethod,
    McpResourceContentPart as McpResourceContentPart,
    PermissionRepliedEvent as PermissionRepliedEvent,
    PersistentPtyReadLines as PersistentPtyReadLines,
    SessionInboxCompaction as SessionInboxCompaction,
    SessionShellEndedEvent as SessionShellEndedEvent,
    SessionStatsModelUsage as SessionStatsModelUsage,
    SessionStatsToolTotals as SessionStatsToolTotals,
    SessionStepFailedEvent as SessionStepFailedEvent,
    SessionStructuredError as SessionStructuredError,
    SessionToolCalledEvent as SessionToolCalledEvent,
    SessionToolFailedEvent as SessionToolFailedEvent,
    SessionUnarchivedEvent as SessionUnarchivedEvent,
    TuiCommandExecuteEvent as TuiCommandExecuteEvent,
    UsageLimitsBudgetModel as UsageLimitsBudgetModel,
    ConfigCompactionPercent as ConfigCompactionPercent,
    ConfigModelCapabilities as ConfigModelCapabilities,
    CredentialSwitchedEvent as CredentialSwitchedEvent,
    GenerateImageResolution as GenerateImageResolution,
    GeneratePredicateAnswer as GeneratePredicateAnswer,
    GenerateVideoResolution as GenerateVideoResolution,
    IntegrationUpdatedEvent as IntegrationUpdatedEvent,
    ModelsDevRefreshedEvent as ModelsDevRefreshedEvent,
    PersistentPtyAddedEvent as PersistentPtyAddedEvent,
    PersistentPtyReadResult as PersistentPtyReadResult,
    SessionContextUsageInfo as SessionContextUsageInfo,
    SessionContextUsageStep as SessionContextUsageStep,
    SessionInboxMovePayload as SessionInboxMovePayload,
    SessionInboxUserPayload as SessionInboxUserPayload,
    SessionMessageAssistant as SessionMessageAssistant,
    SessionMessagesResponse as SessionMessagesResponse,
    SessionMessageSynthetic as SessionMessageSynthetic,
    SessionPermissionsEvent as SessionPermissionsEvent,
    SessionStepStartedEvent as SessionStepStartedEvent,
    SessionTextStartedEvent as SessionTextStartedEvent,
    SessionToolDurableEvent as SessionToolDurableEvent,
    SessionToolSuccessEvent as SessionToolSuccessEvent,
    VoiceWebSocketTransport as VoiceWebSocketTransport,
    ConnectionCredentialInfo as ConnectionCredentialInfo,
    GenerateDecisionFilePart as GenerateDecisionFilePart,
    GenerateDecisionJsonPart as GenerateDecisionJsonPart,
    GenerateDecisionQuestion as GenerateDecisionQuestion,
    GenerateDecisionTextPart as GenerateDecisionTextPart,
    GenerateVideoErrorReason as GenerateVideoErrorReason,
    InstallationUpdatedEvent as InstallationUpdatedEvent,
    InstructionEntrySnapshot as InstructionEntrySnapshot,
    IntegrationAttemptStatus as IntegrationAttemptStatus,
    IntegrationCommandMethod as IntegrationCommandMethod,
    McpResourcesChangedEvent as McpResourcesChangedEvent,
    MoneyUSDPerMillionTokens as MoneyUSDPerMillionTokens,
    SessionContextUsageCache as SessionContextUsageCache,
    SessionContextUsageMedia as SessionContextUsageMedia,
    SessionInboxMovePayload1 as SessionInboxMovePayload1,
    SessionInterruptResponse as SessionInterruptResponse,
    SessionMessageCompaction as SessionMessageCompaction,
    SessionRevertStagedEvent as SessionRevertStagedEvent,
    SessionShellStartedEvent as SessionShellStartedEvent,
    SessionStepStreamedEvent as SessionStepStreamedEvent,
    SessionToolProgressEvent as SessionToolProgressEvent,
    SessionUsageUpdatedEvent as SessionUsageUpdatedEvent,
    ArtifactProviderIDEncoded as ArtifactProviderIDEncoded,
    AutomationCodeActionInput as AutomationCodeActionInput,
    ExperimentalMcpEventEvent as ExperimentalMcpEventEvent,
    GeneratePredicateQuestion as GeneratePredicateQuestion,
    IntegrationCommandAttempt as IntegrationCommandAttempt,
    IntegrationExternalMethod as IntegrationExternalMethod,
    PersistentPtyRemovedEvent as PersistentPtyRemovedEvent,
    PersistentPtyUpdatedEvent as PersistentPtyUpdatedEvent,
    PromptInputFileAttachment as PromptInputFileAttachment,
    SessionAgentSelectedEvent as SessionAgentSelectedEvent,
    SessionContextUsageBucket as SessionContextUsageBucket,
    SessionContextUsagePrompt as SessionContextUsagePrompt,
    SessionContextUsageWindow as SessionContextUsageWindow,
    SessionInboxEnqueuedEvent as SessionInboxEnqueuedEvent,
    SessionModelSelectedEvent as SessionModelSelectedEvent,
    SessionRevertClearedEvent as SessionRevertClearedEvent,
    VoiceWebRTCTransportInput as VoiceWebRTCTransportInput,
    AutomationShellActionInput as AutomationShellActionInput,
    ConfigModelVariantSettings as ConfigModelVariantSettings,
    PromptInputSkillAttachment as PromptInputSkillAttachment,
    SessionContextUsageItemRef as SessionContextUsageItemRef,
    SessionContextUsageRawInfo as SessionContextUsageRawInfo,
    SessionContextUsageRawPart as SessionContextUsageRawPart,
    SessionContextUsageRawRole as SessionContextUsageRawRole,
    SessionContextUsageRawSlot as SessionContextUsageRawSlot,
    SessionInboxCancelledEvent as SessionInboxCancelledEvent,
    SessionInboxDeliveredEvent as SessionInboxDeliveredEvent,
    SessionReasoningDeltaEvent as SessionReasoningDeltaEvent,
    SessionReasoningEndedEvent as SessionReasoningEndedEvent,
    SessionRetryScheduledEvent as SessionRetryScheduledEvent,
    SessionSkillActivatedEvent as SessionSkillActivatedEvent,
    SessionStepFirstTokenEvent as SessionStepFirstTokenEvent,
    SessionToolInputDeltaEvent as SessionToolInputDeltaEvent,
    SessionToolInputEndedEvent as SessionToolInputEndedEvent,
    AutomationPromptActionInput as AutomationPromptActionInput,
    ExperimentalJobUpdatedEvent as ExperimentalJobUpdatedEvent,
    SessionCompactionDeltaEvent as SessionCompactionDeltaEvent,
    SessionCompactionEndedEvent as SessionCompactionEndedEvent,
    SessionContextUsageBucketID as SessionContextUsageBucketID,
    SessionContextUsageMediaDim as SessionContextUsageMediaDim,
    SessionExecutionFailedEvent as SessionExecutionFailedEvent,
    SessionMessageAgentSelected as SessionMessageAgentSelected,
    SessionMessageAssistantText as SessionMessageAssistantText,
    SessionMessageAssistantTool as SessionMessageAssistantTool,
    SessionMessageModelSelected as SessionMessageModelSelected,
    SessionMetadataUpdatedEvent as SessionMetadataUpdatedEvent,
    SessionRevertCommittedEvent as SessionRevertCommittedEvent,
    ExperimentalPushUpdatedEvent as ExperimentalPushUpdatedEvent,
    ExperimentalSpaceResyncEvent as ExperimentalSpaceResyncEvent,
    SessionCompactionFailedEvent as SessionCompactionFailedEvent,
    SessionExecutionStartedEvent as SessionExecutionStartedEvent,
    SessionInboxSyntheticPayload as SessionInboxSyntheticPayload,
    SessionMessageAssistantRetry as SessionMessageAssistantRetry,
    SessionMessageToolStateError as SessionMessageToolStateError,
    SessionReasoningStartedEvent as SessionReasoningStartedEvent,
    SessionToolInputStartedEvent as SessionToolInputStartedEvent,
    VoiceWebSocketTransportInput as VoiceWebSocketTransportInput,
    ExperimentalSpaceDeletedEvent as ExperimentalSpaceDeletedEvent,
    ExperimentalSpaceUpdatedEvent as ExperimentalSpaceUpdatedEvent,
    SessionCompactionStartedEvent as SessionCompactionStartedEvent,
    SessionContextUsageBucketItem as SessionContextUsageBucketItem,
    SessionContextUsagePromptPart as SessionContextUsagePromptPart,
    SessionInboxCompactionPayload as SessionInboxCompactionPayload,
    SessionContextUsageCacheTokens as SessionContextUsageCacheTokens,
    SessionContextUsageItemRefKind as SessionContextUsageItemRefKind,
    SessionExecutionSucceededEvent as SessionExecutionSucceededEvent,
    SessionMessageCompactionFailed as SessionMessageCompactionFailed,
    SessionMessageLocationSwitched as SessionMessageLocationSwitched,
    SessionMessageToolStateRunning as SessionMessageToolStateRunning,
    IntegrationCommandAttemptStatus as IntegrationCommandAttemptStatus,
    SessionContextUsagePromptSource as SessionContextUsagePromptSource,
    SessionInstructionsUpdatedEvent as SessionInstructionsUpdatedEvent,
    SessionMessageCompactionRunning as SessionMessageCompactionRunning,
    InstallationUpdateAvailableEvent as InstallationUpdateAvailableEvent,
    SessionExecutionInterruptedEvent as SessionExecutionInterruptedEvent,
    SessionInboxDeliveryChangedEvent as SessionInboxDeliveryChangedEvent,
    SessionMessageAssistantReasoning as SessionMessageAssistantReasoning,
    SessionMessageToolStateCompleted as SessionMessageToolStateCompleted,
    SessionMessageToolStateStreaming as SessionMessageToolStateStreaming,
    SessionMessageCompactionCompleted as SessionMessageCompactionCompleted,
)
from .vc_get_params import VcGetParams as VcGetParams
from .mcp_add_params import McpAddParams as McpAddParams
from .pty_get_params import PtyGetParams as PtyGetParams
from .vc_base_params import VcBaseParams as VcBaseParams
from .vc_diff_params import VcDiffParams as VcDiffParams
from .vc_init_params import VcInitParams as VcInitParams
from .flag_get_params import FlagGetParams as FlagGetParams
from .mcp_list_params import McpListParams as McpListParams
from .pty_list_params import PtyListParams as PtyListParams
from .rpc_call_params import RpcCallParams as RpcCallParams
from .vc_get_response import VcGetResponse as VcGetResponse
from .agent_get_params import AgentGetParams as AgentGetParams
from .file_find_params import FileFindParams as FileFindParams
from .file_list_params import FileListParams as FileListParams
from .file_read_params import FileReadParams as FileReadParams
from .form_list_params import FormListParams as FormListParams
from .pty_get_response import PtyGetResponse as PtyGetResponse
from .shell_get_params import ShellGetParams as ShellGetParams
from .vc_base_response import VcBaseResponse as VcBaseResponse
from .vc_diff_response import VcDiffResponse as VcDiffResponse
from .vc_status_params import VcStatusParams as VcStatusParams
from .agent_list_params import AgentListParams as AgentListParams
from .config_get_params import ConfigGetParams as ConfigGetParams
from .file_watch_params import FileWatchParams as FileWatchParams
from .file_write_params import FileWriteParams as FileWriteParams
from .flag_get_response import FlagGetResponse as FlagGetResponse
from .mcp_list_response import McpListResponse as McpListResponse
from .mcp_remove_params import McpRemoveParams as McpRemoveParams
from .model_list_params import ModelListParams as ModelListParams
from .plugin_gui_params import PluginGuiParams as PluginGuiParams
from .pty_create_params import PtyCreateParams as PtyCreateParams
from .pty_list_response import PtyListResponse as PtyListResponse
from .pty_remove_params import PtyRemoveParams as PtyRemoveParams
from .pty_update_params import PtyUpdateParams as PtyUpdateParams
from .shell_list_params import ShellListParams as ShellListParams
from .skill_file_params import SkillFileParams as SkillFileParams
from .skill_list_params import SkillListParams as SkillListParams
from .agent_get_response import AgentGetResponse as AgentGetResponse
from .file_find_response import FileFindResponse as FileFindResponse
from .file_list_response import FileListResponse as FileListResponse
from .form_list_response import FormListResponse as FormListResponse
from .mcp_connect_params import McpConnectParams as McpConnectParams
from .plugin_list_params import PluginListParams as PluginListParams
from .session_log_params import SessionLogParams as SessionLogParams
from .shell_get_response import ShellGetResponse as ShellGetResponse
from .vc_status_response import VcStatusResponse as VcStatusResponse
from .agent_list_response import AgentListResponse as AgentListResponse
from .command_list_params import CommandListParams as CommandListParams
from .config_get_response import ConfigGetResponse as ConfigGetResponse
from .file_unwatch_params import FileUnwatchParams as FileUnwatchParams
from .file_write_response import FileWriteResponse as FileWriteResponse
from .location_get_params import LocationGetParams as LocationGetParams
from .message_list_params import MessageListParams as MessageListParams
from .model_list_response import ModelListResponse as ModelListResponse
from .plugin_check_params import PluginCheckParams as PluginCheckParams
from .plugin_gui_response import PluginGuiResponse as PluginGuiResponse
from .project_list_params import ProjectListParams as ProjectListParams
from .provider_get_params import ProviderGetParams as ProviderGetParams
from .pty_create_response import PtyCreateResponse as PtyCreateResponse
from .pty_update_response import PtyUpdateResponse as PtyUpdateResponse
from .session_diff_params import SessionDiffParams as SessionDiffParams
from .session_fork_params import SessionForkParams as SessionForkParams
from .session_list_params import SessionListParams as SessionListParams
from .session_move_params import SessionMoveParams as SessionMoveParams
from .session_view_params import SessionViewParams as SessionViewParams
from .shell_create_params import ShellCreateParams as ShellCreateParams
from .shell_list_response import ShellListResponse as ShellListResponse
from .shell_output_params import ShellOutputParams as ShellOutputParams
from .shell_remove_params import ShellRemoveParams as ShellRemoveParams
from .skill_list_response import SkillListResponse as SkillListResponse
from .usage_limits_params import UsageLimitsParams as UsageLimitsParams
from .config_update_params import ConfigUpdateParams as ConfigUpdateParams
from .generate_text_params import GenerateTextParams as GenerateTextParams
from .model_default_params import ModelDefaultParams as ModelDefaultParams
from .plugin_list_response import PluginListResponse as PluginListResponse
from .plugin_update_params import PluginUpdateParams as PluginUpdateParams
from .provider_list_params import ProviderListParams as ProviderListParams
from .session_shell_params import SessionShellParams as SessionShellParams
from .session_skill_params import SessionSkillParams as SessionSkillParams
from .session_stats_params import SessionStatsParams as SessionStatsParams
from .voice_session_params import VoiceSessionParams as VoiceSessionParams
from .worktree_list_params import WorktreeListParams as WorktreeListParams
from .command_list_response import CommandListResponse as CommandListResponse
from .generate_image_params import GenerateImageParams as GenerateImageParams
from .mcp_disconnect_params import McpDisconnectParams as McpDisconnectParams
from .plugin_check_response import PluginCheckResponse as PluginCheckResponse
from .project_list_response import ProjectListResponse as ProjectListResponse
from .project_update_params import ProjectUpdateParams as ProjectUpdateParams
from .provider_get_response import ProviderGetResponse as ProviderGetResponse
from .reference_list_params import ReferenceListParams as ReferenceListParams
from .session_create_params import SessionCreateParams as SessionCreateParams
from .session_diff_response import SessionDiffResponse as SessionDiffResponse
from .session_export_params import SessionExportParams as SessionExportParams
from .session_prompt_params import SessionPromptParams as SessionPromptParams
from .session_update_params import SessionUpdateParams as SessionUpdateParams
from .shell_create_response import ShellCreateResponse as ShellCreateResponse
from .shell_output_response import ShellOutputResponse as ShellOutputResponse
from .usage_limits_response import UsageLimitsResponse as UsageLimitsResponse
from .voice_models_response import VoiceModelsResponse as VoiceModelsResponse
from .config_shells_response import ConfigShellsResponse as ConfigShellsResponse
from .debug_heap_dump_params import DebugHeapDumpParams as DebugHeapDumpParams
from .event_subscribe_params import EventSubscribeParams as EventSubscribeParams
from .generate_text_response import GenerateTextResponse as GenerateTextResponse
from .integration_get_params import IntegrationGetParams as IntegrationGetParams
from .model_default_response import ModelDefaultResponse as ModelDefaultResponse
from .provider_list_response import ProviderListResponse as ProviderListResponse
from .session_command_params import SessionCommandParams as SessionCommandParams
from .session_compact_params import SessionCompactParams as SessionCompactParams
from .session_import__params import SessionImportParams as SessionImportParams
from .voice_session_response import VoiceSessionResponse as VoiceSessionResponse
from .websearch_query_params import WebsearchQueryParams as WebsearchQueryParams
from .worktree_create_params import WorktreeCreateParams as WorktreeCreateParams
from .worktree_remove_params import WorktreeRemoveParams as WorktreeRemoveParams
from .integration_list_params import IntegrationListParams as IntegrationListParams
from .permission_reply_params import PermissionReplyParams as PermissionReplyParams
from .reference_list_response import ReferenceListResponse as ReferenceListResponse
from .session_active_response import SessionActiveResponse as SessionActiveResponse
from .session_generate_params import SessionGenerateParams as SessionGenerateParams
from .worktree_refresh_params import WorktreeRefreshParams as WorktreeRefreshParams
from .credential_create_params import CredentialCreateParams as CredentialCreateParams
from .credential_list_response import CredentialListResponse as CredentialListResponse
from .credential_update_params import CredentialUpdateParams as CredentialUpdateParams
from .debug_heap_dump_response import DebugHeapDumpResponse as DebugHeapDumpResponse
from .integration_get_response import IntegrationGetResponse as IntegrationGetResponse
from .permission_create_params import PermissionCreateParams as PermissionCreateParams
from .permission_list_response import PermissionListResponse as PermissionListResponse
from .session_context_response import SessionContextResponse as SessionContextResponse
from .session_interrupt_params import SessionInterruptParams as SessionInterruptParams
from .session_synthetic_params import SessionSyntheticParams as SessionSyntheticParams
from .websearch_query_response import WebsearchQueryResponse as WebsearchQueryResponse
from .generate_decisions_params import GenerateDecisionsParams as GenerateDecisionsParams
from .integration_list_response import IntegrationListResponse as IntegrationListResponse
from .session_generate_response import SessionGenerateResponse as SessionGenerateResponse
from .permission_create_response import PermissionCreateResponse as PermissionCreateResponse
from .session_context_raw_params import SessionContextRawParams as SessionContextRawParams
from .session_environment_params import SessionEnvironmentParams as SessionEnvironmentParams
from .websearch_providers_params import WebsearchProvidersParams as WebsearchProvidersParams
from .session_switch_agent_params import SessionSwitchAgentParams as SessionSwitchAgentParams
from .session_switch_model_params import SessionSwitchModelParams as SessionSwitchModelParams
from .session_context_usage_params import SessionContextUsageParams as SessionContextUsageParams
from .websearch_providers_response import WebsearchProvidersResponse as WebsearchProvidersResponse
