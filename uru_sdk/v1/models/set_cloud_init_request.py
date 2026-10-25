from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetCloudInitRequest")


@_attrs_define
class SetCloudInitRequest:
    """
    Attributes:
        user_data (str): The cloud-init user data, usually a #cloud-config document.
        network_config (str | Unset): Optional cloud-init network configuration, in the version 2 YAML format.
    """

    user_data: str
    network_config: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_data = self.user_data

        network_config = self.network_config

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_data": user_data,
            }
        )
        if network_config is not UNSET:
            field_dict["network_config"] = network_config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_data = d.pop("user_data")

        network_config = d.pop("network_config", UNSET)

        set_cloud_init_request = cls(
            user_data=user_data,
            network_config=network_config,
        )

        set_cloud_init_request.additional_properties = d
        return set_cloud_init_request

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
