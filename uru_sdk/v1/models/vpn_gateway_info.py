from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vpn_gateway_info_state import VPNGatewayInfoState
from ..types import UNSET, Unset

T = TypeVar("T", bound="VPNGatewayInfo")


@_attrs_define
class VPNGatewayInfo:
    """The gateway itself.

    Attributes:
        appliance_build (str | Unset): The build the appliance runs; update_available is set when the node it runs on
            carries a newer one. With auto_upgrade on, the appliance is live-patched to it without a restart (Upgrading
            while that runs, upgrade_error when the last attempt failed); otherwise a restart of the appliance picks it up.
        auto_upgrade (bool | Unset): Whether the appliance is live-patched to a newer build without a restart. On by
            default.
        cluster_id (str | Unset): The UUID of the cluster the appliance runs in, one of the router's. Empty for a caller
            who cannot read that cluster.
        created_at (str | Unset): When the gateway was enabled.
        external_network_id (str | Unset): The UUID of the external network the appliance's public address is on. Empty
            for a caller who may not read that network.
        external_network_name (str | Unset): The name of that network. Empty for a caller who may not read it.
        failover_protected (bool | Unset): Whether HA would restart the appliance on another node if its node failed
            now: without it the appliance only comes back when its node does. failover_reason says why not, as a clause to
            follow "because", e.g. "HA is disabled for its cluster"; omitted when protected or not known.
        failover_reason (str | Unset): Why failover_protected is false, as a clause to follow "because". Omitted when
            protected or not known.
        kernel_update_pending (bool | Unset): Set when a live patch brought a new kernel the appliance runs only after
            its next restart.
        public_ip (str | Unset): The address peers dial, set from the moment the gateway is enabled so the remote side
            can be configured while it deploys.
        remote_access (bool | Unset): Whether the gateway takes remote-access clients.
        router_id (str | Unset): The UUID of the router this gateway belongs to.
        router_name (str | Unset): The name of that router.
        state (VPNGatewayInfoState | Unset): Deploying (the appliance is being created or has not reported yet),
            applying (it is applying the latest change), ready, degraded (it reported an error applying its config), down
            (its VM is not running) or deleting.
        state_detail (str | Unset): Why a gateway is not ready, when that is known.
        update_available (bool | Unset): True when the node the appliance runs on carries a newer appliance build than
            the one it runs.
        upgrade_error (str | Unset): Why the last live patch failed. Omitted when it did not.
        upgrading (bool | Unset): True while a live patch is running.
        uuid (str | Unset): The gateway's id.
    """

    appliance_build: str | Unset = UNSET
    auto_upgrade: bool | Unset = UNSET
    cluster_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    external_network_id: str | Unset = UNSET
    external_network_name: str | Unset = UNSET
    failover_protected: bool | Unset = UNSET
    failover_reason: str | Unset = UNSET
    kernel_update_pending: bool | Unset = UNSET
    public_ip: str | Unset = UNSET
    remote_access: bool | Unset = UNSET
    router_id: str | Unset = UNSET
    router_name: str | Unset = UNSET
    state: VPNGatewayInfoState | Unset = UNSET
    state_detail: str | Unset = UNSET
    update_available: bool | Unset = UNSET
    upgrade_error: str | Unset = UNSET
    upgrading: bool | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appliance_build = self.appliance_build

        auto_upgrade = self.auto_upgrade

        cluster_id = self.cluster_id

        created_at = self.created_at

        external_network_id = self.external_network_id

        external_network_name = self.external_network_name

        failover_protected = self.failover_protected

        failover_reason = self.failover_reason

        kernel_update_pending = self.kernel_update_pending

        public_ip = self.public_ip

        remote_access = self.remote_access

        router_id = self.router_id

        router_name = self.router_name

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        state_detail = self.state_detail

        update_available = self.update_available

        upgrade_error = self.upgrade_error

        upgrading = self.upgrading

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if appliance_build is not UNSET:
            field_dict["appliance_build"] = appliance_build
        if auto_upgrade is not UNSET:
            field_dict["auto_upgrade"] = auto_upgrade
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if external_network_id is not UNSET:
            field_dict["external_network_id"] = external_network_id
        if external_network_name is not UNSET:
            field_dict["external_network_name"] = external_network_name
        if failover_protected is not UNSET:
            field_dict["failover_protected"] = failover_protected
        if failover_reason is not UNSET:
            field_dict["failover_reason"] = failover_reason
        if kernel_update_pending is not UNSET:
            field_dict["kernel_update_pending"] = kernel_update_pending
        if public_ip is not UNSET:
            field_dict["public_ip"] = public_ip
        if remote_access is not UNSET:
            field_dict["remote_access"] = remote_access
        if router_id is not UNSET:
            field_dict["router_id"] = router_id
        if router_name is not UNSET:
            field_dict["router_name"] = router_name
        if state is not UNSET:
            field_dict["state"] = state
        if state_detail is not UNSET:
            field_dict["state_detail"] = state_detail
        if update_available is not UNSET:
            field_dict["update_available"] = update_available
        if upgrade_error is not UNSET:
            field_dict["upgrade_error"] = upgrade_error
        if upgrading is not UNSET:
            field_dict["upgrading"] = upgrading
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        appliance_build = d.pop("appliance_build", UNSET)

        auto_upgrade = d.pop("auto_upgrade", UNSET)

        cluster_id = d.pop("cluster_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        external_network_id = d.pop("external_network_id", UNSET)

        external_network_name = d.pop("external_network_name", UNSET)

        failover_protected = d.pop("failover_protected", UNSET)

        failover_reason = d.pop("failover_reason", UNSET)

        kernel_update_pending = d.pop("kernel_update_pending", UNSET)

        public_ip = d.pop("public_ip", UNSET)

        remote_access = d.pop("remote_access", UNSET)

        router_id = d.pop("router_id", UNSET)

        router_name = d.pop("router_name", UNSET)

        _state = d.pop("state", UNSET)
        state: VPNGatewayInfoState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = VPNGatewayInfoState(_state)

        state_detail = d.pop("state_detail", UNSET)

        update_available = d.pop("update_available", UNSET)

        upgrade_error = d.pop("upgrade_error", UNSET)

        upgrading = d.pop("upgrading", UNSET)

        uuid = d.pop("uuid", UNSET)

        vpn_gateway_info = cls(
            appliance_build=appliance_build,
            auto_upgrade=auto_upgrade,
            cluster_id=cluster_id,
            created_at=created_at,
            external_network_id=external_network_id,
            external_network_name=external_network_name,
            failover_protected=failover_protected,
            failover_reason=failover_reason,
            kernel_update_pending=kernel_update_pending,
            public_ip=public_ip,
            remote_access=remote_access,
            router_id=router_id,
            router_name=router_name,
            state=state,
            state_detail=state_detail,
            update_available=update_available,
            upgrade_error=upgrade_error,
            upgrading=upgrading,
            uuid=uuid,
        )

        vpn_gateway_info.additional_properties = d
        return vpn_gateway_info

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
