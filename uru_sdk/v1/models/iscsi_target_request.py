from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.iscsi_portal import ISCSIPortal


T = TypeVar("T", bound="ISCSITargetRequest")


@_attrs_define
class ISCSITargetRequest:
    """
    Attributes:
        iqn (str): The target's iSCSI qualified name, up to 223 characters, e.g. "iqn.2001-05.com.example:array1.lun0".
        name (str): The target's display name. Up to 64 characters.
        portals (list[ISCSIPortal]): The addresses the target is reached at, 1 to 16.
        chap_secret (str | Unset): The CHAP secret, up to 255 characters. It is stored sealed and never returned. Needs
            chap_username.
        chap_username (str | Unset): The username of one-way CHAP, up to 255 characters. Blank means no CHAP.
    """

    iqn: str
    name: str
    portals: list[ISCSIPortal]
    chap_secret: str | Unset = UNSET
    chap_username: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        iqn = self.iqn

        name = self.name

        portals = []
        for portals_item_data in self.portals:
            portals_item = portals_item_data.to_dict()
            portals.append(portals_item)

        chap_secret = self.chap_secret

        chap_username = self.chap_username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "iqn": iqn,
                "name": name,
                "portals": portals,
            }
        )
        if chap_secret is not UNSET:
            field_dict["chap_secret"] = chap_secret
        if chap_username is not UNSET:
            field_dict["chap_username"] = chap_username

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.iscsi_portal import ISCSIPortal

        d = dict(src_dict)
        iqn = d.pop("iqn")

        name = d.pop("name")

        portals = []
        _portals = d.pop("portals")
        for portals_item_data in _portals:
            portals_item = ISCSIPortal.from_dict(portals_item_data)

            portals.append(portals_item)

        chap_secret = d.pop("chap_secret", UNSET)

        chap_username = d.pop("chap_username", UNSET)

        iscsi_target_request = cls(
            iqn=iqn,
            name=name,
            portals=portals,
            chap_secret=chap_secret,
            chap_username=chap_username,
        )

        iscsi_target_request.additional_properties = d
        return iscsi_target_request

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
