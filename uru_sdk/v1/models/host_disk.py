from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.host_disk_status import HostDiskStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.host_disk_finding import HostDiskFinding


T = TypeVar("T", bound="HostDisk")


@_attrs_define
class HostDisk:
    """
    Attributes:
        datastore_id (str | Unset): Name the datastore already built on the disk, if any. Left out, with its name, for a
            datastore the caller may not read, and the reason then says only that a datastore uses the disk.
        datastore_name (str | Unset): The name of that datastore.
        findings (list[HostDiskFinding] | Unset): Everything found on the disk. A finding that names a datastore the
            caller may not read is listed without its detail, which carries the datastore's id.
        kname (str | Unset): The kernel's name for the disk, which can change at boot.
        leftover_datastore_id (str | Unset): Set instead when the disk is in the volume group of an lvmthin datastore
            that no longer exists. The disk stays in_use until it is wiped (POST /nodes/{id}/disks/wipe) or the datastore
            imported (POST /datastores with import_id).
        model (str | Unset): The hardware model string the disk reports, free text.
        path (str | Unset): The disk's stable path, which a datastore names it by.
        reason (str | Unset): Sums up the most serious finding in one line.
        rotational (bool | Unset): True for a spinning disk and false for a solid-state one.
        serial (str | Unset): The disk's serial number, as it reports it.
        size_bytes (int | Unset): The disk's size in bytes.
        status (HostDiskStatus | Unset): Available, has_data (building on it erases what Findings lists, so a create
            must name it in wipe_devices) or in_use (never built on).
        target_iqns (list[str] | Unset): The iSCSI qualified names of those targets.
        transport (str | Unset): How the disk is attached, as the node reports it, for example sata, nvme, usb, iscsi or
            fc. Omitted when unknown.
        wwid (str | Unset): Names a SAN LUN reached over multipath the same way on every node, and target_iqns are the
            iSCSI targets its paths lead to. Empty for any other disk.
        wwn (str | Unset): The disk's World Wide Name, when it has one.
    """

    datastore_id: str | Unset = UNSET
    datastore_name: str | Unset = UNSET
    findings: list[HostDiskFinding] | Unset = UNSET
    kname: str | Unset = UNSET
    leftover_datastore_id: str | Unset = UNSET
    model: str | Unset = UNSET
    path: str | Unset = UNSET
    reason: str | Unset = UNSET
    rotational: bool | Unset = UNSET
    serial: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    status: HostDiskStatus | Unset = UNSET
    target_iqns: list[str] | Unset = UNSET
    transport: str | Unset = UNSET
    wwid: str | Unset = UNSET
    wwn: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        datastore_id = self.datastore_id

        datastore_name = self.datastore_name

        findings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.findings, Unset):
            findings = []
            for findings_item_data in self.findings:
                findings_item = findings_item_data.to_dict()
                findings.append(findings_item)

        kname = self.kname

        leftover_datastore_id = self.leftover_datastore_id

        model = self.model

        path = self.path

        reason = self.reason

        rotational = self.rotational

        serial = self.serial

        size_bytes = self.size_bytes

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        target_iqns: list[str] | Unset = UNSET
        if not isinstance(self.target_iqns, Unset):
            target_iqns = self.target_iqns

        transport = self.transport

        wwid = self.wwid

        wwn = self.wwn

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if datastore_name is not UNSET:
            field_dict["datastore_name"] = datastore_name
        if findings is not UNSET:
            field_dict["findings"] = findings
        if kname is not UNSET:
            field_dict["kname"] = kname
        if leftover_datastore_id is not UNSET:
            field_dict["leftover_datastore_id"] = leftover_datastore_id
        if model is not UNSET:
            field_dict["model"] = model
        if path is not UNSET:
            field_dict["path"] = path
        if reason is not UNSET:
            field_dict["reason"] = reason
        if rotational is not UNSET:
            field_dict["rotational"] = rotational
        if serial is not UNSET:
            field_dict["serial"] = serial
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if status is not UNSET:
            field_dict["status"] = status
        if target_iqns is not UNSET:
            field_dict["target_iqns"] = target_iqns
        if transport is not UNSET:
            field_dict["transport"] = transport
        if wwid is not UNSET:
            field_dict["wwid"] = wwid
        if wwn is not UNSET:
            field_dict["wwn"] = wwn

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.host_disk_finding import HostDiskFinding

        d = dict(src_dict)
        datastore_id = d.pop("datastore_id", UNSET)

        datastore_name = d.pop("datastore_name", UNSET)

        _findings = d.pop("findings", UNSET)
        findings: list[HostDiskFinding] | Unset = UNSET
        if _findings is not UNSET:
            findings = []
            for findings_item_data in _findings:
                findings_item = HostDiskFinding.from_dict(findings_item_data)

                findings.append(findings_item)

        kname = d.pop("kname", UNSET)

        leftover_datastore_id = d.pop("leftover_datastore_id", UNSET)

        model = d.pop("model", UNSET)

        path = d.pop("path", UNSET)

        reason = d.pop("reason", UNSET)

        rotational = d.pop("rotational", UNSET)

        serial = d.pop("serial", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        _status = d.pop("status", UNSET)
        status: HostDiskStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = HostDiskStatus(_status)

        target_iqns = cast(list[str], d.pop("target_iqns", UNSET))

        transport = d.pop("transport", UNSET)

        wwid = d.pop("wwid", UNSET)

        wwn = d.pop("wwn", UNSET)

        host_disk = cls(
            datastore_id=datastore_id,
            datastore_name=datastore_name,
            findings=findings,
            kname=kname,
            leftover_datastore_id=leftover_datastore_id,
            model=model,
            path=path,
            reason=reason,
            rotational=rotational,
            serial=serial,
            size_bytes=size_bytes,
            status=status,
            target_iqns=target_iqns,
            transport=transport,
            wwid=wwid,
            wwn=wwn,
        )

        host_disk.additional_properties = d
        return host_disk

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
