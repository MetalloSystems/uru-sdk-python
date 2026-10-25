from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.guest_write_file_request_encoding import GuestWriteFileRequestEncoding
from ..types import UNSET, Unset

T = TypeVar("T", bound="GuestWriteFileRequest")


@_attrs_define
class GuestWriteFileRequest:
    """
    Attributes:
        path (str): The absolute path of the file in the guest: /etc/motd in a Linux guest, C:/Temp/a.txt in a Windows
            one.
        content (str | Unset): The file's content, written as text or base64 as encoding says. The request body is
            limited to 1 MiB.
        encoding (GuestWriteFileRequestEncoding | Unset): How content carries the bytes: text (the default) or base64.
    """

    path: str
    content: str | Unset = UNSET
    encoding: GuestWriteFileRequestEncoding | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        content = self.content

        encoding: str | Unset = UNSET
        if not isinstance(self.encoding, Unset):
            encoding = self.encoding.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
            }
        )
        if content is not UNSET:
            field_dict["content"] = content
        if encoding is not UNSET:
            field_dict["encoding"] = encoding

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        content = d.pop("content", UNSET)

        _encoding = d.pop("encoding", UNSET)
        encoding: GuestWriteFileRequestEncoding | Unset
        if isinstance(_encoding, Unset):
            encoding = UNSET
        else:
            encoding = GuestWriteFileRequestEncoding(_encoding)

        guest_write_file_request = cls(
            path=path,
            content=content,
            encoding=encoding,
        )

        guest_write_file_request.additional_properties = d
        return guest_write_file_request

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
