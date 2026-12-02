from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AIClientGrant")


@_attrs_define
class AIClientGrant:
    """
    Attributes:
        capabilities (list[str] | Unset): What the client may do for the person: read always, then any of write, delete
            and administer. It never exceeds what the person's own roles allow.
        client_id (str | Unset): The client's id.
        client_name (str | Unset): The name the client registered with.
        connected_at (str | Unset): When the person first connected the client.
        last_used_at (str | Unset): When the client's last MCP call went through every refusal, kept to the minute. Null
            when never. A call refused for a capability the client lacks, for terms of use not accepted or while paused, and
            a tool call that ended in an error, are not uses.
        paused (bool | Unset): Whether an administrator paused the client: its calls are refused until one resumes it,
            and the person cannot disconnect it.
        updated_at (str | Unset): When the person last changed what it may do.
    """

    capabilities: list[str] | Unset = UNSET
    client_id: str | Unset = UNSET
    client_name: str | Unset = UNSET
    connected_at: str | Unset = UNSET
    last_used_at: str | Unset = UNSET
    paused: bool | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        client_id = self.client_id

        client_name = self.client_name

        connected_at = self.connected_at

        last_used_at = self.last_used_at

        paused = self.paused

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if client_name is not UNSET:
            field_dict["client_name"] = client_name
        if connected_at is not UNSET:
            field_dict["connected_at"] = connected_at
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if paused is not UNSET:
            field_dict["paused"] = paused
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        client_id = d.pop("client_id", UNSET)

        client_name = d.pop("client_name", UNSET)

        connected_at = d.pop("connected_at", UNSET)

        last_used_at = d.pop("last_used_at", UNSET)

        paused = d.pop("paused", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        ai_client_grant = cls(
            capabilities=capabilities,
            client_id=client_id,
            client_name=client_name,
            connected_at=connected_at,
            last_used_at=last_used_at,
            paused=paused,
            updated_at=updated_at,
        )

        ai_client_grant.additional_properties = d
        return ai_client_grant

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
