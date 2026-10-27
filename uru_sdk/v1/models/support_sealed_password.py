from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SupportSealedPassword")


@_attrs_define
class SupportSealedPassword:
    """Root's password on the node, sealed for accepting this request for duration_seconds. The node opens and checks it.

    Attributes:
        key_id (str): The key_id of the SupportPasswordKey it was sealed to.
        sealed (str): The encapsulated key followed by the ciphertext, base64: a password of at most 1024 bytes.
    """

    key_id: str
    sealed: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key_id = self.key_id

        sealed = self.sealed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key_id": key_id,
                "sealed": sealed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key_id = d.pop("key_id")

        sealed = d.pop("sealed")

        support_sealed_password = cls(
            key_id=key_id,
            sealed=sealed,
        )

        support_sealed_password.additional_properties = d
        return support_sealed_password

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
