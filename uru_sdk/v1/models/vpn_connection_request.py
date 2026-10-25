from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vpn_connection_request_dpd_action import VPNConnectionRequestDpdAction
from ..models.vpn_connection_request_ike_version import VPNConnectionRequestIkeVersion
from ..models.vpn_connection_request_start_action import VPNConnectionRequestStartAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vpn_proposal import VPNProposal


T = TypeVar("T", bound="VPNConnectionRequest")


@_attrs_define
class VPNConnectionRequest:
    """
    Attributes:
        dpd_action (VPNConnectionRequestDpdAction | Unset): What happens when the peer is found dead: restart (bring the
            tunnel up again), clear (drop it) or trap (bring it up when traffic needs it). Defaults to restart.
        dpd_interval_seconds (int | Unset): How often dead peer detection probes the peer, in seconds, 5 to 3600. Nil
            means the default of 30. 0 turns it off.
        enabled (bool | Unset): Whether the tunnel is configured and started. Defaults to true.
        esp (VPNProposal | Unset): Each a proposal, a list of acceptable algorithms: ike for the IKE security
            association (the control channel) and esp for the data tunnel. On a request, an omitted ike defaults to AES-256
            (GCM first), SHA-256 or SHA-384, and the ecp256 or modp2048 groups, and an omitted esp to AES-256 (GCM first),
            SHA-256, and PFS with ecp256 or modp2048.
        esp_lifetime_seconds (int | Unset): How long the data tunnel's keys last before they are renegotiated, in
            seconds, 300 to 86400. Defaults to 3600.
        ike (VPNProposal | Unset): Each a proposal, a list of acceptable algorithms: ike for the IKE security
            association (the control channel) and esp for the data tunnel. On a request, an omitted ike defaults to AES-256
            (GCM first), SHA-256 or SHA-384, and the ecp256 or modp2048 groups, and an omitted esp to AES-256 (GCM first),
            SHA-256, and PFS with ecp256 or modp2048.
        ike_lifetime_seconds (int | Unset): How long the IKE security association lasts before it is renegotiated, in
            seconds, 300 to 86400. Defaults to 28800.
        ike_version (VPNConnectionRequestIkeVersion | Unset): The IKE protocol version, 1 or 2. Defaults to 2.
        local_id (str | Unset): The identity this gateway presents, up to 255 printable characters with no spaces. Omit
            it to use the gateway's public address.
        local_subnets (list[str] | Unset): The IPv4 networks on this side that the tunnel carries, in CIDR form. 1 to 32
            entries. They may not be 0.0.0.0/0 or overlap remote_subnets.
        name (str | Unset): The tunnel's name: 1 to 63 letters, digits, spaces, dots, dashes or underscores, starting
            with a letter or digit.
        peer_address (str | Unset): The remote gateway: a public IPv4 address or a DNS name.
        peer_id (str | Unset): The identity the remote gateway presents, up to 255 printable characters with no spaces.
            Omit it to use peer_address when that is an IP address. When peer_address is a DNS name and no peer_id is given,
            the gateway accepts any identity from the peer, so set peer_id for a peer found by name.
        psk (str | Unset): The pre-shared key both sides share: 16 to 255 printable characters with no spaces. Required
            on create. On update, empty keeps the current key.
        remote_subnets (list[str] | Unset): The IPv4 networks behind the peer that the tunnel carries, in CIDR form. 1
            to 32 entries. They may not be 0.0.0.0/0 or overlap local_subnets.
        start_action (VPNConnectionRequestStartAction | Unset): Whether this gateway starts the tunnel (start) or only
            waits for the peer to start it (respond). Defaults to start.
    """

    dpd_action: VPNConnectionRequestDpdAction | Unset = UNSET
    dpd_interval_seconds: int | Unset = UNSET
    enabled: bool | Unset = UNSET
    esp: VPNProposal | Unset = UNSET
    esp_lifetime_seconds: int | Unset = UNSET
    ike: VPNProposal | Unset = UNSET
    ike_lifetime_seconds: int | Unset = UNSET
    ike_version: VPNConnectionRequestIkeVersion | Unset = UNSET
    local_id: str | Unset = UNSET
    local_subnets: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    peer_address: str | Unset = UNSET
    peer_id: str | Unset = UNSET
    psk: str | Unset = UNSET
    remote_subnets: list[str] | Unset = UNSET
    start_action: VPNConnectionRequestStartAction | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dpd_action: str | Unset = UNSET
        if not isinstance(self.dpd_action, Unset):
            dpd_action = self.dpd_action.value

        dpd_interval_seconds = self.dpd_interval_seconds

        enabled = self.enabled

        esp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.esp, Unset):
            esp = self.esp.to_dict()

        esp_lifetime_seconds = self.esp_lifetime_seconds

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

        psk = self.psk

        remote_subnets: list[str] | Unset = UNSET
        if not isinstance(self.remote_subnets, Unset):
            remote_subnets = self.remote_subnets

        start_action: str | Unset = UNSET
        if not isinstance(self.start_action, Unset):
            start_action = self.start_action.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        if psk is not UNSET:
            field_dict["psk"] = psk
        if remote_subnets is not UNSET:
            field_dict["remote_subnets"] = remote_subnets
        if start_action is not UNSET:
            field_dict["start_action"] = start_action

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vpn_proposal import VPNProposal

        d = dict(src_dict)
        _dpd_action = d.pop("dpd_action", UNSET)
        dpd_action: VPNConnectionRequestDpdAction | Unset
        if isinstance(_dpd_action, Unset):
            dpd_action = UNSET
        else:
            dpd_action = VPNConnectionRequestDpdAction(_dpd_action)

        dpd_interval_seconds = d.pop("dpd_interval_seconds", UNSET)

        enabled = d.pop("enabled", UNSET)

        _esp = d.pop("esp", UNSET)
        esp: VPNProposal | Unset
        if isinstance(_esp, Unset):
            esp = UNSET
        else:
            esp = VPNProposal.from_dict(_esp)

        esp_lifetime_seconds = d.pop("esp_lifetime_seconds", UNSET)

        _ike = d.pop("ike", UNSET)
        ike: VPNProposal | Unset
        if isinstance(_ike, Unset):
            ike = UNSET
        else:
            ike = VPNProposal.from_dict(_ike)

        ike_lifetime_seconds = d.pop("ike_lifetime_seconds", UNSET)

        _ike_version = d.pop("ike_version", UNSET)
        ike_version: VPNConnectionRequestIkeVersion | Unset
        if isinstance(_ike_version, Unset):
            ike_version = UNSET
        else:
            ike_version = VPNConnectionRequestIkeVersion(_ike_version)

        local_id = d.pop("local_id", UNSET)

        local_subnets = cast(list[str], d.pop("local_subnets", UNSET))

        name = d.pop("name", UNSET)

        peer_address = d.pop("peer_address", UNSET)

        peer_id = d.pop("peer_id", UNSET)

        psk = d.pop("psk", UNSET)

        remote_subnets = cast(list[str], d.pop("remote_subnets", UNSET))

        _start_action = d.pop("start_action", UNSET)
        start_action: VPNConnectionRequestStartAction | Unset
        if isinstance(_start_action, Unset):
            start_action = UNSET
        else:
            start_action = VPNConnectionRequestStartAction(_start_action)

        vpn_connection_request = cls(
            dpd_action=dpd_action,
            dpd_interval_seconds=dpd_interval_seconds,
            enabled=enabled,
            esp=esp,
            esp_lifetime_seconds=esp_lifetime_seconds,
            ike=ike,
            ike_lifetime_seconds=ike_lifetime_seconds,
            ike_version=ike_version,
            local_id=local_id,
            local_subnets=local_subnets,
            name=name,
            peer_address=peer_address,
            peer_id=peer_id,
            psk=psk,
            remote_subnets=remote_subnets,
            start_action=start_action,
        )

        vpn_connection_request.additional_properties = d
        return vpn_connection_request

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
