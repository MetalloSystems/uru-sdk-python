from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageNames")


@_attrs_define
class UsageNames:
    """The router's load balancers whose address its gateway in the cluster serves from outside.

    Attributes:
        count (int | Unset): How many of them the caller reads.
        names (list[str] | Unset): The names of the first few of them the caller reads (at most 5), in name order.
        others (bool | Unset): True when others the caller may not read are there too. They are never counted or named.
    """

    count: int | Unset = UNSET
    names: list[str] | Unset = UNSET
    others: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        names: list[str] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = self.names

        others = self.others

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if names is not UNSET:
            field_dict["names"] = names
        if others is not UNSET:
            field_dict["others"] = others

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count", UNSET)

        names = cast(list[str], d.pop("names", UNSET))

        others = d.pop("others", UNSET)

        usage_names = cls(
            count=count,
            names=names,
            others=others,
        )

        usage_names.additional_properties = d
        return usage_names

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
