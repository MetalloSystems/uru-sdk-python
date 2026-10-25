from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_network import StorageNetwork


T = TypeVar("T", bound="StorageNetworkEnvelope")


@_attrs_define
class StorageNetworkEnvelope:
    """
    Attributes:
        data (StorageNetwork | Unset): The saved storage network: the paths nodes reach iSCSI targets over.
    """

    data: StorageNetwork | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.storage_network import StorageNetwork

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: StorageNetwork | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = StorageNetwork.from_dict(_data)

        storage_network_envelope = cls(
            data=data,
        )

        storage_network_envelope.additional_properties = d
        return storage_network_envelope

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
