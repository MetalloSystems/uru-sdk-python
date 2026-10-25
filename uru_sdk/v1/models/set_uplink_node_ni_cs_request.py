from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SetUplinkNodeNICsRequest")


@_attrs_define
class SetUplinkNodeNICsRequest:
    """
    Attributes:
        nics (list[str]): Replaces the node's members. Empty is refused: 409 on the overlay transport uplink, 422
            elsewhere.
    """

    nics: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nics = self.nics

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "nics": nics,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nics = cast(list[str], d.pop("nics"))

        set_uplink_node_ni_cs_request = cls(
            nics=nics,
        )

        set_uplink_node_ni_cs_request.additional_properties = d
        return set_uplink_node_ni_cs_request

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
