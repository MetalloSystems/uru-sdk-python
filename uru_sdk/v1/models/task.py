from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.task_outcome import TaskOutcome
from ..models.task_resource_type import TaskResourceType
from ..models.task_status import TaskStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.task_result_type_0 import TaskResultType0


T = TypeVar("T", bound="Task")


@_attrs_define
class Task:
    """
    Attributes:
        cluster_id (None | str | Unset): The cluster the task was created in, which it keeps once its VM, node or
            datastore is deleted. For a datastore in several clusters it is the datastore's primary cluster. Null for a task
            in no cluster, such as a detached backup's.
        created_at (str | Unset): When the task was queued.
        datastore_id (None | str | Unset): The datastore a datastore task acts on. Null otherwise.
        dest_node_id (None | str | Unset): The destination node of a migration. Null otherwise.
        id (str | Unset): The task's UUID. Poll it with GET /tasks/{id}.
        message (str | Unset): Why a task ended with a warning or an error.
        node_id (None | str | Unset): The node a node-level task (maintenance, an update) acts on. Null otherwise.
        outcome (TaskOutcome | Unset): How a settled task ended: ok, warning (done, with something to look at) or error.
            It reads ok until the task settles.
        parent_task_id (None | str | Unset): The task this one runs under, such as a provisioning request's VM tasks.
            Null for a top-level task.
        progress (int | None | Unset): The percentage done, 0 to 100. Null when the operation reports none.
        progress_message (str | Unset): What the operation is doing now.
        resource_name (str | Unset): The name of the resource the task acts on.
        resource_type (TaskResourceType | Unset): The kind of that resource: vm, node, datastore or cluster. Empty for a
            task on none of them.
        result (None | TaskResultType0 | Unset): The operation's own result, a JSON object whose shape depends on Type.
            Null when the task has none.
        status (TaskStatus | Unset): Where the task stands: running, then done or failed, which are final.
        type_ (str | Unset): Names the operation, such as vm.start.
        updated_at (str | Unset): When its status, progress or outcome last changed.
        vm_id (None | str | Unset): The VM the task acts on. Null for a task on no VM.
    """

    cluster_id: None | str | Unset = UNSET
    created_at: str | Unset = UNSET
    datastore_id: None | str | Unset = UNSET
    dest_node_id: None | str | Unset = UNSET
    id: str | Unset = UNSET
    message: str | Unset = UNSET
    node_id: None | str | Unset = UNSET
    outcome: TaskOutcome | Unset = UNSET
    parent_task_id: None | str | Unset = UNSET
    progress: int | None | Unset = UNSET
    progress_message: str | Unset = UNSET
    resource_name: str | Unset = UNSET
    resource_type: TaskResourceType | Unset = UNSET
    result: None | TaskResultType0 | Unset = UNSET
    status: TaskStatus | Unset = UNSET
    type_: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    vm_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.task_result_type_0 import TaskResultType0

        cluster_id: None | str | Unset
        if isinstance(self.cluster_id, Unset):
            cluster_id = UNSET
        else:
            cluster_id = self.cluster_id

        created_at = self.created_at

        datastore_id: None | str | Unset
        if isinstance(self.datastore_id, Unset):
            datastore_id = UNSET
        else:
            datastore_id = self.datastore_id

        dest_node_id: None | str | Unset
        if isinstance(self.dest_node_id, Unset):
            dest_node_id = UNSET
        else:
            dest_node_id = self.dest_node_id

        id = self.id

        message = self.message

        node_id: None | str | Unset
        if isinstance(self.node_id, Unset):
            node_id = UNSET
        else:
            node_id = self.node_id

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        parent_task_id: None | str | Unset
        if isinstance(self.parent_task_id, Unset):
            parent_task_id = UNSET
        else:
            parent_task_id = self.parent_task_id

        progress: int | None | Unset
        if isinstance(self.progress, Unset):
            progress = UNSET
        else:
            progress = self.progress

        progress_message = self.progress_message

        resource_name = self.resource_name

        resource_type: str | Unset = UNSET
        if not isinstance(self.resource_type, Unset):
            resource_type = self.resource_type.value

        result: dict[str, Any] | None | Unset
        if isinstance(self.result, Unset):
            result = UNSET
        elif isinstance(self.result, TaskResultType0):
            result = self.result.to_dict()
        else:
            result = self.result

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        type_ = self.type_

        updated_at = self.updated_at

        vm_id: None | str | Unset
        if isinstance(self.vm_id, Unset):
            vm_id = UNSET
        else:
            vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if dest_node_id is not UNSET:
            field_dict["dest_node_id"] = dest_node_id
        if id is not UNSET:
            field_dict["id"] = id
        if message is not UNSET:
            field_dict["message"] = message
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if parent_task_id is not UNSET:
            field_dict["parent_task_id"] = parent_task_id
        if progress is not UNSET:
            field_dict["progress"] = progress
        if progress_message is not UNSET:
            field_dict["progress_message"] = progress_message
        if resource_name is not UNSET:
            field_dict["resource_name"] = resource_name
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type
        if result is not UNSET:
            field_dict["result"] = result
        if status is not UNSET:
            field_dict["status"] = status
        if type_ is not UNSET:
            field_dict["type"] = type_
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.task_result_type_0 import TaskResultType0

        d = dict(src_dict)

        def _parse_cluster_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cluster_id = _parse_cluster_id(d.pop("cluster_id", UNSET))

        created_at = d.pop("created_at", UNSET)

        def _parse_datastore_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datastore_id = _parse_datastore_id(d.pop("datastore_id", UNSET))

        def _parse_dest_node_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dest_node_id = _parse_dest_node_id(d.pop("dest_node_id", UNSET))

        id = d.pop("id", UNSET)

        message = d.pop("message", UNSET)

        def _parse_node_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        node_id = _parse_node_id(d.pop("node_id", UNSET))

        _outcome = d.pop("outcome", UNSET)
        outcome: TaskOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = TaskOutcome(_outcome)

        def _parse_parent_task_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_task_id = _parse_parent_task_id(d.pop("parent_task_id", UNSET))

        def _parse_progress(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        progress = _parse_progress(d.pop("progress", UNSET))

        progress_message = d.pop("progress_message", UNSET)

        resource_name = d.pop("resource_name", UNSET)

        _resource_type = d.pop("resource_type", UNSET)
        resource_type: TaskResourceType | Unset
        if isinstance(_resource_type, Unset):
            resource_type = UNSET
        else:
            resource_type = TaskResourceType(_resource_type)

        def _parse_result(data: object) -> None | TaskResultType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = TaskResultType0.from_dict(data)

                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TaskResultType0 | Unset, data)

        result = _parse_result(d.pop("result", UNSET))

        _status = d.pop("status", UNSET)
        status: TaskStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = TaskStatus(_status)

        type_ = d.pop("type", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        def _parse_vm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vm_id = _parse_vm_id(d.pop("vm_id", UNSET))

        task = cls(
            cluster_id=cluster_id,
            created_at=created_at,
            datastore_id=datastore_id,
            dest_node_id=dest_node_id,
            id=id,
            message=message,
            node_id=node_id,
            outcome=outcome,
            parent_task_id=parent_task_id,
            progress=progress,
            progress_message=progress_message,
            resource_name=resource_name,
            resource_type=resource_type,
            result=result,
            status=status,
            type_=type_,
            updated_at=updated_at,
            vm_id=vm_id,
        )

        task.additional_properties = d
        return task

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
