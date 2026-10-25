from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_release import UpdateRelease


T = TypeVar("T", bound="UpdateCatalog")


@_attrs_define
class UpdateCatalog:
    """
    Attributes:
        channel (str | Unset): The release channel the catalog was read from.
        entries (list[UpdateRelease] | Unset): The releases, newest build first.
    """

    channel: str | Unset = UNSET
    entries: list[UpdateRelease] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel

        entries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entries, Unset):
            entries = []
            for entries_item_data in self.entries:
                entries_item = entries_item_data.to_dict()
                entries.append(entries_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if channel is not UNSET:
            field_dict["channel"] = channel
        if entries is not UNSET:
            field_dict["entries"] = entries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_release import UpdateRelease

        d = dict(src_dict)
        channel = d.pop("channel", UNSET)

        _entries = d.pop("entries", UNSET)
        entries: list[UpdateRelease] | Unset = UNSET
        if _entries is not UNSET:
            entries = []
            for entries_item_data in _entries:
                entries_item = UpdateRelease.from_dict(entries_item_data)

                entries.append(entries_item)

        update_catalog = cls(
            channel=channel,
            entries=entries,
        )

        update_catalog.additional_properties = d
        return update_catalog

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
