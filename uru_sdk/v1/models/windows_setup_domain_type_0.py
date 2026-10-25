from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WindowsSetupDomainType0")


@_attrs_define
class WindowsSetupDomainType0:
    r"""The domain the setup joins, without its password. Null for none.

    Attributes:
        name (str | Unset): The domain's DNS name, as corp.example.
        organizational_unit (str | Unset): The distinguished name of the OU the computer account goes in. Omitted for
            the domain's default.
        password (str | Unset): The account's password. Stored sealed, erased once the setup ended, and never returned.
        username (str | Unset): An account that may join computers to the domain, as user, DOMAIN\user or user@domain.
    """

    name: str | Unset = UNSET
    organizational_unit: str | Unset = UNSET
    password: str | Unset = UNSET
    username: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        organizational_unit = self.organizational_unit

        password = self.password

        username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if organizational_unit is not UNSET:
            field_dict["organizational_unit"] = organizational_unit
        if password is not UNSET:
            field_dict["password"] = password
        if username is not UNSET:
            field_dict["username"] = username

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        organizational_unit = d.pop("organizational_unit", UNSET)

        password = d.pop("password", UNSET)

        username = d.pop("username", UNSET)

        windows_setup_domain_type_0 = cls(
            name=name,
            organizational_unit=organizational_unit,
            password=password,
            username=username,
        )

        windows_setup_domain_type_0.additional_properties = d
        return windows_setup_domain_type_0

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
