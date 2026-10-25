from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pool_stats_health import PoolStatsHealth
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pool_disk import PoolDisk


T = TypeVar("T", bound="PoolStats")


@_attrs_define
class PoolStats:
    """
    Attributes:
        allocation_bytes (int | Unset): The space in use, in bytes.
        available_bytes (int | Unset): The free space, in bytes.
        capacity_bytes (int | Unset): The datastore's total size in bytes.
        disks (list[PoolDisk] | Unset): An lvmthin datastore's disks as its node reports them, a missing one included.
            lvmthin only.
        health (PoolStatsHealth | Unset): An lvmthin datastore's: ok, degraded (a disk is missing or failed, and the
            data is still served), resyncing, or failed.
        metadata_used_percent (float | Unset): How full an lvmthin datastore's metadata is. lvmthin only.
        provisioned_bytes (int | Unset): What an lvmthin datastore's disks could grow to, which may exceed its capacity.
            lvmthin only.
        sync_percent (float | Unset): The slowest RAID resync's progress while Health is resyncing. lvmthin only.
    """

    allocation_bytes: int | Unset = UNSET
    available_bytes: int | Unset = UNSET
    capacity_bytes: int | Unset = UNSET
    disks: list[PoolDisk] | Unset = UNSET
    health: PoolStatsHealth | Unset = UNSET
    metadata_used_percent: float | Unset = UNSET
    provisioned_bytes: int | Unset = UNSET
    sync_percent: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allocation_bytes = self.allocation_bytes

        available_bytes = self.available_bytes

        capacity_bytes = self.capacity_bytes

        disks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disks, Unset):
            disks = []
            for disks_item_data in self.disks:
                disks_item = disks_item_data.to_dict()
                disks.append(disks_item)

        health: str | Unset = UNSET
        if not isinstance(self.health, Unset):
            health = self.health.value

        metadata_used_percent = self.metadata_used_percent

        provisioned_bytes = self.provisioned_bytes

        sync_percent = self.sync_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allocation_bytes is not UNSET:
            field_dict["allocation_bytes"] = allocation_bytes
        if available_bytes is not UNSET:
            field_dict["available_bytes"] = available_bytes
        if capacity_bytes is not UNSET:
            field_dict["capacity_bytes"] = capacity_bytes
        if disks is not UNSET:
            field_dict["disks"] = disks
        if health is not UNSET:
            field_dict["health"] = health
        if metadata_used_percent is not UNSET:
            field_dict["metadata_used_percent"] = metadata_used_percent
        if provisioned_bytes is not UNSET:
            field_dict["provisioned_bytes"] = provisioned_bytes
        if sync_percent is not UNSET:
            field_dict["sync_percent"] = sync_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pool_disk import PoolDisk

        d = dict(src_dict)
        allocation_bytes = d.pop("allocation_bytes", UNSET)

        available_bytes = d.pop("available_bytes", UNSET)

        capacity_bytes = d.pop("capacity_bytes", UNSET)

        _disks = d.pop("disks", UNSET)
        disks: list[PoolDisk] | Unset = UNSET
        if _disks is not UNSET:
            disks = []
            for disks_item_data in _disks:
                disks_item = PoolDisk.from_dict(disks_item_data)

                disks.append(disks_item)

        _health = d.pop("health", UNSET)
        health: PoolStatsHealth | Unset
        if isinstance(_health, Unset):
            health = UNSET
        else:
            health = PoolStatsHealth(_health)

        metadata_used_percent = d.pop("metadata_used_percent", UNSET)

        provisioned_bytes = d.pop("provisioned_bytes", UNSET)

        sync_percent = d.pop("sync_percent", UNSET)

        pool_stats = cls(
            allocation_bytes=allocation_bytes,
            available_bytes=available_bytes,
            capacity_bytes=capacity_bytes,
            disks=disks,
            health=health,
            metadata_used_percent=metadata_used_percent,
            provisioned_bytes=provisioned_bytes,
            sync_percent=sync_percent,
        )

        pool_stats.additional_properties = d
        return pool_stats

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
