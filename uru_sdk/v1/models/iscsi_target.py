from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.iscsi_portal import ISCSIPortal
    from ..models.iscsi_target_node import ISCSITargetNode


T = TypeVar("T", bound="ISCSITarget")


@_attrs_define
class ISCSITarget:
    """
    Attributes:
        chap_username (str | Unset): One-way CHAP's username, empty without CHAP. The secret is stored sealed and never
            returned; has_chap_secret says whether one is set.
        cluster_id (str | Unset): The UUID of the cluster the target belongs to.
        created_at (str | Unset): When the target was created.
        has_chap_secret (bool | Unset): True when a CHAP secret is set.
        id (str | Unset): The target's id (UUID).
        iqn (str | Unset): The target's iSCSI qualified name, e.g. "iqn.2001-05.com.example:array1.lun0".
        name (str | Unset): The target's display name.
        nodes (list[ISCSITargetNode] | Unset): Each node of the cluster the caller reads with how many of the sessions
            it should hold to this target are logged in.
        other_nodes (bool | Unset): True when the cluster has nodes the caller may not read, left out of nodes.
        portals (list[ISCSIPortal] | Unset): The addresses the target is reached at.
        updated_at (str | Unset): When the target was last changed.
    """

    chap_username: str | Unset = UNSET
    cluster_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    has_chap_secret: bool | Unset = UNSET
    id: str | Unset = UNSET
    iqn: str | Unset = UNSET
    name: str | Unset = UNSET
    nodes: list[ISCSITargetNode] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    portals: list[ISCSIPortal] | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chap_username = self.chap_username

        cluster_id = self.cluster_id

        created_at = self.created_at

        has_chap_secret = self.has_chap_secret

        id = self.id

        iqn = self.iqn

        name = self.name

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        other_nodes = self.other_nodes

        portals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.portals, Unset):
            portals = []
            for portals_item_data in self.portals:
                portals_item = portals_item_data.to_dict()
                portals.append(portals_item)

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chap_username is not UNSET:
            field_dict["chap_username"] = chap_username
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if has_chap_secret is not UNSET:
            field_dict["has_chap_secret"] = has_chap_secret
        if id is not UNSET:
            field_dict["id"] = id
        if iqn is not UNSET:
            field_dict["iqn"] = iqn
        if name is not UNSET:
            field_dict["name"] = name
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if portals is not UNSET:
            field_dict["portals"] = portals
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.iscsi_portal import ISCSIPortal
        from ..models.iscsi_target_node import ISCSITargetNode

        d = dict(src_dict)
        chap_username = d.pop("chap_username", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        has_chap_secret = d.pop("has_chap_secret", UNSET)

        id = d.pop("id", UNSET)

        iqn = d.pop("iqn", UNSET)

        name = d.pop("name", UNSET)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[ISCSITargetNode] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = ISCSITargetNode.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        other_nodes = d.pop("other_nodes", UNSET)

        _portals = d.pop("portals", UNSET)
        portals: list[ISCSIPortal] | Unset = UNSET
        if _portals is not UNSET:
            portals = []
            for portals_item_data in _portals:
                portals_item = ISCSIPortal.from_dict(portals_item_data)

                portals.append(portals_item)

        updated_at = d.pop("updated_at", UNSET)

        iscsi_target = cls(
            chap_username=chap_username,
            cluster_id=cluster_id,
            created_at=created_at,
            has_chap_secret=has_chap_secret,
            id=id,
            iqn=iqn,
            name=name,
            nodes=nodes,
            other_nodes=other_nodes,
            portals=portals,
            updated_at=updated_at,
        )

        iscsi_target.additional_properties = d
        return iscsi_target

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
