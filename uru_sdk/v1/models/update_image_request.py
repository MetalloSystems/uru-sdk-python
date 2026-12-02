from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_defaults import ImageDefaults


T = TypeVar("T", bound="UpdateImageRequest")


@_attrs_define
class UpdateImageRequest:
    """
    Attributes:
        defaults (ImageDefaults | Unset): Replaces every default when given.
        description (str | Unset): A new description.
        name (str | Unset): A new name, unique among images.
    """

    defaults: ImageDefaults | Unset = UNSET
    description: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        defaults: dict[str, Any] | Unset = UNSET
        if not isinstance(self.defaults, Unset):
            defaults = self.defaults.to_dict()

        description = self.description

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if defaults is not UNSET:
            field_dict["defaults"] = defaults
        if description is not UNSET:
            field_dict["description"] = description
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_defaults import ImageDefaults

        d = dict(src_dict)
        _defaults = d.pop("defaults", UNSET)
        defaults: ImageDefaults | Unset
        if isinstance(_defaults, Unset):
            defaults = UNSET
        else:
            defaults = ImageDefaults.from_dict(_defaults)

        description = d.pop("description", UNSET)

        name = d.pop("name", UNSET)

        update_image_request = cls(
            defaults=defaults,
            description=description,
            name=name,
        )

        update_image_request.additional_properties = d
        return update_image_request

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
