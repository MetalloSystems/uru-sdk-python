from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bond_member_lacp_state import BondMemberLacpState
from ..types import UNSET, Unset

T = TypeVar("T", bound="BondMember")


@_attrs_define
class BondMember:
    """
    Attributes:
        enabled (bool | Unset): True when the team currently uses the NIC.
        lacp_state (BondMemberLacpState | Unset): "current", "expired" or "defaulted"; empty outside LACP.
        link_up (bool | Unset): True when the NIC has a link.
        nic (str | Unset): The NIC's name on the node, such as "eno1".
    """

    enabled: bool | Unset = UNSET
    lacp_state: BondMemberLacpState | Unset = UNSET
    link_up: bool | Unset = UNSET
    nic: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        lacp_state: str | Unset = UNSET
        if not isinstance(self.lacp_state, Unset):
            lacp_state = self.lacp_state.value

        link_up = self.link_up

        nic = self.nic

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if lacp_state is not UNSET:
            field_dict["lacp_state"] = lacp_state
        if link_up is not UNSET:
            field_dict["link_up"] = link_up
        if nic is not UNSET:
            field_dict["nic"] = nic

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        _lacp_state = d.pop("lacp_state", UNSET)
        lacp_state: BondMemberLacpState | Unset
        if isinstance(_lacp_state, Unset):
            lacp_state = UNSET
        else:
            lacp_state = BondMemberLacpState(_lacp_state)

        link_up = d.pop("link_up", UNSET)

        nic = d.pop("nic", UNSET)

        bond_member = cls(
            enabled=enabled,
            lacp_state=lacp_state,
            link_up=link_up,
            nic=nic,
        )

        bond_member.additional_properties = d
        return bond_member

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
