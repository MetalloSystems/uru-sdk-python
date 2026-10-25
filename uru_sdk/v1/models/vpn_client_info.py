from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vpn_client_status import VPNClientStatus


T = TypeVar("T", bound="VPNClientInfo")


@_attrs_define
class VPNClientInfo:
    """The new client.

    Attributes:
        address (str | Unset): The client's IPv4 address inside the remote access pool, without a prefix length.
        created_at (str | Unset): When the client was added.
        enabled (bool | Unset): Whether the client may connect.
        gateway_id (str | Unset): The UUID of the VPN gateway the client connects to.
        name (str | Unset): The client's name.
        public_key (str | Unset): The client's WireGuard public key.
        status (VPNClientStatus | Unset): The client's live session.
        updated_at (str | Unset): When the client was last changed.
        uuid (str | Unset): The client's id.
    """

    address: str | Unset = UNSET
    created_at: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    gateway_id: str | Unset = UNSET
    name: str | Unset = UNSET
    public_key: str | Unset = UNSET
    status: VPNClientStatus | Unset = UNSET
    updated_at: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        created_at = self.created_at

        enabled = self.enabled

        gateway_id = self.gateway_id

        name = self.name

        public_key = self.public_key

        status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.to_dict()

        updated_at = self.updated_at

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if gateway_id is not UNSET:
            field_dict["gateway_id"] = gateway_id
        if name is not UNSET:
            field_dict["name"] = name
        if public_key is not UNSET:
            field_dict["public_key"] = public_key
        if status is not UNSET:
            field_dict["status"] = status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vpn_client_status import VPNClientStatus

        d = dict(src_dict)
        address = d.pop("address", UNSET)

        created_at = d.pop("created_at", UNSET)

        enabled = d.pop("enabled", UNSET)

        gateway_id = d.pop("gateway_id", UNSET)

        name = d.pop("name", UNSET)

        public_key = d.pop("public_key", UNSET)

        _status = d.pop("status", UNSET)
        status: VPNClientStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = VPNClientStatus.from_dict(_status)

        updated_at = d.pop("updated_at", UNSET)

        uuid = d.pop("uuid", UNSET)

        vpn_client_info = cls(
            address=address,
            created_at=created_at,
            enabled=enabled,
            gateway_id=gateway_id,
            name=name,
            public_key=public_key,
            status=status,
            updated_at=updated_at,
            uuid=uuid,
        )

        vpn_client_info.additional_properties = d
        return vpn_client_info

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
