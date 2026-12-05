from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sanlun_status import SANLUNStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.host_disk_finding import HostDiskFinding


T = TypeVar("T", bound="SANLUN")


@_attrs_define
class SANLUN:
    """
    Attributes:
        datastore_id (str | Unset): Name the SAN datastore built on it.
        datastore_name (str | Unset): The name of that datastore.
        findings (list[HostDiskFinding] | Unset): Everything found on it, as the first node that sees it reports. A
            volume group of a datastore the caller may not read is listed without its name, which carries the datastore's
            id.
        leftover_datastore_id (str | Unset): Set instead when the LUN holds the volume group of a SAN datastore that no
            longer exists. The LUN stays in_use until the datastore is imported (POST /datastores with import_id) or the LUN
            cleared on the array.
        model (str | Unset): The hardware model string the LUN reports, free text.
        node_count (int | Unset): How many online nodes of the cluster were asked, of those the caller reads, so a LUN
            that fewer nodes see is only partly reachable.
        node_ids (list[str] | Unset): The UUIDs of the nodes that see the LUN, those the caller reads.
        other_nodes (bool | Unset): True when nodes the caller may not read were asked too, left out of node_ids and
            node_count.
        reason (str | Unset): Sums up why it is in use or what it holds.
        serial (str | Unset): The LUN's serial number, as it reports it.
        size_bytes (int | Unset): The smallest size a node reports for it.
        status (SANLUNStatus | Unset): Available, has_data (building on it erases what Findings lists, so a create must
            set wipe_lun) or in_use (never built on).
        targets (list[str] | Unset): The cluster's iSCSI targets the LUN's paths lead to, by name, or by IQN for one the
            cluster does not have.
        wwid (str | Unset): Names the LUN the same way on every node.
    """

    datastore_id: str | Unset = UNSET
    datastore_name: str | Unset = UNSET
    findings: list[HostDiskFinding] | Unset = UNSET
    leftover_datastore_id: str | Unset = UNSET
    model: str | Unset = UNSET
    node_count: int | Unset = UNSET
    node_ids: list[str] | Unset = UNSET
    other_nodes: bool | Unset = UNSET
    reason: str | Unset = UNSET
    serial: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    status: SANLUNStatus | Unset = UNSET
    targets: list[str] | Unset = UNSET
    wwid: str | Unset = UNSET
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

        leftover_datastore_id = self.leftover_datastore_id

        model = self.model

        node_count = self.node_count

        node_ids: list[str] | Unset = UNSET
        if not isinstance(self.node_ids, Unset):
            node_ids = self.node_ids

        other_nodes = self.other_nodes

        reason = self.reason

        serial = self.serial

        size_bytes = self.size_bytes

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        targets: list[str] | Unset = UNSET
        if not isinstance(self.targets, Unset):
            targets = self.targets

        wwid = self.wwid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if datastore_name is not UNSET:
            field_dict["datastore_name"] = datastore_name
        if findings is not UNSET:
            field_dict["findings"] = findings
        if leftover_datastore_id is not UNSET:
            field_dict["leftover_datastore_id"] = leftover_datastore_id
        if model is not UNSET:
            field_dict["model"] = model
        if node_count is not UNSET:
            field_dict["node_count"] = node_count
        if node_ids is not UNSET:
            field_dict["node_ids"] = node_ids
        if other_nodes is not UNSET:
            field_dict["other_nodes"] = other_nodes
        if reason is not UNSET:
            field_dict["reason"] = reason
        if serial is not UNSET:
            field_dict["serial"] = serial
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if status is not UNSET:
            field_dict["status"] = status
        if targets is not UNSET:
            field_dict["targets"] = targets
        if wwid is not UNSET:
            field_dict["wwid"] = wwid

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

        leftover_datastore_id = d.pop("leftover_datastore_id", UNSET)

        model = d.pop("model", UNSET)

        node_count = d.pop("node_count", UNSET)

        node_ids = cast(list[str], d.pop("node_ids", UNSET))

        other_nodes = d.pop("other_nodes", UNSET)

        reason = d.pop("reason", UNSET)

        serial = d.pop("serial", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        _status = d.pop("status", UNSET)
        status: SANLUNStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SANLUNStatus(_status)

        targets = cast(list[str], d.pop("targets", UNSET))

        wwid = d.pop("wwid", UNSET)

        sanlun = cls(
            datastore_id=datastore_id,
            datastore_name=datastore_name,
            findings=findings,
            leftover_datastore_id=leftover_datastore_id,
            model=model,
            node_count=node_count,
            node_ids=node_ids,
            other_nodes=other_nodes,
            reason=reason,
            serial=serial,
            size_bytes=size_bytes,
            status=status,
            targets=targets,
            wwid=wwid,
        )

        sanlun.additional_properties = d
        return sanlun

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
