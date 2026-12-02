from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.uplink_info_lacp_rate import UplinkInfoLacpRate
from ..models.uplink_info_role import UplinkInfoRole
from ..models.uplink_info_teaming_mode import UplinkInfoTeamingMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="UplinkInfo")


@_attrs_define
class UplinkInfo:
    """The saved uplink: its identity, teaming and the networks and roles that use it.

    Attributes:
        bridge_name (str | Unset): The name of the bridge the uplink creates on every attached node. It is the same on
            all of them.
        built_in (bool | Unset): True for the platform's built-in uplink: it can be targeted like any other uplink, but
            has no node bindings to attach or detach and cannot be deleted.
        carries_storage (bool | Unset): Whether a path of some cluster's storage network rides this uplink: its nodes'
            storage ports live on its bridge.
        cluster_id (str | Unset): The cluster this uplink belongs to.
        lacp_rate (UplinkInfoLacpRate | Unset): How often the switch is asked to send LACP messages: "slow" (default) or
            "fast". Meaningful only for "lacp".
        name (str | Unset): The uplink's display name.
        network_count (int | Unset): The number of VLAN networks riding on this uplink that the caller reads.
        other_networks (bool | Unset): True when VLAN networks the caller may not read ride it too. They are never
            counted or named.
        physnet_name (str | Unset): The physical network name the uplink's VLAN networks are bridged onto, mapped to the
            bridge on every attached node. It is derived from bridge_name and never typed (an uplink from before the
            derivation keeps the name it was given); the built-in uplink has none.
        role (UplinkInfoRole | Unset): Derived for display from what the caller reads: "overlay" (the cluster's overlay
            transport), "vlan" (carries VLAN networks the caller reads), "both", or "" (neither).
        teaming_mode (UplinkInfoTeamingMode | Unset): How the uplink's nics on each node are teamed: "failover" (active-
            backup, the default), "load_balance" (source-MAC hashing) or "lacp" (needs a matching switch LAG and >= 2 nics
            on every node). One NIC is a plain port whatever the mode.
        uuid (str | Unset): The uplink's id.
    """

    bridge_name: str | Unset = UNSET
    built_in: bool | Unset = UNSET
    carries_storage: bool | Unset = UNSET
    cluster_id: str | Unset = UNSET
    lacp_rate: UplinkInfoLacpRate | Unset = UNSET
    name: str | Unset = UNSET
    network_count: int | Unset = UNSET
    other_networks: bool | Unset = UNSET
    physnet_name: str | Unset = UNSET
    role: UplinkInfoRole | Unset = UNSET
    teaming_mode: UplinkInfoTeamingMode | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bridge_name = self.bridge_name

        built_in = self.built_in

        carries_storage = self.carries_storage

        cluster_id = self.cluster_id

        lacp_rate: str | Unset = UNSET
        if not isinstance(self.lacp_rate, Unset):
            lacp_rate = self.lacp_rate.value

        name = self.name

        network_count = self.network_count

        other_networks = self.other_networks

        physnet_name = self.physnet_name

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        teaming_mode: str | Unset = UNSET
        if not isinstance(self.teaming_mode, Unset):
            teaming_mode = self.teaming_mode.value

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bridge_name is not UNSET:
            field_dict["bridge_name"] = bridge_name
        if built_in is not UNSET:
            field_dict["built_in"] = built_in
        if carries_storage is not UNSET:
            field_dict["carries_storage"] = carries_storage
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if lacp_rate is not UNSET:
            field_dict["lacp_rate"] = lacp_rate
        if name is not UNSET:
            field_dict["name"] = name
        if network_count is not UNSET:
            field_dict["network_count"] = network_count
        if other_networks is not UNSET:
            field_dict["other_networks"] = other_networks
        if physnet_name is not UNSET:
            field_dict["physnet_name"] = physnet_name
        if role is not UNSET:
            field_dict["role"] = role
        if teaming_mode is not UNSET:
            field_dict["teaming_mode"] = teaming_mode
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bridge_name = d.pop("bridge_name", UNSET)

        built_in = d.pop("built_in", UNSET)

        carries_storage = d.pop("carries_storage", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        _lacp_rate = d.pop("lacp_rate", UNSET)
        lacp_rate: UplinkInfoLacpRate | Unset
        if isinstance(_lacp_rate, Unset):
            lacp_rate = UNSET
        else:
            lacp_rate = UplinkInfoLacpRate(_lacp_rate)

        name = d.pop("name", UNSET)

        network_count = d.pop("network_count", UNSET)

        other_networks = d.pop("other_networks", UNSET)

        physnet_name = d.pop("physnet_name", UNSET)

        _role = d.pop("role", UNSET)
        role: UplinkInfoRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = UplinkInfoRole(_role)

        _teaming_mode = d.pop("teaming_mode", UNSET)
        teaming_mode: UplinkInfoTeamingMode | Unset
        if isinstance(_teaming_mode, Unset):
            teaming_mode = UNSET
        else:
            teaming_mode = UplinkInfoTeamingMode(_teaming_mode)

        uuid = d.pop("uuid", UNSET)

        uplink_info = cls(
            bridge_name=bridge_name,
            built_in=built_in,
            carries_storage=carries_storage,
            cluster_id=cluster_id,
            lacp_rate=lacp_rate,
            name=name,
            network_count=network_count,
            other_networks=other_networks,
            physnet_name=physnet_name,
            role=role,
            teaming_mode=teaming_mode,
            uuid=uuid,
        )

        uplink_info.additional_properties = d
        return uplink_info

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
