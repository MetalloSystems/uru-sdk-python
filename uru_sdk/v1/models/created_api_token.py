from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.created_api_token_status import CreatedAPITokenStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreatedAPIToken")


@_attrs_define
class CreatedAPIToken:
    """
    Attributes:
        created_at (str | Unset): When the token was created.
        expires_at (str | Unset): When the token stops working. Omitted for a service account's key that never expires.
        id (str | Unset): The token's id (UUID), used to revoke it.
        last_used_at (str | Unset): When the token was last used, to the minute. Omitted if it was never used.
        name (str | Unset): The name the token was created with.
        status (CreatedAPITokenStatus | Unset): "active" or "expired".
        token (str | Unset): The token itself, sent as a bearer token. It is shown only in this response.
    """

    created_at: str | Unset = UNSET
    expires_at: str | Unset = UNSET
    id: str | Unset = UNSET
    last_used_at: str | Unset = UNSET
    name: str | Unset = UNSET
    status: CreatedAPITokenStatus | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        expires_at = self.expires_at

        id = self.id

        last_used_at = self.last_used_at

        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if id is not UNSET:
            field_dict["id"] = id
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        expires_at = d.pop("expires_at", UNSET)

        id = d.pop("id", UNSET)

        last_used_at = d.pop("last_used_at", UNSET)

        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: CreatedAPITokenStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = CreatedAPITokenStatus(_status)

        token = d.pop("token", UNSET)

        created_api_token = cls(
            created_at=created_at,
            expires_at=expires_at,
            id=id,
            last_used_at=last_used_at,
            name=name,
            status=status,
            token=token,
        )

        created_api_token.additional_properties = d
        return created_api_token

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
