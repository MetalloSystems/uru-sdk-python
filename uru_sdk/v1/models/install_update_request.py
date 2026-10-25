from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InstallUpdateRequest")


@_attrs_define
class InstallUpdateRequest:
    """
    Attributes:
        bundle_url (str | Unset): Must already be reachable from the node, which downloads the bundle and verifies its
            signature itself.
        release_id (str | Unset): A catalog entry's id (GET /updates/catalog). Control resolves it to a fresh download
            URL and the node refuses a bundle whose build is not the entry's.
    """

    bundle_url: str | Unset = UNSET
    release_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bundle_url = self.bundle_url

        release_id = self.release_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bundle_url is not UNSET:
            field_dict["bundle_url"] = bundle_url
        if release_id is not UNSET:
            field_dict["release_id"] = release_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bundle_url = d.pop("bundle_url", UNSET)

        release_id = d.pop("release_id", UNSET)

        install_update_request = cls(
            bundle_url=bundle_url,
            release_id=release_id,
        )

        install_update_request.additional_properties = d
        return install_update_request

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
