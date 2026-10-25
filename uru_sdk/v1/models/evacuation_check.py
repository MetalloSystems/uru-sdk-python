from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evacuation_blocker import EvacuationBlocker


T = TypeVar("T", bound="EvacuationCheck")


@_attrs_define
class EvacuationCheck:
    """
    Attributes:
        blocked (list[EvacuationBlocker] | Unset): Lists the vms that are running and cannot move to another node.
            Evacuation leaves a stopped VM where it is, so only running ones block.
        capacity (str | Unset): Why the vms that can each move do not all fit on the other nodes at once; empty when
            they do.
    """

    blocked: list[EvacuationBlocker] | Unset = UNSET
    capacity: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        blocked: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.blocked, Unset):
            blocked = []
            for blocked_item_data in self.blocked:
                blocked_item = blocked_item_data.to_dict()
                blocked.append(blocked_item)

        capacity = self.capacity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if blocked is not UNSET:
            field_dict["blocked"] = blocked
        if capacity is not UNSET:
            field_dict["capacity"] = capacity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evacuation_blocker import EvacuationBlocker

        d = dict(src_dict)
        _blocked = d.pop("blocked", UNSET)
        blocked: list[EvacuationBlocker] | Unset = UNSET
        if _blocked is not UNSET:
            blocked = []
            for blocked_item_data in _blocked:
                blocked_item = EvacuationBlocker.from_dict(blocked_item_data)

                blocked.append(blocked_item)

        capacity = d.pop("capacity", UNSET)

        evacuation_check = cls(
            blocked=blocked,
            capacity=capacity,
        )

        evacuation_check.additional_properties = d
        return evacuation_check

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
