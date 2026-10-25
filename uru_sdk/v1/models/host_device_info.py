from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.host_device_info_type import HostDeviceInfoType
from ..types import UNSET, Unset

T = TypeVar("T", bound="HostDeviceInfo")


@_attrs_define
class HostDeviceInfo:
    """
    Attributes:
        attached (bool | Unset): True when a VM on this node already holds the device.
        attached_vm_id (str | Unset): The UUID of the VM that holds the device. Absent when the device is free or the
            holder is a platform VM.
        attached_vm_name (str | Unset): The name of the VM that holds the device. Absent when the device is free or the
            holder is a platform VM.
        id (str | Unset): The UUID of the record that holds the attachment. It is set only while Attached is true, and
            is what detaching the device takes.
        pci_bus (int | Unset): The PCI bus number. Used when Type is pci.
        pci_domain (int | Unset): The PCI domain number. Used when Type is pci.
        pci_function (int | Unset): The PCI function number of the slot. Used when Type is pci.
        pci_slot (int | Unset): The PCI slot number on the bus. Used when Type is pci.
        product_id (str | Unset): The product ID the node reports for the device, exactly as its device list gives it:
            hex with a 0x prefix, such as 0x1521.
        product_name (str | Unset): The product's name, for display.
        type_ (HostDeviceInfoType | Unset): The kind of device: usb or pci.
        usb_bus (int | Unset): The USB bus number on the node. Used when Type is usb.
        usb_device (int | Unset): The device number on that USB bus. Used when Type is usb.
        vendor_id (str | Unset): The vendor ID the node reports for the device, exactly as its device list gives it: hex
            with a 0x prefix, such as 0x8086.
        vendor_name (str | Unset): The vendor's name, for display.
    """

    attached: bool | Unset = UNSET
    attached_vm_id: str | Unset = UNSET
    attached_vm_name: str | Unset = UNSET
    id: str | Unset = UNSET
    pci_bus: int | Unset = UNSET
    pci_domain: int | Unset = UNSET
    pci_function: int | Unset = UNSET
    pci_slot: int | Unset = UNSET
    product_id: str | Unset = UNSET
    product_name: str | Unset = UNSET
    type_: HostDeviceInfoType | Unset = UNSET
    usb_bus: int | Unset = UNSET
    usb_device: int | Unset = UNSET
    vendor_id: str | Unset = UNSET
    vendor_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attached = self.attached

        attached_vm_id = self.attached_vm_id

        attached_vm_name = self.attached_vm_name

        id = self.id

        pci_bus = self.pci_bus

        pci_domain = self.pci_domain

        pci_function = self.pci_function

        pci_slot = self.pci_slot

        product_id = self.product_id

        product_name = self.product_name

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        usb_bus = self.usb_bus

        usb_device = self.usb_device

        vendor_id = self.vendor_id

        vendor_name = self.vendor_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attached is not UNSET:
            field_dict["attached"] = attached
        if attached_vm_id is not UNSET:
            field_dict["attached_vm_id"] = attached_vm_id
        if attached_vm_name is not UNSET:
            field_dict["attached_vm_name"] = attached_vm_name
        if id is not UNSET:
            field_dict["id"] = id
        if pci_bus is not UNSET:
            field_dict["pci_bus"] = pci_bus
        if pci_domain is not UNSET:
            field_dict["pci_domain"] = pci_domain
        if pci_function is not UNSET:
            field_dict["pci_function"] = pci_function
        if pci_slot is not UNSET:
            field_dict["pci_slot"] = pci_slot
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if product_name is not UNSET:
            field_dict["product_name"] = product_name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if usb_bus is not UNSET:
            field_dict["usb_bus"] = usb_bus
        if usb_device is not UNSET:
            field_dict["usb_device"] = usb_device
        if vendor_id is not UNSET:
            field_dict["vendor_id"] = vendor_id
        if vendor_name is not UNSET:
            field_dict["vendor_name"] = vendor_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attached = d.pop("attached", UNSET)

        attached_vm_id = d.pop("attached_vm_id", UNSET)

        attached_vm_name = d.pop("attached_vm_name", UNSET)

        id = d.pop("id", UNSET)

        pci_bus = d.pop("pci_bus", UNSET)

        pci_domain = d.pop("pci_domain", UNSET)

        pci_function = d.pop("pci_function", UNSET)

        pci_slot = d.pop("pci_slot", UNSET)

        product_id = d.pop("product_id", UNSET)

        product_name = d.pop("product_name", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: HostDeviceInfoType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = HostDeviceInfoType(_type_)

        usb_bus = d.pop("usb_bus", UNSET)

        usb_device = d.pop("usb_device", UNSET)

        vendor_id = d.pop("vendor_id", UNSET)

        vendor_name = d.pop("vendor_name", UNSET)

        host_device_info = cls(
            attached=attached,
            attached_vm_id=attached_vm_id,
            attached_vm_name=attached_vm_name,
            id=id,
            pci_bus=pci_bus,
            pci_domain=pci_domain,
            pci_function=pci_function,
            pci_slot=pci_slot,
            product_id=product_id,
            product_name=product_name,
            type_=type_,
            usb_bus=usb_bus,
            usb_device=usb_device,
            vendor_id=vendor_id,
            vendor_name=vendor_name,
        )

        host_device_info.additional_properties = d
        return host_device_info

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
