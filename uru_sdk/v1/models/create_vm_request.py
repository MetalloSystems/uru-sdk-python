from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_vm_request_ha_restart_priority import CreateVMRequestHaRestartPriority
from ..models.create_vm_request_video_model import CreateVMRequestVideoModel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.disk_input import DiskInput
    from ..models.iface_input import IfaceInput


T = TypeVar("T", bound="CreateVMRequest")


@_attrs_define
class CreateVMRequest:
    """
    Attributes:
        memory_mb (int): The VM's memory in MiB (1024 is 1 GiB), at least 1.
        name (str): The VM's display name. It is not required to be unique.
        vcpus (int): The number of virtual CPUs, at least 1.
        cluster_id (str | Unset): Places the VM in that cluster. Empty is the cluster of its NICs' networks, else the
            deployment's only cluster: with two or more clusters, a VM on no network but Management (which is in every
            cluster), or on none at all, must name one (422).
        cpu_limit_mhz (int | Unset): The most CPU the whole VM may use, in MHz of its node's CPU clock, shared by all
            its vCPUs: 4 vCPUs limited to 3000 MHz use at most 3 GHz between them. It counts all the CPU the VM costs its
            node, disk and network work included, and holds on a node of another clock too. 0 or omitted is no limit, else
            at least 100 (422).
        disks (list[DiskInput] | Unset): The VM's disks and CD-ROM drives. To add a new empty disk use type volume with
            size_gb and datastore_id. An ISO is a cdrom disk with datastore_id and source.
        efi (bool | Unset): Boots the VM with UEFI firmware instead of BIOS. A UEFI VM has no ide bus. Omitted is off.
        folder_id (str | Unset): Files the VM in that VM folder, which needs vm.create there. Omitted, it is filed in
            none.
        ha_restart_priority (CreateVMRequestHaRestartPriority | Unset): The VM's HA restart priority; empty is
            cluster_default.
        hotplug (bool | Unset): Turns on CPU and memory hot-plug: the VM can then grow its vCPUs and memory while it
            runs, up to its node's. Off by default.
        interfaces (list[IfaceInput] | Unset): The VM's nics. Each sends network_id, and the control plane allocates its
            port.
        nested_virtualization (bool | Unset): Exposes the host's hardware virtualization to the guest, so it can run VMs
            of its own. Omitted is off.
        secure_boot (bool | Unset): Makes the UEFI firmware enforce secure boot with the default keys enrolled. It needs
            a UEFI VM (efi or tpm), else 422. A TPM VM is secure-boot regardless. Omitted is off.
        tpm (bool | Unset): Gives the VM a virtual TPM 2.0, which also makes it a UEFI VM. Omitted is off.
        video_model (CreateVMRequestVideoModel | Unset): The display adapter: virtio (the default), vga, or cirrus,
            which Windows XP and older have a built-in driver for.
    """

    memory_mb: int
    name: str
    vcpus: int
    cluster_id: str | Unset = UNSET
    cpu_limit_mhz: int | Unset = UNSET
    disks: list[DiskInput] | Unset = UNSET
    efi: bool | Unset = UNSET
    folder_id: str | Unset = UNSET
    ha_restart_priority: CreateVMRequestHaRestartPriority | Unset = UNSET
    hotplug: bool | Unset = UNSET
    interfaces: list[IfaceInput] | Unset = UNSET
    nested_virtualization: bool | Unset = UNSET
    secure_boot: bool | Unset = UNSET
    tpm: bool | Unset = UNSET
    video_model: CreateVMRequestVideoModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        memory_mb = self.memory_mb

        name = self.name

        vcpus = self.vcpus

        cluster_id = self.cluster_id

        cpu_limit_mhz = self.cpu_limit_mhz

        disks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disks, Unset):
            disks = []
            for disks_item_data in self.disks:
                disks_item = disks_item_data.to_dict()
                disks.append(disks_item)

        efi = self.efi

        folder_id = self.folder_id

        ha_restart_priority: str | Unset = UNSET
        if not isinstance(self.ha_restart_priority, Unset):
            ha_restart_priority = self.ha_restart_priority.value

        hotplug = self.hotplug

        interfaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interfaces, Unset):
            interfaces = []
            for interfaces_item_data in self.interfaces:
                interfaces_item = interfaces_item_data.to_dict()
                interfaces.append(interfaces_item)

        nested_virtualization = self.nested_virtualization

        secure_boot = self.secure_boot

        tpm = self.tpm

        video_model: str | Unset = UNSET
        if not isinstance(self.video_model, Unset):
            video_model = self.video_model.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "memory_mb": memory_mb,
                "name": name,
                "vcpus": vcpus,
            }
        )
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cpu_limit_mhz is not UNSET:
            field_dict["cpu_limit_mhz"] = cpu_limit_mhz
        if disks is not UNSET:
            field_dict["disks"] = disks
        if efi is not UNSET:
            field_dict["efi"] = efi
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if ha_restart_priority is not UNSET:
            field_dict["ha_restart_priority"] = ha_restart_priority
        if hotplug is not UNSET:
            field_dict["hotplug"] = hotplug
        if interfaces is not UNSET:
            field_dict["interfaces"] = interfaces
        if nested_virtualization is not UNSET:
            field_dict["nested_virtualization"] = nested_virtualization
        if secure_boot is not UNSET:
            field_dict["secure_boot"] = secure_boot
        if tpm is not UNSET:
            field_dict["tpm"] = tpm
        if video_model is not UNSET:
            field_dict["video_model"] = video_model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.disk_input import DiskInput
        from ..models.iface_input import IfaceInput

        d = dict(src_dict)
        memory_mb = d.pop("memory_mb")

        name = d.pop("name")

        vcpus = d.pop("vcpus")

        cluster_id = d.pop("cluster_id", UNSET)

        cpu_limit_mhz = d.pop("cpu_limit_mhz", UNSET)

        _disks = d.pop("disks", UNSET)
        disks: list[DiskInput] | Unset = UNSET
        if _disks is not UNSET:
            disks = []
            for disks_item_data in _disks:
                disks_item = DiskInput.from_dict(disks_item_data)

                disks.append(disks_item)

        efi = d.pop("efi", UNSET)

        folder_id = d.pop("folder_id", UNSET)

        _ha_restart_priority = d.pop("ha_restart_priority", UNSET)
        ha_restart_priority: CreateVMRequestHaRestartPriority | Unset
        if isinstance(_ha_restart_priority, Unset):
            ha_restart_priority = UNSET
        else:
            ha_restart_priority = CreateVMRequestHaRestartPriority(_ha_restart_priority)

        hotplug = d.pop("hotplug", UNSET)

        _interfaces = d.pop("interfaces", UNSET)
        interfaces: list[IfaceInput] | Unset = UNSET
        if _interfaces is not UNSET:
            interfaces = []
            for interfaces_item_data in _interfaces:
                interfaces_item = IfaceInput.from_dict(interfaces_item_data)

                interfaces.append(interfaces_item)

        nested_virtualization = d.pop("nested_virtualization", UNSET)

        secure_boot = d.pop("secure_boot", UNSET)

        tpm = d.pop("tpm", UNSET)

        _video_model = d.pop("video_model", UNSET)
        video_model: CreateVMRequestVideoModel | Unset
        if isinstance(_video_model, Unset):
            video_model = UNSET
        else:
            video_model = CreateVMRequestVideoModel(_video_model)

        create_vm_request = cls(
            memory_mb=memory_mb,
            name=name,
            vcpus=vcpus,
            cluster_id=cluster_id,
            cpu_limit_mhz=cpu_limit_mhz,
            disks=disks,
            efi=efi,
            folder_id=folder_id,
            ha_restart_priority=ha_restart_priority,
            hotplug=hotplug,
            interfaces=interfaces,
            nested_virtualization=nested_virtualization,
            secure_boot=secure_boot,
            tpm=tpm,
            video_model=video_model,
        )

        create_vm_request.additional_properties = d
        return create_vm_request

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
