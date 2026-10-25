from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UplinkNodeInfo")


@_attrs_define
class UplinkNodeInfo:
    """
    Attributes:
        nics (list[str] | Unset): The node's member nics, in bond order.
        node_id (str | Unset): The UUID of the attached node.
    """

    nics: list[str] | Unset = UNSET
    node_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nics: list[str] | Unset = UNSET
        if not isinstance(self.nics, Unset):
            nics = self.nics

        node_id = self.node_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if nics is not UNSET:
            field_dict["nics"] = nics
        if node_id is not UNSET:
            field_dict["node_id"] = node_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nics = cast(list[str], d.pop("nics", UNSET))

        node_id = d.pop("node_id", UNSET)

        uplink_node_info = cls(
            nics=nics,
            node_id=node_id,
        )

        uplink_node_info.additional_properties = d
        return uplink_node_info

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
