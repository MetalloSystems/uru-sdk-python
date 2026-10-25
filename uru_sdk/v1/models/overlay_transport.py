from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.overlay_transport_addressing import OverlayTransportAddressing
from ..types import UNSET, Unset

T = TypeVar("T", bound="OverlayTransport")


@_attrs_define
class OverlayTransport:
    """The saved overlay transport: where each node's tunnel endpoint lives and how it is addressed.

    Attributes:
        addressing (OverlayTransportAddressing | Unset): "pool" (the control plane gives each node an address from
            CIDR/range_start-range_end) or "dhcp" (the node's DHCP client does). Empty for Management.
        cidr (str | Unset): The subnet the TEP addresses come from, for example "10.30.0.0/24" (pool addressing only).
        cluster_id (str | Unset): The UUID of the cluster the transport belongs to.
        gateway (str | Unset): The subnet's gateway address. Set only when the TEP subnet is routed (pool addressing
            only).
        mtu (int | Unset): The TEP interface MTU (1280-9000, default 1700); 0 for Management, whose MTU is the mgmt
            bridge's.
        range_end (str | Unset): The last address given to nodes. With range_start empty, the whole CIDR minus the
            gateway is used (pool addressing only).
        range_start (str | Unset): The first address given to nodes. With range_end empty, the whole CIDR minus the
            gateway is used (pool addressing only).
        updated_at (str | Unset): Omitted while the cluster has never saved a transport.
        uplink_id (str | Unset): The UUID of the uplink whose bridge carries the TEP interfaces. Null means Management.
        uplink_name (str | Unset): The name of the uplink in uplink_id, for display.
        vlan_id (int | Unset): Tags the TEP interface; null means untagged.
    """

    addressing: OverlayTransportAddressing | Unset = UNSET
    cidr: str | Unset = UNSET
    cluster_id: str | Unset = UNSET
    gateway: str | Unset = UNSET
    mtu: int | Unset = UNSET
    range_end: str | Unset = UNSET
    range_start: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    uplink_id: str | Unset = UNSET
    uplink_name: str | Unset = UNSET
    vlan_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        addressing: str | Unset = UNSET
        if not isinstance(self.addressing, Unset):
            addressing = self.addressing.value

        cidr = self.cidr

        cluster_id = self.cluster_id

        gateway = self.gateway

        mtu = self.mtu

        range_end = self.range_end

        range_start = self.range_start

        updated_at = self.updated_at

        uplink_id = self.uplink_id

        uplink_name = self.uplink_name

        vlan_id = self.vlan_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if addressing is not UNSET:
            field_dict["addressing"] = addressing
        if cidr is not UNSET:
            field_dict["cidr"] = cidr
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if range_end is not UNSET:
            field_dict["range_end"] = range_end
        if range_start is not UNSET:
            field_dict["range_start"] = range_start
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if uplink_id is not UNSET:
            field_dict["uplink_id"] = uplink_id
        if uplink_name is not UNSET:
            field_dict["uplink_name"] = uplink_name
        if vlan_id is not UNSET:
            field_dict["vlan_id"] = vlan_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _addressing = d.pop("addressing", UNSET)
        addressing: OverlayTransportAddressing | Unset
        if isinstance(_addressing, Unset):
            addressing = UNSET
        else:
            addressing = OverlayTransportAddressing(_addressing)

        cidr = d.pop("cidr", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        gateway = d.pop("gateway", UNSET)

        mtu = d.pop("mtu", UNSET)

        range_end = d.pop("range_end", UNSET)

        range_start = d.pop("range_start", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        uplink_id = d.pop("uplink_id", UNSET)

        uplink_name = d.pop("uplink_name", UNSET)

        vlan_id = d.pop("vlan_id", UNSET)

        overlay_transport = cls(
            addressing=addressing,
            cidr=cidr,
            cluster_id=cluster_id,
            gateway=gateway,
            mtu=mtu,
            range_end=range_end,
            range_start=range_start,
            updated_at=updated_at,
            uplink_id=uplink_id,
            uplink_name=uplink_name,
            vlan_id=vlan_id,
        )

        overlay_transport.additional_properties = d
        return overlay_transport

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
