from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.disk_record_bus import DiskRecordBus
from ..models.disk_record_type import DiskRecordType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DiskRecord")


@_attrs_define
class DiskRecord:
    """
    Attributes:
        bus (DiskRecordBus | Unset): How the guest sees the disk: virtio, scsi, sata or ide. Empty means the disk was
            added without one: scsi, or sata for a cdrom.
        datastore_id (str | Unset): The UUID of the datastore a volume lives on, or that holds a cdrom's ISO. Empty for
            the other types.
        id (str | Unset): The platform's UUID of this disk. Use it to keep the disk on a reconfigure.
        rbd_auth_username (str | Unset): The Ceph user name an rbd disk connects as.
        rbd_hosts (list[str] | Unset): The Ceph monitors of an rbd disk, each as "host:port".
        rbd_secret_uuid (str | Unset): The UUID of the Ceph secret, defined on the node, that holds the key of
            rbd_auth_username. Used by rbd disks only.
        read_only (bool | Unset): True when the disk is attached read-only to the guest.
        serial (str | Unset): Names the disk within its VM. It is unique in the VM.
        size_gb (int | Unset): The size of a volume disk in GiB. Other types do not use it.
        source (str | Unset): What the disk opens: for a cdrom, the ISO path relative to the root of its datastore (or,
            with no datastore_id, the path of the Uru Tools disc or of the Windows VirtIO driver ISO a node image carries).
            For a file or block disk, an absolute path on the node. For an rbd disk, the Ceph image name. Empty for a volume
            and for an empty CD-ROM drive.
        type_ (DiskRecordType | Unset): What the disk is: volume (a disk the platform created and owns), cdrom (a CD-ROM
            drive), file (an image file on the node), block (a block device of the node) or rbd (a Ceph image).
    """

    bus: DiskRecordBus | Unset = UNSET
    datastore_id: str | Unset = UNSET
    id: str | Unset = UNSET
    rbd_auth_username: str | Unset = UNSET
    rbd_hosts: list[str] | Unset = UNSET
    rbd_secret_uuid: str | Unset = UNSET
    read_only: bool | Unset = UNSET
    serial: str | Unset = UNSET
    size_gb: int | Unset = UNSET
    source: str | Unset = UNSET
    type_: DiskRecordType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bus: str | Unset = UNSET
        if not isinstance(self.bus, Unset):
            bus = self.bus.value

        datastore_id = self.datastore_id

        id = self.id

        rbd_auth_username = self.rbd_auth_username

        rbd_hosts: list[str] | Unset = UNSET
        if not isinstance(self.rbd_hosts, Unset):
            rbd_hosts = self.rbd_hosts

        rbd_secret_uuid = self.rbd_secret_uuid

        read_only = self.read_only

        serial = self.serial

        size_gb = self.size_gb

        source = self.source

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bus is not UNSET:
            field_dict["bus"] = bus
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if id is not UNSET:
            field_dict["id"] = id
        if rbd_auth_username is not UNSET:
            field_dict["rbd_auth_username"] = rbd_auth_username
        if rbd_hosts is not UNSET:
            field_dict["rbd_hosts"] = rbd_hosts
        if rbd_secret_uuid is not UNSET:
            field_dict["rbd_secret_uuid"] = rbd_secret_uuid
        if read_only is not UNSET:
            field_dict["read_only"] = read_only
        if serial is not UNSET:
            field_dict["serial"] = serial
        if size_gb is not UNSET:
            field_dict["size_gb"] = size_gb
        if source is not UNSET:
            field_dict["source"] = source
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _bus = d.pop("bus", UNSET)
        bus: DiskRecordBus | Unset
        if isinstance(_bus, Unset):
            bus = UNSET
        else:
            bus = DiskRecordBus(_bus)

        datastore_id = d.pop("datastore_id", UNSET)

        id = d.pop("id", UNSET)

        rbd_auth_username = d.pop("rbd_auth_username", UNSET)

        rbd_hosts = cast(list[str], d.pop("rbd_hosts", UNSET))

        rbd_secret_uuid = d.pop("rbd_secret_uuid", UNSET)

        read_only = d.pop("read_only", UNSET)

        serial = d.pop("serial", UNSET)

        size_gb = d.pop("size_gb", UNSET)

        source = d.pop("source", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: DiskRecordType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = DiskRecordType(_type_)

        disk_record = cls(
            bus=bus,
            datastore_id=datastore_id,
            id=id,
            rbd_auth_username=rbd_auth_username,
            rbd_hosts=rbd_hosts,
            rbd_secret_uuid=rbd_secret_uuid,
            read_only=read_only,
            serial=serial,
            size_gb=size_gb,
            source=source,
            type_=type_,
        )

        disk_record.additional_properties = d
        return disk_record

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
