from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatastoreChunk")


@_attrs_define
class DatastoreChunk:
    """
    Attributes:
        node_id (str | Unset): The UUID of the node holding the upload.
        offset (int | Unset): How many bytes the node holds, so the next chunk starts there.
        upload_id (str | Unset): The id of the upload the chunk belongs to.
    """

    node_id: str | Unset = UNSET
    offset: int | Unset = UNSET
    upload_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        node_id = self.node_id

        offset = self.offset

        upload_id = self.upload_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if offset is not UNSET:
            field_dict["offset"] = offset
        if upload_id is not UNSET:
            field_dict["upload_id"] = upload_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        node_id = d.pop("node_id", UNSET)

        offset = d.pop("offset", UNSET)

        upload_id = d.pop("upload_id", UNSET)

        datastore_chunk = cls(
            node_id=node_id,
            offset=offset,
            upload_id=upload_id,
        )

        datastore_chunk.additional_properties = d
        return datastore_chunk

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
