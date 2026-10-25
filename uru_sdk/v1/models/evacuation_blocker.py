from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evacuation_blocker_status import EvacuationBlockerStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="EvacuationBlocker")


@_attrs_define
class EvacuationBlocker:
    """
    Attributes:
        folder_id (str | Unset): The VM's folder, which decides who may power it off; empty for a VM in no folder.
        reason (str | Unset): Why it cannot move, as one sentence.
        status (EvacuationBlockerStatus | Unset): The VM's status, as in the VM's status.
        system (bool | Unset): Set for a VM control runs itself, such as a VPN appliance, which no operator powers off.
        vm_id (str | Unset): The UUID of the VM.
        vm_name (str | Unset): The VM's name.
    """

    folder_id: str | Unset = UNSET
    reason: str | Unset = UNSET
    status: EvacuationBlockerStatus | Unset = UNSET
    system: bool | Unset = UNSET
    vm_id: str | Unset = UNSET
    vm_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        folder_id = self.folder_id

        reason = self.reason

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        system = self.system

        vm_id = self.vm_id

        vm_name = self.vm_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if reason is not UNSET:
            field_dict["reason"] = reason
        if status is not UNSET:
            field_dict["status"] = status
        if system is not UNSET:
            field_dict["system"] = system
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id
        if vm_name is not UNSET:
            field_dict["vm_name"] = vm_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        folder_id = d.pop("folder_id", UNSET)

        reason = d.pop("reason", UNSET)

        _status = d.pop("status", UNSET)
        status: EvacuationBlockerStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = EvacuationBlockerStatus(_status)

        system = d.pop("system", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        vm_name = d.pop("vm_name", UNSET)

        evacuation_blocker = cls(
            folder_id=folder_id,
            reason=reason,
            status=status,
            system=system,
            vm_id=vm_id,
            vm_name=vm_name,
        )

        evacuation_blocker.additional_properties = d
        return evacuation_blocker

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
