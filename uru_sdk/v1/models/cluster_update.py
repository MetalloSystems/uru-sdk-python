from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cluster_update_status import ClusterUpdateStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_update_node import ClusterUpdateNode


T = TypeVar("T", bound="ClusterUpdate")


@_attrs_define
class ClusterUpdate:
    """
    Attributes:
        can_manage (bool | Unset): True when the caller holds node.manage on every node of the cluster, as starting,
            resuming, skipping or canceling an update needs.
        cluster_id (str | Unset): The UUID of the cluster.
        created_at (str | Unset): When the update started.
        finished_at (None | str | Unset): When the update finished or was canceled. Null while it is active.
        id (str | Unset): The UUID of the update.
        message (str | Unset): What the update is doing now, or why it paused. Empty for a caller who may not read every
            node of the update, since it names them.
        nodes (list[ClusterUpdateNode] | Unset): The update's nodes the caller reads, in the order it takes them.
        other_nodes (bool | Unset): True when the update takes nodes the caller may not read too. They are never counted
            or named.
        release_id (str | Unset): The catalog id of the release being installed.
        release_version (str | Unset): The release's version label.
        status (ClusterUpdateStatus | Unset): running: working through the nodes. paused: waiting for the operator,
            message says why. done: every node updated or skipped. canceled: stopped by an operator.
        target_build (int | Unset): The release's build number. A node on this build or newer is up to date.
        task_id (str | Unset): The update's task, whose children are each node's evacuation and install. Empty once
            retention purged it.
    """

    can_manage: bool | Unset = UNSET
    cluster_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    finished_at: None | str | Unset = UNSET
    id: str | Unset = UNSET
    message: str | Unset = UNSET
    nodes: list[ClusterUpdateNode] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    release_id: str | Unset = UNSET
    release_version: str | Unset = UNSET
    status: ClusterUpdateStatus | Unset = UNSET
    target_build: int | Unset = UNSET
    task_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_manage = self.can_manage

        cluster_id = self.cluster_id

        created_at = self.created_at

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = self.finished_at

        id = self.id

        message = self.message

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        other_nodes = self.other_nodes

        release_id = self.release_id

        release_version = self.release_version

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        target_build = self.target_build

        task_id = self.task_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if can_manage is not UNSET:
            field_dict["can_manage"] = can_manage
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if id is not UNSET:
            field_dict["id"] = id
        if message is not UNSET:
            field_dict["message"] = message
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if release_id is not UNSET:
            field_dict["release_id"] = release_id
        if release_version is not UNSET:
            field_dict["release_version"] = release_version
        if status is not UNSET:
            field_dict["status"] = status
        if target_build is not UNSET:
            field_dict["target_build"] = target_build
        if task_id is not UNSET:
            field_dict["task_id"] = task_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_update_node import ClusterUpdateNode

        d = dict(src_dict)
        can_manage = d.pop("can_manage", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        def _parse_finished_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finished_at = _parse_finished_at(d.pop("finished_at", UNSET))

        id = d.pop("id", UNSET)

        message = d.pop("message", UNSET)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[ClusterUpdateNode] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = ClusterUpdateNode.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        other_nodes = d.pop("other_nodes", UNSET)

        release_id = d.pop("release_id", UNSET)

        release_version = d.pop("release_version", UNSET)

        _status = d.pop("status", UNSET)
        status: ClusterUpdateStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ClusterUpdateStatus(_status)

        target_build = d.pop("target_build", UNSET)

        task_id = d.pop("task_id", UNSET)

        cluster_update = cls(
            can_manage=can_manage,
            cluster_id=cluster_id,
            created_at=created_at,
            finished_at=finished_at,
            id=id,
            message=message,
            nodes=nodes,
            other_nodes=other_nodes,
            release_id=release_id,
            release_version=release_version,
            status=status,
            target_build=target_build,
            task_id=task_id,
        )

        cluster_update.additional_properties = d
        return cluster_update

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
