from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_storage_port_info_state import NodeStoragePortInfoState
from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeStoragePortInfo")


@_attrs_define
class NodeStoragePortInfo:
    """
    Attributes:
        hostname (str | Unset): The node's hostname, for display.
        ip_address (str | Unset): The port's address in CIDR form: the pool allocation, or what the node reports under
            DHCP.
        mtu (int | Unset): The port's MTU as the node reports it; 0 when unknown.
        node_id (str | Unset): The UUID of the node.
        path (int | Unset): The storage path, 1 or 2.
        port_name (str | Unset): The storage port; empty for Management.
        state (NodeStoragePortInfoState | Unset): "management" (iSCSI from the mgmt IP), "active" (the port is up with
            its address), "pending" (up, its DHCP lease still arriving), "not_attached" (the node is not bound to the path's
            uplink, so it has no port on this path), "failed" or "unreachable".
        warning (str | Unset): Explains a state that needs action, e.g. a node not attached to the path's uplink.
    """

    hostname: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    mtu: int | Unset = UNSET
    node_id: str | Unset = UNSET
    path: int | Unset = UNSET
    port_name: str | Unset = UNSET
    state: NodeStoragePortInfoState | Unset = UNSET
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hostname = self.hostname

        ip_address = self.ip_address

        mtu = self.mtu

        node_id = self.node_id

        path = self.path

        port_name = self.port_name

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        warning = self.warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if path is not UNSET:
            field_dict["path"] = path
        if port_name is not UNSET:
            field_dict["port_name"] = port_name
        if state is not UNSET:
            field_dict["state"] = state
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hostname = d.pop("hostname", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        mtu = d.pop("mtu", UNSET)

        node_id = d.pop("node_id", UNSET)

        path = d.pop("path", UNSET)

        port_name = d.pop("port_name", UNSET)

        _state = d.pop("state", UNSET)
        state: NodeStoragePortInfoState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = NodeStoragePortInfoState(_state)

        warning = d.pop("warning", UNSET)

        node_storage_port_info = cls(
            hostname=hostname,
            ip_address=ip_address,
            mtu=mtu,
            node_id=node_id,
            path=path,
            port_name=port_name,
            state=state,
            warning=warning,
        )

        node_storage_port_info.additional_properties = d
        return node_storage_port_info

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
