from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdatesCheck")


@_attrs_define
class UpdatesCheck:
    """The update server setting: whether control looks for new node image releases, and where.

    Attributes:
        channel (str | Unset): The release channel followed. Empty while updates are off.
        enabled (bool | Unset): True when control looks for new node image releases.
        url (str | Unset): The update server's address. Empty while updates are off.
    """

    channel: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel

        enabled = self.enabled

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if channel is not UNSET:
            field_dict["channel"] = channel
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = d.pop("channel", UNSET)

        enabled = d.pop("enabled", UNSET)

        url = d.pop("url", UNSET)

        updates_check = cls(
            channel=channel,
            enabled=enabled,
            url=url,
        )

        updates_check.additional_properties = d
        return updates_check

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
