from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reconfigure_vm_request_video_model import ReconfigureVMRequestVideoModel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.disk_input import DiskInput
    from ..models.iface_input import IfaceInput


T = TypeVar("T", bound="ReconfigureVMRequest")


@_attrs_define
class ReconfigureVMRequest:
    """
    Attributes:
        memory_mb (int): The VM's new memory in MiB, at least 1. A running VM can only grow it, in steps of 128 MiB and
            only with hotplug on. Any other change needs the VM stopped (409).
        vcpus (int): The new number of virtual CPUs, at least 1. A running VM can only grow it, only with hotplug on,
            and not past its node's logical CPUs. Any other change needs the VM stopped (409).
        cpu_limit_mhz (int | Unset): The CPU limit, as in createVMRequest. It changes while the VM runs, applied at
            once. Leaving it out keeps the VM's limit, and 0 removes it.
        disks (list[DiskInput] | Unset): Disks, as in createVMRequest: a kept disk is named by its serial, and a larger
            size_gb grows a kept volume (0 keeps its size). Leaving it out (or null) keeps every disk the VM has, and an
            empty list removes them all.
        efi (bool | Unset): EFI is UEFI firmware. It changes only while the VM is stopped (409
            while it runs); leaving it out keeps the VM's setting.
        hotplug (bool | Unset): Hotplug, as in createVMRequest. It changes only while the VM is stopped (409 while it
            runs); leaving it out keeps the VM's setting.
        interfaces (list[IfaceInput] | Unset): Interfaces, as in createVMRequest: a NIC keeping its port_id keeps its
            port, one with only network_id gets a new one, and a port no longer listed is released once the reconfigure
            succeeds. Leaving it out (or null) keeps every NIC the VM has, and an empty list removes them all.
        nested_virtualization (bool | Unset): NestedVirtualization exposes the host's virtualization extensions to
            the guest. It changes only while the VM is stopped (409 while it runs);
            leaving it out keeps the VM's setting.
        secure_boot (bool | Unset): SecureBoot enforces UEFI secure boot, and needs efi or tpm (422
            otherwise). It changes only while the VM is stopped (409 while it runs);
            leaving it out keeps the VM's setting.
        tpm (bool | Unset): TPM adds a virtual TPM, which implies UEFI. It changes only while the
            VM is stopped (409 while it runs); leaving it out keeps the VM's setting.
        video_model (ReconfigureVMRequestVideoModel | Unset): The display adapter, as for a create: virtio, vga or
            cirrus. Leaving it out keeps the VM's current display adapter.
    """

    memory_mb: int
    vcpus: int
    cpu_limit_mhz: int | Unset = UNSET
    disks: list[DiskInput] | Unset = UNSET
    efi: bool | Unset = UNSET
    hotplug: bool | Unset = UNSET
    interfaces: list[IfaceInput] | Unset = UNSET
    nested_virtualization: bool | Unset = UNSET
    secure_boot: bool | Unset = UNSET
    tpm: bool | Unset = UNSET
    video_model: ReconfigureVMRequestVideoModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        memory_mb = self.memory_mb

        vcpus = self.vcpus

        cpu_limit_mhz = self.cpu_limit_mhz

        disks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disks, Unset):
            disks = []
            for disks_item_data in self.disks:
                disks_item = disks_item_data.to_dict()
                disks.append(disks_item)

        efi = self.efi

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
                "vcpus": vcpus,
            }
        )
        if cpu_limit_mhz is not UNSET:
            field_dict["cpu_limit_mhz"] = cpu_limit_mhz
        if disks is not UNSET:
            field_dict["disks"] = disks
        if efi is not UNSET:
            field_dict["efi"] = efi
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

        vcpus = d.pop("vcpus")

        cpu_limit_mhz = d.pop("cpu_limit_mhz", UNSET)

        _disks = d.pop("disks", UNSET)
        disks: list[DiskInput] | Unset = UNSET
        if _disks is not UNSET:
            disks = []
            for disks_item_data in _disks:
                disks_item = DiskInput.from_dict(disks_item_data)

                disks.append(disks_item)

        efi = d.pop("efi", UNSET)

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
        video_model: ReconfigureVMRequestVideoModel | Unset
        if isinstance(_video_model, Unset):
            video_model = UNSET
        else:
            video_model = ReconfigureVMRequestVideoModel(_video_model)

        reconfigure_vm_request = cls(
            memory_mb=memory_mb,
            vcpus=vcpus,
            cpu_limit_mhz=cpu_limit_mhz,
            disks=disks,
            efi=efi,
            hotplug=hotplug,
            interfaces=interfaces,
            nested_virtualization=nested_virtualization,
            secure_boot=secure_boot,
            tpm=tpm,
            video_model=video_model,
        )

        reconfigure_vm_request.additional_properties = d
        return reconfigure_vm_request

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
