from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vpn_connection_status_state import VPNConnectionStatusState
from ..types import UNSET, Unset

T = TypeVar("T", bound="VPNConnectionStatus")


@_attrs_define
class VPNConnectionStatus:
    """The tunnel's live state.

    Attributes:
        bytes_in (int | Unset): The bytes received through the tunnel, in bytes, as the appliance reports them.
        bytes_out (int | Unset): The bytes sent through the tunnel, in bytes.
        established_at (str | Unset): When the tunnel came up. Omitted unless it is established.
        last_error (str | Unset): The last error the appliance reported for this tunnel. Omitted when there is none.
        packets_in (int | Unset): The packets received through the tunnel.
        packets_out (int | Unset): The packets sent through the tunnel.
        state (VPNConnectionStatusState | Unset): Established (the tunnel is up), connecting, down (not up), disabled
            (the connection is turned off) or unknown (the appliance has not applied this version yet).
    """

    bytes_in: int | Unset = UNSET
    bytes_out: int | Unset = UNSET
    established_at: str | Unset = UNSET
    last_error: str | Unset = UNSET
    packets_in: int | Unset = UNSET
    packets_out: int | Unset = UNSET
    state: VPNConnectionStatusState | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bytes_in = self.bytes_in

        bytes_out = self.bytes_out

        established_at = self.established_at

        last_error = self.last_error

        packets_in = self.packets_in

        packets_out = self.packets_out

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bytes_in is not UNSET:
            field_dict["bytes_in"] = bytes_in
        if bytes_out is not UNSET:
            field_dict["bytes_out"] = bytes_out
        if established_at is not UNSET:
            field_dict["established_at"] = established_at
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if packets_in is not UNSET:
            field_dict["packets_in"] = packets_in
        if packets_out is not UNSET:
            field_dict["packets_out"] = packets_out
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_in = d.pop("bytes_in", UNSET)

        bytes_out = d.pop("bytes_out", UNSET)

        established_at = d.pop("established_at", UNSET)

        last_error = d.pop("last_error", UNSET)

        packets_in = d.pop("packets_in", UNSET)

        packets_out = d.pop("packets_out", UNSET)

        _state = d.pop("state", UNSET)
        state: VPNConnectionStatusState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = VPNConnectionStatusState(_state)

        vpn_connection_status = cls(
            bytes_in=bytes_in,
            bytes_out=bytes_out,
            established_at=established_at,
            last_error=last_error,
            packets_in=packets_in,
            packets_out=packets_out,
            state=state,
        )

        vpn_connection_status.additional_properties = d
        return vpn_connection_status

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
