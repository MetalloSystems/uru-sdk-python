from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_datastore_request_type import CreateDatastoreRequestType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.datastore_config_request import DatastoreConfigRequest


T = TypeVar("T", bound="CreateDatastoreRequest")


@_attrs_define
class CreateDatastoreRequest:
    """
    Attributes:
        name (str): The datastore's display name, 1 to 64 characters.
        type_ (CreateDatastoreRequestType): The kind of storage: dir (a directory on one node's own file system), nfs (a
            network file share), rbd (a Ceph block pool), lvmthin (thin-provisioned volumes on disks of one node) or san (a
            shared volume group on one iSCSI LUN).
        cluster_id (str | Unset): Deprecated, name the clusters in cluster_ids instead. With cluster_ids, the
            datastore's primary cluster, one of them (422 otherwise). Alone, the datastore's one cluster. Neither means the
            deployment's only cluster, and is refused (422) once the deployment has two or more.
        cluster_ids (list[str] | Unset): The clusters the datastore is available in, one or more: vms in any of them can
            have disks on it. A dir, nfs or rbd datastore can be in several, an lvmthin or san one is in one only (422).
            Putting a dir, nfs or rbd datastore in a cluster needs cluster.attach on it.
        config (DatastoreConfigRequest | Unset): Holds the settings that depend on the datastore type, as when it was
            created. Only the config changes, never the type. Omitted leaves the config as it is.
        import_id (str | Unset): Takes back the datastore a deleted one of this id left, as a node's disk list reports
            it (leftover_datastore_id), keeping that id and every VM disk on it. Nothing is erased: an lvmthin datastore's
            disks and RAID level are read off node_id's disks, so config.devices, config.raid_level and wipe_devices are
            left out.
        node_id (str | Unset): The node an lvmthin datastore is built on, from the disks in config.devices. Required for
            lvmthin, refused for every other type.
        wipe_devices (list[str] | Unset): Names each disk in config.devices that holds data, as the node's disk list
            reports it, which the caller agrees to erase. A disk holding data that is not named here is refused, so nothing
            is erased unconfirmed.
        wipe_lun (bool | Unset): Agrees to erase what a SAN datastore's LUN holds, as the cluster's LUN list reports it
            (status has_data). A LUN holding data without it is refused.
    """

    name: str
    type_: CreateDatastoreRequestType
    cluster_id: str | Unset = UNSET
    cluster_ids: list[str] | Unset = UNSET
    config: DatastoreConfigRequest | Unset = UNSET
    import_id: str | Unset = UNSET
    node_id: str | Unset = UNSET
    wipe_devices: list[str] | Unset = UNSET
    wipe_lun: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        cluster_id = self.cluster_id

        cluster_ids: list[str] | Unset = UNSET
        if not isinstance(self.cluster_ids, Unset):
            cluster_ids = self.cluster_ids

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        import_id = self.import_id

        node_id = self.node_id

        wipe_devices: list[str] | Unset = UNSET
        if not isinstance(self.wipe_devices, Unset):
            wipe_devices = self.wipe_devices

        wipe_lun = self.wipe_lun

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if cluster_ids is not UNSET:
            field_dict["cluster_ids"] = cluster_ids
        if config is not UNSET:
            field_dict["config"] = config
        if import_id is not UNSET:
            field_dict["import_id"] = import_id
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if wipe_devices is not UNSET:
            field_dict["wipe_devices"] = wipe_devices
        if wipe_lun is not UNSET:
            field_dict["wipe_lun"] = wipe_lun

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.datastore_config_request import DatastoreConfigRequest

        d = dict(src_dict)
        name = d.pop("name")

        type_ = CreateDatastoreRequestType(d.pop("type"))

        cluster_id = d.pop("cluster_id", UNSET)

        cluster_ids = cast(list[str], d.pop("cluster_ids", UNSET))

        _config = d.pop("config", UNSET)
        config: DatastoreConfigRequest | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = DatastoreConfigRequest.from_dict(_config)

        import_id = d.pop("import_id", UNSET)

        node_id = d.pop("node_id", UNSET)

        wipe_devices = cast(list[str], d.pop("wipe_devices", UNSET))

        wipe_lun = d.pop("wipe_lun", UNSET)

        create_datastore_request = cls(
            name=name,
            type_=type_,
            cluster_id=cluster_id,
            cluster_ids=cluster_ids,
            config=config,
            import_id=import_id,
            node_id=node_id,
            wipe_devices=wipe_devices,
            wipe_lun=wipe_lun,
        )

        create_datastore_request.additional_properties = d
        return create_datastore_request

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
