from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MigrateVMRequest")


@_attrs_define
class MigrateVMRequest:
    """
    Attributes:
        target_node_id (str | Unset): The UUID of the node to move the VM to. It must be in the VM's cluster. Omitted,
            the scheduler picks a node.
    """

    target_node_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_node_id = self.target_node_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if target_node_id is not UNSET:
            field_dict["target_node_id"] = target_node_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        target_node_id = d.pop("target_node_id", UNSET)

        migrate_vm_request = cls(
            target_node_id=target_node_id,
        )

        migrate_vm_request.additional_properties = d
        return migrate_vm_request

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
