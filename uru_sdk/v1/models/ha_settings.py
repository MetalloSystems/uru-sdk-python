from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ha_settings_default_restart_priority import HASettingsDefaultRestartPriority
from ..models.ha_settings_isolation_response import HASettingsIsolationResponse
from ..types import UNSET, Unset

T = TypeVar("T", bound="HASettings")


@_attrs_define
class HASettings:
    """The cluster's high-availability policy: whether and how vms of a failed node are restarted on other nodes.

    Attributes:
        admission_control (bool | Unset): Refuses a power-on when the cluster could then no longer restart all running
            vms after losing host_failures_tolerated nodes.
        config_generation (int | Unset): Moves whenever a value the nodes act on changes; a node reporting an older one
            has not confirmed it yet. Read-only.
        default_restart_priority (HASettingsDefaultRestartPriority | Unset): The restart priority of vms whose own
            setting is cluster_default. high vms restart first, then medium, then low. disabled means such vms are not
            restarted.
        enabled (bool | Unset): Turns HA on. When on, vms of a failed node are restarted on the surviving nodes. Turning
            it on needs the ha license feature.
        guest_max_resets (int | Unset): How many times in an hour guest monitoring resets one VM, 1 to 10. Past that it
            leaves the VM alone until it next stops. 0 or omitted keeps the cluster's.
        guest_monitoring (bool | Unset): Resets a running VM whose Uru Tools answered and then stopped answering for
            guest_timeout_seconds while the guest still holds their port, as a hung guest does, for vms whose own
            guest_monitoring is cluster_default. It works whether enabled is on or not. Turning it on needs the ha license
            feature.
        guest_timeout_seconds (int | Unset): How long a VM's Uru Tools may go without answering before guest monitoring
            resets the VM, 60 to 3600. 0 or omitted keeps the cluster's.
        host_failures_tolerated (int | Unset): How many node failures admission control keeps memory free for, 0 to 8. 0
            disables the check.
        isolation_addresses (list[str] | Unset): IP addresses (not host names) a node pings to tell its own isolation
            from a control plane outage. A node that reaches any of them is not isolated.
        isolation_response (HASettingsIsolationResponse | Unset): What an isolated node does to its guests: power_off
            stops them at once, shutdown asks each guest to shut down first (see shutdown_timeout_seconds).
        isolation_timeout_seconds (int | Unset): How long a node may go without hearing from the control plane before,
            finding none of its isolation addresses either, it acts on its guests as isolation_response says. Failover waits
            longer than that. 30 to 600.
        shutdown_timeout_seconds (int | Unset): How long an isolated node waits for guests to shut down before it powers
            them off, when isolation_response is shutdown. 10 to 600.
    """

    admission_control: bool | Unset = UNSET
    config_generation: int | Unset = UNSET
    default_restart_priority: HASettingsDefaultRestartPriority | Unset = UNSET
    enabled: bool | Unset = UNSET
    guest_max_resets: int | Unset = UNSET
    guest_monitoring: bool | Unset = UNSET
    guest_timeout_seconds: int | Unset = UNSET
    host_failures_tolerated: int | Unset = UNSET
    isolation_addresses: list[str] | Unset = UNSET
    isolation_response: HASettingsIsolationResponse | Unset = UNSET
    isolation_timeout_seconds: int | Unset = UNSET
    shutdown_timeout_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        admission_control = self.admission_control

        config_generation = self.config_generation

        default_restart_priority: str | Unset = UNSET
        if not isinstance(self.default_restart_priority, Unset):
            default_restart_priority = self.default_restart_priority.value

        enabled = self.enabled

        guest_max_resets = self.guest_max_resets

        guest_monitoring = self.guest_monitoring

        guest_timeout_seconds = self.guest_timeout_seconds

        host_failures_tolerated = self.host_failures_tolerated

        isolation_addresses: list[str] | Unset = UNSET
        if not isinstance(self.isolation_addresses, Unset):
            isolation_addresses = self.isolation_addresses

        isolation_response: str | Unset = UNSET
        if not isinstance(self.isolation_response, Unset):
            isolation_response = self.isolation_response.value

        isolation_timeout_seconds = self.isolation_timeout_seconds

        shutdown_timeout_seconds = self.shutdown_timeout_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if admission_control is not UNSET:
            field_dict["admission_control"] = admission_control
        if config_generation is not UNSET:
            field_dict["config_generation"] = config_generation
        if default_restart_priority is not UNSET:
            field_dict["default_restart_priority"] = default_restart_priority
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if guest_max_resets is not UNSET:
            field_dict["guest_max_resets"] = guest_max_resets
        if guest_monitoring is not UNSET:
            field_dict["guest_monitoring"] = guest_monitoring
        if guest_timeout_seconds is not UNSET:
            field_dict["guest_timeout_seconds"] = guest_timeout_seconds
        if host_failures_tolerated is not UNSET:
            field_dict["host_failures_tolerated"] = host_failures_tolerated
        if isolation_addresses is not UNSET:
            field_dict["isolation_addresses"] = isolation_addresses
        if isolation_response is not UNSET:
            field_dict["isolation_response"] = isolation_response
        if isolation_timeout_seconds is not UNSET:
            field_dict["isolation_timeout_seconds"] = isolation_timeout_seconds
        if shutdown_timeout_seconds is not UNSET:
            field_dict["shutdown_timeout_seconds"] = shutdown_timeout_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        admission_control = d.pop("admission_control", UNSET)

        config_generation = d.pop("config_generation", UNSET)

        _default_restart_priority = d.pop("default_restart_priority", UNSET)
        default_restart_priority: HASettingsDefaultRestartPriority | Unset
        if isinstance(_default_restart_priority, Unset):
            default_restart_priority = UNSET
        else:
            default_restart_priority = HASettingsDefaultRestartPriority(_default_restart_priority)

        enabled = d.pop("enabled", UNSET)

        guest_max_resets = d.pop("guest_max_resets", UNSET)

        guest_monitoring = d.pop("guest_monitoring", UNSET)

        guest_timeout_seconds = d.pop("guest_timeout_seconds", UNSET)

        host_failures_tolerated = d.pop("host_failures_tolerated", UNSET)

        isolation_addresses = cast(list[str], d.pop("isolation_addresses", UNSET))

        _isolation_response = d.pop("isolation_response", UNSET)
        isolation_response: HASettingsIsolationResponse | Unset
        if isinstance(_isolation_response, Unset):
            isolation_response = UNSET
        else:
            isolation_response = HASettingsIsolationResponse(_isolation_response)

        isolation_timeout_seconds = d.pop("isolation_timeout_seconds", UNSET)

        shutdown_timeout_seconds = d.pop("shutdown_timeout_seconds", UNSET)

        ha_settings = cls(
            admission_control=admission_control,
            config_generation=config_generation,
            default_restart_priority=default_restart_priority,
            enabled=enabled,
            guest_max_resets=guest_max_resets,
            guest_monitoring=guest_monitoring,
            guest_timeout_seconds=guest_timeout_seconds,
            host_failures_tolerated=host_failures_tolerated,
            isolation_addresses=isolation_addresses,
            isolation_response=isolation_response,
            isolation_timeout_seconds=isolation_timeout_seconds,
            shutdown_timeout_seconds=shutdown_timeout_seconds,
        )

        ha_settings.additional_properties = d
        return ha_settings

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
