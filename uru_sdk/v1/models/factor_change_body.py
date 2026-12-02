from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.factor_change_body_passkey import FactorChangeBodyPasskey


T = TypeVar("T", bound="FactorChangeBody")


@_attrs_define
class FactorChangeBody:
    """
    Attributes:
        current_password (str): The caller's present password. A wrong one is refused.
        code (str | Unset): Once the caller has a second factor, proof of one: this, recovery_code or passkey. A current
            6-digit code from the authenticator app, which cannot be used again.
        passkey (FactorChangeBodyPasskey | Unset): A passkey's answer (the PublicKeyCredential as JSON) to the challenge
            `POST /users/me/mfa/passkeys/challenge` gave, in place of code. The challenge is used up.
        recovery_code (str | Unset): One of the caller's unused recovery codes, in place of code. It is used up.
    """

    current_password: str
    code: str | Unset = UNSET
    passkey: FactorChangeBodyPasskey | Unset = UNSET
    recovery_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        current_password = self.current_password

        code = self.code

        passkey: dict[str, Any] | Unset = UNSET
        if not isinstance(self.passkey, Unset):
            passkey = self.passkey.to_dict()

        recovery_code = self.recovery_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "current_password": current_password,
            }
        )
        if code is not UNSET:
            field_dict["code"] = code
        if passkey is not UNSET:
            field_dict["passkey"] = passkey
        if recovery_code is not UNSET:
            field_dict["recovery_code"] = recovery_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.factor_change_body_passkey import FactorChangeBodyPasskey

        d = dict(src_dict)
        current_password = d.pop("current_password")

        code = d.pop("code", UNSET)

        _passkey = d.pop("passkey", UNSET)
        passkey: FactorChangeBodyPasskey | Unset
        if isinstance(_passkey, Unset):
            passkey = UNSET
        else:
            passkey = FactorChangeBodyPasskey.from_dict(_passkey)

        recovery_code = d.pop("recovery_code", UNSET)

        factor_change_body = cls(
            current_password=current_password,
            code=code,
            passkey=passkey,
            recovery_code=recovery_code,
        )

        factor_change_body.additional_properties = d
        return factor_change_body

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
