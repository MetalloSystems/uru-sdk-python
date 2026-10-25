from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.guest_file_encoding import GuestFileEncoding
from ..types import UNSET, Unset

T = TypeVar("T", bound="GuestFile")


@_attrs_define
class GuestFile:
    """
    Attributes:
        content (str | Unset): The file's content, encoded as Encoding says.
        encoding (GuestFileEncoding | Unset): How Content carries the bytes: "text" or "base64".
        path (str | Unset): The absolute path of the file in the guest.
        size (int | Unset): The number of bytes of the file that Content holds, in bytes. It is smaller than the file
            when Truncated is true.
        truncated (bool | Unset): True when the file is larger than the read limit, so Content holds only its start.
    """

    content: str | Unset = UNSET
    encoding: GuestFileEncoding | Unset = UNSET
    path: str | Unset = UNSET
    size: int | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        encoding: str | Unset = UNSET
        if not isinstance(self.encoding, Unset):
            encoding = self.encoding.value

        path = self.path

        size = self.size

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if content is not UNSET:
            field_dict["content"] = content
        if encoding is not UNSET:
            field_dict["encoding"] = encoding
        if path is not UNSET:
            field_dict["path"] = path
        if size is not UNSET:
            field_dict["size"] = size
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content = d.pop("content", UNSET)

        _encoding = d.pop("encoding", UNSET)
        encoding: GuestFileEncoding | Unset
        if isinstance(_encoding, Unset):
            encoding = UNSET
        else:
            encoding = GuestFileEncoding(_encoding)

        path = d.pop("path", UNSET)

        size = d.pop("size", UNSET)

        truncated = d.pop("truncated", UNSET)

        guest_file = cls(
            content=content,
            encoding=encoding,
            path=path,
            size=size,
            truncated=truncated,
        )

        guest_file.additional_properties = d
        return guest_file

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
