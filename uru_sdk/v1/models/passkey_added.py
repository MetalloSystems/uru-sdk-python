from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.passkey import Passkey


T = TypeVar("T", bound="PasskeyAdded")


@_attrs_define
class PasskeyAdded:
    """
    Attributes:
        passkey (Passkey | Unset): The passkey added.
        recovery_codes (list[str] | Unset): With the user's first second factor only: 10 one-time recovery codes, shown
            only now.
    """

    passkey: Passkey | Unset = UNSET
    recovery_codes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        passkey: dict[str, Any] | Unset = UNSET
        if not isinstance(self.passkey, Unset):
            passkey = self.passkey.to_dict()

        recovery_codes: list[str] | Unset = UNSET
        if not isinstance(self.recovery_codes, Unset):
            recovery_codes = self.recovery_codes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if passkey is not UNSET:
            field_dict["passkey"] = passkey
        if recovery_codes is not UNSET:
            field_dict["recovery_codes"] = recovery_codes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.passkey import Passkey

        d = dict(src_dict)
        _passkey = d.pop("passkey", UNSET)
        passkey: Passkey | Unset
        if isinstance(_passkey, Unset):
            passkey = UNSET
        else:
            passkey = Passkey.from_dict(_passkey)

        recovery_codes = cast(list[str], d.pop("recovery_codes", UNSET))

        passkey_added = cls(
            passkey=passkey,
            recovery_codes=recovery_codes,
        )

        passkey_added.additional_properties = d
        return passkey_added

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
