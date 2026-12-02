from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_release_type_0 import UpdateReleaseType0


T = TypeVar("T", bound="UpdateCatalog")


@_attrs_define
class UpdateCatalog:
    """
    Attributes:
        channel (str | Unset): The release channel the catalog was read from.
        entries (list[None | UpdateReleaseType0] | Unset): The releases, newest build first.
    """

    channel: str | Unset = UNSET
    entries: list[None | UpdateReleaseType0] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_release_type_0 import UpdateReleaseType0

        channel = self.channel

        entries: list[dict[str, Any] | None] | Unset = UNSET
        if not isinstance(self.entries, Unset):
            entries = []
            for entries_item_data in self.entries:
                entries_item: dict[str, Any] | None
                if isinstance(entries_item_data, UpdateReleaseType0):
                    entries_item = entries_item_data.to_dict()
                else:
                    entries_item = entries_item_data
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
        from ..models.update_release_type_0 import UpdateReleaseType0

        d = dict(src_dict)
        channel = d.pop("channel", UNSET)

        _entries = d.pop("entries", UNSET)
        entries: list[None | UpdateReleaseType0] | Unset = UNSET
        if _entries is not UNSET:
            entries = []
            for entries_item_data in _entries:

                def _parse_entries_item(data: object) -> None | UpdateReleaseType0:
                    if data is None:
                        return data
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        componentsschemas_update_release_type_0 = UpdateReleaseType0.from_dict(data)

                        return componentsschemas_update_release_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(None | UpdateReleaseType0, data)

                entries_item = _parse_entries_item(entries_item_data)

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
