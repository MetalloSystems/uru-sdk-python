from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.password_link_kind import PasswordLinkKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="PasswordLink")


@_attrs_define
class PasswordLink:
    """
    Attributes:
        expires_at (str | Unset): When the link stops working.
        kind (PasswordLinkKind | Unset): invite for a person who has never set a password, reset for one who has. A
            reset keeps the current password working until the link is used.
        url (str | Unset): The link to hand to the person. It works once, until expires_at.
    """

    expires_at: str | Unset = UNSET
    kind: PasswordLinkKind | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expires_at = self.expires_at

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if kind is not UNSET:
            field_dict["kind"] = kind
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expires_at = d.pop("expires_at", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: PasswordLinkKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = PasswordLinkKind(_kind)

        url = d.pop("url", UNSET)

        password_link = cls(
            expires_at=expires_at,
            kind=kind,
            url=url,
        )

        password_link.additional_properties = d
        return password_link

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
