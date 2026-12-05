from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LoadBalancerHealthCheckRequest")


@_attrs_define
class LoadBalancerHealthCheckRequest:
    """How members are probed, replacing the current settings. Omitted keeps them.

    Attributes:
        enabled (bool): Whether members are probed. A member found offline gets no traffic until it is online again.
            Required: the health check replaces the current settings whole, so one sent without it would turn probing off.
        healthy_threshold (int | Unset): Good probes before an offline member is online again, 1 to 10. Omitted means 2.
        interval_seconds (int | Unset): Seconds between probes, 1 to 300. Omitted means 10.
        timeout_seconds (int | Unset): Seconds a probe waits for an answer, 1 to the interval. Omitted means 5, or the
            interval when that is shorter.
        unhealthy_threshold (int | Unset): Failed probes before an online member is offline, 1 to 10. Omitted means 3.
    """

    enabled: bool
    healthy_threshold: int | Unset = UNSET
    interval_seconds: int | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    unhealthy_threshold: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        healthy_threshold = self.healthy_threshold

        interval_seconds = self.interval_seconds

        timeout_seconds = self.timeout_seconds

        unhealthy_threshold = self.unhealthy_threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
            }
        )
        if healthy_threshold is not UNSET:
            field_dict["healthy_threshold"] = healthy_threshold
        if interval_seconds is not UNSET:
            field_dict["interval_seconds"] = interval_seconds
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if unhealthy_threshold is not UNSET:
            field_dict["unhealthy_threshold"] = unhealthy_threshold

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        healthy_threshold = d.pop("healthy_threshold", UNSET)

        interval_seconds = d.pop("interval_seconds", UNSET)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        unhealthy_threshold = d.pop("unhealthy_threshold", UNSET)

        load_balancer_health_check_request = cls(
            enabled=enabled,
            healthy_threshold=healthy_threshold,
            interval_seconds=interval_seconds,
            timeout_seconds=timeout_seconds,
            unhealthy_threshold=unhealthy_threshold,
        )

        load_balancer_health_check_request.additional_properties = d
        return load_balancer_health_check_request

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
