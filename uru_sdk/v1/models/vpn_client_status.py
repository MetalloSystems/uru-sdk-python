from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vpn_client_status_state import VPNClientStatusState
from ..types import UNSET, Unset

T = TypeVar("T", bound="VPNClientStatus")


@_attrs_define
class VPNClientStatus:
    """The client's live session.

    Attributes:
        bytes_in (int | Unset): The bytes received from the client, in bytes.
        bytes_out (int | Unset): The bytes sent to the client, in bytes.
        endpoint (str | Unset): The client's public address and port as last seen, as host:port. Omitted when the client
            has not connected.
        latest_handshake (str | Unset): When the client last completed a handshake. Omitted when it never has.
        state (VPNClientStatusState | Unset): Connected, idle, never, disabled or unknown, as described on the type.
    """

    bytes_in: int | Unset = UNSET
    bytes_out: int | Unset = UNSET
    endpoint: str | Unset = UNSET
    latest_handshake: str | Unset = UNSET
    state: VPNClientStatusState | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bytes_in = self.bytes_in

        bytes_out = self.bytes_out

        endpoint = self.endpoint

        latest_handshake = self.latest_handshake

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
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if latest_handshake is not UNSET:
            field_dict["latest_handshake"] = latest_handshake
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_in = d.pop("bytes_in", UNSET)

        bytes_out = d.pop("bytes_out", UNSET)

        endpoint = d.pop("endpoint", UNSET)

        latest_handshake = d.pop("latest_handshake", UNSET)

        _state = d.pop("state", UNSET)
        state: VPNClientStatusState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = VPNClientStatusState(_state)

        vpn_client_status = cls(
            bytes_in=bytes_in,
            bytes_out=bytes_out,
            endpoint=endpoint,
            latest_handshake=latest_handshake,
            state=state,
        )

        vpn_client_status.additional_properties = d
        return vpn_client_status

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
