from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WipeLeftoverLUNRequest")


@_attrs_define
class WipeLeftoverLUNRequest:
    """
    Attributes:
        datastore_id (str): The UUID of the deleted SAN datastore whose LUN is wiped, as the cluster's LUN list gives it
            in leftover_datastore_id.
    """

    datastore_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        datastore_id = self.datastore_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datastore_id": datastore_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        datastore_id = d.pop("datastore_id")

        wipe_leftover_lun_request = cls(
            datastore_id=datastore_id,
        )

        wipe_leftover_lun_request.additional_properties = d
        return wipe_leftover_lun_request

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
