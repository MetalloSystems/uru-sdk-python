from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.task_initiator_type_0_channel import TaskInitiatorType0Channel
from ..models.task_initiator_type_0_kind import TaskInitiatorType0Kind
from ..models.task_initiator_type_0_reason import TaskInitiatorType0Reason
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.task_initiator_client_type_0 import TaskInitiatorClientType0


T = TypeVar("T", bound="TaskInitiatorType0")


@_attrs_define
class TaskInitiatorType0:
    """Who started the task. Served to any holder of task.read on it, as vSphere shows who started a task, so the name
    reaches MCP clients' read tools too. Null for a task whose initiator is unknown: one started before initiators were
    recorded, with no audit entry to recover it from, or one still running when they began to be.

        Attributes:
            channel (TaskInitiatorType0Channel | Unset): The surface the request came in through: ui, api or mcp. Empty for
                uru and when it was not recorded.
            client (None | TaskInitiatorClientType0 | Unset): The AI client an MCP request came from. Null on every other
                channel.
            kind (TaskInitiatorType0Kind | Unset): What started the task.
            name (str | Unset): The user's email or the service account's name when the task started. Empty for uru.
            reason (TaskInitiatorType0Reason | Unset): Why Uru started the task, kept as data: the web UI names every task
                of kind uru System, whatever its reason, and shows a task a person's action set off under that person's task
                (parent_task_id). One of autostart (a VM that waited for its node, started there once it is back), ha_failover
                (a failed node's VMs, or those of a SAN datastore a node lost, restarted on other nodes), ha_guest_monitoring (a
                VM reset because its Uru Tools stopped answering), balancer (workload balancing on its own timer),
                cluster_update (a cluster update's node step, and the migrations its evacuation sets off), vpn (a router's VPN
                appliance created, started, repaired or removed), evacuation (a VM migrated off a node an evacuation or a node
                removal empties) or provisioning (a VM a provisioning request asked for created, configured or started). Empty
                for a user or service account, and for a task Uru started before reasons were recorded.
    """

    channel: TaskInitiatorType0Channel | Unset = UNSET
    client: None | TaskInitiatorClientType0 | Unset = UNSET
    kind: TaskInitiatorType0Kind | Unset = UNSET
    name: str | Unset = UNSET
    reason: TaskInitiatorType0Reason | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.task_initiator_client_type_0 import TaskInitiatorClientType0

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value

        client: dict[str, Any] | None | Unset
        if isinstance(self.client, Unset):
            client = UNSET
        elif isinstance(self.client, TaskInitiatorClientType0):
            client = self.client.to_dict()
        else:
            client = self.client

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        name = self.name

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if channel is not UNSET:
            field_dict["channel"] = channel
        if client is not UNSET:
            field_dict["client"] = client
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.task_initiator_client_type_0 import TaskInitiatorClientType0

        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: TaskInitiatorType0Channel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = TaskInitiatorType0Channel(_channel)

        def _parse_client(data: object) -> None | TaskInitiatorClientType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_task_initiator_client_type_0 = TaskInitiatorClientType0.from_dict(data)

                return componentsschemas_task_initiator_client_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TaskInitiatorClientType0 | Unset, data)

        client = _parse_client(d.pop("client", UNSET))

        _kind = d.pop("kind", UNSET)
        kind: TaskInitiatorType0Kind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = TaskInitiatorType0Kind(_kind)

        name = d.pop("name", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: TaskInitiatorType0Reason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = TaskInitiatorType0Reason(_reason)

        task_initiator_type_0 = cls(
            channel=channel,
            client=client,
            kind=kind,
            name=name,
            reason=reason,
        )

        task_initiator_type_0.additional_properties = d
        return task_initiator_type_0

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
