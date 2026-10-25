from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vpn_client_info import VPNClientInfo


T = TypeVar("T", bound="VPNClientCreated")


@_attrs_define
class VPNClientCreated:
    """
    Attributes:
        client (VPNClientInfo | Unset): The new client.
        config (str | Unset): The client's WireGuard config file text. It holds the client's private key only when
            control generated the key pair, and only here.
    """

    client: VPNClientInfo | Unset = UNSET
    config: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client: dict[str, Any] | Unset = UNSET
        if not isinstance(self.client, Unset):
            client = self.client.to_dict()

        config = self.config

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if client is not UNSET:
            field_dict["client"] = client
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vpn_client_info import VPNClientInfo

        d = dict(src_dict)
        _client = d.pop("client", UNSET)
        client: VPNClientInfo | Unset
        if isinstance(_client, Unset):
            client = UNSET
        else:
            client = VPNClientInfo.from_dict(_client)

        config = d.pop("config", UNSET)

        vpn_client_created = cls(
            client=client,
            config=config,
        )

        vpn_client_created.additional_properties = d
        return vpn_client_created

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
