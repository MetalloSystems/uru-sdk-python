from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CPUBaselineNode")


@_attrs_define
class CPUBaselineNode:
    """
    Attributes:
        hostname (str | Unset): The node's hostname.
        node_id (str | Unset): The node's UUID.
        unreported (bool | Unset): True when the node has not reported which CPU models it can run (an agent from before
            it, or one that could not read them), rather than reported it cannot run this one.
    """

    hostname: str | Unset = UNSET
    node_id: str | Unset = UNSET
    unreported: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hostname = self.hostname

        node_id = self.node_id

        unreported = self.unreported

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if unreported is not UNSET:
            field_dict["unreported"] = unreported

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hostname = d.pop("hostname", UNSET)

        node_id = d.pop("node_id", UNSET)

        unreported = d.pop("unreported", UNSET)

        cpu_baseline_node = cls(
            hostname=hostname,
            node_id=node_id,
            unreported=unreported,
        )

        cpu_baseline_node.additional_properties = d
        return cpu_baseline_node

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
