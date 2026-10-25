from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SizingAdvice")


@_attrs_define
class SizingAdvice:
    """An advisory resize for an oversized VM. Omitted when nothing is oversized.

    Attributes:
        memory_mb (int | Unset): The advised memory in MiB. Equal to the current memory when memory is not oversized or
            not measurable.
        vcpus (int | Unset): The advised number of vCPUs. Equal to the current number when the vCPUs are not oversized.
    """

    memory_mb: int | Unset = UNSET
    vcpus: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        memory_mb = self.memory_mb

        vcpus = self.vcpus

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if vcpus is not UNSET:
            field_dict["vcpus"] = vcpus

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        memory_mb = d.pop("memory_mb", UNSET)

        vcpus = d.pop("vcpus", UNSET)

        sizing_advice = cls(
            memory_mb=memory_mb,
            vcpus=vcpus,
        )

        sizing_advice.additional_properties = d
        return sizing_advice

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
