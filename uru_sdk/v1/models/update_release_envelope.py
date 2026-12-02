from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_release_type_0 import UpdateReleaseType0


T = TypeVar("T", bound="UpdateReleaseEnvelope")


@_attrs_define
class UpdateReleaseEnvelope:
    """
    Attributes:
        data (None | Unset | UpdateReleaseType0): The release the update would install: the one asked for, or else the
            newest this control plane may install above the cluster's oldest node. Null when every node is already on it.
    """

    data: None | Unset | UpdateReleaseType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_release_type_0 import UpdateReleaseType0

        data: dict[str, Any] | None | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, UpdateReleaseType0):
            data = self.data.to_dict()
        else:
            data = self.data

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_release_type_0 import UpdateReleaseType0

        d = dict(src_dict)

        def _parse_data(data: object) -> None | Unset | UpdateReleaseType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_update_release_type_0 = UpdateReleaseType0.from_dict(data)

                return componentsschemas_update_release_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateReleaseType0, data)

        data = _parse_data(d.pop("data", UNSET))

        update_release_envelope = cls(
            data=data,
        )

        update_release_envelope.additional_properties = d
        return update_release_envelope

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
