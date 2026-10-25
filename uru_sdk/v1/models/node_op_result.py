from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeOpResult")


@_attrs_define
class NodeOpResult:
    """
    Attributes:
        error (str | Unset): Set only when OK is false.
        hostname (str | Unset): The node's hostname, for display.
        node_id (str | Unset): The UUID of the node.
        ok (bool | Unset): True when the node applied the change.
    """

    error: str | Unset = UNSET
    hostname: str | Unset = UNSET
    node_id: str | Unset = UNSET
    ok: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        hostname = self.hostname

        node_id = self.node_id

        ok = self.ok

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if ok is not UNSET:
            field_dict["ok"] = ok

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = d.pop("error", UNSET)

        hostname = d.pop("hostname", UNSET)

        node_id = d.pop("node_id", UNSET)

        ok = d.pop("ok", UNSET)

        node_op_result = cls(
            error=error,
            hostname=hostname,
            node_id=node_id,
            ok=ok,
        )

        node_op_result.additional_properties = d
        return node_op_result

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
