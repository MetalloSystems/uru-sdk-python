from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cluster_update_node_maintenance_state import ClusterUpdateNodeMaintenanceState
from ..models.cluster_update_node_outcome import ClusterUpdateNodeOutcome
from ..models.cluster_update_node_status import ClusterUpdateNodeStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ClusterUpdateNode")


@_attrs_define
class ClusterUpdateNode:
    """
    Attributes:
        current (bool | Unset): Set on the node the update is working on now.
        hostname (str | Unset): The node's hostname.
        image_build (int | Unset): The build number of the image the node runs.
        image_version (str | Unset): The release label of the image the node runs.
        keep_maintenance (bool | Unset): The node was in maintenance before the update reached it, so the update leaves
            it there.
        maintenance_state (ClusterUpdateNodeMaintenanceState | Unset): Where the node is in the maintenance and update
            flow, as on the node.
        node_id (str | Unset): The UUID of the node.
        outcome (ClusterUpdateNodeOutcome | Unset): pending: not done yet. updated: on the release, back in service
            unless it was in maintenance before. skipped: left on its build by an operator.
        status (ClusterUpdateNodeStatus | Unset): The node's liveness: online or offline.
    """

    current: bool | Unset = UNSET
    hostname: str | Unset = UNSET
    image_build: int | Unset = UNSET
    image_version: str | Unset = UNSET
    keep_maintenance: bool | Unset = UNSET
    maintenance_state: ClusterUpdateNodeMaintenanceState | Unset = UNSET
    node_id: str | Unset = UNSET
    outcome: ClusterUpdateNodeOutcome | Unset = UNSET
    status: ClusterUpdateNodeStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        current = self.current

        hostname = self.hostname

        image_build = self.image_build

        image_version = self.image_version

        keep_maintenance = self.keep_maintenance

        maintenance_state: str | Unset = UNSET
        if not isinstance(self.maintenance_state, Unset):
            maintenance_state = self.maintenance_state.value

        node_id = self.node_id

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if current is not UNSET:
            field_dict["current"] = current
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if image_build is not UNSET:
            field_dict["image_build"] = image_build
        if image_version is not UNSET:
            field_dict["image_version"] = image_version
        if keep_maintenance is not UNSET:
            field_dict["keep_maintenance"] = keep_maintenance
        if maintenance_state is not UNSET:
            field_dict["maintenance_state"] = maintenance_state
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        current = d.pop("current", UNSET)

        hostname = d.pop("hostname", UNSET)

        image_build = d.pop("image_build", UNSET)

        image_version = d.pop("image_version", UNSET)

        keep_maintenance = d.pop("keep_maintenance", UNSET)

        _maintenance_state = d.pop("maintenance_state", UNSET)
        maintenance_state: ClusterUpdateNodeMaintenanceState | Unset
        if isinstance(_maintenance_state, Unset):
            maintenance_state = UNSET
        else:
            maintenance_state = ClusterUpdateNodeMaintenanceState(_maintenance_state)

        node_id = d.pop("node_id", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: ClusterUpdateNodeOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = ClusterUpdateNodeOutcome(_outcome)

        _status = d.pop("status", UNSET)
        status: ClusterUpdateNodeStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ClusterUpdateNodeStatus(_status)

        cluster_update_node = cls(
            current=current,
            hostname=hostname,
            image_build=image_build,
            image_version=image_version,
            keep_maintenance=keep_maintenance,
            maintenance_state=maintenance_state,
            node_id=node_id,
            outcome=outcome,
            status=status,
        )

        cluster_update_node.additional_properties = d
        return cluster_update_node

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
