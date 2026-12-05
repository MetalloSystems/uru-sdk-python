from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.load_balancer_health_check_request import LoadBalancerHealthCheckRequest
    from ..models.load_balancer_listener_request import LoadBalancerListenerRequest
    from ..models.load_balancer_member_request import LoadBalancerMemberRequest
    from ..models.load_balancer_vip_request import LoadBalancerVIPRequest


T = TypeVar("T", bound="CreateLoadBalancerRequest")


@_attrs_define
class CreateLoadBalancerRequest:
    """
    Attributes:
        name (str): The load balancer's name, unique on its router.
        router_id (str): The UUID of the router the load balancer is on.
        health_check (LoadBalancerHealthCheckRequest | Unset): How members are probed, replacing the current settings.
            Omitted keeps them.
        listeners (list[LoadBalancerListenerRequest] | Unset): The ports the load balancer answers on, at most 64. More
            can be added later.
        members (list[LoadBalancerMemberRequest] | Unset): The VM ports traffic is spread over, at most 256. More can be
            added later.
        session_affinity_timeout_seconds (int | Unset): How many seconds, 0 to 65535, a client keeps going to the member
            it was first sent to. Omitted or 0 sends each new connection to any member.
        vip (LoadBalancerVIPRequest | Unset): Where the load balancer answers.
    """

    name: str
    router_id: str
    health_check: LoadBalancerHealthCheckRequest | Unset = UNSET
    listeners: list[LoadBalancerListenerRequest] | Unset = UNSET
    members: list[LoadBalancerMemberRequest] | Unset = UNSET
    session_affinity_timeout_seconds: int | Unset = UNSET
    vip: LoadBalancerVIPRequest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        router_id = self.router_id

        health_check: dict[str, Any] | Unset = UNSET
        if not isinstance(self.health_check, Unset):
            health_check = self.health_check.to_dict()

        listeners: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.listeners, Unset):
            listeners = []
            for listeners_item_data in self.listeners:
                listeners_item = listeners_item_data.to_dict()
                listeners.append(listeners_item)

        members: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.members, Unset):
            members = []
            for members_item_data in self.members:
                members_item = members_item_data.to_dict()
                members.append(members_item)

        session_affinity_timeout_seconds = self.session_affinity_timeout_seconds

        vip: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vip, Unset):
            vip = self.vip.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "router_id": router_id,
            }
        )
        if health_check is not UNSET:
            field_dict["health_check"] = health_check
        if listeners is not UNSET:
            field_dict["listeners"] = listeners
        if members is not UNSET:
            field_dict["members"] = members
        if session_affinity_timeout_seconds is not UNSET:
            field_dict["session_affinity_timeout_seconds"] = session_affinity_timeout_seconds
        if vip is not UNSET:
            field_dict["vip"] = vip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.load_balancer_health_check_request import LoadBalancerHealthCheckRequest
        from ..models.load_balancer_listener_request import LoadBalancerListenerRequest
        from ..models.load_balancer_member_request import LoadBalancerMemberRequest
        from ..models.load_balancer_vip_request import LoadBalancerVIPRequest

        d = dict(src_dict)
        name = d.pop("name")

        router_id = d.pop("router_id")

        _health_check = d.pop("health_check", UNSET)
        health_check: LoadBalancerHealthCheckRequest | Unset
        if isinstance(_health_check, Unset):
            health_check = UNSET
        else:
            health_check = LoadBalancerHealthCheckRequest.from_dict(_health_check)

        _listeners = d.pop("listeners", UNSET)
        listeners: list[LoadBalancerListenerRequest] | Unset = UNSET
        if _listeners is not UNSET:
            listeners = []
            for listeners_item_data in _listeners:
                listeners_item = LoadBalancerListenerRequest.from_dict(listeners_item_data)

                listeners.append(listeners_item)

        _members = d.pop("members", UNSET)
        members: list[LoadBalancerMemberRequest] | Unset = UNSET
        if _members is not UNSET:
            members = []
            for members_item_data in _members:
                members_item = LoadBalancerMemberRequest.from_dict(members_item_data)

                members.append(members_item)

        session_affinity_timeout_seconds = d.pop("session_affinity_timeout_seconds", UNSET)

        _vip = d.pop("vip", UNSET)
        vip: LoadBalancerVIPRequest | Unset
        if isinstance(_vip, Unset):
            vip = UNSET
        else:
            vip = LoadBalancerVIPRequest.from_dict(_vip)

        create_load_balancer_request = cls(
            name=name,
            router_id=router_id,
            health_check=health_check,
            listeners=listeners,
            members=members,
            session_affinity_timeout_seconds=session_affinity_timeout_seconds,
            vip=vip,
        )

        create_load_balancer_request.additional_properties = d
        return create_load_balancer_request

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
