from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.iscsi_session import ISCSISession


T = TypeVar("T", bound="NodeISCSI")


@_attrs_define
class NodeISCSI:
    """
    Attributes:
        error (str | Unset): Why the node's iSCSI failed as a whole, as it last reported: it could not read its sessions
            (which are then the ones it last reported), or its last sync failed. Omitted when nothing is wrong.
        initiator_name (str | Unset): Iqn.2026-10.systems.metallo:uru:<node-id>, one per node and shared by both storage
            paths.
        node_id (str | Unset): The UUID of the node.
        sessions (list[ISCSISession] | Unset): The node's iSCSI sessions as it last reported them: each one it holds,
            and each one it should hold and does not, in state not_logged_in.
    """

    error: str | Unset = UNSET
    initiator_name: str | Unset = UNSET
    node_id: str | Unset = UNSET
    sessions: list[ISCSISession] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        initiator_name = self.initiator_name

        node_id = self.node_id

        sessions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sessions, Unset):
            sessions = []
            for sessions_item_data in self.sessions:
                sessions_item = sessions_item_data.to_dict()
                sessions.append(sessions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if initiator_name is not UNSET:
            field_dict["initiator_name"] = initiator_name
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if sessions is not UNSET:
            field_dict["sessions"] = sessions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.iscsi_session import ISCSISession

        d = dict(src_dict)
        error = d.pop("error", UNSET)

        initiator_name = d.pop("initiator_name", UNSET)

        node_id = d.pop("node_id", UNSET)

        _sessions = d.pop("sessions", UNSET)
        sessions: list[ISCSISession] | Unset = UNSET
        if _sessions is not UNSET:
            sessions = []
            for sessions_item_data in _sessions:
                sessions_item = ISCSISession.from_dict(sessions_item_data)

                sessions.append(sessions_item)

        node_iscsi = cls(
            error=error,
            initiator_name=initiator_name,
            node_id=node_id,
            sessions=sessions,
        )

        node_iscsi.additional_properties = d
        return node_iscsi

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
