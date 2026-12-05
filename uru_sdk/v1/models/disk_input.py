from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.disk_input_bus import DiskInputBus
from ..models.disk_input_format import DiskInputFormat
from ..models.disk_input_type import DiskInputType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DiskInput")


@_attrs_define
class DiskInput:
    """
    Attributes:
        bus (DiskInputBus | Unset): How the guest sees the disk: virtio, scsi, sata or ide. Empty means scsi, or sata
            for a cdrom. The node reads any value other than virtio, ide or sata as scsi, so a misspelled bus attaches the
            disk on scsi. A cdrom is on sata or ide, and a UEFI VM has no ide.
        datastore_id (str | Unset): The datastore a volume is created on, or the one holding a cdrom's ISO: an ISO
            image's own, which may be left out. Its id is in the datastore list.
        format_ (DiskInputFormat | Unset): Not used: it was the image format of a file or block disk, which a request
            can no longer add, and it is not stored.
        id (str | Unset): The platform's id of a disk the VM has, its disk record's id. A reconfigure keeps that disk,
            and refuses (422) an id that is none of the VM's disks, one sent twice, or one sent with another serial than its
            disk's: a kept disk keeps its serial, so to give a disk another one, remove it and add a new disk. Leave it out
            when creating and for a disk a reconfigure adds, a disk taken over (volume_id) among them.
        image_disk (int | Unset): Which of the image's disks, its index from 0. Left out is the first.
        image_id (str | Unset): On a new volume disk, a disk image of the library (GET /images?kind=disk) one of whose
            disks it is copied from, instead of created empty: the VM's own copy, which the image's later changes or
            deletion never touch. Only a new volume disk takes one, on create or as a disk a reconfigure adds, on a
            datastore of any type. size_gb 0 is the image disk's size_gb, and a smaller one is refused. On a cdrom, an ISO
            of the library (GET /images?kind=iso) the drive holds, read in place: the ISO is not deleted while a drive holds
            it. Either needs image.use on the image.
        iops_limit (int | Unset): The most I/O operations a second the guest may do on the disk, reads and writes
            together: 0 is no limit, else 10 to 10000000. A cdrom takes none. It changes while the VM runs, applied at once.
            Omitted is no limit on a new disk, and keeps a kept disk's limit on reconfigure. It caps the guest's own I/O,
            never the platform's copies of the disk (backups, clones, moves).
        rbd_auth_username (str | Unset): The Ceph user name an rbd disk connects as.
        rbd_hosts (list[str] | Unset): The Ceph monitors of an rbd disk, each as "host:port".
        rbd_secret_uuid (str | Unset): The UUID of the Ceph secret, already defined on the node, that holds the key of
            rbd_auth_username. Used by rbd disks only.
        read_only (bool | Unset): Attaches the disk read-only to the guest. Omitted is false (read-write).
        serial (str | Unset): Names the disk within its VM. It must be unique in the VM: a create with two disks sharing
            one, or a disk a reconfigure adds under one another disk of the request has, is refused (422). A reconfigure
            keeps a disk sent without an id by its serial: of the VM's disks no id names, the first with that serial, so
            disks sharing one, from before serials were unique, pair in their order.
        size_gb (int | Unset): The size of a volume in GiB (1 GiB is 1024 MiB), which must be above 0 on a create. A
            reconfigure grows a kept volume with a larger value, and 0 keeps its size. It is ignored for the other types.
        source (str | Unset): What the disk opens, by type: /usr/share/uru/media/uru-tools.iso with no datastore_id for
            a cdrom holding the Uru Tools disc with the Windows VirtIO drivers (/usr/share/uru/media/virtio-win.iso, their
            older path, is still accepted), or the image of an rbd disk. Empty for a volume and for a cdrom holding an ISO
            image. A cdrom that already holds a datastore's ISO file keeps its path here, relative to the datastore, and a
            file or block disk a VM already has its absolute path on the node.
        throughput_limit_mbs (int | Unset): The most MB a second the guest may read and write on the disk together, 1 MB
            being 1048576 bytes: 0 is no limit, else 1 to 100000. A cdrom takes none. It changes while the VM runs, applied
            at once. Omitted is no limit on a new disk, and keeps a kept disk's limit on reconfigure. It caps the guest's
            own I/O, never the platform's copies of the disk (backups, clones, moves).
        type_ (DiskInputType | Unset): What the disk is: volume, cdrom or rbd. It decides which of the other fields
            apply. A file or block disk a VM already has is sent back as it is on a reconfigure.
        volume_id (str | Unset): Takes over a disk no VM uses on datastore_id (as GET /datastores/{id}/volumes lists
            it), a disk made before any VM or one a deleted VM left, instead of creating one: the disk keeps its id, its
            size and what it holds. Only a volume disk takes one over, on create or as a disk a reconfigure adds, so one
            sent with an id is refused (422), and only one with no snapshots. size_gb may be left out. A disk on a Directory
            datastore is on one node, which the VM is created on, and a reconfigure takes it over only for a VM on that
            node. Needs datastore.allocate on the datastore.
    """

    bus: DiskInputBus | Unset = UNSET
    datastore_id: str | Unset = UNSET
    format_: DiskInputFormat | Unset = UNSET
    id: str | Unset = UNSET
    image_disk: int | Unset = UNSET
    image_id: str | Unset = UNSET
    iops_limit: int | Unset = UNSET
    rbd_auth_username: str | Unset = UNSET
    rbd_hosts: list[str] | Unset = UNSET
    rbd_secret_uuid: str | Unset = UNSET
    read_only: bool | Unset = UNSET
    serial: str | Unset = UNSET
    size_gb: int | Unset = UNSET
    source: str | Unset = UNSET
    throughput_limit_mbs: int | Unset = UNSET
    type_: DiskInputType | Unset = UNSET
    volume_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bus: str | Unset = UNSET
        if not isinstance(self.bus, Unset):
            bus = self.bus.value

        datastore_id = self.datastore_id

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_.value

        id = self.id

        image_disk = self.image_disk

        image_id = self.image_id

        iops_limit = self.iops_limit

        rbd_auth_username = self.rbd_auth_username

        rbd_hosts: list[str] | Unset = UNSET
        if not isinstance(self.rbd_hosts, Unset):
            rbd_hosts = self.rbd_hosts

        rbd_secret_uuid = self.rbd_secret_uuid

        read_only = self.read_only

        serial = self.serial

        size_gb = self.size_gb

        source = self.source

        throughput_limit_mbs = self.throughput_limit_mbs

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        volume_id = self.volume_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bus is not UNSET:
            field_dict["bus"] = bus
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if format_ is not UNSET:
            field_dict["format"] = format_
        if id is not UNSET:
            field_dict["id"] = id
        if image_disk is not UNSET:
            field_dict["image_disk"] = image_disk
        if image_id is not UNSET:
            field_dict["image_id"] = image_id
        if iops_limit is not UNSET:
            field_dict["iops_limit"] = iops_limit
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
        if throughput_limit_mbs is not UNSET:
            field_dict["throughput_limit_mbs"] = throughput_limit_mbs
        if type_ is not UNSET:
            field_dict["type"] = type_
        if volume_id is not UNSET:
            field_dict["volume_id"] = volume_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _bus = d.pop("bus", UNSET)
        bus: DiskInputBus | Unset
        if isinstance(_bus, Unset):
            bus = UNSET
        else:
            bus = DiskInputBus(_bus)

        datastore_id = d.pop("datastore_id", UNSET)

        _format_ = d.pop("format", UNSET)
        format_: DiskInputFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = DiskInputFormat(_format_)

        id = d.pop("id", UNSET)

        image_disk = d.pop("image_disk", UNSET)

        image_id = d.pop("image_id", UNSET)

        iops_limit = d.pop("iops_limit", UNSET)

        rbd_auth_username = d.pop("rbd_auth_username", UNSET)

        rbd_hosts = cast(list[str], d.pop("rbd_hosts", UNSET))

        rbd_secret_uuid = d.pop("rbd_secret_uuid", UNSET)

        read_only = d.pop("read_only", UNSET)

        serial = d.pop("serial", UNSET)

        size_gb = d.pop("size_gb", UNSET)

        source = d.pop("source", UNSET)

        throughput_limit_mbs = d.pop("throughput_limit_mbs", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: DiskInputType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = DiskInputType(_type_)

        volume_id = d.pop("volume_id", UNSET)

        disk_input = cls(
            bus=bus,
            datastore_id=datastore_id,
            format_=format_,
            id=id,
            image_disk=image_disk,
            image_id=image_id,
            iops_limit=iops_limit,
            rbd_auth_username=rbd_auth_username,
            rbd_hosts=rbd_hosts,
            rbd_secret_uuid=rbd_secret_uuid,
            read_only=read_only,
            serial=serial,
            size_gb=size_gb,
            source=source,
            throughput_limit_mbs=throughput_limit_mbs,
            type_=type_,
            volume_id=volume_id,
        )

        disk_input.additional_properties = d
        return disk_input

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
