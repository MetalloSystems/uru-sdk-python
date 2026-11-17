from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TOTPEnrollment")


@_attrs_define
class TOTPEnrollment:
    """
    Attributes:
        otpauth_url (str | Unset): The otpauth:// URL the QR image encodes.
        qr_png (str | Unset): A PNG image of the QR code, base64 encoded.
        secret (str | Unset): The base32 secret, to type into an authenticator app.
    """

    otpauth_url: str | Unset = UNSET
    qr_png: str | Unset = UNSET
    secret: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        otpauth_url = self.otpauth_url

        qr_png = self.qr_png

        secret = self.secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if otpauth_url is not UNSET:
            field_dict["otpauth_url"] = otpauth_url
        if qr_png is not UNSET:
            field_dict["qr_png"] = qr_png
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        otpauth_url = d.pop("otpauth_url", UNSET)

        qr_png = d.pop("qr_png", UNSET)

        secret = d.pop("secret", UNSET)

        totp_enrollment = cls(
            otpauth_url=otpauth_url,
            qr_png=qr_png,
            secret=secret,
        )

        totp_enrollment.additional_properties = d
        return totp_enrollment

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
