from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tunnel_peer import TunnelPeer


T = TypeVar("T", bound="NodeTunnel")


@_attrs_define
class NodeTunnel:
    """The node's WireGuard tunnel to the control-plane members, which carries the message bus and the network controller
    above. Present only on a control plane that carries nodes over WireGuard.

        Attributes:
            address (str | Unset): The node's own address in the tunnel.
            peers (list[TunnelPeer] | Unset): The members the node dials.
            prefix (str | Unset): The deployment's tunnel prefix, a unique local IPv6 /48.
    """

    address: str | Unset = UNSET
    peers: list[TunnelPeer] | Unset = UNSET
    prefix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        peers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.peers, Unset):
            peers = []
            for peers_item_data in self.peers:
                peers_item = peers_item_data.to_dict()
                peers.append(peers_item)

        prefix = self.prefix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if peers is not UNSET:
            field_dict["peers"] = peers
        if prefix is not UNSET:
            field_dict["prefix"] = prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tunnel_peer import TunnelPeer

        d = dict(src_dict)
        address = d.pop("address", UNSET)

        _peers = d.pop("peers", UNSET)
        peers: list[TunnelPeer] | Unset = UNSET
        if _peers is not UNSET:
            peers = []
            for peers_item_data in _peers:
                peers_item = TunnelPeer.from_dict(peers_item_data)

                peers.append(peers_item)

        prefix = d.pop("prefix", UNSET)

        node_tunnel = cls(
            address=address,
            peers=peers,
            prefix=prefix,
        )

        node_tunnel.additional_properties = d
        return node_tunnel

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
