from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vm_failover_state import VMFailoverState
from ..types import UNSET, Unset

T = TypeVar("T", bound="VMFailover")


@_attrs_define
class VMFailover:
    """
    Attributes:
        attempts (int | Unset): How many restart attempts have been made.
        datastore_id (str | Unset): Names the SAN datastore its node lost, for a VM restarted elsewhere while its node
            stayed up; omitted when its node failed.
        from_node_id (str | Unset): The UUID of the node the VM was running on when it failed. Empty when the caller may
            not read that node.
        reason (str | Unset): A sentence saying why the VM is in its state.
        state (VMFailoverState | Unset): Pending (waiting to be restarted), restarting, restarted, skipped (the VM was
            not running or its restart priority is disabled), failed, or awaiting_return (restarts on its own node once that
            node is back).
        task_id (str | Unset): The UUID of the task that restarts the VM. Omitted until a restart has started.
        to_node_id (str | Unset): The UUID of the node chosen to restart the VM. Omitted until one is chosen, or when
            the caller may not read it.
        vm_id (str | Unset): The UUID of the VM.
        vm_name (str | Unset): The VM's name.
    """

    attempts: int | Unset = UNSET
    datastore_id: str | Unset = UNSET
    from_node_id: str | Unset = UNSET
    reason: str | Unset = UNSET
    state: VMFailoverState | Unset = UNSET
    task_id: str | Unset = UNSET
    to_node_id: str | Unset = UNSET
    vm_id: str | Unset = UNSET
    vm_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attempts = self.attempts

        datastore_id = self.datastore_id

        from_node_id = self.from_node_id

        reason = self.reason

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        task_id = self.task_id

        to_node_id = self.to_node_id

        vm_id = self.vm_id

        vm_name = self.vm_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if from_node_id is not UNSET:
            field_dict["from_node_id"] = from_node_id
        if reason is not UNSET:
            field_dict["reason"] = reason
        if state is not UNSET:
            field_dict["state"] = state
        if task_id is not UNSET:
            field_dict["task_id"] = task_id
        if to_node_id is not UNSET:
            field_dict["to_node_id"] = to_node_id
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id
        if vm_name is not UNSET:
            field_dict["vm_name"] = vm_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attempts = d.pop("attempts", UNSET)

        datastore_id = d.pop("datastore_id", UNSET)

        from_node_id = d.pop("from_node_id", UNSET)

        reason = d.pop("reason", UNSET)

        _state = d.pop("state", UNSET)
        state: VMFailoverState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = VMFailoverState(_state)

        task_id = d.pop("task_id", UNSET)

        to_node_id = d.pop("to_node_id", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        vm_name = d.pop("vm_name", UNSET)

        vm_failover = cls(
            attempts=attempts,
            datastore_id=datastore_id,
            from_node_id=from_node_id,
            reason=reason,
            state=state,
            task_id=task_id,
            to_node_id=to_node_id,
            vm_id=vm_id,
            vm_name=vm_name,
        )

        vm_failover.additional_properties = d
        return vm_failover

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
