from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.storage_endpoint_lock_default_mode import StorageEndpointLockDefaultMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageEndpointLockDefault")


@_attrs_define
class StorageEndpointLockDefault:
    """The retention every new object gets, when Object Lock sets a default.

    Attributes:
        days (int | Unset): The retention in days, 0 when it is set in years.
        mode (StorageEndpointLockDefaultMode | Unset): GOVERNANCE or COMPLIANCE.
        years (int | Unset): The retention in years, 0 when it is set in days.
    """

    days: int | Unset = UNSET
    mode: StorageEndpointLockDefaultMode | Unset = UNSET
    years: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days = self.days

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        years = self.years

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if days is not UNSET:
            field_dict["days"] = days
        if mode is not UNSET:
            field_dict["mode"] = mode
        if years is not UNSET:
            field_dict["years"] = years

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        days = d.pop("days", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: StorageEndpointLockDefaultMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = StorageEndpointLockDefaultMode(_mode)

        years = d.pop("years", UNSET)

        storage_endpoint_lock_default = cls(
            days=days,
            mode=mode,
            years=years,
        )

        storage_endpoint_lock_default.additional_properties = d
        return storage_endpoint_lock_default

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
