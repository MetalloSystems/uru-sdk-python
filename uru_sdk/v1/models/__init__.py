"""Contains all the data models used in inputs/outputs"""

from .accept_node_support_request_body_type_0 import AcceptNodeSupportRequestBodyType0
from .accept_terms_body import AcceptTermsBody
from .accept_terms_body_type_0 import AcceptTermsBodyType0
from .access_allowlist import AccessAllowlist
from .access_allowlist_body import AccessAllowlistBody
from .access_allowlist_envelope import AccessAllowlistEnvelope
from .access_change import AccessChange
from .access_change_effect import AccessChangeEffect
from .access_kept import AccessKept
from .access_preview import AccessPreview
from .access_preview_envelope import AccessPreviewEnvelope
from .access_refusal import AccessRefusal
from .access_refusal_effect import AccessRefusalEffect
from .add_datastore_disks_request import AddDatastoreDisksRequest
from .add_group_body import AddGroupBody
from .add_own_passkey_body_type_0 import AddOwnPasskeyBodyType0
from .add_passkey_body import AddPasskeyBody
from .add_passkey_body_credential import AddPasskeyBodyCredential
from .add_static_route_request import AddStaticRouteRequest
from .ai_client_grant import AIClientGrant
from .ai_client_grant_envelope import AIClientGrantEnvelope
from .ai_client_grant_list_envelope import AIClientGrantListEnvelope
from .ai_client_record import AIClientRecord
from .ai_client_record_envelope import AIClientRecordEnvelope
from .ai_client_record_kind import AIClientRecordKind
from .ai_client_record_list_envelope import AIClientRecordListEnvelope
from .allocate_reserved_ip_request import AllocateReservedIPRequest
from .answer_file import AnswerFile
from .answer_file_envelope import AnswerFileEnvelope
from .answer_file_request import AnswerFileRequest
from .answer_file_request_answers import AnswerFileRequestAnswers
from .api_token import APIToken
from .api_token_created_envelope import APITokenCreatedEnvelope
from .api_token_list_envelope import APITokenListEnvelope
from .api_token_status import APITokenStatus
from .assign_folder_request import AssignFolderRequest
from .attach_host_device_request import AttachHostDeviceRequest
from .attach_host_device_request_type import AttachHostDeviceRequestType
from .attach_network_request import AttachNetworkRequest
from .attach_security_group_port_request import AttachSecurityGroupPortRequest
from .attach_uplink_node_request import AttachUplinkNodeRequest
from .audit_actor import AuditActor
from .audit_entry import AuditEntry
from .audit_entry_outcome import AuditEntryOutcome
from .audit_page import AuditPage
from .audit_page_envelope import AuditPageEnvelope
from .audit_resource import AuditResource
from .balancer_recommendation import BalancerRecommendation
from .balancer_recommendation_status import BalancerRecommendationStatus
from .balancer_settings import BalancerSettings
from .balancer_settings_automation_level import BalancerSettingsAutomationLevel
from .balancer_status import BalancerStatus
from .balancer_status_automation_level import BalancerStatusAutomationLevel
from .balancer_status_envelope import BalancerStatusEnvelope
from .begin_own_passkey_body_type_0 import BeginOwnPasskeyBodyType0
from .begin_own_totp_body_type_0 import BeginOwnTOTPBodyType0
from .bond_member import BondMember
from .bond_member_lacp_state import BondMemberLacpState
from .bond_status import BondStatus
from .bond_status_mode import BondStatusMode
from .breakglass_envelope import BreakglassEnvelope
from .breakglass_status import BreakglassStatus
from .change_password_body import ChangePasswordBody
from .check_my_privileges_body_type_0 import CheckMyPrivilegesBodyType0
from .clone_vm_request import CloneVMRequest
from .cloud_init_envelope import CloudInitEnvelope
from .cloud_init_record import CloudInitRecord
from .cluster import Cluster
from .cluster_access import ClusterAccess
from .cluster_envelope import ClusterEnvelope
from .cluster_gateway import ClusterGateway
from .cluster_gateway_request import ClusterGatewayRequest
from .cluster_list_envelope import ClusterListEnvelope
from .cluster_settings import ClusterSettings
from .cluster_settings_envelope import ClusterSettingsEnvelope
from .cluster_settings_tools_update import ClusterSettingsToolsUpdate
from .cluster_summary import ClusterSummary
from .cluster_update import ClusterUpdate
from .cluster_update_check import ClusterUpdateCheck
from .cluster_update_check_envelope import ClusterUpdateCheckEnvelope
from .cluster_update_check_node import ClusterUpdateCheckNode
from .cluster_update_check_node_maintenance_state import ClusterUpdateCheckNodeMaintenanceState
from .cluster_update_envelope import ClusterUpdateEnvelope
from .cluster_update_node import ClusterUpdateNode
from .cluster_update_node_maintenance_state import ClusterUpdateNodeMaintenanceState
from .cluster_update_node_outcome import ClusterUpdateNodeOutcome
from .cluster_update_node_status import ClusterUpdateNodeStatus
from .cluster_update_status import ClusterUpdateStatus
from .cluster_uplink import ClusterUplink
from .cluster_uplink_request import ClusterUplinkRequest
from .cluster_vm_metrics_envelope import ClusterVMMetricsEnvelope
from .cluster_vm_metrics_result import ClusterVMMetricsResult
from .confirm_own_totp_body_type_0 import ConfirmOwnTOTPBodyType0
from .cpu_baseline import CPUBaseline
from .cpu_baseline_model import CPUBaselineModel
from .cpu_baseline_node import CPUBaselineNode
from .cpu_baseline_vendor import CPUBaselineVendor
from .cpu_baselines import CPUBaselines
from .cpu_baselines_envelope import CPUBaselinesEnvelope
from .create_api_token_request import CreateAPITokenRequest
from .create_cluster_body import CreateClusterBody
from .create_datastore_request import CreateDatastoreRequest
from .create_datastore_request_type import CreateDatastoreRequestType
from .create_datastore_volume_body_type_0 import CreateDatastoreVolumeBodyType0
from .create_datastore_volume_request import CreateDatastoreVolumeRequest
from .create_first_admin_body import CreateFirstAdminBody
from .create_folder_request import CreateFolderRequest
from .create_folder_request_resource_type import CreateFolderRequestResourceType
from .create_identity_provider_request import CreateIdentityProviderRequest
from .create_identity_provider_request_provider_type import CreateIdentityProviderRequestProviderType
from .create_image_request import CreateImageRequest
from .create_image_request_format import CreateImageRequestFormat
from .create_install_answer_file_body_type_0 import CreateInstallAnswerFileBodyType0
from .create_install_seed_image_body_type_0 import CreateInstallSeedImageBodyType0
from .create_iscsi_target_body_type_0 import CreateISCSITargetBodyType0
from .create_my_api_token_body_type_0 import CreateMyAPITokenBodyType0
from .create_network_request import CreateNetworkRequest
from .create_network_request_kind import CreateNetworkRequestKind
from .create_permission_body_type_0 import CreatePermissionBodyType0
from .create_role_body_type_0 import CreateRoleBodyType0
from .create_router_request import CreateRouterRequest
from .create_security_group_request import CreateSecurityGroupRequest
from .create_security_group_rule_request import CreateSecurityGroupRuleRequest
from .create_security_group_rule_request_direction import CreateSecurityGroupRuleRequestDirection
from .create_security_group_rule_request_protocol import CreateSecurityGroupRuleRequestProtocol
from .create_service_account_api_key_body_type_0 import CreateServiceAccountAPIKeyBodyType0
from .create_service_account_api_key_request import CreateServiceAccountAPIKeyRequest
from .create_service_account_request import CreateServiceAccountRequest
from .create_setup_key_body_type_0 import CreateSetupKeyBodyType0
from .create_setup_token_request import CreateSetupTokenRequest
from .create_snapshot_request import CreateSnapshotRequest
from .create_uplink_request import CreateUplinkRequest
from .create_uplink_request_lacp_rate import CreateUplinkRequestLacpRate
from .create_uplink_request_teaming_mode import CreateUplinkRequestTeamingMode
from .create_user_body import CreateUserBody
from .create_vm_request import CreateVMRequest
from .create_vm_request_ha_restart_priority import CreateVMRequestHaRestartPriority
from .create_vm_request_video_model import CreateVMRequestVideoModel
from .create_vpn_client_body_type_0 import CreateVPNClientBodyType0
from .create_vpn_connection_body_type_0 import CreateVPNConnectionBodyType0
from .created_api_token import CreatedAPIToken
from .created_api_token_status import CreatedAPITokenStatus
from .created_scim_token import CreatedSCIMToken
from .created_setup_token import CreatedSetupToken
from .current_session import CurrentSession
from .current_session_envelope import CurrentSessionEnvelope
from .datastore_chunk import DatastoreChunk
from .datastore_chunk_envelope import DatastoreChunkEnvelope
from .datastore_cluster_usage import DatastoreClusterUsage
from .datastore_config_request import DatastoreConfigRequest
from .datastore_config_request_raid_level import DatastoreConfigRequestRaidLevel
from .datastore_config_response import DatastoreConfigResponse
from .datastore_config_response_raid_level import DatastoreConfigResponseRaidLevel
from .datastore_envelope import DatastoreEnvelope
from .datastore_file import DatastoreFile
from .datastore_file_list_envelope import DatastoreFileListEnvelope
from .datastore_list_envelope import DatastoreListEnvelope
from .datastore_node import DatastoreNode
from .datastore_node_state import DatastoreNodeState
from .datastore_response import DatastoreResponse
from .datastore_response_type import DatastoreResponseType
from .datastore_stats_envelope import DatastoreStatsEnvelope
from .datastore_task import DatastoreTask
from .datastore_task_ref import DatastoreTaskRef
from .datastore_task_ref_envelope import DatastoreTaskRefEnvelope
from .datastore_task_type import DatastoreTaskType
from .datastore_upload import DatastoreUpload
from .datastore_upload_envelope import DatastoreUploadEnvelope
from .datastore_usage import DatastoreUsage
from .datastore_usage_envelope import DatastoreUsageEnvelope
from .deployment_checks import DeploymentChecks
from .deployment_checks_envelope import DeploymentChecksEnvelope
from .disk_input import DiskInput
from .disk_input_bus import DiskInputBus
from .disk_input_format import DiskInputFormat
from .disk_input_type import DiskInputType
from .disk_record import DiskRecord
from .disk_record_bus import DiskRecordBus
from .disk_record_type import DiskRecordType
from .effective_access import EffectiveAccess
from .effective_access_envelope import EffectiveAccessEnvelope
from .effective_access_source import EffectiveAccessSource
from .enable_vpn_body_type_0 import EnableVPNBodyType0
from .enable_vpn_remote_access_body_type_0 import EnableVPNRemoteAccessBodyType0
from .enable_vpn_request import EnableVPNRequest
from .enrollment_ca import EnrollmentCA
from .envelope import Envelope
from .error_response import ErrorResponse
from .evacuation_blocker import EvacuationBlocker
from .evacuation_blocker_status import EvacuationBlockerStatus
from .evacuation_check_envelope import EvacuationCheckEnvelope
from .evacuation_check_type_0 import EvacuationCheckType0
from .factor_change_body import FactorChangeBody
from .factor_change_body_passkey import FactorChangeBodyPasskey
from .failover_capacity import FailoverCapacity
from .fleet_summary import FleetSummary
from .fleet_summary_envelope import FleetSummaryEnvelope
from .fleet_summary_node_vms import FleetSummaryNodeVms
from .folder_delete_preview import FolderDeletePreview
from .folder_delete_preview_envelope import FolderDeletePreviewEnvelope
from .folder_delete_preview_moves import FolderDeletePreviewMoves
from .folder_envelope import FolderEnvelope
from .folder_info import FolderInfo
from .folder_info_access import FolderInfoAccess
from .folder_info_resource_type import FolderInfoResourceType
from .folder_list_envelope import FolderListEnvelope
from .folder_node import FolderNode
from .folder_node_access import FolderNodeAccess
from .folder_node_resource_type import FolderNodeResourceType
from .folder_tree_envelope import FolderTreeEnvelope
from .get_balancer_status import GetBalancerStatus
from .get_cluster_vm_usage_include import GetClusterVMUsageInclude
from .get_cluster_vm_usage_sort_by import GetClusterVMUsageSortBy
from .guest_agent_info import GuestAgentInfo
from .guest_agent_info_envelope import GuestAgentInfoEnvelope
from .guest_exec_request import GuestExecRequest
from .guest_file import GuestFile
from .guest_file_encoding import GuestFileEncoding
from .guest_file_envelope import GuestFileEnvelope
from .guest_file_system import GuestFileSystem
from .guest_file_write_envelope import GuestFileWriteEnvelope
from .guest_file_write_result import GuestFileWriteResult
from .guest_memory_type_0 import GuestMemoryType0
from .guest_tools import GuestTools
from .guest_tools_envelope import GuestToolsEnvelope
from .guest_tools_interface import GuestToolsInterface
from .guest_tools_os_type_0 import GuestToolsOSType0
from .guest_tools_setup_type_0 import GuestToolsSetupType0
from .guest_tools_setup_type_0_phase import GuestToolsSetupType0Phase
from .guest_tools_status import GuestToolsStatus
from .guest_tools_update_type_0 import GuestToolsUpdateType0
from .guest_tools_update_type_0_phase import GuestToolsUpdateType0Phase
from .guest_write_file_request import GuestWriteFileRequest
from .guest_write_file_request_encoding import GuestWriteFileRequestEncoding
from .ha_protection import HAProtection
from .ha_settings import HASettings
from .ha_settings_default_restart_priority import HASettingsDefaultRestartPriority
from .ha_settings_isolation_response import HASettingsIsolationResponse
from .ha_settings_update import HASettingsUpdate
from .ha_settings_update_default_restart_priority import HASettingsUpdateDefaultRestartPriority
from .ha_settings_update_isolation_response import HASettingsUpdateIsolationResponse
from .ha_status import HAStatus
from .ha_status_envelope import HAStatusEnvelope
from .host_device_info import HostDeviceInfo
from .host_device_info_type import HostDeviceInfoType
from .host_device_list_envelope import HostDeviceListEnvelope
from .host_disk import HostDisk
from .host_disk_finding import HostDiskFinding
from .host_disk_list_envelope import HostDiskListEnvelope
from .host_disk_status import HostDiskStatus
from .id_p_group import IdPGroup
from .id_p_group_envelope import IdPGroupEnvelope
from .id_p_group_list_envelope import IdPGroupListEnvelope
from .id_p_group_member import IdPGroupMember
from .id_p_group_member_list_envelope import IdPGroupMemberListEnvelope
from .identity_provider_callback_url import IdentityProviderCallbackURL
from .identity_provider_callback_url_envelope import IdentityProviderCallbackURLEnvelope
from .identity_provider_config import IdentityProviderConfig
from .identity_provider_config_request import IdentityProviderConfigRequest
from .identity_provider_config_request_security import IdentityProviderConfigRequestSecurity
from .identity_provider_config_security import IdentityProviderConfigSecurity
from .identity_provider_envelope import IdentityProviderEnvelope
from .identity_provider_info import IdentityProviderInfo
from .identity_provider_info_provider_type import IdentityProviderInfoProviderType
from .identity_provider_list_envelope import IdentityProviderListEnvelope
from .iface_input import IfaceInput
from .iface_input_model import IfaceInputModel
from .iface_record import IfaceRecord
from .iface_record_model import IfaceRecordModel
from .image_defaults import ImageDefaults
from .image_defaults_disk_bus import ImageDefaultsDiskBus
from .image_defaults_firmware import ImageDefaultsFirmware
from .image_defaults_nic_model import ImageDefaultsNicModel
from .image_defaults_os_family import ImageDefaultsOsFamily
from .image_disk import ImageDisk
from .image_envelope import ImageEnvelope
from .image_info import ImageInfo
from .image_info_kind import ImageInfoKind
from .image_info_source_format import ImageInfoSourceFormat
from .image_info_status import ImageInfoStatus
from .image_list_envelope import ImageListEnvelope
from .image_task import ImageTask
from .image_task_ref import ImageTaskRef
from .image_task_ref_envelope import ImageTaskRefEnvelope
from .image_task_type import ImageTaskType
from .import_datastore_file_request import ImportDatastoreFileRequest
from .install_update_request import InstallUpdateRequest
from .iscsi_portal import ISCSIPortal
from .iscsi_session import ISCSISession
from .iscsi_session_disk import ISCSISessionDisk
from .iscsi_target import ISCSITarget
from .iscsi_target_envelope import ISCSITargetEnvelope
from .iscsi_target_list_envelope import ISCSITargetListEnvelope
from .iscsi_target_node import ISCSITargetNode
from .iscsi_target_request import ISCSITargetRequest
from .license_envelope import LicenseEnvelope
from .license_info import LicenseInfo
from .license_info_limits import LicenseInfoLimits
from .license_info_status import LicenseInfoStatus
from .license_info_usage import LicenseInfoUsage
from .licensed_features import LicensedFeatures
from .list_images_kind import ListImagesKind
from .metallo_reporting import MetalloReporting
from .metallo_reporting_body import MetalloReportingBody
from .metallo_reporting_envelope import MetalloReportingEnvelope
from .metallo_reporting_preview import MetalloReportingPreview
from .metallo_reporting_preview_envelope import MetalloReportingPreviewEnvelope
from .metallo_reporting_request_type_0_body import MetalloReportingRequestType0Body
from .metallo_reporting_request_type_0_content_type import MetalloReportingRequestType0ContentType
from .metric_point import MetricPoint
from .metric_series import MetricSeries
from .metric_series_labels import MetricSeriesLabels
from .metrics_envelope import MetricsEnvelope
from .metrics_result import MetricsResult
from .mfa_policy import MFAPolicy
from .mfa_policy_body import MfaPolicyBody
from .mfa_policy_body_required import MfaPolicyBodyRequired
from .mfa_policy_envelope import MFAPolicyEnvelope
from .mfa_policy_required import MFAPolicyRequired
from .mfa_status import MFAStatus
from .mfa_status_envelope import MFAStatusEnvelope
from .migrate_vm_request import MigrateVMRequest
from .move_folder_request import MoveFolderRequest
from .move_node_body import MoveNodeBody
from .my_permissions import MyPermissions
from .my_permissions_envelope import MyPermissionsEnvelope
from .named_ref import NamedRef
from .network_cluster_usage import NetworkClusterUsage
from .network_envelope import NetworkEnvelope
from .network_info import NetworkInfo
from .network_info_kind import NetworkInfoKind
from .network_list_envelope import NetworkListEnvelope
from .network_outbound import NetworkOutbound
from .network_outbound_path import NetworkOutboundPath
from .network_router_rule import NetworkRouterRule
from .network_usage import NetworkUsage
from .network_usage_envelope import NetworkUsageEnvelope
from .node import Node
from .node_counts import NodeCounts
from .node_envelope import NodeEnvelope
from .node_ha_state import NodeHaState
from .node_ha_status import NodeHAStatus
from .node_ha_status_state import NodeHAStatusState
from .node_ha_status_status import NodeHAStatusStatus
from .node_iscsi import NodeISCSI
from .node_iscsi_envelope import NodeISCSIEnvelope
from .node_list_envelope import NodeListEnvelope
from .node_load import NodeLoad
from .node_maintenance_state import NodeMaintenanceState
from .node_metrics_summary import NodeMetricsSummary
from .node_metrics_summary_envelope import NodeMetricsSummaryEnvelope
from .node_network_status import NodeNetworkStatus
from .node_network_status_envelope import NodeNetworkStatusEnvelope
from .node_op_result import NodeOpResult
from .node_status import NodeStatus
from .node_storage_port_info import NodeStoragePortInfo
from .node_storage_port_info_state import NodeStoragePortInfoState
from .node_storage_port_list_envelope import NodeStoragePortListEnvelope
from .node_summary import NodeSummary
from .node_summary_stats import NodeSummaryStats
from .node_support import NodeSupport
from .node_support_envelope import NodeSupportEnvelope
from .node_support_state import NodeSupportState
from .node_tep_info import NodeTEPInfo
from .node_tep_info_state import NodeTEPInfoState
from .node_tep_list_envelope import NodeTEPListEnvelope
from .node_tunnel import NodeTunnel
from .object_ref import ObjectRef
from .object_ref_kind import ObjectRefKind
from .open_datastore_upload_request import OpenDatastoreUploadRequest
from .open_image_upload_request import OpenImageUploadRequest
from .overlay_transport import OverlayTransport
from .overlay_transport_addressing import OverlayTransportAddressing
from .overlay_transport_envelope import OverlayTransportEnvelope
from .overlay_transport_result import OverlayTransportResult
from .overlay_transport_result_envelope import OverlayTransportResultEnvelope
from .passkey import Passkey
from .passkey_added import PasskeyAdded
from .passkey_added_envelope import PasskeyAddedEnvelope
from .passkey_options import PasskeyOptions
from .passkey_options_envelope import PasskeyOptionsEnvelope
from .passkey_options_options import PasskeyOptionsOptions
from .password_link import PasswordLink
from .password_link_envelope import PasswordLinkEnvelope
from .password_link_kind import PasswordLinkKind
from .password_link_state import PasswordLinkState
from .password_link_state_kind import PasswordLinkStateKind
from .password_link_state_status import PasswordLinkStateStatus
from .permission import Permission
from .permission_change import PermissionChange
from .permission_envelope import PermissionEnvelope
from .permission_list_envelope import PermissionListEnvelope
from .permission_object_kind import PermissionObjectKind
from .permission_principal import PermissionPrincipal
from .permission_principal_kind import PermissionPrincipalKind
from .permission_request import PermissionRequest
from .pool_disk import PoolDisk
from .pool_stats import PoolStats
from .pool_stats_health import PoolStatsHealth
from .port_envelope import PortEnvelope
from .port_info import PortInfo
from .port_list_envelope import PortListEnvelope
from .privilege import Privilege
from .privilege_answer import PrivilegeAnswer
from .privilege_answer_kind import PrivilegeAnswerKind
from .privilege_answer_list_envelope import PrivilegeAnswerListEnvelope
from .privilege_area import PrivilegeArea
from .privilege_check import PrivilegeCheck
from .privilege_check_kind import PrivilegeCheckKind
from .privilege_checks import PrivilegeChecks
from .privilege_list_envelope import PrivilegeListEnvelope
from .product_analytics import ProductAnalytics
from .product_analytics_envelope import ProductAnalyticsEnvelope
from .product_analytics_event import ProductAnalyticsEvent
from .product_analytics_property import ProductAnalyticsProperty
from .reconfigure_vm_request import ReconfigureVMRequest
from .reconfigure_vm_request_video_model import ReconfigureVMRequestVideoModel
from .recovery_codes import RecoveryCodes
from .recovery_codes_envelope import RecoveryCodesEnvelope
from .redeem_setup_key_body_type_0 import RedeemSetupKeyBodyType0
from .redeem_setup_token_body import RedeemSetupTokenBody
from .regenerate_own_recovery_codes_body_type_0 import RegenerateOwnRecoveryCodesBodyType0
from .remove_own_mfa_body_type_0 import RemoveOwnMFABodyType0
from .remove_own_passkey_body_type_0 import RemoveOwnPasskeyBodyType0
from .remove_own_totp_body_type_0 import RemoveOwnTOTPBodyType0
from .rename_datastore_request import RenameDatastoreRequest
from .rename_folder_request import RenameFolderRequest
from .rename_resource_request import RenameResourceRequest
from .rename_snapshot_request import RenameSnapshotRequest
from .replace_datastore_disk_request import ReplaceDatastoreDiskRequest
from .reported_nic import ReportedNIC
from .reserved_ip_envelope import ReservedIPEnvelope
from .reserved_ip_info import ReservedIPInfo
from .reserved_ip_list_envelope import ReservedIPListEnvelope
from .role import Role
from .role_builtin import RoleBuiltin
from .role_envelope import RoleEnvelope
from .role_list_envelope import RoleListEnvelope
from .role_request import RoleRequest
from .router_cluster_usage import RouterClusterUsage
from .router_envelope import RouterEnvelope
from .router_gateway import RouterGateway
from .router_info import RouterInfo
from .router_interface_envelope import RouterInterfaceEnvelope
from .router_interface_info import RouterInterfaceInfo
from .router_interface_list_envelope import RouterInterfaceListEnvelope
from .router_list_envelope import RouterListEnvelope
from .router_network import RouterNetwork
from .router_usage import RouterUsage
from .router_usage_envelope import RouterUsageEnvelope
from .sanlun import SANLUN
from .sanlun_list_envelope import SANLUNListEnvelope
from .sanlun_status import SANLUNStatus
from .scim_provisioning import SCIMProvisioning
from .scim_provisioning_envelope import SCIMProvisioningEnvelope
from .scim_token import SCIMToken
from .scim_token_created_envelope import SCIMTokenCreatedEnvelope
from .security_group_envelope import SecurityGroupEnvelope
from .security_group_info import SecurityGroupInfo
from .security_group_list_envelope import SecurityGroupListEnvelope
from .security_group_port_envelope import SecurityGroupPortEnvelope
from .security_group_port_info import SecurityGroupPortInfo
from .security_group_port_list_envelope import SecurityGroupPortListEnvelope
from .security_group_rule_envelope import SecurityGroupRuleEnvelope
from .security_group_rule_info import SecurityGroupRuleInfo
from .security_group_rule_info_direction import SecurityGroupRuleInfoDirection
from .security_group_rule_info_protocol import SecurityGroupRuleInfoProtocol
from .security_group_rule_list_envelope import SecurityGroupRuleListEnvelope
from .seed_image_request import SeedImageRequest
from .service_account_created import ServiceAccountCreated
from .service_account_created_envelope import ServiceAccountCreatedEnvelope
from .service_account_envelope import ServiceAccountEnvelope
from .service_account_info import ServiceAccountInfo
from .service_account_list_envelope import ServiceAccountListEnvelope
from .service_account_secret import ServiceAccountSecret
from .service_account_secret_created import ServiceAccountSecretCreated
from .service_account_secret_created_envelope import ServiceAccountSecretCreatedEnvelope
from .service_account_secret_list_envelope import ServiceAccountSecretListEnvelope
from .session import Session
from .session_list_envelope import SessionListEnvelope
from .session_policy import SessionPolicy
from .session_policy_envelope import SessionPolicyEnvelope
from .set_access_allowlist_body_type_0 import SetAccessAllowlistBodyType0
from .set_ai_capabilities_request import SetAICapabilitiesRequest
from .set_ai_client_capabilities_body_type_0 import SetAIClientCapabilitiesBodyType0
from .set_cloud_init_request import SetCloudInitRequest
from .set_gateway_request import SetGatewayRequest
from .set_metallo_reporting_body_type_0 import SetMetalloReportingBodyType0
from .set_mfa_policy_body_type_0 import SetMFAPolicyBodyType0
from .set_my_ai_client_capabilities_body_type_0 import SetMyAIClientCapabilitiesBodyType0
from .set_overlay_transport_request import SetOverlayTransportRequest
from .set_overlay_transport_request_addressing import SetOverlayTransportRequestAddressing
from .set_password_body import SetPasswordBody
from .set_port_qo_s_request import SetPortQoSRequest
from .set_port_security_request import SetPortSecurityRequest
from .set_service_account_ai_capabilities_body_type_0 import SetServiceAccountAICapabilitiesBodyType0
from .set_session_policy_body_type_0 import SetSessionPolicyBodyType0
from .set_storage_network_request import SetStorageNetworkRequest
from .set_storage_path_request import SetStoragePathRequest
from .set_storage_path_request_addressing import SetStoragePathRequestAddressing
from .set_uplink_node_ni_cs_request import SetUplinkNodeNICsRequest
from .set_vmha_request import SetVMHARequest
from .set_vmha_request_restart_priority import SetVMHARequestRestartPriority
from .set_vmha_settings_body_type_0 import SetVMHASettingsBodyType0
from .set_windows_setup_body_type_0 import SetWindowsSetupBodyType0
from .setup_code_body import SetupCodeBody
from .setup_key_created_envelope import SetupKeyCreatedEnvelope
from .setup_key_enrollment import SetupKeyEnrollment
from .setup_key_enrollment_envelope import SetupKeyEnrollmentEnvelope
from .setup_key_list_envelope import SetupKeyListEnvelope
from .setup_key_redeemed import SetupKeyRedeemed
from .setup_key_redeemed_envelope import SetupKeyRedeemedEnvelope
from .setup_key_trust import SetupKeyTrust
from .setup_key_trust_envelope import SetupKeyTrustEnvelope
from .setup_progress import SetupProgress
from .setup_progress_envelope import SetupProgressEnvelope
from .setup_status import SetupStatus
from .setup_status_envelope import SetupStatusEnvelope
from .setup_token import SetupToken
from .setup_token_status import SetupTokenStatus
from .sizing_advice import SizingAdvice
from .snapshot_envelope import SnapshotEnvelope
from .snapshot_list_envelope import SnapshotListEnvelope
from .snapshot_record import SnapshotRecord
from .snapshot_record_status import SnapshotRecordStatus
from .snapshot_task_ref import SnapshotTaskRef
from .snapshot_task_ref_envelope import SnapshotTaskRefEnvelope
from .start_cluster_update_request import StartClusterUpdateRequest
from .static_route_envelope import StaticRouteEnvelope
from .static_route_info import StaticRouteInfo
from .static_route_list_envelope import StaticRouteListEnvelope
from .storage_network import StorageNetwork
from .storage_network_envelope import StorageNetworkEnvelope
from .storage_network_result import StorageNetworkResult
from .storage_network_result_envelope import StorageNetworkResultEnvelope
from .storage_path import StoragePath
from .storage_path_addressing import StoragePathAddressing
from .summary import Summary
from .summary_problem import SummaryProblem
from .summary_problem_kind import SummaryProblemKind
from .summary_stat import SummaryStat
from .support_accept_request import SupportAcceptRequest
from .support_event import SupportEvent
from .support_event_type import SupportEventType
from .support_grant_type_0 import SupportGrantType0
from .support_password_key import SupportPasswordKey
from .support_password_key_envelope import SupportPasswordKeyEnvelope
from .support_request_type_0 import SupportRequestType0
from .support_sealed_password import SupportSealedPassword
from .support_turn_on_request import SupportTurnOnRequest
from .task import Task
from .task_counts import TaskCounts
from .task_envelope import TaskEnvelope
from .task_initiator_client_type_0 import TaskInitiatorClientType0
from .task_initiator_type_0 import TaskInitiatorType0
from .task_initiator_type_0_channel import TaskInitiatorType0Channel
from .task_initiator_type_0_kind import TaskInitiatorType0Kind
from .task_initiator_type_0_reason import TaskInitiatorType0Reason
from .task_list_envelope import TaskListEnvelope
from .task_outcome import TaskOutcome
from .task_ref import TaskRef
from .task_ref_envelope import TaskRefEnvelope
from .task_resource_type import TaskResourceType
from .task_result_type_0 import TaskResultType0
from .task_status import TaskStatus
from .totp_code_body import TotpCodeBody
from .totp_enrollment import TOTPEnrollment
from .totp_enrollment_envelope import TOTPEnrollmentEnvelope
from .trust_setup_key_body_type_0 import TrustSetupKeyBodyType0
from .trust_setup_token_body import TrustSetupTokenBody
from .tunnel_peer import TunnelPeer
from .turn_on_node_support_body_type_0 import TurnOnNodeSupportBodyType0
from .update_catalog import UpdateCatalog
from .update_catalog_envelope import UpdateCatalogEnvelope
from .update_cluster_body import UpdateClusterBody
from .update_cluster_settings_body_type_0 import UpdateClusterSettingsBodyType0
from .update_cluster_settings_request import UpdateClusterSettingsRequest
from .update_cluster_settings_request_tools_update import UpdateClusterSettingsRequestToolsUpdate
from .update_datastore_config_request import UpdateDatastoreConfigRequest
from .update_group_body import UpdateGroupBody
from .update_identity_provider_request import UpdateIdentityProviderRequest
from .update_image_request import UpdateImageRequest
from .update_iscsi_target_body_type_0 import UpdateISCSITargetBodyType0
from .update_license_request import UpdateLicenseRequest
from .update_network_request import UpdateNetworkRequest
from .update_permission_body_type_0 import UpdatePermissionBodyType0
from .update_release_envelope import UpdateReleaseEnvelope
from .update_release_type_0 import UpdateReleaseType0
from .update_reserved_ip_request import UpdateReservedIPRequest
from .update_role_body_type_0 import UpdateRoleBodyType0
from .update_router_request import UpdateRouterRequest
from .update_security_group_request import UpdateSecurityGroupRequest
from .update_uplink_request import UpdateUplinkRequest
from .update_uplink_request_lacp_rate import UpdateUplinkRequestLacpRate
from .update_uplink_request_teaming_mode import UpdateUplinkRequestTeamingMode
from .update_user_body import UpdateUserBody
from .update_vpn_body_type_0 import UpdateVPNBodyType0
from .update_vpn_client_body_type_0 import UpdateVPNClientBodyType0
from .update_vpn_client_request import UpdateVPNClientRequest
from .update_vpn_connection_body_type_0 import UpdateVPNConnectionBodyType0
from .update_vpn_gateway_request import UpdateVPNGatewayRequest
from .updates_check import UpdatesCheck
from .uplink_envelope import UplinkEnvelope
from .uplink_info import UplinkInfo
from .uplink_info_lacp_rate import UplinkInfoLacpRate
from .uplink_info_role import UplinkInfoRole
from .uplink_info_teaming_mode import UplinkInfoTeamingMode
from .uplink_list_envelope import UplinkListEnvelope
from .uplink_node_envelope import UplinkNodeEnvelope
from .uplink_node_info import UplinkNodeInfo
from .uplink_node_list_envelope import UplinkNodeListEnvelope
from .uplink_node_status import UplinkNodeStatus
from .uplink_node_status_envelope import UplinkNodeStatusEnvelope
from .uplink_node_status_lacp_rate import UplinkNodeStatusLacpRate
from .uplink_node_status_teaming_mode import UplinkNodeStatusTeamingMode
from .uplink_update_envelope import UplinkUpdateEnvelope
from .uplink_update_result import UplinkUpdateResult
from .usage_names import UsageNames
from .usage_stat import UsageStat
from .usage_thresholds import UsageThresholds
from .user_envelope import UserEnvelope
from .user_groups import UserGroups
from .user_groups_envelope import UserGroupsEnvelope
from .user_info import UserInfo
from .user_info_source import UserInfoSource
from .user_list_envelope import UserListEnvelope
from .version_envelope import VersionEnvelope
from .version_info import VersionInfo
from .vm_counts import VMCounts
from .vm_envelope import VMEnvelope
from .vm_failover import VMFailover
from .vm_failover_state import VMFailoverState
from .vm_list_envelope import VMListEnvelope
from .vm_metrics import VMMetrics
from .vm_record import VMRecord
from .vm_record_ha_guest_monitoring import VMRecordHaGuestMonitoring
from .vm_record_ha_restart_priority import VMRecordHaRestartPriority
from .vm_record_status import VMRecordStatus
from .vm_record_video_model import VMRecordVideoModel
from .vm_usage import VMUsage
from .vm_usage_report import VMUsageReport
from .vm_usage_report_envelope import VMUsageReportEnvelope
from .vm_usage_status import VMUsageStatus
from .volume import Volume
from .volume_list_envelope import VolumeListEnvelope
from .vpn_client_config import VPNClientConfig
from .vpn_client_config_envelope import VPNClientConfigEnvelope
from .vpn_client_created import VPNClientCreated
from .vpn_client_created_envelope import VPNClientCreatedEnvelope
from .vpn_client_envelope import VPNClientEnvelope
from .vpn_client_info import VPNClientInfo
from .vpn_client_list_envelope import VPNClientListEnvelope
from .vpn_client_request import VPNClientRequest
from .vpn_client_status import VPNClientStatus
from .vpn_client_status_state import VPNClientStatusState
from .vpn_connection_envelope import VPNConnectionEnvelope
from .vpn_connection_info import VPNConnectionInfo
from .vpn_connection_info_dpd_action import VPNConnectionInfoDpdAction
from .vpn_connection_info_ike_version import VPNConnectionInfoIkeVersion
from .vpn_connection_info_start_action import VPNConnectionInfoStartAction
from .vpn_connection_list_envelope import VPNConnectionListEnvelope
from .vpn_connection_request import VPNConnectionRequest
from .vpn_connection_request_dpd_action import VPNConnectionRequestDpdAction
from .vpn_connection_request_ike_version import VPNConnectionRequestIkeVersion
from .vpn_connection_request_start_action import VPNConnectionRequestStartAction
from .vpn_connection_status import VPNConnectionStatus
from .vpn_connection_status_state import VPNConnectionStatusState
from .vpn_gateway_envelope import VPNGatewayEnvelope
from .vpn_gateway_info import VPNGatewayInfo
from .vpn_gateway_info_state import VPNGatewayInfoState
from .vpn_gateway_list_envelope import VPNGatewayListEnvelope
from .vpn_gateway_status import VPNGatewayStatus
from .vpn_gateway_status_envelope import VPNGatewayStatusEnvelope
from .vpn_proposal import VPNProposal
from .vpn_remote_access_envelope import VPNRemoteAccessEnvelope
from .vpn_remote_access_info import VPNRemoteAccessInfo
from .vpn_remote_access_request import VPNRemoteAccessRequest
from .windows_setup import WindowsSetup
from .windows_setup_domain_type_0 import WindowsSetupDomainType0
from .windows_setup_envelope import WindowsSetupEnvelope
from .windows_setup_interface import WindowsSetupInterface
from .windows_setup_phase import WindowsSetupPhase
from .windows_setup_request import WindowsSetupRequest
from .windows_setup_step import WindowsSetupStep
from .windows_setup_step_name import WindowsSetupStepName
from .wipe_leftover_lun_request import WipeLeftoverLUNRequest
from .wipe_leftover_request import WipeLeftoverRequest

