from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.image_info_kind import ImageInfoKind
from ..models.image_info_source_format import ImageInfoSourceFormat
from ..models.image_info_status import ImageInfoStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_defaults import ImageDefaults
    from ..models.image_disk import ImageDisk
    from ..models.image_task import ImageTask


T = TypeVar("T", bound="ImageInfo")


@_attrs_define
class ImageInfo:
    """
    Attributes:
        created_at (str | Unset): When the image was added.
        datastore_id (str | Unset): The datastore its disks are on.
        datastore_name (str | Unset): The datastore's name, given when the caller may read the datastore.
        defaults (ImageDefaults | Unset): Replaces every default when given.
        description (str | Unset): What the image is, in the uploader's words.
        disks (list[ImageDisk] | Unset): Its disks, in the order a VM gets them. Empty until it is ready.
        error (str | Unset): Why the import failed. Empty otherwise.
        folder_id (str | Unset): The Image folder it is filed in; omitted when it is in none.
        id (str | Unset): The image's UUID.
        import_task_id (str | Unset): The task that imported it, to follow with GET /tasks/{id}.
        inaccessible (bool | Unset): True when no online node reaches its datastore. No VM can be made
            from it then, and deleting it removes it from Uru without touching
            its disks.
        kind (ImageInfoKind | Unset): disk, an image a VM's new disks are copied from, or iso, a disc a
            VM's CD/DVD drive reads in place (a cdrom disk's image_id).
        name (str | Unset): Unique among images.
        node_id (str | Unset): The node holding its files, for a Directory datastore, whose files
            differ per node. Empty on NFS.
        node_name (str | Unset): The node's host name, given when the caller may read the node.
        source_format (ImageInfoSourceFormat | Unset): What was uploaded: qcow2, raw, vmdk, vhdx, vpc (VHD), ova or iso.
            Empty while importing, unless the uploader said which.
        status (ImageInfoStatus | Unset): importing while its node checks and converts the upload, ready once a
            VM's disk can be made from it, failed when the import did not end
            (error says why), deleting while its files are removed.
        task (ImageTask | Unset): The import running on it (its node downloading, checking, converting
            or copying its disks), as far as it got. Set only while the image is
            importing.
        updated_at (str | Unset): When it last changed.
    """

    created_at: str | Unset = UNSET
    datastore_id: str | Unset = UNSET
    datastore_name: str | Unset = UNSET
    defaults: ImageDefaults | Unset = UNSET
    description: str | Unset = UNSET
    disks: list[ImageDisk] | Unset = UNSET
    error: str | Unset = UNSET
    folder_id: str | Unset = UNSET
    id: str | Unset = UNSET
    import_task_id: str | Unset = UNSET
    inaccessible: bool | Unset = UNSET
    kind: ImageInfoKind | Unset = UNSET
    name: str | Unset = UNSET
    node_id: str | Unset = UNSET
    node_name: str | Unset = UNSET
    source_format: ImageInfoSourceFormat | Unset = UNSET
    status: ImageInfoStatus | Unset = UNSET
    task: ImageTask | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        datastore_id = self.datastore_id

        datastore_name = self.datastore_name

        defaults: dict[str, Any] | Unset = UNSET
        if not isinstance(self.defaults, Unset):
            defaults = self.defaults.to_dict()

        description = self.description

        disks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disks, Unset):
            disks = []
            for disks_item_data in self.disks:
                disks_item = disks_item_data.to_dict()
                disks.append(disks_item)

        error = self.error

        folder_id = self.folder_id

        id = self.id

        import_task_id = self.import_task_id

        inaccessible = self.inaccessible

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        name = self.name

        node_id = self.node_id

        node_name = self.node_name

        source_format: str | Unset = UNSET
        if not isinstance(self.source_format, Unset):
            source_format = self.source_format.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        task: dict[str, Any] | Unset = UNSET
        if not isinstance(self.task, Unset):
            task = self.task.to_dict()

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if datastore_id is not UNSET:
            field_dict["datastore_id"] = datastore_id
        if datastore_name is not UNSET:
            field_dict["datastore_name"] = datastore_name
        if defaults is not UNSET:
            field_dict["defaults"] = defaults
        if description is not UNSET:
            field_dict["description"] = description
        if disks is not UNSET:
            field_dict["disks"] = disks
        if error is not UNSET:
            field_dict["error"] = error
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if id is not UNSET:
            field_dict["id"] = id
        if import_task_id is not UNSET:
            field_dict["import_task_id"] = import_task_id
        if inaccessible is not UNSET:
            field_dict["inaccessible"] = inaccessible
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if node_name is not UNSET:
            field_dict["node_name"] = node_name
        if source_format is not UNSET:
            field_dict["source_format"] = source_format
        if status is not UNSET:
            field_dict["status"] = status
        if task is not UNSET:
            field_dict["task"] = task
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_defaults import ImageDefaults
        from ..models.image_disk import ImageDisk
        from ..models.image_task import ImageTask

        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        datastore_id = d.pop("datastore_id", UNSET)

        datastore_name = d.pop("datastore_name", UNSET)

        _defaults = d.pop("defaults", UNSET)
        defaults: ImageDefaults | Unset
        if isinstance(_defaults, Unset):
            defaults = UNSET
        else:
            defaults = ImageDefaults.from_dict(_defaults)

        description = d.pop("description", UNSET)

        _disks = d.pop("disks", UNSET)
        disks: list[ImageDisk] | Unset = UNSET
        if _disks is not UNSET:
            disks = []
            for disks_item_data in _disks:
                disks_item = ImageDisk.from_dict(disks_item_data)

                disks.append(disks_item)

        error = d.pop("error", UNSET)

        folder_id = d.pop("folder_id", UNSET)

        id = d.pop("id", UNSET)

        import_task_id = d.pop("import_task_id", UNSET)

        inaccessible = d.pop("inaccessible", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: ImageInfoKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = ImageInfoKind(_kind)

        name = d.pop("name", UNSET)

        node_id = d.pop("node_id", UNSET)

        node_name = d.pop("node_name", UNSET)

        _source_format = d.pop("source_format", UNSET)
        source_format: ImageInfoSourceFormat | Unset
        if isinstance(_source_format, Unset):
            source_format = UNSET
        else:
            source_format = ImageInfoSourceFormat(_source_format)

        _status = d.pop("status", UNSET)
        status: ImageInfoStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ImageInfoStatus(_status)

        _task = d.pop("task", UNSET)
        task: ImageTask | Unset
        if isinstance(_task, Unset):
            task = UNSET
        else:
            task = ImageTask.from_dict(_task)

        updated_at = d.pop("updated_at", UNSET)

        image_info = cls(
            created_at=created_at,
            datastore_id=datastore_id,
            datastore_name=datastore_name,
            defaults=defaults,
            description=description,
            disks=disks,
            error=error,
            folder_id=folder_id,
            id=id,
            import_task_id=import_task_id,
            inaccessible=inaccessible,
            kind=kind,
            name=name,
            node_id=node_id,
            node_name=node_name,
            source_format=source_format,
            status=status,
            task=task,
            updated_at=updated_at,
        )

        image_info.additional_properties = d
        return image_info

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
