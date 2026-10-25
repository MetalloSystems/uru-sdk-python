from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LicensedFeatures")


@_attrs_define
class LicensedFeatures:
    """Reports which halves the installed license allows enabling or reconfiguring. Read-only.

    Attributes:
        ha (bool | Unset): True when the license allows enabling and changing HA.
        workload_balancing (bool | Unset): True when the license allows enabling and changing the workload balancer.
    """

    ha: bool | Unset = UNSET
    workload_balancing: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ha = self.ha

        workload_balancing = self.workload_balancing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ha is not UNSET:
            field_dict["ha"] = ha
        if workload_balancing is not UNSET:
            field_dict["workload_balancing"] = workload_balancing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ha = d.pop("ha", UNSET)

        workload_balancing = d.pop("workload_balancing", UNSET)

        licensed_features = cls(
            ha=ha,
            workload_balancing=workload_balancing,
        )

        licensed_features.additional_properties = d
        return licensed_features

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
