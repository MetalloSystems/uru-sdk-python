from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_ha_status_state import NodeHAStatusState
from ..models.node_ha_status_status import NodeHAStatusStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ha_protection import HAProtection


T = TypeVar("T", bound="NodeHAStatus")


@_attrs_define
class NodeHAStatus:
    """
    Attributes:
        config_in_sync (bool | Unset): True when the node has confirmed the cluster's current HA configuration. A node
            that has not is never failed over automatically.
        hostname (str | Unset): The node's host name.
        node_id (str | Unset): The UUID of the node.
        protection (HAProtection | Unset): Whether HA would restart the VM on another node if its node failed now. Only
            a single-VM Get fills it in: it costs a few lookups per VM.
        reason (str | Unset): A sentence saying why the node is in its state. May be empty.
        since (str | Unset): When the node entered its current state. Omitted until the state first changes.
        state (NodeHAStatusState | Unset): The node's HA state: ok, unreachable (its heartbeat stopped),
            failover_blocked (a safety check holds back its failover, see reason), failing_over (its vms are being restarted
            elsewhere), failed (the failover is done) or recovering (the node is back and being cleaned up). Reason explains
            it in words.
        status (NodeHAStatusStatus | Unset): The node's liveness from its heartbeat, separate from the HA state: online
            while heartbeats arrive, offline once they stop or before the node has joined.
    """

    config_in_sync: bool | Unset = UNSET
    hostname: str | Unset = UNSET
    node_id: str | Unset = UNSET
    protection: HAProtection | Unset = UNSET
    reason: str | Unset = UNSET
    since: str | Unset = UNSET
    state: NodeHAStatusState | Unset = UNSET
    status: NodeHAStatusStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config_in_sync = self.config_in_sync

        hostname = self.hostname

        node_id = self.node_id

        protection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.protection, Unset):
            protection = self.protection.to_dict()

        reason = self.reason

        since = self.since

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if config_in_sync is not UNSET:
            field_dict["config_in_sync"] = config_in_sync
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if protection is not UNSET:
            field_dict["protection"] = protection
        if reason is not UNSET:
            field_dict["reason"] = reason
        if since is not UNSET:
            field_dict["since"] = since
        if state is not UNSET:
            field_dict["state"] = state
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ha_protection import HAProtection

        d = dict(src_dict)
        config_in_sync = d.pop("config_in_sync", UNSET)

        hostname = d.pop("hostname", UNSET)

        node_id = d.pop("node_id", UNSET)

        _protection = d.pop("protection", UNSET)
        protection: HAProtection | Unset
        if isinstance(_protection, Unset):
            protection = UNSET
        else:
            protection = HAProtection.from_dict(_protection)

        reason = d.pop("reason", UNSET)

        since = d.pop("since", UNSET)

        _state = d.pop("state", UNSET)
        state: NodeHAStatusState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = NodeHAStatusState(_state)

        _status = d.pop("status", UNSET)
        status: NodeHAStatusStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = NodeHAStatusStatus(_status)

        node_ha_status = cls(
            config_in_sync=config_in_sync,
            hostname=hostname,
            node_id=node_id,
            protection=protection,
            reason=reason,
            since=since,
            state=state,
            status=status,
        )

        node_ha_status.additional_properties = d
        return node_ha_status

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
