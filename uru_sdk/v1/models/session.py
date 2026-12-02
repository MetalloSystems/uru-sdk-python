from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Session")


@_attrs_define
class Session:
    """
    Attributes:
        address (str | Unset): The address the browser signed in from, as control saw it.
        current (bool | Unset): Whether this is the session the request was made with.
        id (str | Unset): The session's id (UUID), used to end it.
        last_active_at (str | Unset): When the browser last made a request, to the minute.
        signed_in_at (str | Unset): When the browser signed in.
        user_agent (str | Unset): The browser's User-Agent header at sign-in.
    """

    address: str | Unset = UNSET
    current: bool | Unset = UNSET
    id: str | Unset = UNSET
    last_active_at: str | Unset = UNSET
    signed_in_at: str | Unset = UNSET
    user_agent: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        current = self.current

        id = self.id

        last_active_at = self.last_active_at

        signed_in_at = self.signed_in_at

        user_agent = self.user_agent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if current is not UNSET:
            field_dict["current"] = current
        if id is not UNSET:
            field_dict["id"] = id
        if last_active_at is not UNSET:
            field_dict["last_active_at"] = last_active_at
        if signed_in_at is not UNSET:
            field_dict["signed_in_at"] = signed_in_at
        if user_agent is not UNSET:
            field_dict["user_agent"] = user_agent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address = d.pop("address", UNSET)

        current = d.pop("current", UNSET)

        id = d.pop("id", UNSET)

        last_active_at = d.pop("last_active_at", UNSET)

        signed_in_at = d.pop("signed_in_at", UNSET)

        user_agent = d.pop("user_agent", UNSET)

        session = cls(
            address=address,
            current=current,
            id=id,
            last_active_at=last_active_at,
            signed_in_at=signed_in_at,
            user_agent=user_agent,
        )

        session.additional_properties = d
        return session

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
