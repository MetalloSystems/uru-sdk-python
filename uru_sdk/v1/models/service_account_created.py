from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAccountCreated")


@_attrs_define
class ServiceAccountCreated:
    """
    Attributes:
        ai_capabilities (list[str] | Unset): What the account's MCP token may do: read always, then any of write, delete
            and administer. It never exceeds what the account's role bindings allow, and the account's /api/v1 token is not
            limited by it.
        ai_paused (bool | Unset): Whether an administrator paused the account's MCP token in AI Clients: its MCP calls
            are refused until one resumes it. The account's /api/v1 token is not affected.
        client_secret (str | Unset): The secret to send with the client_id when requesting a token. It is shown only in
            this response and cannot be read again.
        created_at (str | Unset): When the account was created.
        id (str | Unset): The account's UUID. It is also the client_id used to request a token.
        label (str | Unset): The display name of the account's highest role, such as "Viewer", or "No access" while it
            has no role binding.
        name (str | Unset): The account's unique name.
    """

    ai_capabilities: list[str] | Unset = UNSET
    ai_paused: bool | Unset = UNSET
    client_secret: str | Unset = UNSET
    created_at: str | Unset = UNSET
    id: str | Unset = UNSET
    label: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ai_capabilities: list[str] | Unset = UNSET
        if not isinstance(self.ai_capabilities, Unset):
            ai_capabilities = self.ai_capabilities

        ai_paused = self.ai_paused

        client_secret = self.client_secret

        created_at = self.created_at

        id = self.id

        label = self.label

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ai_capabilities is not UNSET:
            field_dict["ai_capabilities"] = ai_capabilities
        if ai_paused is not UNSET:
            field_dict["ai_paused"] = ai_paused
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ai_capabilities = cast(list[str], d.pop("ai_capabilities", UNSET))

        ai_paused = d.pop("ai_paused", UNSET)

        client_secret = d.pop("client_secret", UNSET)

        created_at = d.pop("created_at", UNSET)

        id = d.pop("id", UNSET)

        label = d.pop("label", UNSET)

        name = d.pop("name", UNSET)

        service_account_created = cls(
            ai_capabilities=ai_capabilities,
            ai_paused=ai_paused,
            client_secret=client_secret,
            created_at=created_at,
            id=id,
            label=label,
            name=name,
        )

        service_account_created.additional_properties = d
        return service_account_created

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
