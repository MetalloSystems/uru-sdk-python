from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.datastore_response_type import DatastoreResponseType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.datastore_config_response import DatastoreConfigResponse
    from ..models.datastore_node import DatastoreNode
    from ..models.datastore_task import DatastoreTask


T = TypeVar("T", bound="DatastoreResponse")


@_attrs_define
class DatastoreResponse:
    """
    Attributes:
        cluster_id (str | Unset): Deprecated, read cluster_ids instead. One cluster of cluster_ids: the datastore's
            primary cluster when the caller can read it, else the first of cluster_ids.
        cluster_ids (list[str] | Unset): The clusters the datastore is available in that the caller can read. Its vms
            run in any of them.
        config (DatastoreConfigResponse | Unset): Holds the settings of a datastore that depend on its type. Secrets are
            never included.
        folder_id (str | Unset): The UUID of the datastore folder that holds it. Omitted when it is not in a folder.
        id (str | Unset): The datastore's UUID.
        inaccessible (bool | Unset): True when no online node reaches the datastore: an online node of its set reports
            it lost or not mounted, and none has it mounted or has yet to report it. Offline nodes say nothing. Read from
            every node, whatever clusters the caller reads. Deleting it then removes it from Uru without touching its
            storage, once nothing else is on it. Only a list or a get of datastores carries it.
        name (str | Unset): The datastore's display name.
        node_id (str | Unset): The node an lvmthin datastore lives on, the only node its vms run on. Omitted for every
            other type.
        nodes (list[DatastoreNode] | Unset): The datastore's state on each node that serves it and the caller reads:
            every node of each cluster it is in, or its own node alone for an lvmthin one. Only a list or a get of
            datastores carries it.
        other_cluster_count (int | Unset): Deprecated. Deprecated, read other_clusters instead. 1 when the datastore is
            available in clusters the caller cannot read too, else 0, never a count of them.
        other_clusters (bool | Unset): True when the datastore is available in clusters the caller cannot read too,
            never named or counted.
        other_nodes (bool | Unset): True when nodes the caller may not read serve it too, left out of nodes.
        task (DatastoreTask | Unset): The work running on the datastore (building, growing, rebuilding or removing it),
            as far as it got. Omitted when none runs. Only a list or a get of datastores carries it.
        type_ (DatastoreResponseType | Unset): The kind of storage: dir, nfs, rbd, lvmthin or san, as when it was
            created.
    """

    cluster_id: str | Unset = UNSET
    cluster_ids: list[str] | Unset = UNSET
    config: DatastoreConfigResponse | Unset = UNSET
    folder_id: str | Unset = UNSET
    id: str | Unset = UNSET
    inaccessible: bool | Unset = UNSET
    name: str | Unset = UNSET
    node_id: str | Unset = UNSET
    nodes: list[DatastoreNode] | Unset = UNSET
    other_cluster_count: int | Unset = UNSET
    other_clusters: bool | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    task: DatastoreTask | Unset = UNSET
    type_: DatastoreResponseType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        folder_id = self.folder_id

        id = self.id

        inaccessible = self.inaccessible

        name = self.name

        node_id = self.node_id

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        other_cluster_count = self.other_cluster_count

        other_clusters = self.other_clusters

        other_nodes = self.other_nodes

        task: dict[str, Any] | Unset = UNSET
        if not isinstance(self.task, Unset):
            task = self.task.to_dict()

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids
        if config is not UNSET:
            field_dict["config"] = config
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if id is not UNSET:
            field_dict["id"] = id
        if inaccessible is not UNSET:
            field_dict["inaccessible"] = inaccessible
        if name is not UNSET:
            field_dict["name"] = name
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_cluster_count is not UNSET:
            field_dict["other_cluster_count"] = other_cluster_count
        if other_clusters is not UNSET:
            field_dict["other_clusters"] = other_clusters
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if task is not UNSET:
            field_dict["task"] = task
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.datastore_config_response import DatastoreConfigResponse
        from ..models.datastore_node import DatastoreNode
        from ..models.datastore_task import DatastoreTask

        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        _config = d.pop("config", UNSET)
        config: DatastoreConfigResponse | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = DatastoreConfigResponse.from_dict(_config)

        folder_id = d.pop("folder_id", UNSET)

        id = d.pop("id", UNSET)

        inaccessible = d.pop("inaccessible", UNSET)

        name = d.pop("name", UNSET)

        node_id = d.pop("node_id", UNSET)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[DatastoreNode] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = DatastoreNode.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        other_cluster_count = d.pop("other_cluster_count", UNSET)

        other_clusters = d.pop("other_clusters", UNSET)

        other_nodes = d.pop("other_nodes", UNSET)

        _task = d.pop("task", UNSET)
        task: DatastoreTask | Unset
        if isinstance(_task, Unset):
            task = UNSET
        else:
            task = DatastoreTask.from_dict(_task)

        _type_ = d.pop("type", UNSET)
        type_: DatastoreResponseType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = DatastoreResponseType(_type_)

        datastore_response = cls(
            cluster_id=cluster_id,
            cluster_ids=cluster_ids,
            config=config,
            folder_id=folder_id,
            id=id,
            inaccessible=inaccessible,
            name=name,
            node_id=node_id,
            nodes=nodes,
            other_cluster_count=other_cluster_count,
            other_clusters=other_clusters,
            other_nodes=other_nodes,
            task=task,
            type_=type_,
        )

        datastore_response.additional_properties = d
        return datastore_response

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
