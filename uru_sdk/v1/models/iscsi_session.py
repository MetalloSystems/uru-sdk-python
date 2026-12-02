from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.iscsi_session_disk import ISCSISessionDisk


T = TypeVar("T", bound="ISCSISession")


@_attrs_define
class ISCSISession:
    """
    Attributes:
        disks (list[ISCSISessionDisk] | Unset): The disks the target's LUNs show as over this session, one per LUN,
            empty before they are scanned.
        error (str | Unset): Why the node's last login to a not_logged_in session failed, with what the initiator said.
            Omitted before the node tried, and for every other state.
        path (int | Unset): The storage path the session rides, 0 when it is on none.
        portal (str | Unset): "<address>:<port>".
        state (str | Unset): The initiator's state for the session, in lower case. The usual values are logged_in,
            failed (reconnecting) and free, and not_logged_in for a session the node should hold and does not. The initiator
            can report others, which are passed on as it names them.
        target_id (str | Unset): The UUID of the cluster's target with that IQN. Empty for a session to a target the
            cluster no longer has.
        target_iqn (str | Unset): The iSCSI qualified name of the target the session is to.
        target_name (str | Unset): The name of that target. Empty when target_id is.
        updated_at (str | Unset): When the node last reported a change to this session.
    """

    disks: list[ISCSISessionDisk] | Unset = UNSET
    error: str | Unset = UNSET
    path: int | Unset = UNSET
    portal: str | Unset = UNSET
    state: str | Unset = UNSET
    target_id: str | Unset = UNSET
    target_iqn: str | Unset = UNSET
    target_name: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        disks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disks, Unset):
            disks = []
            for disks_item_data in self.disks:
                disks_item = disks_item_data.to_dict()
                disks.append(disks_item)

        error = self.error

        path = self.path

        portal = self.portal

        state = self.state

        target_id = self.target_id

        target_iqn = self.target_iqn

        target_name = self.target_name

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if disks is not UNSET:
            field_dict["disks"] = disks
        if error is not UNSET:
            field_dict["error"] = error
        if path is not UNSET:
            field_dict["path"] = path
        if portal is not UNSET:
            field_dict["portal"] = portal
        if state is not UNSET:
            field_dict["state"] = state
        if target_id is not UNSET:
            field_dict["target_id"] = target_id
        if target_iqn is not UNSET:
            field_dict["target_iqn"] = target_iqn
        if target_name is not UNSET:
            field_dict["target_name"] = target_name
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.iscsi_session_disk import ISCSISessionDisk

        d = dict(src_dict)
        _disks = d.pop("disks", UNSET)
        disks: list[ISCSISessionDisk] | Unset = UNSET
        if _disks is not UNSET:
            disks = []
            for disks_item_data in _disks:
                disks_item = ISCSISessionDisk.from_dict(disks_item_data)

                disks.append(disks_item)

        error = d.pop("error", UNSET)

        path = d.pop("path", UNSET)

        portal = d.pop("portal", UNSET)

        state = d.pop("state", UNSET)

        target_id = d.pop("target_id", UNSET)

        target_iqn = d.pop("target_iqn", UNSET)

        target_name = d.pop("target_name", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        iscsi_session = cls(
            disks=disks,
            error=error,
            path=path,
            portal=portal,
            state=state,
            target_id=target_id,
            target_iqn=target_iqn,
            target_name=target_name,
            updated_at=updated_at,
        )

        iscsi_session.additional_properties = d
        return iscsi_session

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
