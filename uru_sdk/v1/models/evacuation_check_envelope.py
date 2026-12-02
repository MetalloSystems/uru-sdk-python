from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evacuation_check_type_0 import EvacuationCheckType0


T = TypeVar("T", bound="EvacuationCheckEnvelope")


@_attrs_define
class EvacuationCheckEnvelope:
    """
    Attributes:
        data (EvacuationCheckType0 | None | Unset): What would keep the node's evacuation from finishing, where the
            update would pause until the operator deals with it. Null for a node already evacuated.
    """

    data: EvacuationCheckType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.evacuation_check_type_0 import EvacuationCheckType0

        data: dict[str, Any] | None | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, EvacuationCheckType0):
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
        from ..models.evacuation_check_type_0 import EvacuationCheckType0

        d = dict(src_dict)

        def _parse_data(data: object) -> EvacuationCheckType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_evacuation_check_type_0 = EvacuationCheckType0.from_dict(data)

                return componentsschemas_evacuation_check_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvacuationCheckType0 | None | Unset, data)

        data = _parse_data(d.pop("data", UNSET))

        evacuation_check_envelope = cls(
            data=data,
        )

        evacuation_check_envelope.additional_properties = d
        return evacuation_check_envelope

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
