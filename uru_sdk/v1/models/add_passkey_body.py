from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.add_passkey_body_credential import AddPasskeyBodyCredential


T = TypeVar("T", bound="AddPasskeyBody")


@_attrs_define
class AddPasskeyBody:
    """
    Attributes:
        credential (AddPasskeyBodyCredential): The browser's answer (the PublicKeyCredential as JSON) to the options
            `POST /users/me/mfa/passkeys/options` gave.
        name (str): What the caller calls the passkey or security key.
    """

    credential: AddPasskeyBodyCredential
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credential": credential,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_passkey_body_credential import AddPasskeyBodyCredential

        d = dict(src_dict)
        credential = AddPasskeyBodyCredential.from_dict(d.pop("credential"))

        name = d.pop("name")

        add_passkey_body = cls(
            credential=credential,
            name=name,
        )

        add_passkey_body.additional_properties = d
        return add_passkey_body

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
