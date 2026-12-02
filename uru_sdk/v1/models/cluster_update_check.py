from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cluster_update_check_node import ClusterUpdateCheckNode
    from ..models.update_release_type_0 import UpdateReleaseType0


T = TypeVar("T", bound="ClusterUpdateCheck")


@_attrs_define
class ClusterUpdateCheck:
    """
    Attributes:
        nodes (list[ClusterUpdateCheckNode] | Unset): The nodes the update would take, in the order it takes them.
        refusals (list[str] | Unset): Why the update cannot start now, one sentence each. Empty when it can.
        release (None | Unset | UpdateReleaseType0): The release the update would install: the one asked for, or else
            the newest this control plane may install above the cluster's oldest node. Null when every node is already on
            it.
        up_to_date (int | Unset): How many nodes of the cluster already run the release or a newer build, which the
            update leaves alone.
    """

    nodes: list[ClusterUpdateCheckNode] | Unset = UNSET
    refusals: list[str] | Unset = UNSET
    release: None | Unset | UpdateReleaseType0 = UNSET
    up_to_date: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_release_type_0 import UpdateReleaseType0

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        refusals: list[str] | Unset = UNSET
        if not isinstance(self.refusals, Unset):
            refusals = self.refusals

        release: dict[str, Any] | None | Unset
        if isinstance(self.release, Unset):
            release = UNSET
        elif isinstance(self.release, UpdateReleaseType0):
            release = self.release.to_dict()
        else:
            release = self.release

        up_to_date = self.up_to_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if refusals is not UNSET:
            field_dict["refusals"] = refusals
        if release is not UNSET:
            field_dict["release"] = release
        if up_to_date is not UNSET:
            field_dict["up_to_date"] = up_to_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cluster_update_check_node import ClusterUpdateCheckNode
        from ..models.update_release_type_0 import UpdateReleaseType0

        d = dict(src_dict)
        _nodes = d.pop("nodes", UNSET)
        nodes: list[ClusterUpdateCheckNode] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = ClusterUpdateCheckNode.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        refusals = cast(list[str], d.pop("refusals", UNSET))

        def _parse_release(data: object) -> None | Unset | UpdateReleaseType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_update_release_type_0 = UpdateReleaseType0.from_dict(data)

                return componentsschemas_update_release_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateReleaseType0, data)

        release = _parse_release(d.pop("release", UNSET))

        up_to_date = d.pop("up_to_date", UNSET)

        cluster_update_check = cls(
            nodes=nodes,
            refusals=refusals,
            release=release,
            up_to_date=up_to_date,
        )

        cluster_update_check.additional_properties = d
        return cluster_update_check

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
