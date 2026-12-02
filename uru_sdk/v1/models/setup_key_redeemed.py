from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_tunnel import NodeTunnel


T = TypeVar("T", bound="SetupKeyRedeemed")


@_attrs_define
class SetupKeyRedeemed:
    """
    Attributes:
        ca_cert (str | Unset): The certificate authority the node trusts, PEM. Present with node_cert.
        controller_endpoint (str | Unset): The address of the network controller the node's virtual switch connects to.
        encap_type (str | Unset): The encapsulation protocol of the overlay networks' tunnels.
        message_bus_url (str | Unset): The address of the message bus the node connects to.
        node_cert (str | Unset): The node's signed certificate, PEM. Present only when the request carried a csr and the
            deployment has a certificate authority.
        tunnel (NodeTunnel | Unset): The node's WireGuard tunnel to the control-plane members, which carries the message
            bus and the network controller above. Present only on a control plane that carries nodes over WireGuard.
    """

    ca_cert: str | Unset = UNSET
    controller_endpoint: str | Unset = UNSET
    encap_type: str | Unset = UNSET
    message_bus_url: str | Unset = UNSET
    node_cert: str | Unset = UNSET
    tunnel: NodeTunnel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ca_cert = self.ca_cert

        controller_endpoint = self.controller_endpoint

        encap_type = self.encap_type

        message_bus_url = self.message_bus_url

        node_cert = self.node_cert

        tunnel: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tunnel, Unset):
            tunnel = self.tunnel.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ca_cert is not UNSET:
            field_dict["ca_cert"] = ca_cert
        if controller_endpoint is not UNSET:
            field_dict["controller_endpoint"] = controller_endpoint
        if encap_type is not UNSET:
            field_dict["encap_type"] = encap_type
        if message_bus_url is not UNSET:
            field_dict["message_bus_url"] = message_bus_url
        if node_cert is not UNSET:
            field_dict["node_cert"] = node_cert
        if tunnel is not UNSET:
            field_dict["tunnel"] = tunnel

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_tunnel import NodeTunnel

        d = dict(src_dict)
        ca_cert = d.pop("ca_cert", UNSET)

        controller_endpoint = d.pop("controller_endpoint", UNSET)

        encap_type = d.pop("encap_type", UNSET)

        message_bus_url = d.pop("message_bus_url", UNSET)

        node_cert = d.pop("node_cert", UNSET)

        _tunnel = d.pop("tunnel", UNSET)
        tunnel: NodeTunnel | Unset
        if isinstance(_tunnel, Unset):
            tunnel = UNSET
        else:
            tunnel = NodeTunnel.from_dict(_tunnel)

        setup_key_redeemed = cls(
            ca_cert=ca_cert,
            controller_endpoint=controller_endpoint,
            encap_type=encap_type,
            message_bus_url=message_bus_url,
            node_cert=node_cert,
            tunnel=tunnel,
        )

        setup_key_redeemed.additional_properties = d
        return setup_key_redeemed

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
