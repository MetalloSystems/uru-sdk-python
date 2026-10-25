from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.datastore_node_state import DatastoreNodeState
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatastoreNode")


@_attrs_define
class DatastoreNode:
    """
    Attributes:
        hostname (str | Unset): The node's hostname, for display.
        node_id (str | Unset): The UUID of the node.
        state (DatastoreNodeState | Unset): Mounted, unmounted (the node reports it cannot serve it), no_lun (the node
            has no iSCSI session reaching a SAN datastore's LUN, so it cannot start it), offline (the node is, so what it
            last reported no longer holds), unreported (the node has not reported it yet) or lost (the node lost a SAN
            datastore's storage: its vms there are restarted elsewhere, and the node starts it again once a path to its LUN
            is back).
    """

    hostname: str | Unset = UNSET
    node_id: str | Unset = UNSET
    state: DatastoreNodeState | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hostname = self.hostname

        node_id = self.node_id

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hostname = d.pop("hostname", UNSET)

        node_id = d.pop("node_id", UNSET)

        _state = d.pop("state", UNSET)
        state: DatastoreNodeState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = DatastoreNodeState(_state)

        datastore_node = cls(
            hostname=hostname,
            node_id=node_id,
            state=state,
        )

        datastore_node.additional_properties = d
        return datastore_node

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
