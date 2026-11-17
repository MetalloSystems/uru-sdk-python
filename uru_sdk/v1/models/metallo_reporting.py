from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MetalloReporting")


@_attrs_define
class MetalloReporting:
    """
    Attributes:
        changed_at (str | Unset): When an admin last turned reporting on or off. A crash stored before then is never
            sent. Absent while nobody has chosen.
        chosen (bool | Unset): True once an admin turned reporting on or off.
        default_enabled (bool | Unset): Whether this release reports while nobody has chosen.
        enabled (bool | Unset): Whether control reports to Metallo now: the admin's choice, or the built-in default
            while nobody has chosen.
        licensed (bool | Unset): False while no license is installed: nothing is sent without one, since reports name
            the license and authenticate with its key.
        receiver (str | Unset): Where reports go.
        usage_reported_at (str | Unset): The end of the last usage report Metallo took. Absent until one was.
    """

    changed_at: str | Unset = UNSET
    chosen: bool | Unset = UNSET
    default_enabled: bool | Unset = UNSET
    enabled: bool | Unset = UNSET
    licensed: bool | Unset = UNSET
    receiver: str | Unset = UNSET
    usage_reported_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changed_at = self.changed_at

        chosen = self.chosen

        default_enabled = self.default_enabled

        enabled = self.enabled

        licensed = self.licensed

        receiver = self.receiver

        usage_reported_at = self.usage_reported_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if changed_at is not UNSET:
            field_dict["changed_at"] = changed_at
        if chosen is not UNSET:
            field_dict["chosen"] = chosen
        if default_enabled is not UNSET:
            field_dict["default_enabled"] = default_enabled
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if licensed is not UNSET:
            field_dict["licensed"] = licensed
        if receiver is not UNSET:
            field_dict["receiver"] = receiver
        if usage_reported_at is not UNSET:
            field_dict["usage_reported_at"] = usage_reported_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        changed_at = d.pop("changed_at", UNSET)

        chosen = d.pop("chosen", UNSET)

        default_enabled = d.pop("default_enabled", UNSET)

        enabled = d.pop("enabled", UNSET)

        licensed = d.pop("licensed", UNSET)

        receiver = d.pop("receiver", UNSET)

        usage_reported_at = d.pop("usage_reported_at", UNSET)

        metallo_reporting = cls(
            changed_at=changed_at,
            chosen=chosen,
            default_enabled=default_enabled,
            enabled=enabled,
            licensed=licensed,
            receiver=receiver,
            usage_reported_at=usage_reported_at,
        )

        metallo_reporting.additional_properties = d
        return metallo_reporting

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
