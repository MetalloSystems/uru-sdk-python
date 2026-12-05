from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.datastore_config_request_raid_level import DatastoreConfigRequestRaidLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatastoreConfigRequest")


@_attrs_define
class DatastoreConfigRequest:
    """Holds the settings that depend on the datastore type, as when it was created. Only the config changes, never the
    type. Omitted leaves the config as it is.

        Attributes:
            ceph_secret (str | Unset): The key of ceph_username, for rbd. It is stored encrypted and never returned.
            ceph_username (str | Unset): The Ceph user to connect as, for rbd.
            devices (list[str] | Unset): The node's disks an lvmthin datastore is built on, by the stable path its disk list
                reports. Building erases them.
            export (str | Unset): The path the NFS server exports, for nfs.
            lun_wwid (str | Unset): The LUN a SAN datastore is built on, by the WWID the cluster's LUN list (GET
                /clusters/{id}/san/luns) reports.
            monitors (list[str] | Unset): The addresses of the Ceph monitors, each as host:port, for rbd. At least one is
                required.
            path (str | Unset): Leave empty. A dir datastore always uses a default directory named after the datastore on
                each node, so a create giving a path is refused, and an update may only send back the path the datastore already
                has.
            raid_level (DatastoreConfigRequestRaidLevel | Unset): How an lvmthin datastore spreads its data across Devices:
                none (no redundancy, at least 1 disk), raid1 (2), raid5 (3), raid6 (5) or raid10 (an even number, at least 4).
            rbd_pool (str | Unset): The name of the Ceph pool, for rbd.
            server (str | Unset): The host name or IP address of the NFS server, for nfs.
    """

    ceph_secret: str | Unset = UNSET
    ceph_username: str | Unset = UNSET
    devices: list[str] | Unset = UNSET
    export: str | Unset = UNSET
    lun_wwid: str | Unset = UNSET
    monitors: list[str] | Unset = UNSET
    path: str | Unset = UNSET
    raid_level: DatastoreConfigRequestRaidLevel | Unset = UNSET
    rbd_pool: str | Unset = UNSET
    server: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ceph_secret = self.ceph_secret

        ceph_username = self.ceph_username

        devices: list[str] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = self.devices

        export = self.export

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ceph_secret is not UNSET:
            field_dict["ceph_secret"] = ceph_secret
        if ceph_username is not UNSET:
            field_dict["ceph_username"] = ceph_username
        if devices is not UNSET:
            field_dict["devices"] = devices
        if export is not UNSET:
            field_dict["export"] = export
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ceph_secret = d.pop("ceph_secret", UNSET)

        ceph_username = d.pop("ceph_username", UNSET)

        devices = cast(list[str], d.pop("devices", UNSET))

        export = d.pop("export", UNSET)

        lun_wwid = d.pop("lun_wwid", UNSET)

        monitors = cast(list[str], d.pop("monitors", UNSET))

        path = d.pop("path", UNSET)

        _raid_level = d.pop("raid_level", UNSET)
        raid_level: DatastoreConfigRequestRaidLevel | Unset
        if isinstance(_raid_level, Unset):
            raid_level = UNSET
        else:
            raid_level = DatastoreConfigRequestRaidLevel(_raid_level)

        rbd_pool = d.pop("rbd_pool", UNSET)

        server = d.pop("server", UNSET)

        datastore_config_request = cls(
            ceph_secret=ceph_secret,
            ceph_username=ceph_username,
            devices=devices,
            export=export,
            lun_wwid=lun_wwid,
            monitors=monitors,
            path=path,
            raid_level=raid_level,
            rbd_pool=rbd_pool,
            server=server,
        )

        datastore_config_request.additional_properties = d
        return datastore_config_request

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
