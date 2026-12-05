from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.load_balancer_listener_protocol import LoadBalancerListenerProtocol
from ..types import UNSET, Unset

T = TypeVar("T", bound="LoadBalancerListener")


@_attrs_define
class LoadBalancerListener:
    """
    Attributes:
        backend_port (int | Unset): The port of each member traffic is forwarded to.
        port (int | Unset): The port of the load balancer's address.
        protocol (LoadBalancerListenerProtocol | Unset): The protocol the listener forwards.
        uuid (str | Unset): The listener's UUID.
    """

    backend_port: int | Unset = UNSET
    port: int | Unset = UNSET
    protocol: LoadBalancerListenerProtocol | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backend_port = self.backend_port

        port = self.port

        protocol: str | Unset = UNSET
        if not isinstance(self.protocol, Unset):
            protocol = self.protocol.value

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backend_port is not UNSET:
            field_dict["backend_port"] = backend_port
        if port is not UNSET:
            field_dict["port"] = port
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        backend_port = d.pop("backend_port", UNSET)

        port = d.pop("port", UNSET)

        _protocol = d.pop("protocol", UNSET)
        protocol: LoadBalancerListenerProtocol | Unset
        if isinstance(_protocol, Unset):
            protocol = UNSET
        else:
            protocol = LoadBalancerListenerProtocol(_protocol)

        uuid = d.pop("uuid", UNSET)

        load_balancer_listener = cls(
            backend_port=backend_port,
            port=port,
            protocol=protocol,
            uuid=uuid,
        )

        load_balancer_listener.additional_properties = d
        return load_balancer_listener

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
