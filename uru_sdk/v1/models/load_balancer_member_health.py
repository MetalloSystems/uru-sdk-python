from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.load_balancer_member_health_status import LoadBalancerMemberHealthStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="LoadBalancerMemberHealth")


@_attrs_define
class LoadBalancerMemberHealth:
    """
    Attributes:
        listener_id (str | Unset): The UUID of the listener.
        status (LoadBalancerMemberHealthStatus | Unset): online: it answers on the listener's backend port and gets
            traffic. offline: it does not, and gets none. unknown: health checks are off, or the member has not been probed
            yet (it still gets traffic), or its health could not be read.
    """

    listener_id: str | Unset = UNSET
    status: LoadBalancerMemberHealthStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        listener_id = self.listener_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if listener_id is not UNSET:
            field_dict["listener_id"] = listener_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listener_id = d.pop("listener_id", UNSET)

        _status = d.pop("status", UNSET)
        status: LoadBalancerMemberHealthStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = LoadBalancerMemberHealthStatus(_status)

        load_balancer_member_health = cls(
            listener_id=listener_id,
            status=status,
        )

        load_balancer_member_health.additional_properties = d
        return load_balancer_member_health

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
