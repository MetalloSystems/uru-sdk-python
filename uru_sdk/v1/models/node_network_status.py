from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bond_status import BondStatus


T = TypeVar("T", bound="NodeNetworkStatus")


@_attrs_define
class NodeNetworkStatus:
    """
    Attributes:
        bond (BondStatus | Unset): The team's live state on the node: what its virtual switch reports for the teamed
            nics. It is never stored.
        bridge_name (str | Unset): Always "mgmt".
        error (str | Unset): Why the node was not reachable; empty otherwise.
        node_id (str | Unset): The UUID of the node.
        reachable (bool | Unset): True when the node answered the status request.
        tunnel_mtu (int | Unset): The MTU of the interface the node's overlay tunnels leave from; omitted until the node
            reports it.
        underlay_warning (str | Unset): Set when the tunnel MTU is too small for the largest overlay network of the
            node's cluster. Omitted when fine or when the tunnel MTU is unknown.
    """

    bond: BondStatus | Unset = UNSET
    bridge_name: str | Unset = UNSET
    error: str | Unset = UNSET
    node_id: str | Unset = UNSET
    reachable: bool | Unset = UNSET
    tunnel_mtu: int | Unset = UNSET
    underlay_warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bond: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bond, Unset):
            bond = self.bond.to_dict()

        bridge_name = self.bridge_name

        error = self.error

        node_id = self.node_id

        reachable = self.reachable

        tunnel_mtu = self.tunnel_mtu

        underlay_warning = self.underlay_warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bond is not UNSET:
            field_dict["bond"] = bond
        if bridge_name is not UNSET:
            field_dict["bridge_name"] = bridge_name
        if error is not UNSET:
            field_dict["error"] = error
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if reachable is not UNSET:
            field_dict["reachable"] = reachable
        if tunnel_mtu is not UNSET:
            field_dict["tunnel_mtu"] = tunnel_mtu
        if underlay_warning is not UNSET:
            field_dict["underlay_warning"] = underlay_warning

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

        node_id = d.pop("node_id", UNSET)

        reachable = d.pop("reachable", UNSET)

        tunnel_mtu = d.pop("tunnel_mtu", UNSET)

        underlay_warning = d.pop("underlay_warning", UNSET)

        node_network_status = cls(
            bond=bond,
            bridge_name=bridge_name,
            error=error,
            node_id=node_id,
            reachable=reachable,
            tunnel_mtu=tunnel_mtu,
            underlay_warning=underlay_warning,
        )

        node_network_status.additional_properties = d
        return node_network_status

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
