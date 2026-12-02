from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ai_client_record_kind import AIClientRecordKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="AIClientRecord")


@_attrs_define
class AIClientRecord:
    """
    Attributes:
        capabilities (list[str] | Unset): What the client may do: read always, then any of write, delete and administer.
            It never exceeds what its person's or service account's roles allow.
        client_id (str | Unset): The client's id: the one it signs in with, the service account's id for its MCP token.
        client_name (str | Unset): The name the client registered with, or MCP token for a service account.
        connected_at (str | Unset): When the person first connected the client, or when the service account was created.
        id (str | Unset): The id the fleet's routes name it by: the grant's for a person's client, the service account's
            for its MCP token.
        kind (AIClientRecordKind | Unset): person or service_account.
        last_used_at (str | Unset): When the client's last MCP call went through every refusal, kept to the minute. Null
            when never. A call refused for a capability the client lacks, for terms of use not accepted or while paused, and
            a tool call that ended in an error, are not uses.
        paused (bool | Unset): Whether an administrator paused it: its MCP calls are refused until one resumes it.
        service_account_id (str | Unset): The service account the MCP token acts as. Absent for a person's client.
        service_account_name (str | Unset): The service account's name. Absent for a person's client.
        updated_at (str | Unset): When what it may do last changed. Null for a service account, which keeps no such
            time.
        user_email (str | Unset): The person's email. Absent for a service account.
        user_id (str | Unset): The person the client acts as. Absent for a service account.
        user_name (str | Unset): The person's username. Absent for a service account.
    """

    capabilities: list[str] | Unset = UNSET
    client_id: str | Unset = UNSET
    client_name: str | Unset = UNSET
    connected_at: str | Unset = UNSET
    id: str | Unset = UNSET
    kind: AIClientRecordKind | Unset = UNSET
    last_used_at: str | Unset = UNSET
    paused: bool | Unset = UNSET
    service_account_id: str | Unset = UNSET
    service_account_name: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    user_email: str | Unset = UNSET
    user_id: str | Unset = UNSET
    user_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        client_id = self.client_id

        client_name = self.client_name

        connected_at = self.connected_at

        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        last_used_at = self.last_used_at

        paused = self.paused

        service_account_id = self.service_account_id

        service_account_name = self.service_account_name

        updated_at = self.updated_at

        user_email = self.user_email

        user_id = self.user_id

        user_name = self.user_name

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
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if paused is not UNSET:
            field_dict["paused"] = paused
        if service_account_id is not UNSET:
            field_dict["service_account_id"] = service_account_id
        if service_account_name is not UNSET:
            field_dict["service_account_name"] = service_account_name
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if user_email is not UNSET:
            field_dict["user_email"] = user_email
        if user_id is not UNSET:
            field_dict["user_id"] = user_id
        if user_name is not UNSET:
            field_dict["user_name"] = user_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        client_id = d.pop("client_id", UNSET)

        client_name = d.pop("client_name", UNSET)

        connected_at = d.pop("connected_at", UNSET)

        id = d.pop("id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: AIClientRecordKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = AIClientRecordKind(_kind)

        last_used_at = d.pop("last_used_at", UNSET)

        paused = d.pop("paused", UNSET)

        service_account_id = d.pop("service_account_id", UNSET)

        service_account_name = d.pop("service_account_name", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        user_email = d.pop("user_email", UNSET)

        user_id = d.pop("user_id", UNSET)

        user_name = d.pop("user_name", UNSET)

        ai_client_record = cls(
            capabilities=capabilities,
            client_id=client_id,
            client_name=client_name,
            connected_at=connected_at,
            id=id,
            kind=kind,
            last_used_at=last_used_at,
            paused=paused,
            service_account_id=service_account_id,
            service_account_name=service_account_name,
            updated_at=updated_at,
            user_email=user_email,
            user_id=user_id,
            user_name=user_name,
        )

        ai_client_record.additional_properties = d
        return ai_client_record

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
