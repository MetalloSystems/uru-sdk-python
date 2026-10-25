from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BreakglassStatus")


@_attrs_define
class BreakglassStatus:
    """
    Attributes:
        idp_enabled (bool | Unset): True when at least one identity provider is enabled.
        local_fleet_admin (bool | Unset): True when an active local user holds the Fleet Admin role.
        warning (bool | Unset): True when an identity provider is enabled but no active local user is a Fleet Admin, so
            an identity provider outage would lock everyone out.
    """

    idp_enabled: bool | Unset = UNSET
    local_fleet_admin: bool | Unset = UNSET
    warning: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        idp_enabled = self.idp_enabled

        local_fleet_admin = self.local_fleet_admin

        warning = self.warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if idp_enabled is not UNSET:
            field_dict["idp_enabled"] = idp_enabled
        if local_fleet_admin is not UNSET:
            field_dict["local_fleet_admin"] = local_fleet_admin
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        idp_enabled = d.pop("idp_enabled", UNSET)

        local_fleet_admin = d.pop("local_fleet_admin", UNSET)

        warning = d.pop("warning", UNSET)

        breakglass_status = cls(
            idp_enabled=idp_enabled,
            local_fleet_admin=local_fleet_admin,
            warning=warning,
        )

        breakglass_status.additional_properties = d
        return breakglass_status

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
