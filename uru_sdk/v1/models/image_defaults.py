from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.image_defaults_disk_bus import ImageDefaultsDiskBus
from ..models.image_defaults_firmware import ImageDefaultsFirmware
from ..models.image_defaults_nic_model import ImageDefaultsNicModel
from ..models.image_defaults_os_family import ImageDefaultsOsFamily
from ..types import UNSET, Unset

T = TypeVar("T", bound="ImageDefaults")


@_attrs_define
class ImageDefaults:
    """Replaces every default when given.

    Attributes:
        cloud_init (bool | Unset): The guest runs cloud-init, so the wizard offers its first-boot
            settings.
        disk_bus (ImageDefaultsDiskBus | Unset): The bus its disks attach on, as a VM's disk takes it.
        firmware (ImageDefaultsFirmware | Unset): The firmware it boots with: bios, or uefi (a VM's efi).
        memory_mb (int | Unset): Memory in MiB.
        nic_model (ImageDefaultsNicModel | Unset): The NIC model, as a VM's NIC takes it.
        os_family (ImageDefaultsOsFamily | Unset): The guest's operating system family.
        os_name (str | Unset): The operating system, as a person reads it, such as Ubuntu 24.04.
        secure_boot (bool | Unset): UEFI secure boot. Meaningful with uefi only.
        tpm (bool | Unset): A virtual TPM, which Windows 11 needs.
        vcpus (int | Unset): Virtual CPUs.
        windows_setup (bool | Unset): A Windows guest whose Uru Tools set it up at first boot (a new SID,
            computer name, Administrator password, network and domain), so the
            wizard offers that setup.
    """

    cloud_init: bool | Unset = UNSET
    disk_bus: ImageDefaultsDiskBus | Unset = UNSET
    firmware: ImageDefaultsFirmware | Unset = UNSET
    memory_mb: int | Unset = UNSET
    nic_model: ImageDefaultsNicModel | Unset = UNSET
    os_family: ImageDefaultsOsFamily | Unset = UNSET
    os_name: str | Unset = UNSET
    secure_boot: bool | Unset = UNSET
    tpm: bool | Unset = UNSET
    vcpus: int | Unset = UNSET
    windows_setup: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cloud_init = self.cloud_init

        disk_bus: str | Unset = UNSET
        if not isinstance(self.disk_bus, Unset):
            disk_bus = self.disk_bus.value

        firmware: str | Unset = UNSET
        if not isinstance(self.firmware, Unset):
            firmware = self.firmware.value

        memory_mb = self.memory_mb

        nic_model: str | Unset = UNSET
        if not isinstance(self.nic_model, Unset):
            nic_model = self.nic_model.value

        os_family: str | Unset = UNSET
        if not isinstance(self.os_family, Unset):
            os_family = self.os_family.value

        os_name = self.os_name

        secure_boot = self.secure_boot

        tpm = self.tpm

        vcpus = self.vcpus

        windows_setup = self.windows_setup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cloud_init is not UNSET:
            field_dict["cloud_init"] = cloud_init
        if disk_bus is not UNSET:
            field_dict["disk_bus"] = disk_bus
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if nic_model is not UNSET:
            field_dict["nic_model"] = nic_model
        if os_family is not UNSET:
            field_dict["os_family"] = os_family
        if os_name is not UNSET:
            field_dict["os_name"] = os_name
        if secure_boot is not UNSET:
            field_dict["secure_boot"] = secure_boot
        if tpm is not UNSET:
            field_dict["tpm"] = tpm
        if vcpus is not UNSET:
            field_dict["vcpus"] = vcpus
        if windows_setup is not UNSET:
            field_dict["windows_setup"] = windows_setup

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cloud_init = d.pop("cloud_init", UNSET)

        _disk_bus = d.pop("disk_bus", UNSET)
        disk_bus: ImageDefaultsDiskBus | Unset
        if isinstance(_disk_bus, Unset):
            disk_bus = UNSET
        else:
            disk_bus = ImageDefaultsDiskBus(_disk_bus)

        _firmware = d.pop("firmware", UNSET)
        firmware: ImageDefaultsFirmware | Unset
        if isinstance(_firmware, Unset):
            firmware = UNSET
        else:
            firmware = ImageDefaultsFirmware(_firmware)

        memory_mb = d.pop("memory_mb", UNSET)

        _nic_model = d.pop("nic_model", UNSET)
        nic_model: ImageDefaultsNicModel | Unset
        if isinstance(_nic_model, Unset):
            nic_model = UNSET
        else:
            nic_model = ImageDefaultsNicModel(_nic_model)

        _os_family = d.pop("os_family", UNSET)
        os_family: ImageDefaultsOsFamily | Unset
        if isinstance(_os_family, Unset):
            os_family = UNSET
        else:
            os_family = ImageDefaultsOsFamily(_os_family)

        os_name = d.pop("os_name", UNSET)

        secure_boot = d.pop("secure_boot", UNSET)

        tpm = d.pop("tpm", UNSET)

        vcpus = d.pop("vcpus", UNSET)

        windows_setup = d.pop("windows_setup", UNSET)

        image_defaults = cls(
            cloud_init=cloud_init,
            disk_bus=disk_bus,
            firmware=firmware,
            memory_mb=memory_mb,
            nic_model=nic_model,
            os_family=os_family,
            os_name=os_name,
            secure_boot=secure_boot,
            tpm=tpm,
            vcpus=vcpus,
            windows_setup=windows_setup,
        )

        image_defaults.additional_properties = d
        return image_defaults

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
