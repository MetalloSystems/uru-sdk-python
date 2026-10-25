from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GuestToolsOSType0")


@_attrs_define
class GuestToolsOSType0:
    """The guest's operating system, as the tools last reported it. Null when they never did.

    Attributes:
        arch (str | Unset): The architecture as uname names it: x86_64.
        family (str | Unset): linux or windows, empty when the tools did not say.
        id (str | Unset): A short id: os-release's ID on Linux (ubuntu), windows on Windows.
        kernel (str | Unset): The kernel's release: 6.8.0-45-generic, or 10.0.20348.2700 on Windows.
        name (str | Unset): The name a person reads: Ubuntu, Windows Server 2022 Datacenter.
        version (str | Unset): The release: 24.04.1 LTS (Noble Numbat), 21H2, build 20348.2700.
    """

    arch: str | Unset = UNSET
    family: str | Unset = UNSET
    id: str | Unset = UNSET
    kernel: str | Unset = UNSET
    name: str | Unset = UNSET
    version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        arch = self.arch

        family = self.family

        id = self.id

        kernel = self.kernel

        name = self.name

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if arch is not UNSET:
            field_dict["arch"] = arch
        if family is not UNSET:
            field_dict["family"] = family
        if id is not UNSET:
            field_dict["id"] = id
        if kernel is not UNSET:
            field_dict["kernel"] = kernel
        if name is not UNSET:
            field_dict["name"] = name
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        arch = d.pop("arch", UNSET)

        family = d.pop("family", UNSET)

        id = d.pop("id", UNSET)

        kernel = d.pop("kernel", UNSET)

        name = d.pop("name", UNSET)

        version = d.pop("version", UNSET)

        guest_tools_os_type_0 = cls(
            arch=arch,
            family=family,
            id=id,
            kernel=kernel,
            name=name,
            version=version,
        )

        guest_tools_os_type_0.additional_properties = d
        return guest_tools_os_type_0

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
