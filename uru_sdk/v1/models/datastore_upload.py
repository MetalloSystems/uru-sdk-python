from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatastoreUpload")


@_attrs_define
class DatastoreUpload:
    """
    Attributes:
        chunk_size (int | Unset): The chunk length in bytes the client should send.
        node_id (str | Unset): The UUID of the node holding the upload.
        offset (int | Unset): How many bytes the node holds, so the next chunk starts here.
        path (str | Unset): The file's path relative to the datastore's root.
        sha256 (str | Unset): The expected SHA-256 of the whole file, as 64 hex digits. Omitted when none was given.
        size (int | Unset): The total size of the file in bytes.
        upload_id (str | Unset): The id of the upload, to name it in every later call.
    """

    chunk_size: int | Unset = UNSET
    node_id: str | Unset = UNSET
    offset: int | Unset = UNSET
    path: str | Unset = UNSET
    sha256: str | Unset = UNSET
    size: int | Unset = UNSET
    upload_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chunk_size = self.chunk_size

        node_id = self.node_id

        offset = self.offset

        path = self.path

        sha256 = self.sha256

        size = self.size

        upload_id = self.upload_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chunk_size is not UNSET:
            field_dict["chunk_size"] = chunk_size
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if offset is not UNSET:
            field_dict["offset"] = offset
        if path is not UNSET:
            field_dict["path"] = path
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256
        if size is not UNSET:
            field_dict["size"] = size
        if upload_id is not UNSET:
            field_dict["upload_id"] = upload_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chunk_size = d.pop("chunk_size", UNSET)

        node_id = d.pop("node_id", UNSET)

        offset = d.pop("offset", UNSET)

        path = d.pop("path", UNSET)

        sha256 = d.pop("sha256", UNSET)

        size = d.pop("size", UNSET)

        upload_id = d.pop("upload_id", UNSET)

        datastore_upload = cls(
            chunk_size=chunk_size,
            node_id=node_id,
            offset=offset,
            path=path,
            sha256=sha256,
            size=size,
            upload_id=upload_id,
        )

        datastore_upload.additional_properties = d
        return datastore_upload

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
