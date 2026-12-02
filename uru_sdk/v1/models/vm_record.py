from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vm_record_ha_guest_monitoring import VMRecordHaGuestMonitoring
from ..models.vm_record_ha_restart_priority import VMRecordHaRestartPriority
from ..models.vm_record_status import VMRecordStatus
from ..models.vm_record_video_model import VMRecordVideoModel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.disk_record import DiskRecord
    from ..models.ha_protection import HAProtection
    from ..models.iface_record import IfaceRecord


T = TypeVar("T", bound="VMRecord")


@_attrs_define
class VMRecord:
    """
    Attributes:
        balancer_enabled (bool | Unset): False when the VM is excluded from workload balancing.
        cluster_id (str | Unset): The cluster the VM is in, its node's. Omitted while that node is in no cluster.
        cpu_baseline (str | Unset): The CPU the VM booted with when it last started from off: host (its node's own CPU)
            or the model of the cluster CPU baseline it took then. It keeps it until it next starts from off, so a running
            VM may still have another than its cluster's cpu_baseline. Example: host.
        cpu_limit_mhz (int | Unset): The most CPU the whole VM may use, in MHz of its node's CPU clock, shared by all
            its vCPUs. 0 is no limit.
        created_at (str | Unset): When the VM was created, as an RFC 3339 timestamp.
        disks (list[DiskRecord] | Unset): The VM's disks and CD-ROM drives.
        efi (bool | Unset): True when the VM boots with UEFI firmware instead of BIOS.
        folder_id (str | Unset): Omitted when the VM is unfiled.
        ha_guest_monitoring (VMRecordHaGuestMonitoring | Unset): Whether HA resets the VM once its Uru Tools stop
            answering: cluster_default follows its cluster's ha.guest_monitoring.
        ha_protection (HAProtection | Unset): Whether HA would restart the VM on another node if its node failed now.
            Only a single-VM Get fills it in: it costs a few lookups per VM.
        ha_restart_priority (VMRecordHaRestartPriority | Unset): Cluster_default, disabled, low, medium or high.
        has_host_devices (bool | Unset): True when the VM has an attached USB or PCI passthrough device, which blocks
            migration. It lets a VM list render that gate without a live per-VM device-inventory round trip.
        hotplug (bool | Unset): CPU and memory hot-plug: with it on, the VM can grow its vCPUs and memory while it runs,
            up to max_vcpus and max_memory_mb.
        inaccessible (bool | Unset): True when no online node reaches the datastore of one of its disks or CD-ROM drives
            (those carry inaccessible too). Derived on every read, never stored. Deleting it then removes it from Uru: its
            node powers it off and forgets it, the disks on those datastores stay untouched, and its other disks go or stay
            as delete_disks says.
        interfaces (list[IfaceRecord] | Unset): The VM's network interfaces.
        max_cpu_mhz (int | Unset): The most CPU the VM's vCPUs can use on its node without a limit, in MHz: its vCPUs
            times its node's CPU clock, 0 until the node has reported its clock. Read-only, from the node.
        max_memory_mb (int | Unset): The memory the VM can grow to while it runs with hot-plug on, in MiB: its node's
            memory in the 128 MiB steps a running VM grows by, 0 until the node has reported it. Read-only, from the node.
        max_vcpus (int | Unset): How many vCPUs the VM can grow to while it runs, with hot-plug on: its node's logical
            CPUs, at most 255. Read-only, from the node.
        memory_mb (int | Unset): The VM's memory in MiB (mebibytes).
        name (str | Unset): The VM's display name. It is not unique.
        nested_virt (bool | Unset): True when the guest can use hardware virtualization itself (nested virtualization).
        network_pending_restart (bool | Unset): True while the running VM still has a NIC wired the way an older release
            did it: its network configuration has already moved, and the next start applies it. Live migration is refused
            (409) until then. Derived from the node's live answer, never stored; false when the node did not answer.
        node_hostname (str | Unset): The hostname of that node, for display.
        node_id (str | Unset): The UUID of the node the VM is placed on.
        plugin (str | Unset): The name of the plugin the VM was created through, absent for a VM created any other way.
        secure_boot (bool | Unset): True when UEFI secure boot is enforced.
        status (VMRecordStatus | Unset): The VM's state: creating (being built), running, stopped, error (the last
            operation failed), migrating (moving to another node), suspending (saving its memory to disk) or suspended.
        system (bool | Unset): True for a VM the platform runs for itself, such as a VPN gateway. Such vms are hidden
            from lists unless asked for.
        tpm (bool | Unset): True when the VM has a virtual TPM device. A TPM VM boots with UEFI.
        uuid (str | Unset): The VM's id. Every VM endpoint takes it as {id}.
        vcpus (int | Unset): The number of virtual CPUs.
        video_model (VMRecordVideoModel | Unset): The display adapter: virtio, vga or cirrus.
    """

    balancer_enabled: bool | Unset = UNSET
    cluster_id: str | Unset = UNSET
    cpu_baseline: str | Unset = UNSET
    cpu_limit_mhz: int | Unset = UNSET
    created_at: str | Unset = UNSET
    disks: list[DiskRecord] | Unset = UNSET
    efi: bool | Unset = UNSET
    folder_id: str | Unset = UNSET
    ha_guest_monitoring: VMRecordHaGuestMonitoring | Unset = UNSET
    ha_protection: HAProtection | Unset = UNSET
    ha_restart_priority: VMRecordHaRestartPriority | Unset = UNSET
    has_host_devices: bool | Unset = UNSET
    hotplug: bool | Unset = UNSET
    inaccessible: bool | Unset = UNSET
    interfaces: list[IfaceRecord] | Unset = UNSET
    max_cpu_mhz: int | Unset = UNSET
    max_memory_mb: int | Unset = UNSET
    max_vcpus: int | Unset = UNSET
    memory_mb: int | Unset = UNSET
    name: str | Unset = UNSET
    nested_virt: bool | Unset = UNSET
    network_pending_restart: bool | Unset = UNSET
    node_hostname: str | Unset = UNSET
    node_id: str | Unset = UNSET
    plugin: str | Unset = UNSET
    secure_boot: bool | Unset = UNSET
    status: VMRecordStatus | Unset = UNSET
    system: bool | Unset = UNSET
    tpm: bool | Unset = UNSET
    uuid: str | Unset = UNSET
    vcpus: int | Unset = UNSET
    video_model: VMRecordVideoModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balancer_enabled = self.balancer_enabled

        cluster_id = self.cluster_id

        cpu_baseline = self.cpu_baseline

        cpu_limit_mhz = self.cpu_limit_mhz

        created_at = self.created_at

        disks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disks, Unset):
            disks = []
            for disks_item_data in self.disks:
                disks_item = disks_item_data.to_dict()
                disks.append(disks_item)

        efi = self.efi

        folder_id = self.folder_id

        ha_guest_monitoring: str | Unset = UNSET
        if not isinstance(self.ha_guest_monitoring, Unset):
            ha_guest_monitoring = self.ha_guest_monitoring.value

        ha_protection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ha_protection, Unset):
            ha_protection = self.ha_protection.to_dict()

        ha_restart_priority: str | Unset = UNSET
        if not isinstance(self.ha_restart_priority, Unset):
            ha_restart_priority = self.ha_restart_priority.value

        has_host_devices = self.has_host_devices

        hotplug = self.hotplug

        inaccessible = self.inaccessible

        interfaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interfaces, Unset):
            interfaces = []
            for interfaces_item_data in self.interfaces:
                interfaces_item = interfaces_item_data.to_dict()
                interfaces.append(interfaces_item)

        max_cpu_mhz = self.max_cpu_mhz

        max_memory_mb = self.max_memory_mb

        max_vcpus = self.max_vcpus

        memory_mb = self.memory_mb

        name = self.name

        nested_virt = self.nested_virt

        network_pending_restart = self.network_pending_restart

        node_hostname = self.node_hostname

        node_id = self.node_id

        plugin = self.plugin

        secure_boot = self.secure_boot

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        system = self.system

        tpm = self.tpm

        uuid = self.uuid

        vcpus = self.vcpus

        video_model: str | Unset = UNSET
        if not isinstance(self.video_model, Unset):
            video_model = self.video_model.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if balancer_enabled is not UNSET:
            field_dict["balancer_enabled"] = balancer_enabled
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cpu_baseline is not UNSET:
            field_dict["cpu_baseline"] = cpu_baseline
        if cpu_limit_mhz is not UNSET:
            field_dict["cpu_limit_mhz"] = cpu_limit_mhz
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if disks is not UNSET:
            field_dict["disks"] = disks
        if efi is not UNSET:
            field_dict["efi"] = efi
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if ha_guest_monitoring is not UNSET:
            field_dict["ha_guest_monitoring"] = ha_guest_monitoring
        if ha_protection is not UNSET:
            field_dict["ha_protection"] = ha_protection
        if ha_restart_priority is not UNSET:
            field_dict["ha_restart_priority"] = ha_restart_priority
        if has_host_devices is not UNSET:
            field_dict["has_host_devices"] = has_host_devices
        if hotplug is not UNSET:
            field_dict["hotplug"] = hotplug
        if inaccessible is not UNSET:
            field_dict["inaccessible"] = inaccessible
        if interfaces is not UNSET:
            field_dict["interfaces"] = interfaces
        if max_cpu_mhz is not UNSET:
            field_dict["max_cpu_mhz"] = max_cpu_mhz
        if max_memory_mb is not UNSET:
            field_dict["max_memory_mb"] = max_memory_mb
        if max_vcpus is not UNSET:
            field_dict["max_vcpus"] = max_vcpus
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if name is not UNSET:
            field_dict["name"] = name
        if nested_virt is not UNSET:
            field_dict["nested_virt"] = nested_virt
        if network_pending_restart is not UNSET:
            field_dict["network_pending_restart"] = network_pending_restart
        if node_hostname is not UNSET:
            field_dict["node_hostname"] = node_hostname
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if plugin is not UNSET:
            field_dict["plugin"] = plugin
        if secure_boot is not UNSET:
            field_dict["secure_boot"] = secure_boot
        if status is not UNSET:
            field_dict["status"] = status
        if system is not UNSET:
            field_dict["system"] = system
        if tpm is not UNSET:
            field_dict["tpm"] = tpm
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if vcpus is not UNSET:
            field_dict["vcpus"] = vcpus
        if video_model is not UNSET:
            field_dict["video_model"] = video_model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.disk_record import DiskRecord
        from ..models.ha_protection import HAProtection
        from ..models.iface_record import IfaceRecord

        d = dict(src_dict)
        balancer_enabled = d.pop("balancer_enabled", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        cpu_baseline = d.pop("cpu_baseline", UNSET)

        cpu_limit_mhz = d.pop("cpu_limit_mhz", UNSET)

        created_at = d.pop("created_at", UNSET)

        _disks = d.pop("disks", UNSET)
        disks: list[DiskRecord] | Unset = UNSET
        if _disks is not UNSET:
            disks = []
            for disks_item_data in _disks:
                disks_item = DiskRecord.from_dict(disks_item_data)

                disks.append(disks_item)

        efi = d.pop("efi", UNSET)

        folder_id = d.pop("folder_id", UNSET)

        _ha_guest_monitoring = d.pop("ha_guest_monitoring", UNSET)
        ha_guest_monitoring: VMRecordHaGuestMonitoring | Unset
        if isinstance(_ha_guest_monitoring, Unset):
            ha_guest_monitoring = UNSET
        else:
            ha_guest_monitoring = VMRecordHaGuestMonitoring(_ha_guest_monitoring)

        _ha_protection = d.pop("ha_protection", UNSET)
        ha_protection: HAProtection | Unset
        if isinstance(_ha_protection, Unset):
            ha_protection = UNSET
        else:
            ha_protection = HAProtection.from_dict(_ha_protection)

        _ha_restart_priority = d.pop("ha_restart_priority", UNSET)
        ha_restart_priority: VMRecordHaRestartPriority | Unset
        if isinstance(_ha_restart_priority, Unset):
            ha_restart_priority = UNSET
        else:
            ha_restart_priority = VMRecordHaRestartPriority(_ha_restart_priority)

        has_host_devices = d.pop("has_host_devices", UNSET)

        hotplug = d.pop("hotplug", UNSET)

        inaccessible = d.pop("inaccessible", UNSET)

        _interfaces = d.pop("interfaces", UNSET)
        interfaces: list[IfaceRecord] | Unset = UNSET
        if _interfaces is not UNSET:
            interfaces = []
            for interfaces_item_data in _interfaces:
                interfaces_item = IfaceRecord.from_dict(interfaces_item_data)

                interfaces.append(interfaces_item)

        max_cpu_mhz = d.pop("max_cpu_mhz", UNSET)

        max_memory_mb = d.pop("max_memory_mb", UNSET)

        max_vcpus = d.pop("max_vcpus", UNSET)

        memory_mb = d.pop("memory_mb", UNSET)

        name = d.pop("name", UNSET)

        nested_virt = d.pop("nested_virt", UNSET)

        network_pending_restart = d.pop("network_pending_restart", UNSET)

        node_hostname = d.pop("node_hostname", UNSET)

        node_id = d.pop("node_id", UNSET)

        plugin = d.pop("plugin", UNSET)

        secure_boot = d.pop("secure_boot", UNSET)

        _status = d.pop("status", UNSET)
        status: VMRecordStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = VMRecordStatus(_status)

        system = d.pop("system", UNSET)

        tpm = d.pop("tpm", UNSET)

        uuid = d.pop("uuid", UNSET)

        vcpus = d.pop("vcpus", UNSET)

        _video_model = d.pop("video_model", UNSET)
        video_model: VMRecordVideoModel | Unset
        if isinstance(_video_model, Unset):
            video_model = UNSET
        else:
            video_model = VMRecordVideoModel(_video_model)

        vm_record = cls(
            balancer_enabled=balancer_enabled,
            cluster_id=cluster_id,
            cpu_baseline=cpu_baseline,
            cpu_limit_mhz=cpu_limit_mhz,
            created_at=created_at,
            disks=disks,
            efi=efi,
            folder_id=folder_id,
            ha_guest_monitoring=ha_guest_monitoring,
            ha_protection=ha_protection,
            ha_restart_priority=ha_restart_priority,
            has_host_devices=has_host_devices,
            hotplug=hotplug,
            inaccessible=inaccessible,
            interfaces=interfaces,
            max_cpu_mhz=max_cpu_mhz,
            max_memory_mb=max_memory_mb,
            max_vcpus=max_vcpus,
            memory_mb=memory_mb,
            name=name,
            nested_virt=nested_virt,
            network_pending_restart=network_pending_restart,
            node_hostname=node_hostname,
            node_id=node_id,
            plugin=plugin,
            secure_boot=secure_boot,
            status=status,
            system=system,
            tpm=tpm,
            uuid=uuid,
            vcpus=vcpus,
            video_model=video_model,
        )

        vm_record.additional_properties = d
        return vm_record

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
