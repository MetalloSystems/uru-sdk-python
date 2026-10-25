from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AddStaticRouteRequest")


@_attrs_define
class AddStaticRouteRequest:
    """
    Attributes:
        next_hop (str): The IP address that traffic for prefix is sent to.
        prefix (str): The destination network in CIDR form, such as 10.20.0.0/16. Traffic for it is sent to next_hop.
    """

    next_hop: str
    prefix: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_hop = self.next_hop

        prefix = self.prefix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "next_hop": next_hop,
                "prefix": prefix,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        next_hop = d.pop("next_hop")

        prefix = d.pop("prefix")

        add_static_route_request = cls(
            next_hop=next_hop,
            prefix=prefix,
        )

        add_static_route_request.additional_properties = d
        return add_static_route_request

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
