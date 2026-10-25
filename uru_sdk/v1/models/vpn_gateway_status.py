from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vpn_connection_info import VPNConnectionInfo
    from ..models.vpn_gateway_info import VPNGatewayInfo


T = TypeVar("T", bound="VPNGatewayStatus")


@_attrs_define
class VPNGatewayStatus:
    """
    Attributes:
        apply_error (str | Unset): The error the appliance hit applying its config. Omitted when there is none.
        connections (list[VPNConnectionInfo] | Unset): The gateway's site-to-site tunnels with their live state.
        gateway (VPNGatewayInfo | Unset): The gateway itself.
        observed_at (str | Unset): When the appliance last reported. Omitted until it has.
        recent_log (list[str] | Unset): The last lines of the appliance's IKE log, oldest first. Empty until the
            appliance has reported.
    """

    apply_error: str | Unset = UNSET
    connections: list[VPNConnectionInfo] | Unset = UNSET
    gateway: VPNGatewayInfo | Unset = UNSET
    observed_at: str | Unset = UNSET
    recent_log: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        apply_error = self.apply_error

        connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = []
            for connections_item_data in self.connections:
                connections_item = connections_item_data.to_dict()
                connections.append(connections_item)

        gateway: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gateway, Unset):
            gateway = self.gateway.to_dict()

        observed_at = self.observed_at

        recent_log: list[str] | Unset = UNSET
        if not isinstance(self.recent_log, Unset):
            recent_log = self.recent_log

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if apply_error is not UNSET:
            field_dict["apply_error"] = apply_error
        if connections is not UNSET:
            field_dict["connections"] = connections
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if observed_at is not UNSET:
            field_dict["observed_at"] = observed_at
        if recent_log is not UNSET:
            field_dict["recent_log"] = recent_log

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vpn_connection_info import VPNConnectionInfo
        from ..models.vpn_gateway_info import VPNGatewayInfo

        d = dict(src_dict)
        apply_error = d.pop("apply_error", UNSET)

        _connections = d.pop("connections", UNSET)
        connections: list[VPNConnectionInfo] | Unset = UNSET
        if _connections is not UNSET:
            connections = []
            for connections_item_data in _connections:
                connections_item = VPNConnectionInfo.from_dict(connections_item_data)

                connections.append(connections_item)

        _gateway = d.pop("gateway", UNSET)
        gateway: VPNGatewayInfo | Unset
        if isinstance(_gateway, Unset):
            gateway = UNSET
        else:
            gateway = VPNGatewayInfo.from_dict(_gateway)

        observed_at = d.pop("observed_at", UNSET)

        recent_log = cast(list[str], d.pop("recent_log", UNSET))

        vpn_gateway_status = cls(
            apply_error=apply_error,
            connections=connections,
            gateway=gateway,
            observed_at=observed_at,
            recent_log=recent_log,
        )

        vpn_gateway_status.additional_properties = d
        return vpn_gateway_status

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
