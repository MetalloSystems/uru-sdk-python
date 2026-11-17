from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.password_link_state_kind import PasswordLinkStateKind
from ..models.password_link_state_status import PasswordLinkStateStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="PasswordLinkState")


@_attrs_define
class PasswordLinkState:
    """The user's set-password link, absent when they have none and have set a password. Set in the user list only.

    Attributes:
        expires_at (str | Unset): When the link stops or stopped working. Absent while there is no link.
        kind (PasswordLinkStateKind | Unset): invite for a person who has never set a password, reset for one who has.
        status (PasswordLinkStateStatus | Unset): none while an invited person has no link yet, open while the link
            works, expired once it no longer does.
    """

    expires_at: str | Unset = UNSET
    kind: PasswordLinkStateKind | Unset = UNSET
    status: PasswordLinkStateStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if kind is not UNSET:
            field_dict["kind"] = kind
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expires_at = d.pop("expires_at", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: PasswordLinkStateKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = PasswordLinkStateKind(_kind)

        _status = d.pop("status", UNSET)
        status: PasswordLinkStateStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PasswordLinkStateStatus(_status)

        password_link_state = cls(
            expires_at=expires_at,
            kind=kind,
            status=status,
        )

        password_link_state.additional_properties = d
        return password_link_state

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
