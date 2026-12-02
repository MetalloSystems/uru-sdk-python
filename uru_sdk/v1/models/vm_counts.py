from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VMCounts")


@_attrs_define
class VMCounts:
    """The VMs, by state, as GET /vms lists them.

    Attributes:
        attention (int | Unset): error or not_responding, or inaccessible whatever its status.
        busy (int | Unset): creating, migrating or suspending.
        running (int | Unset): running.
        stopped (int | Unset): stopped, paused or suspended.
        total (int | Unset): Every VM.
    """

    attention: int | Unset = UNSET
    busy: int | Unset = UNSET
    running: int | Unset = UNSET
    stopped: int | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attention = self.attention

        busy = self.busy

        running = self.running

        stopped = self.stopped

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attention is not UNSET:
            field_dict["attention"] = attention
        if busy is not UNSET:
            field_dict["busy"] = busy
        if running is not UNSET:
            field_dict["running"] = running
        if stopped is not UNSET:
            field_dict["stopped"] = stopped
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attention = d.pop("attention", UNSET)

        busy = d.pop("busy", UNSET)

        running = d.pop("running", UNSET)

        stopped = d.pop("stopped", UNSET)

        total = d.pop("total", UNSET)

        vm_counts = cls(
            attention=attention,
            busy=busy,
            running=running,
            stopped=stopped,
            total=total,
        )

        vm_counts.additional_properties = d
        return vm_counts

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
