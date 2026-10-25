from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vpn_connection_info_dpd_action import VPNConnectionInfoDpdAction
from ..models.vpn_connection_info_ike_version import VPNConnectionInfoIkeVersion
from ..models.vpn_connection_info_start_action import VPNConnectionInfoStartAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vpn_connection_status import VPNConnectionStatus
    from ..models.vpn_proposal import VPNProposal


T = TypeVar("T", bound="VPNConnectionInfo")


@_attrs_define
class VPNConnectionInfo:
    """
    Attributes:
        created_at (str | Unset): When the tunnel was created.
        dpd_action (VPNConnectionInfoDpdAction | Unset): What happens when the peer is found dead: restart (bring the
            tunnel up again), clear (drop it) or trap (bring it up when traffic needs it).
        dpd_interval_seconds (int | Unset): How often dead peer detection probes the peer, in seconds. 0 means it is
            off.
        enabled (bool | Unset): Whether the tunnel is configured and started.
        esp (VPNProposal | Unset): Each a proposal, a list of acceptable algorithms: ike for the IKE security
            association (the control channel) and esp for the data tunnel. On a request, an omitted ike defaults to AES-256
            (GCM first), SHA-256 or SHA-384, and the ecp256 or modp2048 groups, and an omitted esp to AES-256 (GCM first),
            SHA-256, and PFS with ecp256 or modp2048.
        esp_lifetime_seconds (int | Unset): How long the data tunnel's keys last before they are renegotiated, in
            seconds.
        gateway_id (str | Unset): The UUID of the VPN gateway the tunnel runs on.
        ike (VPNProposal | Unset): Each a proposal, a list of acceptable algorithms: ike for the IKE security
            association (the control channel) and esp for the data tunnel. On a request, an omitted ike defaults to AES-256
            (GCM first), SHA-256 or SHA-384, and the ecp256 or modp2048 groups, and an omitted esp to AES-256 (GCM first),
            SHA-256, and PFS with ecp256 or modp2048.
        ike_lifetime_seconds (int | Unset): How long the IKE security association lasts before it is renegotiated, in
            seconds.
        ike_version (VPNConnectionInfoIkeVersion | Unset): The IKE protocol version, 1 or 2.
        local_id (str | Unset): The identity this gateway presents. Empty means the gateway's public address.
        local_subnets (list[str] | Unset): The IPv4 networks on this side that the tunnel carries, in CIDR form.
        name (str | Unset): The tunnel's name.
        peer_address (str | Unset): The remote gateway: a public IPv4 address or a DNS name.
        peer_id (str | Unset): The identity expected from the remote gateway. Empty means the peer address when that is
            an IP address. For a peer given by DNS name with no peer_id, any identity is accepted.
        remote_subnets (list[str] | Unset): The IPv4 networks behind the peer that the tunnel carries, in CIDR form.
        start_action (VPNConnectionInfoStartAction | Unset): Whether this gateway starts the tunnel (start) or only
            waits for the peer to start it (respond).
        status (VPNConnectionStatus | Unset): The tunnel's live state.
        updated_at (str | Unset): When the tunnel was last changed.
        uuid (str | Unset): The tunnel's id.
    """

    created_at: str | Unset = UNSET
    dpd_action: VPNConnectionInfoDpdAction | Unset = UNSET
    dpd_interval_seconds: int | Unset = UNSET
    enabled: bool | Unset = UNSET
    esp: VPNProposal | Unset = UNSET
    esp_lifetime_seconds: int | Unset = UNSET
    gateway_id: str | Unset = UNSET
    ike: VPNProposal | Unset = UNSET
    ike_lifetime_seconds: int | Unset = UNSET
    ike_version: VPNConnectionInfoIkeVersion | Unset = UNSET
    local_id: str | Unset = UNSET
    local_subnets: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    peer_address: str | Unset = UNSET
    peer_id: str | Unset = UNSET
    remote_subnets: list[str] | Unset = UNSET
    start_action: VPNConnectionInfoStartAction | Unset = UNSET
    status: VPNConnectionStatus | Unset = UNSET
    updated_at: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        dpd_action: str | Unset = UNSET
        if not isinstance(self.dpd_action, Unset):
            dpd_action = self.dpd_action.value

        dpd_interval_seconds = self.dpd_interval_seconds

        enabled = self.enabled

        esp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.esp, Unset):
            esp = self.esp.to_dict()

        esp_lifetime_seconds = self.esp_lifetime_seconds

        gateway_id = self.gateway_id

        ike: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ike, Unset):
            ike = self.ike.to_dict()

        ike_lifetime_seconds = self.ike_lifetime_seconds

        ike_version: int | Unset = UNSET
        if not isinstance(self.ike_version, Unset):
            ike_version = self.ike_version.value

        local_id = self.local_id

        local_subnets: list[str] | Unset = UNSET
        if not isinstance(self.local_subnets, Unset):
            local_subnets = self.local_subnets

        name = self.name

        peer_address = self.peer_address

        peer_id = self.peer_id

        remote_subnets: list[str] | Unset = UNSET
        if not isinstance(self.remote_subnets, Unset):
            remote_subnets = self.remote_subnets

        start_action: str | Unset = UNSET
        if not isinstance(self.start_action, Unset):
            start_action = self.start_action.value

        status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.to_dict()

        updated_at = self.updated_at

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if dpd_action is not UNSET:
            field_dict["dpd_action"] = dpd_action
        if dpd_interval_seconds is not UNSET:
            field_dict["dpd_interval_seconds"] = dpd_interval_seconds
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if esp is not UNSET:
            field_dict["esp"] = esp
        if esp_lifetime_seconds is not UNSET:
            field_dict["esp_lifetime_seconds"] = esp_lifetime_seconds
        if gateway_id is not UNSET:
            field_dict["gateway_id"] = gateway_id
        if ike is not UNSET:
            field_dict["ike"] = ike
        if ike_lifetime_seconds is not UNSET:
            field_dict["ike_lifetime_seconds"] = ike_lifetime_seconds
        if ike_version is not UNSET:
            field_dict["ike_version"] = ike_version
        if local_id is not UNSET:
            field_dict["local_id"] = local_id
        if local_subnets is not UNSET:
            field_dict["local_subnets"] = local_subnets
        if name is not UNSET:
            field_dict["name"] = name
        if peer_address is not UNSET:
            field_dict["peer_address"] = peer_address
        if peer_id is not UNSET:
            field_dict["peer_id"] = peer_id
        if remote_subnets is not UNSET:
            field_dict["remote_subnets"] = remote_subnets
        if start_action is not UNSET:
            field_dict["start_action"] = start_action
        if status is not UNSET:
            field_dict["status"] = status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vpn_connection_status import VPNConnectionStatus
        from ..models.vpn_proposal import VPNProposal

        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        _dpd_action = d.pop("dpd_action", UNSET)
        dpd_action: VPNConnectionInfoDpdAction | Unset
        if isinstance(_dpd_action, Unset):
            dpd_action = UNSET
        else:
            dpd_action = VPNConnectionInfoDpdAction(_dpd_action)

        dpd_interval_seconds = d.pop("dpd_interval_seconds", UNSET)

        enabled = d.pop("enabled", UNSET)

        _esp = d.pop("esp", UNSET)
        esp: VPNProposal | Unset
        if isinstance(_esp, Unset):
            esp = UNSET
        else:
            esp = VPNProposal.from_dict(_esp)

        esp_lifetime_seconds = d.pop("esp_lifetime_seconds", UNSET)

        gateway_id = d.pop("gateway_id", UNSET)

        _ike = d.pop("ike", UNSET)
        ike: VPNProposal | Unset
        if isinstance(_ike, Unset):
            ike = UNSET
        else:
            ike = VPNProposal.from_dict(_ike)

        ike_lifetime_seconds = d.pop("ike_lifetime_seconds", UNSET)

        _ike_version = d.pop("ike_version", UNSET)
        ike_version: VPNConnectionInfoIkeVersion | Unset
        if isinstance(_ike_version, Unset):
            ike_version = UNSET
        else:
            ike_version = VPNConnectionInfoIkeVersion(_ike_version)

        local_id = d.pop("local_id", UNSET)

        local_subnets = cast(list[str], d.pop("local_subnets", UNSET))

        name = d.pop("name", UNSET)

        peer_address = d.pop("peer_address", UNSET)

        peer_id = d.pop("peer_id", UNSET)

        remote_subnets = cast(list[str], d.pop("remote_subnets", UNSET))

        _start_action = d.pop("start_action", UNSET)
        start_action: VPNConnectionInfoStartAction | Unset
        if isinstance(_start_action, Unset):
            start_action = UNSET
        else:
            start_action = VPNConnectionInfoStartAction(_start_action)

        _status = d.pop("status", UNSET)
        status: VPNConnectionStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = VPNConnectionStatus.from_dict(_status)

        updated_at = d.pop("updated_at", UNSET)

        uuid = d.pop("uuid", UNSET)

        vpn_connection_info = cls(
            created_at=created_at,
            dpd_action=dpd_action,
            dpd_interval_seconds=dpd_interval_seconds,
            enabled=enabled,
            esp=esp,
            esp_lifetime_seconds=esp_lifetime_seconds,
            gateway_id=gateway_id,
            ike=ike,
            ike_lifetime_seconds=ike_lifetime_seconds,
            ike_version=ike_version,
            local_id=local_id,
            local_subnets=local_subnets,
            name=name,
            peer_address=peer_address,
            peer_id=peer_id,
            remote_subnets=remote_subnets,
            start_action=start_action,
            status=status,
            updated_at=updated_at,
            uuid=uuid,
        )

        vpn_connection_info.additional_properties = d
        return vpn_connection_info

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
