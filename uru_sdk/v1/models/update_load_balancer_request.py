from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.load_balancer_health_check_request import LoadBalancerHealthCheckRequest


T = TypeVar("T", bound="UpdateLoadBalancerRequest")


@_attrs_define
class UpdateLoadBalancerRequest:
    """
    Attributes:
        health_check (LoadBalancerHealthCheckRequest | Unset): How members are probed, replacing the current settings.
            Omitted keeps them.
        name (str | Unset): A new name, unique on the router. Omitted keeps the name.
        session_affinity_timeout_seconds (int | Unset): How many seconds, 0 to 65535, a client keeps going to the member
            it was first sent to. Omitted keeps the current value.
    """

    health_check: LoadBalancerHealthCheckRequest | Unset = UNSET
    name: str | Unset = UNSET
    session_affinity_timeout_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        health_check: dict[str, Any] | Unset = UNSET
        if not isinstance(self.health_check, Unset):
            health_check = self.health_check.to_dict()

        name = self.name

        session_affinity_timeout_seconds = self.session_affinity_timeout_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if health_check is not UNSET:
            field_dict["health_check"] = health_check
        if name is not UNSET:
            field_dict["name"] = name
        if session_affinity_timeout_seconds is not UNSET:
            field_dict["session_affinity_timeout_seconds"] = session_affinity_timeout_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.load_balancer_health_check_request import LoadBalancerHealthCheckRequest

        d = dict(src_dict)
        _health_check = d.pop("health_check", UNSET)
        health_check: LoadBalancerHealthCheckRequest | Unset
        if isinstance(_health_check, Unset):
            health_check = UNSET
        else:
            health_check = LoadBalancerHealthCheckRequest.from_dict(_health_check)

        name = d.pop("name", UNSET)

        session_affinity_timeout_seconds = d.pop("session_affinity_timeout_seconds", UNSET)

        update_load_balancer_request = cls(
            health_check=health_check,
            name=name,
            session_affinity_timeout_seconds=session_affinity_timeout_seconds,
        )

        update_load_balancer_request.additional_properties = d
        return update_load_balancer_request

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
