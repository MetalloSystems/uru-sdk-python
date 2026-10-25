from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_tep_info_state import NodeTEPInfoState
from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeTEPInfo")


@_attrs_define
class NodeTEPInfo:
    """
    Attributes:
        encap_active (bool | Unset): True when the encap IP is the TEP's address.
        encap_ip (str | Unset): The address the node's overlay tunnels leave from, as the node reports it; encap_active
            is whether it is the TEP's.
        hostname (str | Unset): The node's hostname, for display.
        ip_address (str | Unset): The TEP address in CIDR form: the pool allocation, or what the node reports under
            DHCP.
        mtu (int | Unset): The MTU of the interface holding the encap IP (the node's tunnel_mtu when not live); 0 when
            unknown.
        node_id (str | Unset): The UUID of the node.
        port_name (str | Unset): The TEP interface, "tep-<12hex>"; empty for Management.
        state (NodeTEPInfoState | Unset): "management" (tunnels from the mgmt IP), "active" (the TEP is up and holds the
            encap IP), "pending" (saved, not yet applied), "not_attached" (the node is not bound to the transport uplink, so
            it keeps its mgmt TEP), "failed" or "unreachable".
        warning (str | Unset): The underlay MTU or routing warning for the node, e.g. "tunnels to it need a routed path
            between TEP subnets".
    """

    encap_active: bool | Unset = UNSET
    encap_ip: str | Unset = UNSET
    hostname: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    mtu: int | Unset = UNSET
    node_id: str | Unset = UNSET
    port_name: str | Unset = UNSET
    state: NodeTEPInfoState | Unset = UNSET
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        encap_active = self.encap_active

        encap_ip = self.encap_ip

        hostname = self.hostname

        ip_address = self.ip_address

        mtu = self.mtu

        node_id = self.node_id

        port_name = self.port_name

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        warning = self.warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if encap_active is not UNSET:
            field_dict["encap_active"] = encap_active
        if encap_ip is not UNSET:
            field_dict["encap_ip"] = encap_ip
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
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
        encap_active = d.pop("encap_active", UNSET)

        encap_ip = d.pop("encap_ip", UNSET)

        hostname = d.pop("hostname", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        mtu = d.pop("mtu", UNSET)

        node_id = d.pop("node_id", UNSET)

        port_name = d.pop("port_name", UNSET)

        _state = d.pop("state", UNSET)
        state: NodeTEPInfoState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = NodeTEPInfoState(_state)

        warning = d.pop("warning", UNSET)

        node_tep_info = cls(
            encap_active=encap_active,
            encap_ip=encap_ip,
            hostname=hostname,
            ip_address=ip_address,
            mtu=mtu,
            node_id=node_id,
            port_name=port_name,
            state=state,
            warning=warning,
        )

        node_tep_info.additional_properties = d
        return node_tep_info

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
