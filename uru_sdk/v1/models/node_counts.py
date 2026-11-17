from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeCounts")


@_attrs_define
class NodeCounts:
    """The nodes, by state.

    Attributes:
        maintenance (int | Unset): Online and in maintenance.
        offline (int | Unset): Not online.
        online (int | Unset): Online and not in maintenance.
        total (int | Unset): Every node.
    """

    maintenance: int | Unset = UNSET
    offline: int | Unset = UNSET
    online: int | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        maintenance = self.maintenance

        offline = self.offline

        online = self.online

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if maintenance is not UNSET:
            field_dict["maintenance"] = maintenance
        if offline is not UNSET:
            field_dict["offline"] = offline
        if online is not UNSET:
            field_dict["online"] = online
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        maintenance = d.pop("maintenance", UNSET)

        offline = d.pop("offline", UNSET)

        online = d.pop("online", UNSET)

        total = d.pop("total", UNSET)

        node_counts = cls(
            maintenance=maintenance,
            offline=offline,
            online=online,
            total=total,
        )

        node_counts.additional_properties = d
        return node_counts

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
