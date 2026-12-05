from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenDatastoreUploadRequest")


@_attrs_define
class OpenDatastoreUploadRequest:
    """
    Attributes:
        node_id (str | Unset): Required for a node-local (dir) datastore.
        overwrite (bool | Unset): Replaces a file that already exists at path. False (the default) refuses the upload
            when it exists.
        path (str | Unset): Relative to the datastore, e.g. "iso/debian-13.iso".
        sha256 (str | Unset): SHA256, when given, is verified before the file appears.
        size (int | Unset): The total size of the file in bytes.
    """

    node_id: str | Unset = UNSET
    overwrite: bool | Unset = UNSET
    path: str | Unset = UNSET
    sha256: str | Unset = UNSET
    size: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        node_id = self.node_id

        overwrite = self.overwrite

        path = self.path

        sha256 = self.sha256

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if overwrite is not UNSET:
            field_dict["overwrite"] = overwrite
        if path is not UNSET:
            field_dict["path"] = path
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        node_id = d.pop("node_id", UNSET)

        overwrite = d.pop("overwrite", UNSET)

        path = d.pop("path", UNSET)

        sha256 = d.pop("sha256", UNSET)

        size = d.pop("size", UNSET)

        open_datastore_upload_request = cls(
            node_id=node_id,
            overwrite=overwrite,
            path=path,
            sha256=sha256,
            size=size,
        )

        open_datastore_upload_request.additional_properties = d
        return open_datastore_upload_request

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
