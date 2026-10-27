from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupportPasswordKey")


@_attrs_define
class SupportPasswordKey:
    """
    Attributes:
        expires_at (str | Unset): When the node forgets the key unused: two minutes after it made it.
        key_id (str | Unset): Which of the node's keys this is, for the sealed password to name.
        public_key (str | Unset): The X25519 public key, 32 bytes, base64.
    """

    expires_at: str | Unset = UNSET
    key_id: str | Unset = UNSET
    public_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at

        key_id = self.key_id

        public_key = self.public_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if key_id is not UNSET:
            field_dict["key_id"] = key_id
        if public_key is not UNSET:
            field_dict["public_key"] = public_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expires_at = d.pop("expires_at", UNSET)

        key_id = d.pop("key_id", UNSET)

        public_key = d.pop("public_key", UNSET)

        support_password_key = cls(
            expires_at=expires_at,
            key_id=key_id,
            public_key=public_key,
        )

        support_password_key.additional_properties = d
        return support_password_key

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
