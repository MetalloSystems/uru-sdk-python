from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_image_request_format import CreateImageRequestFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_defaults import ImageDefaults


T = TypeVar("T", bound="CreateImageRequest")


@_attrs_define
class CreateImageRequest:
    """
    Attributes:
        datastore_id (str): The datastore the image's disks go on, of any type, which needs
            datastore.allocate: qcow2 files on a Directory or NFS one, raw volumes
            on an LVM-Thin, SAN or Ceph RBD one.
        name (str): Unique among images.
        defaults (ImageDefaults | Unset): Replaces every default when given.
        description (str | Unset): What the image is, for whoever picks it.
        format_ (CreateImageRequestFormat | Unset): What the file is: qcow2, raw, vmdk, vhdx, vpc (VHD), ova, or iso for
            an ISO 9660 or UDF disc a VM's CD/DVD drive reads in place. Left out,
            the node tells from its contents. A file of another format is refused,
            except that raw takes any disk image as the disk's bytes. An ISO is
            never taken as a disk, nor a disk as an ISO, and an ISO takes no
            cloud_init or windows_setup default.
        node_id (str | Unset): The node the upload was staged on, which upload_id needs on any
            datastore but an LVM-Thin one, and the node of a Directory datastore
            whose copy holds the image. Leave it out otherwise.
        path (str | Unset): Deprecated. Deprecated, and refused (422) when set: a file already on a datastore is
            no longer an image's source. Leave it out, then stage the file with POST
            /datastores/{id}/image-uploads and give its upload_id.
        remove_source (bool | Unset): Deprecated. Deprecated, and refused (422) when set: an upload is taken whole by
            the
            image, so no source file is left to remove. Leave it out.
        sha256 (str | Unset): The download's SHA-256, checked before it is read. Optional.
        upload_id (str | Unset): An upload staged on a node of the datastore (POST
            /datastores/{id}/image-uploads), with the node_id it answered for any
            datastore but an LVM-Thin one. Give one of upload_id, url and vm_id.
        url (str | Unset): An http(s) URL the node downloads the image from instead.
        vm_id (str | Unset): A stopped VM saved as the image, which needs vm.clone on it: its
            volume disks become the image's, copied on its node, and its hardware
            the image's defaults. It is held from a start or change until the copy
            ends.
    """

    datastore_id: str
    name: str
    defaults: ImageDefaults | Unset = UNSET
    description: str | Unset = UNSET
    format_: CreateImageRequestFormat | Unset = UNSET
    node_id: str | Unset = UNSET
    path: str | Unset = UNSET
    remove_source: bool | Unset = UNSET
    sha256: str | Unset = UNSET
    upload_id: str | Unset = UNSET
    url: str | Unset = UNSET
    vm_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        datastore_id = self.datastore_id

        name = self.name

        defaults: dict[str, Any] | Unset = UNSET
        if not isinstance(self.defaults, Unset):
            defaults = self.defaults.to_dict()

        description = self.description

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_.value

        node_id = self.node_id

        path = self.path

        remove_source = self.remove_source

        sha256 = self.sha256

        upload_id = self.upload_id

        url = self.url

        vm_id = self.vm_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datastore_id": datastore_id,
                "name": name,
            }
        )
        if defaults is not UNSET:
            field_dict["defaults"] = defaults
        if description is not UNSET:
            field_dict["description"] = description
        if format_ is not UNSET:
            field_dict["format"] = format_
        if node_id is not UNSET:
            field_dict["node_id"] = node_id
        if path is not UNSET:
            field_dict["path"] = path
        if remove_source is not UNSET:
            field_dict["remove_source"] = remove_source
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256
        if upload_id is not UNSET:
            field_dict["upload_id"] = upload_id
        if url is not UNSET:
            field_dict["url"] = url
        if vm_id is not UNSET:
            field_dict["vm_id"] = vm_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_defaults import ImageDefaults

        d = dict(src_dict)
        datastore_id = d.pop("datastore_id")

        name = d.pop("name")

        _defaults = d.pop("defaults", UNSET)
        defaults: ImageDefaults | Unset
        if isinstance(_defaults, Unset):
            defaults = UNSET
        else:
            defaults = ImageDefaults.from_dict(_defaults)

        description = d.pop("description", UNSET)

        _format_ = d.pop("format", UNSET)
        format_: CreateImageRequestFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = CreateImageRequestFormat(_format_)

        node_id = d.pop("node_id", UNSET)

        path = d.pop("path", UNSET)

        remove_source = d.pop("remove_source", UNSET)

        sha256 = d.pop("sha256", UNSET)

        upload_id = d.pop("upload_id", UNSET)

        url = d.pop("url", UNSET)

        vm_id = d.pop("vm_id", UNSET)

        create_image_request = cls(
            datastore_id=datastore_id,
            name=name,
            defaults=defaults,
            description=description,
            format_=format_,
            node_id=node_id,
            path=path,
            remove_source=remove_source,
            sha256=sha256,
            upload_id=upload_id,
            url=url,
            vm_id=vm_id,
        )

        create_image_request.additional_properties = d
        return create_image_request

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
