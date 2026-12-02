from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_ha_state import NodeHaState
from ..models.node_maintenance_state import NodeMaintenanceState
from ..models.node_status import NodeStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ha_protection import HAProtection
    from ..models.reported_nic import ReportedNIC


T = TypeVar("T", bound="Node")


@_attrs_define
class Node:
    """
    Attributes:
        address (str | Unset): The node's IP address, as the node reports it. VM migration connects to it over SSH.
        boot_slot (str | Unset): The boot slot the node started from: a or b. An update is installed into the other
            slot.
        booted_at (None | str | Unset): When the node's host last booted, as the node reports it when it joins and in
            its heartbeats. Null until it does, and when the node came back without reporting one. Kept while the node is
            offline, so a reader works out uptime only for an online node.
        cert_fingerprint (str | Unset): The SHA-256 of the certificate the node may connect with, the one control issued
            it last. Empty for a certificate issued before these were recorded.
        cert_issuer (str | Unset): Identifies the authority that signed the node's certificate: the hex of its key id.
        cert_not_after (None | str | Unset): When the node's certificate expires, as an RFC 3339 timestamp. It is null
            until the node has been issued a certificate.
        cluster_id (None | str | Unset): Null for a node that has not been placed in a cluster.
        cpu_cores (int | Unset): The number of physical CPU cores. 0 when the node does not report its topology.
        cpu_features (list[str] | None | Unset): The features of the node's CPU a migratable guest can see, as its
            hypervisor names them, e.g. "avx2". A running VM live-migrates only to a node whose CPU has every feature of the
            node it runs on. Empty as for cpu_vendor.
        cpu_mhz (int | Unset): The clock of one of the node's CPU cores in MHz: its nominal frequency where the node can
            tell, else the highest or the current one. A VM's cpu_limit_mhz is measured against it on this node. 0 until the
            node's agent reports it on join, or where the node cannot tell.
        cpu_model (str | Unset): The model name of the node's first processor, free text, e.g. "AMD EPYC 7543 32-Core
            Processor". Empty until the node's agent reports it on join, or where the node cannot tell.
        cpu_models (list[str] | None | Unset): The named CPU models a guest can boot with on the node, e.g. "EPYC-Rome":
            the cluster CPU baselines it can run. Empty as for cpu_vendor.
        cpu_pct (float | Unset): The node's CPU use in percent (0 to 100), from its last heartbeat.
        cpu_sockets (int | Unset): The number of physical CPU packages. 0 when the node does not report its topology.
        cpu_threads (int | Unset): The node's logical CPUs, what a VM's vCPUs run on and so how far a running VM on it
            can grow its vCPUs; 0 until the node's agent reports it.
        cpu_vendor (str | Unset): The vendor of the node's CPU as its hypervisor reports it, e.g. "AMD" or "Intel".
            Empty until the node's agent reports it on join, or where the node could not read it.
        created_at (str | Unset): When the node was first registered, as an RFC 3339 timestamp.
        data_inodes_total (int | Unset): The inodes that partition holds in all. 0 until the node reports it.
        data_inodes_used (int | Unset): The inodes in use on that partition. It can refuse writes with bytes free once
            they run out. 0 until the node reports it, and for a file system without a fixed count.
        data_total (int | Unset): The size of that partition in bytes. 0 until the node reports it.
        data_used (int | Unset): The bytes in use on the partition behind the node's persisted state, which holds the
            node's VM definitions and logs, from its last heartbeat. It is not any datastore's space. 0 until the node
            reports it.
        disk_model (int | Unset): Which disks made before any VM the node's agent handles: 1 or more for one that makes,
            writes and takes over such disks on every datastore type, 0 for an older agent, which only takes over an LVM-
            Thin or SAN one. A VM taking over a disk on a file or Ceph RBD datastore runs only on a node with 1 or more.
        ha_config_generation (int | Unset): The cluster HA configuration generation the node last confirmed in a
            heartbeat.
        ha_protection (HAProtection | Unset): Whether HA would restart the VM on another node if its node failed now.
            Only a single-VM Get fills it in: it costs a few lookups per VM.
        ha_state (NodeHaState | Unset): The node's HA state, separate from liveness: ok, unreachable, failover_blocked,
            failing_over, failed or recovering.
        ha_state_changed_at (None | str | Unset): Null until the node's HA state first changes.
        ha_state_reason (str | Unset): Why the node is in its HA state, e.g. why a failover is blocked; empty when there
            is nothing to explain.
        hostname (str | Unset): The node's hostname, as the node reports it. Empty until the node has joined.
        id (str | Unset): The node's UUID. Node endpoints take it as {id}.
        image_build (int | Unset): The build number of the image the node runs; 0 for an image from before build
            numbers.
        image_version (str | Unset): The release label of the image the node runs.
        interfaces (list[ReportedNIC] | None | Unset): The node's nics exactly as the node last reported them; null only
            when it never has.
        iscsi_error (str | Unset): Why the node's iSCSI failed as a whole, as its last heartbeat said: it could not read
            its sessions, or its last sync failed. Empty when nothing is wrong. GET /nodes/{id}/iscsi shows it with the
            sessions.
        last_seen (str | Unset): When the node's last heartbeat arrived, as an RFC 3339 timestamp.
        lock_host_id (int | None | Unset): The id the node takes part in its cluster's SAN datastores' locking under
            (sanlock's host_id), given at its first join and kept. Null for a node that has not joined, or once all 2000 are
            held.
        maintenance_mode (bool | Unset): True while the node is cordoned for maintenance. The scheduler places no vms on
            it then.
        maintenance_state (NodeMaintenanceState | Unset): Where the node is in the maintenance and update flow. none:
            not in it. evacuating: moving its vms away. in_maintenance: evacuated and cordoned. evacuate_failed: the
            evacuation did not finish. installing: an update is being installed. update_staged: an update is installed and
            waits for a reboot. install_failed: the install failed. rebooting: rebooting into the staged update.
            update_reverted: the node came back on its old build.
        maintenance_task_id (None | str | Unset): The node's latest maintenance task: its evacuation, then the update
            install once one starts. Null if it never entered maintenance.
        pending_bundle_url (str | Unset): The URL of the update bundle staged on the node. Empty when no update is
            staged.
        pending_image_build (int | Unset): The build number of the staged update, 0 when nothing is staged or the build
            is unknown.
        pending_image_version (str | Unset): What a staged update claims to be, so the rejoin after its reboot can
            confirm the node booted into it; empty and 0 when nothing is staged or the build is unknown.
        prev_cert_fingerprint (str | Unset): The certificate a renewal replaced, still good until the node connects with
            the new one. Empty otherwise.
        ram_total (int | Unset): The node's physical memory in bytes.
        ram_used (int | Unset): The memory in use on the node, in bytes, from its last heartbeat.
        ssh_host_key (str | Unset): The node's SSH host public key, as one line of the form "<key type> <base64 key>".
            Empty until the node reports it.
        status (NodeStatus | Unset): Online while the node's heartbeats arrive, and offline once they stop.
        system_model (str | Unset): The product name of the node's server, free text, e.g. "ProLiant DL365 Gen10 Plus".
            Empty as for cpu_model.
        system_vendor (str | Unset): The vendor of the node's server (from its firmware tables), free text, e.g. "HPE".
            Empty as for cpu_model.
        tools_build (int | Unset): The build of the Uru Tools the node's image carries (UTC YYYYMMDDHHMMSS), 0 on an
            image without them, where no VM holding the Uru Tools ISO can run. A guest running an older build is outdated.
        tunnel_mtu (int | None | Unset): The MTU of the interface the node's overlay tunnels leave from; null until the
            node reports it.
        underlay_warning (str | Unset): Set when the node's tunnel_mtu is below the largest overlay network MTU in its
            cluster plus 58 bytes of tunnel overhead, e.g. "overlay packets over 1442 bytes will be dropped: tunnel MTU 1500
            < 1558 required". Omitted when fine or when tunnel_mtu is unknown.
        update_revert_at (None | str | Unset): When the last revert the node reported happened, by its own clock; null
            until it has reported one.
        update_revert_detail (str | Unset): The node agent's last log lines from that boot. Set and empty under the same
            rules as update_revert_reason.
        update_revert_open (bool | Unset): Whether a revert is waiting for the operator: set when one is settled or
            recorded, whoever drove the update, cleared when the update is retried, maintenance entered or exited, or it is
            dismissed.
        update_revert_reason (str | Unset): Why the node's last update did not take, in the node's own words, e.g. "the
            node agent did not join the control plane within 10m0s". Set while maintenance_state is update_reverted and the
            node said why; empty otherwise.
        updated_at (str | Unset): When the node's record last changed, as an RFC 3339 timestamp.
        virtio_win_version (str | Unset): The version of the Windows VirtIO driver ISO the node's image carries, empty
            on an image without one, where no VM holding that ISO can run.
        vpn_appliance_build (str | Unset): The build of the VPN appliance the node's image carries; empty on an image
            without one, where no VPN gateway's appliance can run.
        wg_address (None | str | Unset): The node's address in its WireGuard tunnel to the control plane, null with
            wg_public_key.
        wg_public_key (None | str | Unset): The WireGuard public key the node enrolled with, where it reaches the
            control plane over WireGuard. Null for a node that dials the control plane directly.
    """

    address: str | Unset = UNSET
    boot_slot: str | Unset = UNSET
    booted_at: None | str | Unset = UNSET
    cert_fingerprint: str | Unset = UNSET
    cert_issuer: str | Unset = UNSET
    cert_not_after: None | str | Unset = UNSET
    cluster_id: None | str | Unset = UNSET
    cpu_cores: int | Unset = UNSET
    cpu_features: list[str] | None | Unset = UNSET
    cpu_mhz: int | Unset = UNSET
    cpu_model: str | Unset = UNSET
    cpu_models: list[str] | None | Unset = UNSET
    cpu_pct: float | Unset = UNSET
    cpu_sockets: int | Unset = UNSET
    cpu_threads: int | Unset = UNSET
    cpu_vendor: str | Unset = UNSET
    created_at: str | Unset = UNSET
    data_inodes_total: int | Unset = UNSET
    data_inodes_used: int | Unset = UNSET
    data_total: int | Unset = UNSET
    data_used: int | Unset = UNSET
    disk_model: int | Unset = UNSET
    ha_config_generation: int | Unset = UNSET
    ha_protection: HAProtection | Unset = UNSET
    ha_state: NodeHaState | Unset = UNSET
    ha_state_changed_at: None | str | Unset = UNSET
    ha_state_reason: str | Unset = UNSET
    hostname: str | Unset = UNSET
    id: str | Unset = UNSET
    image_build: int | Unset = UNSET
    image_version: str | Unset = UNSET
    interfaces: list[ReportedNIC] | None | Unset = UNSET
    iscsi_error: str | Unset = UNSET
    last_seen: str | Unset = UNSET
    lock_host_id: int | None | Unset = UNSET
    maintenance_mode: bool | Unset = UNSET
    maintenance_state: NodeMaintenanceState | Unset = UNSET
    maintenance_task_id: None | str | Unset = UNSET
    pending_bundle_url: str | Unset = UNSET
    pending_image_build: int | Unset = UNSET
    pending_image_version: str | Unset = UNSET
    prev_cert_fingerprint: str | Unset = UNSET
    ram_total: int | Unset = UNSET
    ram_used: int | Unset = UNSET
    ssh_host_key: str | Unset = UNSET
    status: NodeStatus | Unset = UNSET
    system_model: str | Unset = UNSET
    system_vendor: str | Unset = UNSET
    tools_build: int | Unset = UNSET
    tunnel_mtu: int | None | Unset = UNSET
    underlay_warning: str | Unset = UNSET
    update_revert_at: None | str | Unset = UNSET
    update_revert_detail: str | Unset = UNSET
    update_revert_open: bool | Unset = UNSET
    update_revert_reason: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    virtio_win_version: str | Unset = UNSET
    vpn_appliance_build: str | Unset = UNSET
    wg_address: None | str | Unset = UNSET
    wg_public_key: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        boot_slot = self.boot_slot

        booted_at: None | str | Unset
        if isinstance(self.booted_at, Unset):
            booted_at = UNSET
        else:
            booted_at = self.booted_at

        cert_fingerprint = self.cert_fingerprint

        cert_issuer = self.cert_issuer

        cert_not_after: None | str | Unset
        if isinstance(self.cert_not_after, Unset):
            cert_not_after = UNSET
        else:
            cert_not_after = self.cert_not_after

        cluster_id: None | str | Unset
        if isinstance(self.cluster_id, Unset):
            cluster_id = UNSET
        else:
            cluster_id = self.cluster_id

        cpu_cores = self.cpu_cores

        cpu_features: list[str] | None | Unset
        if isinstance(self.cpu_features, Unset):
            cpu_features = UNSET
        elif isinstance(self.cpu_features, list):
            cpu_features = self.cpu_features

        else:
            cpu_features = self.cpu_features

        cpu_mhz = self.cpu_mhz

        cpu_model = self.cpu_model

        cpu_models: list[str] | None | Unset
        if isinstance(self.cpu_models, Unset):
            cpu_models = UNSET
        elif isinstance(self.cpu_models, list):
            cpu_models = self.cpu_models

        else:
            cpu_models = self.cpu_models

        cpu_pct = self.cpu_pct

        cpu_sockets = self.cpu_sockets

        cpu_threads = self.cpu_threads

        cpu_vendor = self.cpu_vendor

        created_at = self.created_at

        data_inodes_total = self.data_inodes_total

        data_inodes_used = self.data_inodes_used

        data_total = self.data_total

        data_used = self.data_used

        disk_model = self.disk_model

        ha_config_generation = self.ha_config_generation

        ha_protection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ha_protection, Unset):
            ha_protection = self.ha_protection.to_dict()

        ha_state: str | Unset = UNSET
        if not isinstance(self.ha_state, Unset):
            ha_state = self.ha_state.value

        ha_state_changed_at: None | str | Unset
        if isinstance(self.ha_state_changed_at, Unset):
            ha_state_changed_at = UNSET
        else:
            ha_state_changed_at = self.ha_state_changed_at

        ha_state_reason = self.ha_state_reason

        hostname = self.hostname

        id = self.id

        image_build = self.image_build

        image_version = self.image_version

        interfaces: list[dict[str, Any]] | None | Unset
        if isinstance(self.interfaces, Unset):
            interfaces = UNSET
        elif isinstance(self.interfaces, list):
            interfaces = []
            for interfaces_type_0_item_data in self.interfaces:
                interfaces_type_0_item = interfaces_type_0_item_data.to_dict()
                interfaces.append(interfaces_type_0_item)

        else:
            interfaces = self.interfaces

        iscsi_error = self.iscsi_error

        last_seen = self.last_seen

        lock_host_id: int | None | Unset
        if isinstance(self.lock_host_id, Unset):
            lock_host_id = UNSET
        else:
            lock_host_id = self.lock_host_id

        maintenance_mode = self.maintenance_mode

        maintenance_state: str | Unset = UNSET
        if not isinstance(self.maintenance_state, Unset):
            maintenance_state = self.maintenance_state.value

        maintenance_task_id: None | str | Unset
        if isinstance(self.maintenance_task_id, Unset):
            maintenance_task_id = UNSET
        else:
            maintenance_task_id = self.maintenance_task_id

        pending_bundle_url = self.pending_bundle_url

        pending_image_build = self.pending_image_build

        pending_image_version = self.pending_image_version

        prev_cert_fingerprint = self.prev_cert_fingerprint

        ram_total = self.ram_total

        ram_used = self.ram_used

        ssh_host_key = self.ssh_host_key

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        system_model = self.system_model

        system_vendor = self.system_vendor

        tools_build = self.tools_build

        tunnel_mtu: int | None | Unset
        if isinstance(self.tunnel_mtu, Unset):
            tunnel_mtu = UNSET
        else:
            tunnel_mtu = self.tunnel_mtu

        underlay_warning = self.underlay_warning

        update_revert_at: None | str | Unset
        if isinstance(self.update_revert_at, Unset):
            update_revert_at = UNSET
        else:
            update_revert_at = self.update_revert_at

        update_revert_detail = self.update_revert_detail

        update_revert_open = self.update_revert_open

        update_revert_reason = self.update_revert_reason

        updated_at = self.updated_at

        virtio_win_version = self.virtio_win_version

        vpn_appliance_build = self.vpn_appliance_build

        wg_address: None | str | Unset
        if isinstance(self.wg_address, Unset):
            wg_address = UNSET
        else:
            wg_address = self.wg_address

        wg_public_key: None | str | Unset
        if isinstance(self.wg_public_key, Unset):
            wg_public_key = UNSET
        else:
            wg_public_key = self.wg_public_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if boot_slot is not UNSET:
            field_dict["boot_slot"] = boot_slot
        if booted_at is not UNSET:
            field_dict["booted_at"] = booted_at
        if cert_fingerprint is not UNSET:
            field_dict["cert_fingerprint"] = cert_fingerprint
        if cert_issuer is not UNSET:
            field_dict["cert_issuer"] = cert_issuer
        if cert_not_after is not UNSET:
            field_dict["cert_not_after"] = cert_not_after
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cpu_cores is not UNSET:
            field_dict["cpu_cores"] = cpu_cores
        if cpu_features is not UNSET:
            field_dict["cpu_features"] = cpu_features
        if cpu_mhz is not UNSET:
            field_dict["cpu_mhz"] = cpu_mhz
        if cpu_model is not UNSET:
            field_dict["cpu_model"] = cpu_model
        if cpu_models is not UNSET:
            field_dict["cpu_models"] = cpu_models
        if cpu_pct is not UNSET:
            field_dict["cpu_pct"] = cpu_pct
        if cpu_sockets is not UNSET:
            field_dict["cpu_sockets"] = cpu_sockets
        if cpu_threads is not UNSET:
            field_dict["cpu_threads"] = cpu_threads
        if cpu_vendor is not UNSET:
            field_dict["cpu_vendor"] = cpu_vendor
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if data_inodes_total is not UNSET:
            field_dict["data_inodes_total"] = data_inodes_total
        if data_inodes_used is not UNSET:
            field_dict["data_inodes_used"] = data_inodes_used
        if data_total is not UNSET:
            field_dict["data_total"] = data_total
        if data_used is not UNSET:
            field_dict["data_used"] = data_used
        if disk_model is not UNSET:
            field_dict["disk_model"] = disk_model
        if ha_config_generation is not UNSET:
            field_dict["ha_config_generation"] = ha_config_generation
        if ha_protection is not UNSET:
            field_dict["ha_protection"] = ha_protection
        if ha_state is not UNSET:
            field_dict["ha_state"] = ha_state
        if ha_state_changed_at is not UNSET:
            field_dict["ha_state_changed_at"] = ha_state_changed_at
        if ha_state_reason is not UNSET:
            field_dict["ha_state_reason"] = ha_state_reason
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if id is not UNSET:
            field_dict["id"] = id
        if image_build is not UNSET:
            field_dict["image_build"] = image_build
        if image_version is not UNSET:
            field_dict["image_version"] = image_version
        if interfaces is not UNSET:
            field_dict["interfaces"] = interfaces
        if iscsi_error is not UNSET:
            field_dict["iscsi_error"] = iscsi_error
        if last_seen is not UNSET:
            field_dict["last_seen"] = last_seen
        if lock_host_id is not UNSET:
            field_dict["lock_host_id"] = lock_host_id
        if maintenance_mode is not UNSET:
            field_dict["maintenance_mode"] = maintenance_mode
        if maintenance_state is not UNSET:
            field_dict["maintenance_state"] = maintenance_state
        if maintenance_task_id is not UNSET:
            field_dict["maintenance_task_id"] = maintenance_task_id
        if pending_bundle_url is not UNSET:
            field_dict["pending_bundle_url"] = pending_bundle_url
        if pending_image_build is not UNSET:
            field_dict["pending_image_build"] = pending_image_build
        if pending_image_version is not UNSET:
            field_dict["pending_image_version"] = pending_image_version
        if prev_cert_fingerprint is not UNSET:
            field_dict["prev_cert_fingerprint"] = prev_cert_fingerprint
        if ram_total is not UNSET:
            field_dict["ram_total"] = ram_total
        if ram_used is not UNSET:
            field_dict["ram_used"] = ram_used
        if ssh_host_key is not UNSET:
            field_dict["ssh_host_key"] = ssh_host_key
        if status is not UNSET:
            field_dict["status"] = status
        if system_model is not UNSET:
            field_dict["system_model"] = system_model
        if system_vendor is not UNSET:
            field_dict["system_vendor"] = system_vendor
        if tools_build is not UNSET:
            field_dict["tools_build"] = tools_build
        if tunnel_mtu is not UNSET:
            field_dict["tunnel_mtu"] = tunnel_mtu
        if underlay_warning is not UNSET:
            field_dict["underlay_warning"] = underlay_warning
        if update_revert_at is not UNSET:
            field_dict["update_revert_at"] = update_revert_at
        if update_revert_detail is not UNSET:
            field_dict["update_revert_detail"] = update_revert_detail
        if update_revert_open is not UNSET:
            field_dict["update_revert_open"] = update_revert_open
        if update_revert_reason is not UNSET:
            field_dict["update_revert_reason"] = update_revert_reason
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if virtio_win_version is not UNSET:
            field_dict["virtio_win_version"] = virtio_win_version
        if vpn_appliance_build is not UNSET:
            field_dict["vpn_appliance_build"] = vpn_appliance_build
        if wg_address is not UNSET:
            field_dict["wg_address"] = wg_address
        if wg_public_key is not UNSET:
            field_dict["wg_public_key"] = wg_public_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ha_protection import HAProtection
        from ..models.reported_nic import ReportedNIC

        d = dict(src_dict)
        address = d.pop("address", UNSET)

        boot_slot = d.pop("boot_slot", UNSET)

        def _parse_booted_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        booted_at = _parse_booted_at(d.pop("booted_at", UNSET))

        cert_fingerprint = d.pop("cert_fingerprint", UNSET)

        cert_issuer = d.pop("cert_issuer", UNSET)

        def _parse_cert_not_after(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cert_not_after = _parse_cert_not_after(d.pop("cert_not_after", UNSET))

        def _parse_cluster_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cluster_id = _parse_cluster_id(d.pop("cluster_id", UNSET))

        cpu_cores = d.pop("cpu_cores", UNSET)

        def _parse_cpu_features(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cpu_features_type_0 = cast(list[str], data)

                return cpu_features_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cpu_features = _parse_cpu_features(d.pop("cpu_features", UNSET))

        cpu_mhz = d.pop("cpu_mhz", UNSET)

        cpu_model = d.pop("cpu_model", UNSET)

        def _parse_cpu_models(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cpu_models_type_0 = cast(list[str], data)

                return cpu_models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cpu_models = _parse_cpu_models(d.pop("cpu_models", UNSET))

        cpu_pct = d.pop("cpu_pct", UNSET)

        cpu_sockets = d.pop("cpu_sockets", UNSET)

        cpu_threads = d.pop("cpu_threads", UNSET)

        cpu_vendor = d.pop("cpu_vendor", UNSET)

        created_at = d.pop("created_at", UNSET)

        data_inodes_total = d.pop("data_inodes_total", UNSET)

        data_inodes_used = d.pop("data_inodes_used", UNSET)

        data_total = d.pop("data_total", UNSET)

        data_used = d.pop("data_used", UNSET)

        disk_model = d.pop("disk_model", UNSET)

        ha_config_generation = d.pop("ha_config_generation", UNSET)

        _ha_protection = d.pop("ha_protection", UNSET)
        ha_protection: HAProtection | Unset
        if isinstance(_ha_protection, Unset):
            ha_protection = UNSET
        else:
            ha_protection = HAProtection.from_dict(_ha_protection)

        _ha_state = d.pop("ha_state", UNSET)
        ha_state: NodeHaState | Unset
        if isinstance(_ha_state, Unset):
            ha_state = UNSET
        else:
            ha_state = NodeHaState(_ha_state)

        def _parse_ha_state_changed_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ha_state_changed_at = _parse_ha_state_changed_at(d.pop("ha_state_changed_at", UNSET))

        ha_state_reason = d.pop("ha_state_reason", UNSET)

        hostname = d.pop("hostname", UNSET)

        id = d.pop("id", UNSET)

        image_build = d.pop("image_build", UNSET)

        image_version = d.pop("image_version", UNSET)

        def _parse_interfaces(data: object) -> list[ReportedNIC] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                interfaces_type_0 = []
                _interfaces_type_0 = data
                for interfaces_type_0_item_data in _interfaces_type_0:
                    interfaces_type_0_item = ReportedNIC.from_dict(interfaces_type_0_item_data)

                    interfaces_type_0.append(interfaces_type_0_item)

                return interfaces_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportedNIC] | None | Unset, data)

        interfaces = _parse_interfaces(d.pop("interfaces", UNSET))

        iscsi_error = d.pop("iscsi_error", UNSET)

        last_seen = d.pop("last_seen", UNSET)

        def _parse_lock_host_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lock_host_id = _parse_lock_host_id(d.pop("lock_host_id", UNSET))

        maintenance_mode = d.pop("maintenance_mode", UNSET)

        _maintenance_state = d.pop("maintenance_state", UNSET)
        maintenance_state: NodeMaintenanceState | Unset
        if isinstance(_maintenance_state, Unset):
            maintenance_state = UNSET
        else:
            maintenance_state = NodeMaintenanceState(_maintenance_state)

        def _parse_maintenance_task_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        maintenance_task_id = _parse_maintenance_task_id(d.pop("maintenance_task_id", UNSET))

        pending_bundle_url = d.pop("pending_bundle_url", UNSET)

        pending_image_build = d.pop("pending_image_build", UNSET)

        pending_image_version = d.pop("pending_image_version", UNSET)

        prev_cert_fingerprint = d.pop("prev_cert_fingerprint", UNSET)

        ram_total = d.pop("ram_total", UNSET)

        ram_used = d.pop("ram_used", UNSET)

        ssh_host_key = d.pop("ssh_host_key", UNSET)

        _status = d.pop("status", UNSET)
        status: NodeStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = NodeStatus(_status)

        system_model = d.pop("system_model", UNSET)

        system_vendor = d.pop("system_vendor", UNSET)

        tools_build = d.pop("tools_build", UNSET)

        def _parse_tunnel_mtu(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tunnel_mtu = _parse_tunnel_mtu(d.pop("tunnel_mtu", UNSET))

        underlay_warning = d.pop("underlay_warning", UNSET)

        def _parse_update_revert_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_revert_at = _parse_update_revert_at(d.pop("update_revert_at", UNSET))

        update_revert_detail = d.pop("update_revert_detail", UNSET)

        update_revert_open = d.pop("update_revert_open", UNSET)

        update_revert_reason = d.pop("update_revert_reason", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        virtio_win_version = d.pop("virtio_win_version", UNSET)

        vpn_appliance_build = d.pop("vpn_appliance_build", UNSET)

        def _parse_wg_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wg_address = _parse_wg_address(d.pop("wg_address", UNSET))

        def _parse_wg_public_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wg_public_key = _parse_wg_public_key(d.pop("wg_public_key", UNSET))

        node = cls(
            address=address,
            boot_slot=boot_slot,
            booted_at=booted_at,
            cert_fingerprint=cert_fingerprint,
            cert_issuer=cert_issuer,
            cert_not_after=cert_not_after,
            cluster_id=cluster_id,
            cpu_cores=cpu_cores,
            cpu_features=cpu_features,
            cpu_mhz=cpu_mhz,
            cpu_model=cpu_model,
            cpu_models=cpu_models,
            cpu_pct=cpu_pct,
            cpu_sockets=cpu_sockets,
            cpu_threads=cpu_threads,
            cpu_vendor=cpu_vendor,
            created_at=created_at,
            data_inodes_total=data_inodes_total,
            data_inodes_used=data_inodes_used,
            data_total=data_total,
            data_used=data_used,
            disk_model=disk_model,
            ha_config_generation=ha_config_generation,
            ha_protection=ha_protection,
            ha_state=ha_state,
            ha_state_changed_at=ha_state_changed_at,
            ha_state_reason=ha_state_reason,
            hostname=hostname,
            id=id,
            image_build=image_build,
            image_version=image_version,
            interfaces=interfaces,
            iscsi_error=iscsi_error,
            last_seen=last_seen,
            lock_host_id=lock_host_id,
            maintenance_mode=maintenance_mode,
            maintenance_state=maintenance_state,
            maintenance_task_id=maintenance_task_id,
            pending_bundle_url=pending_bundle_url,
            pending_image_build=pending_image_build,
            pending_image_version=pending_image_version,
            prev_cert_fingerprint=prev_cert_fingerprint,
            ram_total=ram_total,
            ram_used=ram_used,
            ssh_host_key=ssh_host_key,
            status=status,
            system_model=system_model,
            system_vendor=system_vendor,
            tools_build=tools_build,
            tunnel_mtu=tunnel_mtu,
            underlay_warning=underlay_warning,
            update_revert_at=update_revert_at,
            update_revert_detail=update_revert_detail,
            update_revert_open=update_revert_open,
            update_revert_reason=update_revert_reason,
            updated_at=updated_at,
            virtio_win_version=virtio_win_version,
            vpn_appliance_build=vpn_appliance_build,
            wg_address=wg_address,
            wg_public_key=wg_public_key,
        )

        node.additional_properties = d
        return node

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
