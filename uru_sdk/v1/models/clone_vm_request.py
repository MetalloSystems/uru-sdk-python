from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_setup_request import WindowsSetupRequest


T = TypeVar("T", bound="CloneVMRequest")


@_attrs_define
class CloneVMRequest:
    """
    Attributes:
        name (str): The display name of the new VM.
        folder_id (str | Unset): Files the clone in a VM folder of its cluster; omitted, it goes where its source is.
            Needs vm.create there.
        windows_setup (WindowsSetupRequest | Unset): Sets the clone up at its first boot, as PUT /vms/{id}/windows-setup
            does: its Uru Tools run sysprep with an answer file made from it, so the clone gets a new SID, its own computer
            name and network, and joins a domain. The source must run Uru Tools that take one. Checked before the clone
            starts.
    """

    name: str
    folder_id: str | Unset = UNSET
    windows_setup: WindowsSetupRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        folder_id = self.folder_id

        windows_setup: dict[str, Any] | Unset = UNSET
        if not isinstance(self.windows_setup, Unset):
            windows_setup = self.windows_setup.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if windows_setup is not UNSET:
            field_dict["windows_setup"] = windows_setup

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.windows_setup_request import WindowsSetupRequest

        d = dict(src_dict)
        name = d.pop("name")

        folder_id = d.pop("folder_id", UNSET)

        _windows_setup = d.pop("windows_setup", UNSET)
        windows_setup: WindowsSetupRequest | Unset
        if isinstance(_windows_setup, Unset):
            windows_setup = UNSET
        else:
            windows_setup = WindowsSetupRequest.from_dict(_windows_setup)

        clone_vm_request = cls(
            name=name,
            folder_id=folder_id,
            windows_setup=windows_setup,
        )

        clone_vm_request.additional_properties = d
        return clone_vm_request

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
