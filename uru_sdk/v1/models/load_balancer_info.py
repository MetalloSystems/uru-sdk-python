from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.load_balancer_health_check import LoadBalancerHealthCheck
    from ..models.load_balancer_listener import LoadBalancerListener
    from ..models.load_balancer_member import LoadBalancerMember
    from ..models.load_balancer_vip import LoadBalancerVIP


T = TypeVar("T", bound="LoadBalancerInfo")


@_attrs_define
class LoadBalancerInfo:
    """
    Attributes:
        created_at (str | Unset): When the load balancer was created.
        health_check (LoadBalancerHealthCheck | Unset): How the members are probed. Off, every member's health reads
            unknown.
        listeners (list[LoadBalancerListener] | Unset): The ports the load balancer answers on, by protocol then port.
        members (list[LoadBalancerMember] | Unset): The VM ports traffic is spread over, each serving every listener.
        name (str | Unset): The load balancer's name, unique on its router.
        router_id (str | Unset): The UUID of the router the load balancer is on.
        router_name (str | Unset): The name of the router in router_id, for display.
        session_affinity_timeout_seconds (int | Unset): How many seconds a client keeps going to the member it was first
            sent to. 0 sends each new connection to any member.
        uuid (str | Unset): The load balancer's UUID.
        vip (LoadBalancerVIP | Unset): The address the load balancer answers on.
    """

    created_at: str | Unset = UNSET
    health_check: LoadBalancerHealthCheck | Unset = UNSET
    listeners: list[LoadBalancerListener] | Unset = UNSET
    members: list[LoadBalancerMember] | Unset = UNSET
    name: str | Unset = UNSET
    router_id: str | Unset = UNSET
    router_name: str | Unset = UNSET
    session_affinity_timeout_seconds: int | Unset = UNSET
    uuid: str | Unset = UNSET
    vip: LoadBalancerVIP | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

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

        name = self.name

        router_id = self.router_id

        router_name = self.router_name

        session_affinity_timeout_seconds = self.session_affinity_timeout_seconds

        uuid = self.uuid

        vip: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vip, Unset):
            vip = self.vip.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if health_check is not UNSET:
            field_dict["health_check"] = health_check
        if listeners is not UNSET:
            field_dict["listeners"] = listeners
        if members is not UNSET:
            field_dict["members"] = members
        if name is not UNSET:
            field_dict["name"] = name
        if router_id is not UNSET:
            field_dict["router_id"] = router_id
        if router_name is not UNSET:
            field_dict["router_name"] = router_name
        if session_affinity_timeout_seconds is not UNSET:
            field_dict["session_affinity_timeout_seconds"] = session_affinity_timeout_seconds
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if vip is not UNSET:
            field_dict["vip"] = vip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.load_balancer_health_check import LoadBalancerHealthCheck
        from ..models.load_balancer_listener import LoadBalancerListener
        from ..models.load_balancer_member import LoadBalancerMember
        from ..models.load_balancer_vip import LoadBalancerVIP

        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        _health_check = d.pop("health_check", UNSET)
        health_check: LoadBalancerHealthCheck | Unset
        if isinstance(_health_check, Unset):
            health_check = UNSET
        else:
            health_check = LoadBalancerHealthCheck.from_dict(_health_check)

        _listeners = d.pop("listeners", UNSET)
        listeners: list[LoadBalancerListener] | Unset = UNSET
        if _listeners is not UNSET:
            listeners = []
            for listeners_item_data in _listeners:
                listeners_item = LoadBalancerListener.from_dict(listeners_item_data)

                listeners.append(listeners_item)

        _members = d.pop("members", UNSET)
        members: list[LoadBalancerMember] | Unset = UNSET
        if _members is not UNSET:
            members = []
            for members_item_data in _members:
                members_item = LoadBalancerMember.from_dict(members_item_data)

                members.append(members_item)

        name = d.pop("name", UNSET)

        router_id = d.pop("router_id", UNSET)

        router_name = d.pop("router_name", UNSET)

        session_affinity_timeout_seconds = d.pop("session_affinity_timeout_seconds", UNSET)

        uuid = d.pop("uuid", UNSET)

        _vip = d.pop("vip", UNSET)
        vip: LoadBalancerVIP | Unset
        if isinstance(_vip, Unset):
            vip = UNSET
        else:
            vip = LoadBalancerVIP.from_dict(_vip)

        load_balancer_info = cls(
            created_at=created_at,
            health_check=health_check,
            listeners=listeners,
            members=members,
            name=name,
            router_id=router_id,
            router_name=router_name,
            session_affinity_timeout_seconds=session_affinity_timeout_seconds,
            uuid=uuid,
            vip=vip,
        )

        load_balancer_info.additional_properties = d
        return load_balancer_info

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
