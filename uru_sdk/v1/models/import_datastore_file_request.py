from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ImportDatastoreFileRequest")


@_attrs_define
class ImportDatastoreFileRequest:
    """
    Attributes:
        node_id (str | Unset): The UUID of the node that downloads the file. Required for a node-local (dir) datastore.
            For a shared datastore it is optional and an online node is picked when omitted.
        overwrite (bool | Unset): Replaces a file that already exists at path. False (the default) refuses the import
            when it exists.
        path (str | Unset): Where the file is stored, relative to the datastore, such as iso/debian-13.iso.
        sha256 (str | Unset): The expected SHA-256 of the file as 64 hexadecimal characters. When given, the import
            fails if the download does not match.
        url (str | Unset): The http or https address the node downloads the file from.
    """

    node_id: str | Unset = UNSET
    overwrite: bool | Unset = UNSET
    path: str | Unset = UNSET
    sha256: str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        node_id = self.node_id

        overwrite = self.overwrite

        path = self.path

        sha256 = self.sha256

        url = self.url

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
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        node_id = d.pop("node_id", UNSET)

        overwrite = d.pop("overwrite", UNSET)

        path = d.pop("path", UNSET)

        sha256 = d.pop("sha256", UNSET)

        url = d.pop("url", UNSET)

        import_datastore_file_request = cls(
            node_id=node_id,
            overwrite=overwrite,
            path=path,
            sha256=sha256,
            url=url,
        )

        import_datastore_file_request.additional_properties = d
        return import_datastore_file_request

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
