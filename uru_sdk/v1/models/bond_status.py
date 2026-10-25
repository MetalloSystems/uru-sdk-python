from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bond_status_mode import BondStatusMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bond_member import BondMember


T = TypeVar("T", bound="BondStatus")


@_attrs_define
class BondStatus:
    """The team's live state on the node: what its virtual switch reports for the teamed nics. It is never stored.

    Attributes:
        active_member (str | Unset): The NIC currently carrying traffic in failover mode.
        members (list[BondMember] | Unset): The live state of each NIC of the team.
        mode (BondStatusMode | Unset): The teaming mode the node's virtual switch is running ("failover",
            "load_balance", "lacp"), empty for a single-NIC plain port.
    """

    active_member: str | Unset = UNSET
    members: list[BondMember] | Unset = UNSET
    mode: BondStatusMode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active_member = self.active_member

        members: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.members, Unset):
            members = []
            for members_item_data in self.members:
                members_item = members_item_data.to_dict()
                members.append(members_item)

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active_member is not UNSET:
            field_dict["active_member"] = active_member
        if members is not UNSET:
            field_dict["members"] = members
        if mode is not UNSET:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bond_member import BondMember

        d = dict(src_dict)
        active_member = d.pop("active_member", UNSET)

        _members = d.pop("members", UNSET)
        members: list[BondMember] | Unset = UNSET
        if _members is not UNSET:
            members = []
            for members_item_data in _members:
                members_item = BondMember.from_dict(members_item_data)

                members.append(members_item)

        _mode = d.pop("mode", UNSET)
        mode: BondStatusMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = BondStatusMode(_mode)

        bond_status = cls(
            active_member=active_member,
            members=members,
            mode=mode,
        )

        bond_status.additional_properties = d
        return bond_status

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
