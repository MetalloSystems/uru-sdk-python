from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.passkey import Passkey


T = TypeVar("T", bound="MFAStatus")


@_attrs_define
class MFAStatus:
    """
    Attributes:
        available (bool | Unset): False when this deployment cannot hold a second factor: it has no encryption key.
        passkeys (list[Passkey] | Unset): The user's passkeys and security keys, oldest first.
        passkeys_available (bool | Unset): True when this deployment can add passkeys: it has an encryption key, and
            browsers reach it by a DNS name over HTTPS or at localhost.
        passkeys_unavailable_reason (str | Unset): Why the deployment's address rules passkeys out, to show the user.
            Empty when it does not.
        recovery_codes_remaining (int | Unset): How many recovery codes are left unused.
        required (bool | Unset): True when the fleet's policy requires a second factor of this user, who then cannot
            remove it.
        totp_confirmed_at (str | Unset): When the authenticator app in use was confirmed. Absent while none is.
        totp_enrolled (bool | Unset): True once an authenticator app is confirmed.
    """

    available: bool | Unset = UNSET
    passkeys: list[Passkey] | Unset = UNSET
    passkeys_available: bool | Unset = UNSET
    passkeys_unavailable_reason: str | Unset = UNSET
    recovery_codes_remaining: int | Unset = UNSET
    required: bool | Unset = UNSET
    totp_confirmed_at: str | Unset = UNSET
    totp_enrolled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        passkeys: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.passkeys, Unset):
            passkeys = []
            for passkeys_item_data in self.passkeys:
                passkeys_item = passkeys_item_data.to_dict()
                passkeys.append(passkeys_item)

        passkeys_available = self.passkeys_available

        passkeys_unavailable_reason = self.passkeys_unavailable_reason

        recovery_codes_remaining = self.recovery_codes_remaining

        required = self.required

        totp_confirmed_at = self.totp_confirmed_at

        totp_enrolled = self.totp_enrolled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available is not UNSET:
            field_dict["available"] = available
        if passkeys is not UNSET:
            field_dict["passkeys"] = passkeys
        if passkeys_available is not UNSET:
            field_dict["passkeys_available"] = passkeys_available
        if passkeys_unavailable_reason is not UNSET:
            field_dict["passkeys_unavailable_reason"] = passkeys_unavailable_reason
        if recovery_codes_remaining is not UNSET:
            field_dict["recovery_codes_remaining"] = recovery_codes_remaining
        if required is not UNSET:
            field_dict["required"] = required
        if totp_confirmed_at is not UNSET:
            field_dict["totp_confirmed_at"] = totp_confirmed_at
        if totp_enrolled is not UNSET:
            field_dict["totp_enrolled"] = totp_enrolled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.passkey import Passkey

        d = dict(src_dict)
        available = d.pop("available", UNSET)

        _passkeys = d.pop("passkeys", UNSET)
        passkeys: list[Passkey] | Unset = UNSET
        if _passkeys is not UNSET:
            passkeys = []
            for passkeys_item_data in _passkeys:
                passkeys_item = Passkey.from_dict(passkeys_item_data)

                passkeys.append(passkeys_item)

        passkeys_available = d.pop("passkeys_available", UNSET)

        passkeys_unavailable_reason = d.pop("passkeys_unavailable_reason", UNSET)

        recovery_codes_remaining = d.pop("recovery_codes_remaining", UNSET)

        required = d.pop("required", UNSET)

        totp_confirmed_at = d.pop("totp_confirmed_at", UNSET)

        totp_enrolled = d.pop("totp_enrolled", UNSET)

        mfa_status = cls(
            available=available,
            passkeys=passkeys,
            passkeys_available=passkeys_available,
            passkeys_unavailable_reason=passkeys_unavailable_reason,
            recovery_codes_remaining=recovery_codes_remaining,
            required=required,
            totp_confirmed_at=totp_confirmed_at,
            totp_enrolled=totp_enrolled,
        )

        mfa_status.additional_properties = d
        return mfa_status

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
