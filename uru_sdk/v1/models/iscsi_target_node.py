from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ISCSITargetNode")


@_attrs_define
class ISCSITargetNode:
    """
    Attributes:
        errors (list[str] | Unset): Why sessions the node should hold to the target are not logged in, each reason once,
            and first, when the node's iSCSI failed as a whole, why. Empty when nothing is wrong.
        expected (int | Unset): Counts the target's portals on the storage paths the node can use, which is how many
            sessions it should have.
        hostname (str | Unset): The node's hostname, for display.
        logged_in (int | Unset): Counts the node's logged-in sessions to the target.
        node_id (str | Unset): The UUID of the node.
    """

    errors: list[str] | Unset = UNSET
    expected: int | Unset = UNSET
    hostname: str | Unset = UNSET
    logged_in: int | Unset = UNSET
    node_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        errors: list[str] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors

        expected = self.expected

        hostname = self.hostname

        logged_in = self.logged_in

        node_id = self.node_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if errors is not UNSET:
            field_dict["errors"] = errors
        if expected is not UNSET:
            field_dict["expected"] = expected
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if logged_in is not UNSET:
            field_dict["logged_in"] = logged_in
        if node_id is not UNSET:
            field_dict["node_id"] = node_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        errors = cast(list[str], d.pop("errors", UNSET))

        expected = d.pop("expected", UNSET)

        hostname = d.pop("hostname", UNSET)

        logged_in = d.pop("logged_in", UNSET)

        node_id = d.pop("node_id", UNSET)

        iscsi_target_node = cls(
            errors=errors,
            expected=expected,
            hostname=hostname,
            logged_in=logged_in,
            node_id=node_id,
        )

        iscsi_target_node.additional_properties = d
        return iscsi_target_node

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
