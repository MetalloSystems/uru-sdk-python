from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_cluster_settings_request_tools_update import UpdateClusterSettingsRequestToolsUpdate
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.balancer_settings import BalancerSettings
    from ..models.ha_settings_update import HASettingsUpdate


T = TypeVar("T", bound="UpdateClusterSettingsRequest")


@_attrs_define
class UpdateClusterSettingsRequest:
    """
    Attributes:
        balancer (BalancerSettings | Unset): The workload-balancing policy to set.
        cpu_baseline (str | Unset): The CPU the cluster's vms boot with: host, or the model of a CPU baseline every node
            of the cluster runs (409 when one does not). Empty keeps the cluster's setting. Example: EPYC-Rome.
        ha (HASettingsUpdate | Unset): The high-availability policy to set.
        host_memory_reserve_mb (int | Unset): The memory in MiB to hold back on every node for the hypervisor itself, 0
            to 1048576.
        tools_update (UpdateClusterSettingsRequestToolsUpdate | Unset): How Uru Tools in the cluster's vms get their
            node's build. Empty keeps the cluster's setting.
    """

    balancer: BalancerSettings | Unset = UNSET
    cpu_baseline: str | Unset = UNSET
    ha: HASettingsUpdate | Unset = UNSET
    host_memory_reserve_mb: int | Unset = UNSET
    tools_update: UpdateClusterSettingsRequestToolsUpdate | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balancer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.balancer, Unset):
            balancer = self.balancer.to_dict()

        cpu_baseline = self.cpu_baseline

        ha: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ha, Unset):
            ha = self.ha.to_dict()

        host_memory_reserve_mb = self.host_memory_reserve_mb

        tools_update: str | Unset = UNSET
        if not isinstance(self.tools_update, Unset):
            tools_update = self.tools_update.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if balancer is not UNSET:
            field_dict["balancer"] = balancer
        if cpu_baseline is not UNSET:
            field_dict["cpu_baseline"] = cpu_baseline
        if ha is not UNSET:
            field_dict["ha"] = ha
        if host_memory_reserve_mb is not UNSET:
            field_dict["host_memory_reserve_mb"] = host_memory_reserve_mb
        if tools_update is not UNSET:
            field_dict["tools_update"] = tools_update

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.balancer_settings import BalancerSettings
        from ..models.ha_settings_update import HASettingsUpdate

        d = dict(src_dict)
        _balancer = d.pop("balancer", UNSET)
        balancer: BalancerSettings | Unset
        if isinstance(_balancer, Unset):
            balancer = UNSET
        else:
            balancer = BalancerSettings.from_dict(_balancer)

        cpu_baseline = d.pop("cpu_baseline", UNSET)

        _ha = d.pop("ha", UNSET)
        ha: HASettingsUpdate | Unset
        if isinstance(_ha, Unset):
            ha = UNSET
        else:
            ha = HASettingsUpdate.from_dict(_ha)

        host_memory_reserve_mb = d.pop("host_memory_reserve_mb", UNSET)

        _tools_update = d.pop("tools_update", UNSET)
        tools_update: UpdateClusterSettingsRequestToolsUpdate | Unset
        if isinstance(_tools_update, Unset):
            tools_update = UNSET
        else:
            tools_update = UpdateClusterSettingsRequestToolsUpdate(_tools_update)

        update_cluster_settings_request = cls(
            balancer=balancer,
            cpu_baseline=cpu_baseline,
            ha=ha,
            host_memory_reserve_mb=host_memory_reserve_mb,
            tools_update=tools_update,
        )

        update_cluster_settings_request.additional_properties = d
        return update_cluster_settings_request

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
