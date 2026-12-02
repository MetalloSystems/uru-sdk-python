from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccessAllowlist")


@_attrs_define
class AccessAllowlist:
    """
    Attributes:
        ranges (list[str] | Unset): Each range in CIDR notation, a single address as /32 or /128. Empty while every
            address is answered.
        your_address (str | Unset): The address control sees this request come from, the one the list is checked
            against.
    """

    ranges: list[str] | Unset = UNSET
    your_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ranges: list[str] | Unset = UNSET
        if not isinstance(self.ranges, Unset):
            ranges = self.ranges

        your_address = self.your_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ranges is not UNSET:
            field_dict["ranges"] = ranges
        if your_address is not UNSET:
            field_dict["your_address"] = your_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ranges = cast(list[str], d.pop("ranges", UNSET))

        your_address = d.pop("your_address", UNSET)

        access_allowlist = cls(
            ranges=ranges,
            your_address=your_address,
        )

        access_allowlist.additional_properties = d
        return access_allowlist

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
