from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.uplink_node_status_lacp_rate import UplinkNodeStatusLacpRate
from ..models.uplink_node_status_teaming_mode import UplinkNodeStatusTeamingMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bond_status import BondStatus


T = TypeVar("T", bound="UplinkNodeStatus")


@_attrs_define
class UplinkNodeStatus:
    """
    Attributes:
        bond (BondStatus | Unset): The team's live state on the node: what its virtual switch reports for the teamed
            nics. It is never stored.
        bridge_name (str | Unset): The name of the uplink's bridge on the node.
        error (str | Unset): Why the node was not reachable; empty otherwise.
        lacp_rate (UplinkNodeStatusLacpRate | Unset): The saved LACP rate, "slow" or "fast".
        nics (list[str] | Unset): The node's member nics of the uplink, in bond order.
        node_id (str | Unset): The UUID of the node.
        reachable (bool | Unset): True when the node answered. When false, the rest comes from the saved state.
        teaming_mode (UplinkNodeStatusTeamingMode | Unset): The saved configuration; Bond.Mode is what the node actually
            runs.
        uplink_id (str | Unset): The UUID of the uplink.
    """

    bond: BondStatus | Unset = UNSET
    bridge_name: str | Unset = UNSET
    error: str | Unset = UNSET
    lacp_rate: UplinkNodeStatusLacpRate | Unset = UNSET
    nics: list[str] | Unset = UNSET
    node_id: str | Unset = UNSET
    reachable: bool | Unset = UNSET
    teaming_mode: UplinkNodeStatusTeamingMode | Unset = UNSET
    uplink_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bond: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bond, Unset):
            bond = self.bond.to_dict()

        bridge_name = self.bridge_name

        error = self.error

        lacp_rate: str | Unset = UNSET
        if not isinstance(self.lacp_rate, Unset):
            lacp_rate = self.lacp_rate.value

        nics: list[str] | Unset = UNSET
        if not isinstance(self.nics, Unset):
            nics = self.nics

        node_id = self.node_id

        reachable = self.reachable

        teaming_mode: str | Unset = UNSET
        if not isinstance(self.teaming_mode, Unset):
            teaming_mode = self.teaming_mode.value

        uplink_id = self.uplink_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bond is not UNSET:
            field_dict["bond"] = bond
        if bridge_name is not UNSET:
            field_dict["bridge_name"] = bridge_name
        if error is not UNSET:
            field_dict["error"] = error
        if lacp_rate is not UNSET:
            field_dict["lacp_rate"] = lacp_rate
        if nics is not UNSET:
            field_dict["nics"] = nics
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if reachable is not UNSET:
            field_dict["reachable"] = reachable
        if teaming_mode is not UNSET:
            field_dict["teaming_mode"] = teaming_mode
        if uplink_id is not UNSET:
            field_dict["uplink_id"] = uplink_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bond_status import BondStatus

        d = dict(src_dict)
        _bond = d.pop("bond", UNSET)
        bond: BondStatus | Unset
        if isinstance(_bond, Unset):
            bond = UNSET
        else:
            bond = BondStatus.from_dict(_bond)

        bridge_name = d.pop("bridge_name", UNSET)

        error = d.pop("error", UNSET)

        _lacp_rate = d.pop("lacp_rate", UNSET)
        lacp_rate: UplinkNodeStatusLacpRate | Unset
        if isinstance(_lacp_rate, Unset):
            lacp_rate = UNSET
        else:
            lacp_rate = UplinkNodeStatusLacpRate(_lacp_rate)

        nics = cast(list[str], d.pop("nics", UNSET))

        node_id = d.pop("node_id", UNSET)

        reachable = d.pop("reachable", UNSET)

        _teaming_mode = d.pop("teaming_mode", UNSET)
        teaming_mode: UplinkNodeStatusTeamingMode | Unset
        if isinstance(_teaming_mode, Unset):
            teaming_mode = UNSET
        else:
            teaming_mode = UplinkNodeStatusTeamingMode(_teaming_mode)

        uplink_id = d.pop("uplink_id", UNSET)

        uplink_node_status = cls(
            bond=bond,
            bridge_name=bridge_name,
            error=error,
            lacp_rate=lacp_rate,
            nics=nics,
            node_id=node_id,
            reachable=reachable,
            teaming_mode=teaming_mode,
            uplink_id=uplink_id,
        )

        uplink_node_status.additional_properties = d
        return uplink_node_status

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
