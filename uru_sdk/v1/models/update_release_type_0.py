from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateReleaseType0")


@_attrs_define
class UpdateReleaseType0:
    """The release the update would install: the one asked for, or else the newest this control plane may install above the
    cluster's oldest node. Null when every node is already on it.

        Attributes:
            build (int | Unset): The release's build number, a timestamp in the form YYYYMMDDHHMMSS. A higher build is a
                newer release.
            channel (str | Unset): The release channel the release is published on, such as stable.
            compatible (str | Unset): Names the kind of image the release is for. A node image is always uru-hypervisor.
            id (str | Unset): The release's ID in the update server's catalog. Pass it as release_id to install it.
            min_control_version (str | Unset): The oldest control plane that may install it; null means any.
            notes (str | Unset): The release notes. Null when there are none.
            published_at (str | Unset): When the release was published.
            size (int | Unset): The size of the update bundle, in bytes.
            version (str | Unset): The release's version label, such as 0.5.0.
    """

    build: int | Unset = UNSET
    channel: str | Unset = UNSET
    compatible: str | Unset = UNSET
    id: str | Unset = UNSET
    min_control_version: str | Unset = UNSET
    notes: str | Unset = UNSET
    published_at: str | Unset = UNSET
    size: int | Unset = UNSET
    version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build = self.build

        channel = self.channel

        compatible = self.compatible

        id = self.id

        min_control_version = self.min_control_version

        notes = self.notes

        published_at = self.published_at

        size = self.size

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if build is not UNSET:
            field_dict["build"] = build
        if channel is not UNSET:
            field_dict["channel"] = channel
        if compatible is not UNSET:
            field_dict["compatible"] = compatible
        if id is not UNSET:
            field_dict["id"] = id
        if min_control_version is not UNSET:
            field_dict["min_control_version"] = min_control_version
        if notes is not UNSET:
            field_dict["notes"] = notes
        if published_at is not UNSET:
            field_dict["published_at"] = published_at
        if size is not UNSET:
            field_dict["size"] = size
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build = d.pop("build", UNSET)

        channel = d.pop("channel", UNSET)

        compatible = d.pop("compatible", UNSET)

        id = d.pop("id", UNSET)

        min_control_version = d.pop("min_control_version", UNSET)

        notes = d.pop("notes", UNSET)

        published_at = d.pop("published_at", UNSET)

        size = d.pop("size", UNSET)

        version = d.pop("version", UNSET)

        update_release_type_0 = cls(
            build=build,
            channel=channel,
            compatible=compatible,
            id=id,
            min_control_version=min_control_version,
            notes=notes,
            published_at=published_at,
            size=size,
            version=version,
        )

        update_release_type_0.additional_properties = d
        return update_release_type_0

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
