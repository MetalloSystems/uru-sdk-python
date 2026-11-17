from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cluster_settings_tools_update import ClusterSettingsToolsUpdate
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.balancer_settings import BalancerSettings
    from ..models.ha_settings import HASettings
    from ..models.licensed_features import LicensedFeatures


T = TypeVar("T", bound="ClusterSettings")


@_attrs_define
class ClusterSettings:
    """
    Attributes:
        balancer (BalancerSettings | Unset): The workload-balancing policy to set.
        cluster_id (str | Unset): The UUID of the cluster these settings belong to.
        cpu_baseline (str | Unset): The CPU the cluster's vms boot with: host (each vm gets its node's own CPU, the
            default) or the model of one of the cluster's CPU baselines (GET /clusters/{id}/cpu-baselines), which every node
            of the cluster runs, so vms live-migrate between nodes of different CPUs. A vm takes it when it next starts from
            off. Example: EPYC-Rome.
        ha (HASettings | Unset): The cluster's high-availability policy: whether and how vms of a failed node are
            restarted on other nodes.
        host_memory_reserve_mb (int | Unset): The memory in MiB held back on every node for the hypervisor itself.
            Placement and admission control count only what is left. 0 to 1048576, default 2048.
        licensed (LicensedFeatures | Unset): Reports which halves the installed license allows enabling or
            reconfiguring. Read-only.
        tools_update (ClusterSettingsToolsUpdate | Unset): How Uru Tools in the cluster's vms get their node's build:
            off (only from the Uru Tools disc), manual (an operator updates a vm's tools, the default) or automatic (each
            node updates older tools that can update themselves on its own, a few at a time).
        updated_at (str | Unset): When these settings were last changed.
    """

    balancer: BalancerSettings | Unset = UNSET
    cluster_id: str | Unset = UNSET
    cpu_baseline: str | Unset = UNSET
    ha: HASettings | Unset = UNSET
    host_memory_reserve_mb: int | Unset = UNSET
    licensed: LicensedFeatures | Unset = UNSET
    tools_update: ClusterSettingsToolsUpdate | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balancer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.balancer, Unset):
            balancer = self.balancer.to_dict()

        cluster_id = self.cluster_id

        cpu_baseline = self.cpu_baseline

        ha: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ha, Unset):
            ha = self.ha.to_dict()

        host_memory_reserve_mb = self.host_memory_reserve_mb

        licensed: dict[str, Any] | Unset = UNSET
        if not isinstance(self.licensed, Unset):
            licensed = self.licensed.to_dict()

        tools_update: str | Unset = UNSET
        if not isinstance(self.tools_update, Unset):
            tools_update = self.tools_update.value

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if balancer is not UNSET:
            field_dict["balancer"] = balancer
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cpu_baseline is not UNSET:
            field_dict["cpu_baseline"] = cpu_baseline
        if ha is not UNSET:
            field_dict["ha"] = ha
        if host_memory_reserve_mb is not UNSET:
            field_dict["host_memory_reserve_mb"] = host_memory_reserve_mb
        if licensed is not UNSET:
            field_dict["licensed"] = licensed
        if tools_update is not UNSET:
            field_dict["tools_update"] = tools_update
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.balancer_settings import BalancerSettings
        from ..models.ha_settings import HASettings
        from ..models.licensed_features import LicensedFeatures

        d = dict(src_dict)
        _balancer = d.pop("balancer", UNSET)
        balancer: BalancerSettings | Unset
        if isinstance(_balancer, Unset):
            balancer = UNSET
        else:
            balancer = BalancerSettings.from_dict(_balancer)

        cluster_id = d.pop("cluster_id", UNSET)

        cpu_baseline = d.pop("cpu_baseline", UNSET)

        _ha = d.pop("ha", UNSET)
        ha: HASettings | Unset
        if isinstance(_ha, Unset):
            ha = UNSET
        else:
            ha = HASettings.from_dict(_ha)

        host_memory_reserve_mb = d.pop("host_memory_reserve_mb", UNSET)

        _licensed = d.pop("licensed", UNSET)
        licensed: LicensedFeatures | Unset
        if isinstance(_licensed, Unset):
            licensed = UNSET
        else:
            licensed = LicensedFeatures.from_dict(_licensed)

        _tools_update = d.pop("tools_update", UNSET)
        tools_update: ClusterSettingsToolsUpdate | Unset
        if isinstance(_tools_update, Unset):
            tools_update = UNSET
        else:
            tools_update = ClusterSettingsToolsUpdate(_tools_update)

        updated_at = d.pop("updated_at", UNSET)

        cluster_settings = cls(
            balancer=balancer,
            cluster_id=cluster_id,
            cpu_baseline=cpu_baseline,
            ha=ha,
            host_memory_reserve_mb=host_memory_reserve_mb,
            licensed=licensed,
            tools_update=tools_update,
            updated_at=updated_at,
        )

        cluster_settings.additional_properties = d
        return cluster_settings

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