__all__ = (
    "AcceptNodeSupportRequestBodyType0",
    "AcceptTermsBody",
    "AcceptTermsBodyType0",
    "AccessAllowlist",
    "AccessAllowlistBody",
    "AccessAllowlistEnvelope",
    "AccessChange",
    "AccessChangeEffect",
    "AccessKept",
    "AccessPreview",
    "AccessPreviewEnvelope",
    "AccessRefusal",
    "AccessRefusalEffect",
    "AddDatastoreDisksRequest",
    "AddGroupBody",
    "AddOwnPasskeyBodyType0",
    "AddPasskeyBody",
    "AddPasskeyBodyCredential",
    "AddStaticRouteRequest",
    "AIClientGrant",
    "AIClientGrantEnvelope",
    "AIClientGrantListEnvelope",
    "AIClientRecord",
    "AIClientRecordEnvelope",
    "AIClientRecordKind",
    "AIClientRecordListEnvelope",
    "AllocateReservedIPRequest",
    "AnswerFile",
    "AnswerFileEnvelope",
    "AnswerFileRequest",
    "AnswerFileRequestAnswers",
    "APIToken",
    "APITokenCreatedEnvelope",
    "APITokenListEnvelope",
    "APITokenStatus",
    "AssignFolderRequest",
    "AttachHostDeviceRequest",
    "AttachHostDeviceRequestType",
    "AttachNetworkRequest",
    "AttachSecurityGroupPortRequest",
    "AttachUplinkNodeRequest",
    "AuditActor",
    "AuditEntry",
    "AuditEntryOutcome",
    "AuditPage",
    "AuditPageEnvelope",
    "AuditResource",
    "BalancerRecommendation",
    "BalancerRecommendationStatus",
    "BalancerSettings",
    "BalancerSettingsAutomationLevel",
    "BalancerStatus",
    "BalancerStatusAutomationLevel",
    "BalancerStatusEnvelope",
    "BeginOwnPasskeyBodyType0",
    "BeginOwnTOTPBodyType0",
    "BondMember",
    "BondMemberLacpState",
    "BondStatus",
    "BondStatusMode",
    "BreakglassEnvelope",
    "BreakglassStatus",
    "ChangePasswordBody",
    "CheckMyPrivilegesBodyType0",
    "CloneVMRequest",
    "CloudInitEnvelope",
    "CloudInitRecord",
    "Cluster",
    "ClusterAccess",
    "ClusterEnvelope",
    "ClusterGateway",
    "ClusterGatewayRequest",
    "ClusterListEnvelope",
    "ClusterSettings",
    "ClusterSettingsEnvelope",
    "ClusterSettingsToolsUpdate",
    "ClusterSummary",
    "ClusterUpdate",
    "ClusterUpdateCheck",
    "ClusterUpdateCheckEnvelope",
    "ClusterUpdateCheckNode",
    "ClusterUpdateCheckNodeMaintenanceState",
    "ClusterUpdateEnvelope",
    "ClusterUpdateNode",
    "ClusterUpdateNodeMaintenanceState",
    "ClusterUpdateNodeOutcome",
    "ClusterUpdateNodeStatus",
    "ClusterUpdateStatus",
    "ClusterUplink",
    "ClusterUplinkRequest",
    "ClusterVMMetricsEnvelope",
    "ClusterVMMetricsResult",
    "ConfirmOwnTOTPBodyType0",
    "CPUBaseline",
    "CPUBaselineModel",
    "CPUBaselineNode",
    "CPUBaselines",
    "CPUBaselinesEnvelope",
    "CPUBaselineVendor",
    "CreateAPITokenRequest",
    "CreateClusterBody",
    "CreatedAPIToken",
    "CreatedAPITokenStatus",
    "CreateDatastoreRequest",
    "CreateDatastoreRequestType",
    "CreateDatastoreVolumeBodyType0",
    "CreateDatastoreVolumeRequest",
    "CreatedSCIMToken",
    "CreatedSetupToken",
    "CreateFirstAdminBody",
    "CreateFolderRequest",
    "CreateFolderRequestResourceType",
    "CreateIdentityProviderRequest",
    "CreateIdentityProviderRequestProviderType",
    "CreateImageRequest",
    "CreateImageRequestFormat",
    "CreateInstallAnswerFileBodyType0",
    "CreateInstallSeedImageBodyType0",
    "CreateISCSITargetBodyType0",
    "CreateMyAPITokenBodyType0",
    "CreateNetworkRequest",
    "CreateNetworkRequestKind",
    "CreatePermissionBodyType0",
    "CreateRoleBodyType0",
    "CreateRouterRequest",
    "CreateSecurityGroupRequest",
    "CreateSecurityGroupRuleRequest",
    "CreateSecurityGroupRuleRequestDirection",
    "CreateSecurityGroupRuleRequestProtocol",
    "CreateServiceAccountAPIKeyBodyType0",
    "CreateServiceAccountAPIKeyRequest",
    "CreateServiceAccountRequest",
    "CreateSetupKeyBodyType0",
    "CreateSetupTokenRequest",
    "CreateSnapshotRequest",
    "CreateUplinkRequest",
    "CreateUplinkRequestLacpRate",
    "CreateUplinkRequestTeamingMode",
    "CreateUserBody",
    "CreateVMRequest",
    "CreateVMRequestHaRestartPriority",
    "CreateVMRequestVideoModel",
    "CreateVPNClientBodyType0",
    "CreateVPNConnectionBodyType0",
    "CurrentSession",
    "CurrentSessionEnvelope",
    "DatastoreChunk",
    "DatastoreChunkEnvelope",
    "DatastoreClusterUsage",
    "DatastoreConfigRequest",
    "DatastoreConfigRequestRaidLevel",
    "DatastoreConfigResponse",
    "DatastoreConfigResponseRaidLevel",
    "DatastoreEnvelope",
    "DatastoreFile",
    "DatastoreFileListEnvelope",
    "DatastoreListEnvelope",
    "DatastoreNode",
    "DatastoreNodeState",
    "DatastoreResponse",
    "DatastoreResponseType",
    "DatastoreStatsEnvelope",
    "DatastoreTask",
    "DatastoreTaskRef",
    "DatastoreTaskRefEnvelope",
    "DatastoreTaskType",
    "DatastoreUpload",
    "DatastoreUploadEnvelope",
    "DatastoreUsage",
    "DatastoreUsageEnvelope",
    "DeploymentChecks",
    "DeploymentChecksEnvelope",
    "DiskInput",
    "DiskInputBus",
    "DiskInputFormat",
    "DiskInputType",
    "DiskRecord",
    "DiskRecordBus",
    "DiskRecordType",
    "EffectiveAccess",
    "EffectiveAccessEnvelope",
    "EffectiveAccessSource",
    "EnableVPNBodyType0",
    "EnableVPNRemoteAccessBodyType0",
    "EnableVPNRequest",
    "EnrollmentCA",
    "Envelope",
    "ErrorResponse",
    "EvacuationBlocker",
    "EvacuationBlockerStatus",
    "EvacuationCheckEnvelope",
    "EvacuationCheckType0",
    "FactorChangeBody",
    "FactorChangeBodyPasskey",
    "FailoverCapacity",
    "FleetSummary",
    "FleetSummaryEnvelope",
    "FleetSummaryNodeVms",
    "FolderDeletePreview",
    "FolderDeletePreviewEnvelope",
    "FolderDeletePreviewMoves",
    "FolderEnvelope",
    "FolderInfo",
    "FolderInfoAccess",
    "FolderInfoResourceType",
    "FolderListEnvelope",
    "FolderNode",
    "FolderNodeAccess",
    "FolderNodeResourceType",
    "FolderTreeEnvelope",
    "GetBalancerStatus",
    "GetClusterVMUsageInclude",
    "GetClusterVMUsageSortBy",
    "GuestAgentInfo",
    "GuestAgentInfoEnvelope",
    "GuestExecRequest",
    "GuestFile",
    "GuestFileEncoding",
    "GuestFileEnvelope",
    "GuestFileSystem",
    "GuestFileWriteEnvelope",
    "GuestFileWriteResult",
    "GuestMemoryType0",
    "GuestTools",
    "GuestToolsEnvelope",
    "GuestToolsInterface",
    "GuestToolsOSType0",
    "GuestToolsSetupType0",
    "GuestToolsSetupType0Phase",
    "GuestToolsStatus",
    "GuestToolsUpdateType0",
    "GuestToolsUpdateType0Phase",
    "GuestWriteFileRequest",
    "GuestWriteFileRequestEncoding",
    "HAProtection",
    "HASettings",
    "HASettingsDefaultRestartPriority",
    "HASettingsIsolationResponse",
    "HASettingsUpdate",
    "HASettingsUpdateDefaultRestartPriority",
    "HASettingsUpdateIsolationResponse",
    "HAStatus",
    "HAStatusEnvelope",
    "HostDeviceInfo",
    "HostDeviceInfoType",
    "HostDeviceListEnvelope",
    "HostDisk",
    "HostDiskFinding",
    "HostDiskListEnvelope",
    "HostDiskStatus",
    "IdentityProviderCallbackURL",
    "IdentityProviderCallbackURLEnvelope",
    "IdentityProviderConfig",
    "IdentityProviderConfigRequest",
    "IdentityProviderConfigRequestSecurity",
    "IdentityProviderConfigSecurity",
    "IdentityProviderEnvelope",
    "IdentityProviderInfo",
    "IdentityProviderInfoProviderType",
    "IdentityProviderListEnvelope",
    "IdPGroup",
    "IdPGroupEnvelope",
    "IdPGroupListEnvelope",
    "IdPGroupMember",
    "IdPGroupMemberListEnvelope",
    "IfaceInput",
    "IfaceInputModel",
    "IfaceRecord",
    "IfaceRecordModel",
    "ImageDefaults",
    "ImageDefaultsDiskBus",
    "ImageDefaultsFirmware",
    "ImageDefaultsNicModel",
    "ImageDefaultsOsFamily",
    "ImageDisk",
    "ImageEnvelope",
    "ImageInfo",
    "ImageInfoKind",
    "ImageInfoSourceFormat",
    "ImageInfoStatus",
    "ImageListEnvelope",
    "ImageTask",
    "ImageTaskRef",
    "ImageTaskRefEnvelope",
    "ImageTaskType",
    "ImportDatastoreFileRequest",
    "InstallUpdateRequest",
    "ISCSIPortal",
    "ISCSISession",
    "ISCSISessionDisk",
    "ISCSITarget",
    "ISCSITargetEnvelope",
    "ISCSITargetListEnvelope",
    "ISCSITargetNode",
    "ISCSITargetRequest",
    "LicensedFeatures",
    "LicenseEnvelope",
    "LicenseInfo",
    "LicenseInfoLimits",
    "LicenseInfoStatus",
    "LicenseInfoUsage",
    "ListImagesKind",
    "MetalloReporting",
    "MetalloReportingBody",
    "MetalloReportingEnvelope",
    "MetalloReportingPreview",
    "MetalloReportingPreviewEnvelope",
    "MetalloReportingRequestType0Body",
    "MetalloReportingRequestType0ContentType",
    "MetricPoint",
    "MetricsEnvelope",
    "MetricSeries",
    "MetricSeriesLabels",
    "MetricsResult",
    "MFAPolicy",
    "MfaPolicyBody",
    "MfaPolicyBodyRequired",
    "MFAPolicyEnvelope",
    "MFAPolicyRequired",
    "MFAStatus",
    "MFAStatusEnvelope",
    "MigrateVMRequest",
    "MoveFolderRequest",
    "MoveNodeBody",
    "MyPermissions",
    "MyPermissionsEnvelope",
    "NamedRef",
    "NetworkClusterUsage",
    "NetworkEnvelope",
    "NetworkInfo",
    "NetworkInfoKind",
    "NetworkListEnvelope",
    "NetworkOutbound",
    "NetworkOutboundPath",
    "NetworkRouterRule",
    "NetworkUsage",
    "NetworkUsageEnvelope",
    "Node",
    "NodeCounts",
    "NodeEnvelope",
    "NodeHaState",
    "NodeHAStatus",
    "NodeHAStatusState",
    "NodeHAStatusStatus",
    "NodeISCSI",
    "NodeISCSIEnvelope",
    "NodeListEnvelope",
    "NodeLoad",
    "NodeMaintenanceState",
    "NodeMetricsSummary",
    "NodeMetricsSummaryEnvelope",
    "NodeNetworkStatus",
    "NodeNetworkStatusEnvelope",
    "NodeOpResult",
    "NodeStatus",
    "NodeStoragePortInfo",
    "NodeStoragePortInfoState",
    "NodeStoragePortListEnvelope",
    "NodeSummary",
    "NodeSummaryStats",
    "NodeSupport",
    "NodeSupportEnvelope",
    "NodeSupportState",
    "NodeTEPInfo",
    "NodeTEPInfoState",
    "NodeTEPListEnvelope",
    "NodeTunnel",
    "ObjectRef",
    "ObjectRefKind",
    "OpenDatastoreUploadRequest",
    "OpenImageUploadRequest",
    "OverlayTransport",
    "OverlayTransportAddressing",
    "OverlayTransportEnvelope",
    "OverlayTransportResult",
    "OverlayTransportResultEnvelope",
    "Passkey",
    "PasskeyAdded",
    "PasskeyAddedEnvelope",
    "PasskeyOptions",
    "PasskeyOptionsEnvelope",
    "PasskeyOptionsOptions",
    "PasswordLink",
    "PasswordLinkEnvelope",
    "PasswordLinkKind",
    "PasswordLinkState",
    "PasswordLinkStateKind",
    "PasswordLinkStateStatus",
    "Permission",
    "PermissionChange",
    "PermissionEnvelope",
    "PermissionListEnvelope",
    "PermissionObjectKind",
    "PermissionPrincipal",
    "PermissionPrincipalKind",
    "PermissionRequest",
    "PoolDisk",
    "PoolStats",
    "PoolStatsHealth",
    "PortEnvelope",
    "PortInfo",
    "PortListEnvelope",
    "Privilege",
    "PrivilegeAnswer",
    "PrivilegeAnswerKind",
    "PrivilegeAnswerListEnvelope",
    "PrivilegeArea",
    "PrivilegeCheck",
    "PrivilegeCheckKind",
    "PrivilegeChecks",
    "PrivilegeListEnvelope",
    "ProductAnalytics",
    "ProductAnalyticsEnvelope",
    "ProductAnalyticsEvent",
    "ProductAnalyticsProperty",
    "ReconfigureVMRequest",
    "ReconfigureVMRequestVideoModel",
    "RecoveryCodes",
    "RecoveryCodesEnvelope",
    "RedeemSetupKeyBodyType0",
    "RedeemSetupTokenBody",
    "RegenerateOwnRecoveryCodesBodyType0",
    "RemoveOwnMFABodyType0",
    "RemoveOwnPasskeyBodyType0",
    "RemoveOwnTOTPBodyType0",
    "RenameDatastoreRequest",
    "RenameFolderRequest",
    "RenameResourceRequest",
    "RenameSnapshotRequest",
    "ReplaceDatastoreDiskRequest",
    "ReportedNIC",
    "ReservedIPEnvelope",
    "ReservedIPInfo",
    "ReservedIPListEnvelope",
    "Role",
    "RoleBuiltin",
    "RoleEnvelope",
    "RoleListEnvelope",
    "RoleRequest",
    "RouterClusterUsage",
    "RouterEnvelope",
    "RouterGateway",
    "RouterInfo",
    "RouterInterfaceEnvelope",
    "RouterInterfaceInfo",
    "RouterInterfaceListEnvelope",
    "RouterListEnvelope",
    "RouterNetwork",
    "RouterUsage",
    "RouterUsageEnvelope",
    "SANLUN",
    "SANLUNListEnvelope",
    "SANLUNStatus",
    "SCIMProvisioning",
    "SCIMProvisioningEnvelope",
    "SCIMToken",
    "SCIMTokenCreatedEnvelope",
    "SecurityGroupEnvelope",
    "SecurityGroupInfo",
    "SecurityGroupListEnvelope",
    "SecurityGroupPortEnvelope",
    "SecurityGroupPortInfo",
    "SecurityGroupPortListEnvelope",
    "SecurityGroupRuleEnvelope",
    "SecurityGroupRuleInfo",
    "SecurityGroupRuleInfoDirection",
    "SecurityGroupRuleInfoProtocol",
    "SecurityGroupRuleListEnvelope",
    "SeedImageRequest",
    "ServiceAccountCreated",
    "ServiceAccountCreatedEnvelope",
    "ServiceAccountEnvelope",
    "ServiceAccountInfo",
    "ServiceAccountListEnvelope",
    "ServiceAccountSecret",
    "ServiceAccountSecretCreated",
    "ServiceAccountSecretCreatedEnvelope",
    "ServiceAccountSecretListEnvelope",
    "Session",
    "SessionListEnvelope",
    "SessionPolicy",
    "SessionPolicyEnvelope",
    "SetAccessAllowlistBodyType0",
    "SetAICapabilitiesRequest",
    "SetAIClientCapabilitiesBodyType0",
    "SetCloudInitRequest",
    "SetGatewayRequest",
    "SetMetalloReportingBodyType0",
    "SetMFAPolicyBodyType0",
    "SetMyAIClientCapabilitiesBodyType0",
    "SetOverlayTransportRequest",
    "SetOverlayTransportRequestAddressing",
    "SetPasswordBody",
    "SetPortQoSRequest",
    "SetPortSecurityRequest",
    "SetServiceAccountAICapabilitiesBodyType0",
    "SetSessionPolicyBodyType0",
    "SetStorageNetworkRequest",
    "SetStoragePathRequest",
    "SetStoragePathRequestAddressing",
    "SetupCodeBody",
    "SetupKeyCreatedEnvelope",
    "SetupKeyEnrollment",
    "SetupKeyEnrollmentEnvelope",
    "SetupKeyListEnvelope",
    "SetupKeyRedeemed",
    "SetupKeyRedeemedEnvelope",
    "SetupKeyTrust",
    "SetupKeyTrustEnvelope",
    "SetUplinkNodeNICsRequest",
    "SetupProgress",
    "SetupProgressEnvelope",
    "SetupStatus",
    "SetupStatusEnvelope",
    "SetupToken",
    "SetupTokenStatus",
    "SetVMHARequest",
    "SetVMHARequestRestartPriority",
    "SetVMHASettingsBodyType0",
    "SetWindowsSetupBodyType0",
    "SizingAdvice",
    "SnapshotEnvelope",
    "SnapshotListEnvelope",
    "SnapshotRecord",
    "SnapshotRecordStatus",
    "SnapshotTaskRef",
    "SnapshotTaskRefEnvelope",
    "StartClusterUpdateRequest",
    "StaticRouteEnvelope",
    "StaticRouteInfo",
    "StaticRouteListEnvelope",
    "StorageNetwork",
    "StorageNetworkEnvelope",
    "StorageNetworkResult",
    "StorageNetworkResultEnvelope",
    "StoragePath",
    "StoragePathAddressing",
    "Summary",
    "SummaryProblem",
    "SummaryProblemKind",
    "SummaryStat",
    "SupportAcceptRequest",
    "SupportEvent",
    "SupportEventType",
    "SupportGrantType0",
    "SupportPasswordKey",
    "SupportPasswordKeyEnvelope",
    "SupportRequestType0",
    "SupportSealedPassword",
    "SupportTurnOnRequest",
    "Task",
    "TaskCounts",
    "TaskEnvelope",
    "TaskInitiatorClientType0",
    "TaskInitiatorType0",
    "TaskInitiatorType0Channel",
    "TaskInitiatorType0Kind",
    "TaskInitiatorType0Reason",
    "TaskListEnvelope",
    "TaskOutcome",
    "TaskRef",
    "TaskRefEnvelope",
    "TaskResourceType",
    "TaskResultType0",
    "TaskStatus",
    "TotpCodeBody",
    "TOTPEnrollment",
    "TOTPEnrollmentEnvelope",
    "TrustSetupKeyBodyType0",
    "TrustSetupTokenBody",
    "TunnelPeer",
    "TurnOnNodeSupportBodyType0",
    "UpdateCatalog",
    "UpdateCatalogEnvelope",
    "UpdateClusterBody",
    "UpdateClusterSettingsBodyType0",
    "UpdateClusterSettingsRequest",
    "UpdateClusterSettingsRequestToolsUpdate",
    "UpdateDatastoreConfigRequest",
    "UpdateGroupBody",
    "UpdateIdentityProviderRequest",
    "UpdateImageRequest",
    "UpdateISCSITargetBodyType0",
    "UpdateLicenseRequest",
    "UpdateNetworkRequest",
    "UpdatePermissionBodyType0",
    "UpdateReleaseEnvelope",
    "UpdateReleaseType0",
    "UpdateReservedIPRequest",
    "UpdateRoleBodyType0",
    "UpdateRouterRequest",
    "UpdatesCheck",
    "UpdateSecurityGroupRequest",
    "UpdateUplinkRequest",
    "UpdateUplinkRequestLacpRate",
    "UpdateUplinkRequestTeamingMode",
    "UpdateUserBody",
    "UpdateVPNBodyType0",
    "UpdateVPNClientBodyType0",
    "UpdateVPNClientRequest",
    "UpdateVPNConnectionBodyType0",
    "UpdateVPNGatewayRequest",
    "UplinkEnvelope",
    "UplinkInfo",
    "UplinkInfoLacpRate",
    "UplinkInfoRole",
    "UplinkInfoTeamingMode",
    "UplinkListEnvelope",
    "UplinkNodeEnvelope",
    "UplinkNodeInfo",
    "UplinkNodeListEnvelope",
    "UplinkNodeStatus",
    "UplinkNodeStatusEnvelope",
    "UplinkNodeStatusLacpRate",
    "UplinkNodeStatusTeamingMode",
    "UplinkUpdateEnvelope",
    "UplinkUpdateResult",
    "UsageNames",
    "UsageStat",
    "UsageThresholds",
    "UserEnvelope",
    "UserGroups",
    "UserGroupsEnvelope",
    "UserInfo",
    "UserInfoSource",
    "UserListEnvelope",
    "VersionEnvelope",
    "VersionInfo",
    "VMCounts",
    "VMEnvelope",
    "VMFailover",
    "VMFailoverState",
    "VMListEnvelope",
    "VMMetrics",
    "VMRecord",
    "VMRecordHaGuestMonitoring",
    "VMRecordHaRestartPriority",
    "VMRecordStatus",
    "VMRecordVideoModel",
    "VMUsage",
    "VMUsageReport",
    "VMUsageReportEnvelope",
    "VMUsageStatus",
    "Volume",
    "VolumeListEnvelope",
    "VPNClientConfig",
    "VPNClientConfigEnvelope",
    "VPNClientCreated",
    "VPNClientCreatedEnvelope",
    "VPNClientEnvelope",
    "VPNClientInfo",
    "VPNClientListEnvelope",
    "VPNClientRequest",
    "VPNClientStatus",
    "VPNClientStatusState",
    "VPNConnectionEnvelope",
    "VPNConnectionInfo",
    "VPNConnectionInfoDpdAction",
    "VPNConnectionInfoIkeVersion",
    "VPNConnectionInfoStartAction",
    "VPNConnectionListEnvelope",
    "VPNConnectionRequest",
    "VPNConnectionRequestDpdAction",
    "VPNConnectionRequestIkeVersion",
    "VPNConnectionRequestStartAction",
    "VPNConnectionStatus",
    "VPNConnectionStatusState",
    "VPNGatewayEnvelope",
    "VPNGatewayInfo",
    "VPNGatewayInfoState",
    "VPNGatewayListEnvelope",
    "VPNGatewayStatus",
    "VPNGatewayStatusEnvelope",
    "VPNProposal",
    "VPNRemoteAccessEnvelope",
    "VPNRemoteAccessInfo",
    "VPNRemoteAccessRequest",
    "WindowsSetup",
    "WindowsSetupDomainType0",
    "WindowsSetupEnvelope",
    "WindowsSetupInterface",
    "WindowsSetupPhase",
    "WindowsSetupRequest",
    "WindowsSetupStep",
    "WindowsSetupStepName",
    "WipeLeftoverLUNRequest",
    "WipeLeftoverRequest",
)
