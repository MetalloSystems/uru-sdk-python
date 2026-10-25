from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.attach_host_device_request_type import AttachHostDeviceRequestType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AttachHostDeviceRequest")


@_attrs_define
class AttachHostDeviceRequest:
    """
    Attributes:
        type_ (AttachHostDeviceRequestType): The kind of device: usb or pci. Only the address fields of that kind are
            used.
        pci_bus (int | Unset): The PCI bus number of the device. Used when type is pci.
        pci_domain (int | Unset): The PCI domain number of the device on its node. Used when type is pci.
        pci_function (int | Unset): The PCI function number of the device. Used when type is pci.
        pci_slot (int | Unset): The PCI slot number of the device. Used when type is pci.
        product_id (str | Unset): The device's product id as the device list shows it, hex with a 0x prefix such as
            0x1521. Display only.
        product_name (str | Unset): The product's name as the device list shows it. Display only.
        usb_bus (int | Unset): The USB bus number of the device on its node. Used when type is usb.
        usb_device (int | Unset): The device number of the device on its USB bus. Used when type is usb.
        vendor_id (str | Unset): The device's vendor id as the device list shows it, hex with a 0x prefix such as
            0x8086. Display only.
        vendor_name (str | Unset): The vendor's name as the device list shows it. Display only.
    """

    type_: AttachHostDeviceRequestType
    pci_bus: int | Unset = UNSET
    pci_domain: int | Unset = UNSET
    pci_function: int | Unset = UNSET
    pci_slot: int | Unset = UNSET
    product_id: str | Unset = UNSET
    product_name: str | Unset = UNSET
    usb_bus: int | Unset = UNSET
    usb_device: int | Unset = UNSET
    vendor_id: str | Unset = UNSET
    vendor_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        pci_bus = self.pci_bus

        pci_domain = self.pci_domain

        pci_function = self.pci_function

        pci_slot = self.pci_slot

        product_id = self.product_id

        product_name = self.product_name

        usb_bus = self.usb_bus

        usb_device = self.usb_device

        vendor_id = self.vendor_id

        vendor_name = self.vendor_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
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
        type_ = AttachHostDeviceRequestType(d.pop("type"))

        pci_bus = d.pop("pci_bus", UNSET)

        pci_domain = d.pop("pci_domain", UNSET)

        pci_function = d.pop("pci_function", UNSET)

        pci_slot = d.pop("pci_slot", UNSET)

        product_id = d.pop("product_id", UNSET)

        product_name = d.pop("product_name", UNSET)

        usb_bus = d.pop("usb_bus", UNSET)

        usb_device = d.pop("usb_device", UNSET)

        vendor_id = d.pop("vendor_id", UNSET)

        vendor_name = d.pop("vendor_name", UNSET)

        attach_host_device_request = cls(
            type_=type_,
            pci_bus=pci_bus,
            pci_domain=pci_domain,
            pci_function=pci_function,
            pci_slot=pci_slot,
            product_id=product_id,
            product_name=product_name,
            usb_bus=usb_bus,
            usb_device=usb_device,
            vendor_id=vendor_id,
            vendor_name=vendor_name,
        )

        attach_host_device_request.additional_properties = d
        return attach_host_device_request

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
