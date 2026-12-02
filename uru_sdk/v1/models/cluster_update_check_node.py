from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cluster_update_check_node_maintenance_state import ClusterUpdateCheckNodeMaintenanceState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evacuation_check_type_0 import EvacuationCheckType0


T = TypeVar("T", bound="ClusterUpdateCheckNode")


@_attrs_define
class ClusterUpdateCheckNode:
    """
    Attributes:
        evacuation (EvacuationCheckType0 | None | Unset): What would keep the node's evacuation from finishing, where
            the update would pause until the operator deals with it. Null for a node already evacuated.
        hostname (str | Unset): The node's hostname.
        image_build (int | Unset): The build number of the image the node runs.
        image_version (str | Unset): The release label of the image the node runs.
        maintenance_state (ClusterUpdateCheckNodeMaintenanceState | Unset): Where the node is in the maintenance and
            update flow, as on the node.
        node_id (str | Unset): The UUID of the node.
    """

    evacuation: EvacuationCheckType0 | None | Unset = UNSET
    hostname: str | Unset = UNSET
    image_build: int | Unset = UNSET
    image_version: str | Unset = UNSET
    maintenance_state: ClusterUpdateCheckNodeMaintenanceState | Unset = UNSET
    node_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.evacuation_check_type_0 import EvacuationCheckType0

        evacuation: dict[str, Any] | None | Unset
        if isinstance(self.evacuation, Unset):
            evacuation = UNSET
        elif isinstance(self.evacuation, EvacuationCheckType0):
            evacuation = self.evacuation.to_dict()
        else:
            evacuation = self.evacuation

        hostname = self.hostname

        image_build = self.image_build

        image_version = self.image_version

        maintenance_state: str | Unset = UNSET
        if not isinstance(self.maintenance_state, Unset):
            maintenance_state = self.maintenance_state.value

        node_id = self.node_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if evacuation is not UNSET:
            field_dict["evacuation"] = evacuation
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if image_build is not UNSET:
            field_dict["image_build"] = image_build
        if image_version is not UNSET:
            field_dict["image_version"] = image_version
        if maintenance_state is not UNSET:
            field_dict["maintenance_state"] = maintenance_state
        if node_id is not UNSET:
            field_dict["node_id"] = node_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evacuation_check_type_0 import EvacuationCheckType0

        d = dict(src_dict)

        def _parse_evacuation(data: object) -> EvacuationCheckType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_evacuation_check_type_0 = EvacuationCheckType0.from_dict(data)

                return componentsschemas_evacuation_check_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvacuationCheckType0 | None | Unset, data)

        evacuation = _parse_evacuation(d.pop("evacuation", UNSET))

        hostname = d.pop("hostname", UNSET)

        image_build = d.pop("image_build", UNSET)

        image_version = d.pop("image_version", UNSET)

        _maintenance_state = d.pop("maintenance_state", UNSET)
        maintenance_state: ClusterUpdateCheckNodeMaintenanceState | Unset
        if isinstance(_maintenance_state, Unset):
            maintenance_state = UNSET
        else:
            maintenance_state = ClusterUpdateCheckNodeMaintenanceState(_maintenance_state)

        node_id = d.pop("node_id", UNSET)

        cluster_update_check_node = cls(
            evacuation=evacuation,
            hostname=hostname,
            image_build=image_build,
            image_version=image_version,
            maintenance_state=maintenance_state,
            node_id=node_id,
        )

        cluster_update_check_node.additional_properties = d
        return cluster_update_check_node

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
