from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.set_overlay_transport_request_addressing import SetOverlayTransportRequestAddressing
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetOverlayTransportRequest")


@_attrs_define
class SetOverlayTransportRequest:
    """
    Attributes:
        addressing (SetOverlayTransportRequestAddressing | Unset): "pool" (the control plane gives each node an address
            from CIDR/range_start-range_end) or "dhcp" (the node's DHCP client does).
        cidr (str | Unset): The subnet the TEP addresses come from (pool addressing only).
        gateway (str | Unset): The subnet's gateway address, when the TEP subnet is routed (pool addressing only).
        mtu (int | Unset): Defaults to 1700 when zero.
        range_end (str | Unset): The last address given to nodes. Set it together with range_start.
        range_start (str | Unset): The first address given to nodes. Set it together with range_end, or leave both empty
            for the whole CIDR minus the gateway.
        uplink_id (str | Unset): The UUID of the uplink whose bridge carries the TEP interfaces. Null or empty means
            Management.
        vlan_id (int | Unset): Tags the TEP interface. Omit it for untagged.
    """

    addressing: SetOverlayTransportRequestAddressing | Unset = UNSET
    cidr: str | Unset = UNSET
    gateway: str | Unset = UNSET
    mtu: int | Unset = UNSET
    range_end: str | Unset = UNSET
    range_start: str | Unset = UNSET
    uplink_id: str | Unset = UNSET
    vlan_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        addressing: str | Unset = UNSET
        if not isinstance(self.addressing, Unset):
            addressing = self.addressing.value

        cidr = self.cidr

        gateway = self.gateway

        mtu = self.mtu

        range_end = self.range_end

        range_start = self.range_start

        uplink_id = self.uplink_id

        vlan_id = self.vlan_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if addressing is not UNSET:
            field_dict["addressing"] = addressing
        if cidr is not UNSET:
            field_dict["cidr"] = cidr
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if range_end is not UNSET:
            field_dict["range_end"] = range_end
        if range_start is not UNSET:
            field_dict["range_start"] = range_start
        if uplink_id is not UNSET:
            field_dict["uplink_id"] = uplink_id
        if vlan_id is not UNSET:
            field_dict["vlan_id"] = vlan_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _addressing = d.pop("addressing", UNSET)
        addressing: SetOverlayTransportRequestAddressing | Unset
        if isinstance(_addressing, Unset):
            addressing = UNSET
        else:
            addressing = SetOverlayTransportRequestAddressing(_addressing)

        cidr = d.pop("cidr", UNSET)

        gateway = d.pop("gateway", UNSET)

        mtu = d.pop("mtu", UNSET)

        range_end = d.pop("range_end", UNSET)

        range_start = d.pop("range_start", UNSET)

        uplink_id = d.pop("uplink_id", UNSET)

        vlan_id = d.pop("vlan_id", UNSET)

        set_overlay_transport_request = cls(
            addressing=addressing,
            cidr=cidr,
            gateway=gateway,
            mtu=mtu,
            range_end=range_end,
            range_start=range_start,
            uplink_id=uplink_id,
            vlan_id=vlan_id,
        )

        set_overlay_transport_request.additional_properties = d
        return set_overlay_transport_request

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
