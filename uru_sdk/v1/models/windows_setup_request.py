from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_setup_domain_type_0 import WindowsSetupDomainType0
    from ..models.windows_setup_interface import WindowsSetupInterface


T = TypeVar("T", bound="WindowsSetupRequest")


@_attrs_define
class WindowsSetupRequest:
    """Sets the clone up at its first boot, as PUT /vms/{id}/windows-setup does: its Uru Tools run sysprep with an answer
    file made from it, so the clone gets a new SID, its own computer name and network, and joins a domain. The source
    must run Uru Tools that take one. Checked before the clone starts.

        Attributes:
            admin_password (str): The built-in Administrator's password, which the setup also enables. Stored sealed, and
                erased once the setup ended.
            computer_name (str): The NetBIOS computer name: 1 to 15 letters, digits and hyphens, not only digits.
            domain (None | Unset | WindowsSetupDomainType0): The domain the setup joins, without its password. Null for
                none.
            interfaces (list[WindowsSetupInterface] | Unset): The NICs given static addresses. Every other NIC keeps DHCP.
            script (str | Unset): A PowerShell script the tools run once, as SYSTEM, after Windows applied the rest. At most
                32 KiB.
    """

    admin_password: str
    computer_name: str
    domain: None | Unset | WindowsSetupDomainType0 = UNSET
    interfaces: list[WindowsSetupInterface] | Unset = UNSET
    script: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_setup_domain_type_0 import WindowsSetupDomainType0

        admin_password = self.admin_password

        computer_name = self.computer_name

        domain: dict[str, Any] | None | Unset
        if isinstance(self.domain, Unset):
            domain = UNSET
        elif isinstance(self.domain, WindowsSetupDomainType0):
            domain = self.domain.to_dict()
        else:
            domain = self.domain

        interfaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interfaces, Unset):
            interfaces = []
            for interfaces_item_data in self.interfaces:
                interfaces_item = interfaces_item_data.to_dict()
                interfaces.append(interfaces_item)

        script = self.script

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "admin_password": admin_password,
                "computer_name": computer_name,
            }
        )
        if domain is not UNSET:
            field_dict["domain"] = domain
        if interfaces is not UNSET:
            field_dict["interfaces"] = interfaces
        if script is not UNSET:
            field_dict["script"] = script

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.windows_setup_domain_type_0 import WindowsSetupDomainType0
        from ..models.windows_setup_interface import WindowsSetupInterface

        d = dict(src_dict)
        admin_password = d.pop("admin_password")

        computer_name = d.pop("computer_name")

        def _parse_domain(data: object) -> None | Unset | WindowsSetupDomainType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_windows_setup_domain_type_0 = WindowsSetupDomainType0.from_dict(data)

                return componentsschemas_windows_setup_domain_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsSetupDomainType0, data)

        domain = _parse_domain(d.pop("domain", UNSET))

        _interfaces = d.pop("interfaces", UNSET)
        interfaces: list[WindowsSetupInterface] | Unset = UNSET
        if _interfaces is not UNSET:
            interfaces = []
            for interfaces_item_data in _interfaces:
                interfaces_item = WindowsSetupInterface.from_dict(interfaces_item_data)

                interfaces.append(interfaces_item)

        script = d.pop("script", UNSET)

        windows_setup_request = cls(
            admin_password=admin_password,
            computer_name=computer_name,
            domain=domain,
            interfaces=interfaces,
            script=script,
        )

        windows_setup_request.additional_properties = d
        return windows_setup_request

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
