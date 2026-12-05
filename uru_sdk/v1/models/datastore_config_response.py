from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.datastore_config_response_raid_level import DatastoreConfigResponseRaidLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatastoreConfigResponse")


@_attrs_define
class DatastoreConfigResponse:
    """Holds the settings of a datastore that depend on its type. Secrets are never included.

    Attributes:
        ceph_username (str | Unset): The Ceph user the datastore connects as, for rbd. The secret is never returned.
        devices (list[str] | Unset): The node's disks an lvmthin datastore is built on, by the stable path the node's
            disk list reports.
        export (str | Unset): The path the NFS server exports, for nfs.
        global_lock (bool | Unset): Whether the volume group of a san datastore holds the cluster's LVM global lock. One
            of the cluster's SAN datastores always does.
        lun_wwid (str | Unset): The WWID of the LUN a san datastore is built on.
        monitors (list[str] | Unset): The addresses of the Ceph monitors, each as host:port, for rbd.
        path (str | Unset): The directory on each node that a dir datastore uses, set only on one made with a path of
            its own before paths were refused. Empty means its default directory.
        raid_level (DatastoreConfigResponseRaidLevel | Unset): How an lvmthin datastore spreads its data across devices:
            none (no redundancy), raid1, raid5, raid6 or raid10.
        rbd_pool (str | Unset): The name of the Ceph pool, for rbd.
        server (str | Unset): The host name or IP address of the NFS server, for nfs.
        target_iqns (list[str] | Unset): The iSCSI targets the LUN of a san datastore is reached through. A target in
            this list cannot be deleted while the datastore exists.
        thin_pool (str | Unset): The name of the thin pool the node built for an lvmthin datastore.
        vg_name (str | Unset): The name of the volume group the node built for an lvmthin or san datastore.
    """

    ceph_username: str | Unset = UNSET
    devices: list[str] | Unset = UNSET
    export: str | Unset = UNSET
    global_lock: bool | Unset = UNSET
    lun_wwid: str | Unset = UNSET
    monitors: list[str] | Unset = UNSET
    path: str | Unset = UNSET
    raid_level: DatastoreConfigResponseRaidLevel | Unset = UNSET
    rbd_pool: str | Unset = UNSET
    server: str | Unset = UNSET
    target_iqns: list[str] | Unset = UNSET
    thin_pool: str | Unset = UNSET
    vg_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ceph_username = self.ceph_username

        devices: list[str] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = self.devices

        export = self.export

        global_lock = self.global_lock

        lun_wwid = self.lun_wwid

        monitors: list[str] | Unset = UNSET
        if not isinstance(self.monitors, Unset):
            monitors = self.monitors

        path = self.path

        raid_level: str | Unset = UNSET
        if not isinstance(self.raid_level, Unset):
            raid_level = self.raid_level.value

        rbd_pool = self.rbd_pool

        server = self.server

        target_iqns: list[str] | Unset = UNSET
        if not isinstance(self.target_iqns, Unset):
            target_iqns = self.target_iqns

        thin_pool = self.thin_pool

        vg_name = self.vg_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ceph_username is not UNSET:
            field_dict["ceph_username"] = ceph_username
        if devices is not UNSET:
            field_dict["devices"] = devices
        if export is not UNSET:
            field_dict["export"] = export
        if global_lock is not UNSET:
            field_dict["global_lock"] = global_lock
        if lun_wwid is not UNSET:
            field_dict["lun_wwid"] = lun_wwid
        if monitors is not UNSET:
            field_dict["monitors"] = monitors
        if path is not UNSET:
            field_dict["path"] = path
        if raid_level is not UNSET:
            field_dict["raid_level"] = raid_level
        if rbd_pool is not UNSET:
            field_dict["rbd_pool"] = rbd_pool
        if server is not UNSET:
            field_dict["server"] = server
        if target_iqns is not UNSET:
            field_dict["target_iqns"] = target_iqns
        if thin_pool is not UNSET:
            field_dict["thin_pool"] = thin_pool
        if vg_name is not UNSET:
            field_dict["vg_name"] = vg_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ceph_username = d.pop("ceph_username", UNSET)

        devices = cast(list[str], d.pop("devices", UNSET))

        export = d.pop("export", UNSET)

        global_lock = d.pop("global_lock", UNSET)

        lun_wwid = d.pop("lun_wwid", UNSET)

        monitors = cast(list[str], d.pop("monitors", UNSET))

        path = d.pop("path", UNSET)

        _raid_level = d.pop("raid_level", UNSET)
        raid_level: DatastoreConfigResponseRaidLevel | Unset
        if isinstance(_raid_level, Unset):
            raid_level = UNSET
        else:
            raid_level = DatastoreConfigResponseRaidLevel(_raid_level)

        rbd_pool = d.pop("rbd_pool", UNSET)

        server = d.pop("server", UNSET)

        target_iqns = cast(list[str], d.pop("target_iqns", UNSET))

        thin_pool = d.pop("thin_pool", UNSET)

        vg_name = d.pop("vg_name", UNSET)

        datastore_config_response = cls(
            ceph_username=ceph_username,
            devices=devices,
            export=export,
            global_lock=global_lock,
            lun_wwid=lun_wwid,
            monitors=monitors,
            path=path,
            raid_level=raid_level,
            rbd_pool=rbd_pool,
            server=server,
            target_iqns=target_iqns,
            thin_pool=thin_pool,
            vg_name=vg_name,
        )

        datastore_config_response.additional_properties = d
        return datastore_config_response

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
