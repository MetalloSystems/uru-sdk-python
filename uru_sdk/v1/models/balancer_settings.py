from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.balancer_settings_automation_level import BalancerSettingsAutomationLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="BalancerSettings")


@_attrs_define
class BalancerSettings:
    """The workload-balancing policy to set.

    Attributes:
        automation_level (BalancerSettingsAutomationLevel | Unset): Manual (recommendations only), partially_automated
            (also places vms at power-on) or fully_automated (also applies its own recommendations).
        enabled (bool | Unset): Turns the balancer on. Turning it on needs the workload-balancing license feature.
        max_concurrent_migrations (int | Unset): How many migrations the balancer may run at once in this cluster, 1 to
            4.
        migration_threshold (int | Unset): Runs 1 (conservative: only relieve an overcommitted node) to 5 (aggressive:
            act on small imbalances).
    """

    automation_level: BalancerSettingsAutomationLevel | Unset = UNSET
    enabled: bool | Unset = UNSET
    max_concurrent_migrations: int | Unset = UNSET
    migration_threshold: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        automation_level: str | Unset = UNSET
        if not isinstance(self.automation_level, Unset):
            automation_level = self.automation_level.value

        enabled = self.enabled

        max_concurrent_migrations = self.max_concurrent_migrations

        migration_threshold = self.migration_threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if automation_level is not UNSET:
            field_dict["automation_level"] = automation_level
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if max_concurrent_migrations is not UNSET:
            field_dict["max_concurrent_migrations"] = max_concurrent_migrations
        if migration_threshold is not UNSET:
            field_dict["migration_threshold"] = migration_threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _automation_level = d.pop("automation_level", UNSET)
        automation_level: BalancerSettingsAutomationLevel | Unset
        if isinstance(_automation_level, Unset):
            automation_level = UNSET
        else:
            automation_level = BalancerSettingsAutomationLevel(_automation_level)

        enabled = d.pop("enabled", UNSET)

        max_concurrent_migrations = d.pop("max_concurrent_migrations", UNSET)

        migration_threshold = d.pop("migration_threshold", UNSET)

        balancer_settings = cls(
            automation_level=automation_level,
            enabled=enabled,
            max_concurrent_migrations=max_concurrent_migrations,
            migration_threshold=migration_threshold,
        )

        balancer_settings.additional_properties = d
        return balancer_settings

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
