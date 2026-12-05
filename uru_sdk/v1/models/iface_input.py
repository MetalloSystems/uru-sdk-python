from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.iface_input_model import IfaceInputModel
from ..types import UNSET, Unset

T = TypeVar("T", bound="IfaceInput")


@_attrs_define
class IfaceInput:
    """
    Attributes:
        ip_address (str | Unset): Requests a fixed address on a network with a managed subnet (422 elsewhere or outside
            the subnet/range, 409 when taken). Empty allocates a free one picked at random, or none on an unmanaged network.
        is_virtio (bool | Unset): The model before nics had one, read only when Model is empty: virtio when true, e1000e
            when false.
        mac_address (str | Unset): The NIC's MAC address, such as "52:54:00:12:34:56". When the NIC has a port, the
            port's address replaces it.
        model (IfaceInputModel | Unset): The NIC model: virtio, e1000e, e1000, rtl8139 or pcnet. The Realtek RTL8139 and
            AMD PCnet are for Windows XP and older, which have built-in drivers for them. Empty falls back to is_virtio.
        network_id (str | Unset): The UUID of the network the NIC is on, and what a client sends: the control plane
            allocates the NIC's port and derives tap_dev and port_id from it. A NIC that carries its existing port_id
            (reconfigure) keeps that port, and a port_id on a different network is a 422; a NIC with neither is a 422.
        port_id (str | Unset): The UUID of the network port the NIC uses (see the network's ports). Leave it out when
            creating: it is allocated from network_id. Send it back unchanged on a reconfigure to keep the NIC's port. A
            port the VM does not have needs network_id beside it, naming its network (422 without).
        security_group_ids (list[str] | Unset): Attached to the NIC's port once it exists. A NIC with no IP (a network
            without a managed subnet) cannot join a group a remote_group rule names (422).
        tap_dev (str | Unset): The name of the virtual device on the node that carries the NIC's traffic. Leave it out:
            it is taken from the NIC's port.
    """

    ip_address: str | Unset = UNSET
    is_virtio: bool | Unset = UNSET
    mac_address: str | Unset = UNSET
    model: IfaceInputModel | Unset = UNSET
    network_id: str | Unset = UNSET
    port_id: str | Unset = UNSET
    security_group_ids: list[str] | Unset = UNSET
    tap_dev: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ip_address = self.ip_address

        is_virtio = self.is_virtio

        mac_address = self.mac_address

        model: str | Unset = UNSET
        if not isinstance(self.model, Unset):
            model = self.model.value

        network_id = self.network_id

        port_id = self.port_id

        security_group_ids: list[str] | Unset = UNSET
        if not isinstance(self.security_group_ids, Unset):
            security_group_ids = self.security_group_ids

        tap_dev = self.tap_dev

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if is_virtio is not UNSET:
            field_dict["is_virtio"] = is_virtio
        if mac_address is not UNSET:
            field_dict["mac_address"] = mac_address
        if model is not UNSET:
            field_dict["model"] = model
        if network_id is not UNSET:
            field_dict["network_id"] = network_id
        if port_id is not UNSET:
            field_dict["port_id"] = port_id
        if security_group_ids is not UNSET:
            field_dict["security_group_ids"] = security_group_ids
        if tap_dev is not UNSET:
            field_dict["tap_dev"] = tap_dev

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ip_address = d.pop("ip_address", UNSET)

        is_virtio = d.pop("is_virtio", UNSET)

        mac_address = d.pop("mac_address", UNSET)

        _model = d.pop("model", UNSET)
        model: IfaceInputModel | Unset
        if isinstance(_model, Unset):
            model = UNSET
        else:
            model = IfaceInputModel(_model)

        network_id = d.pop("network_id", UNSET)

        port_id = d.pop("port_id", UNSET)

        security_group_ids = cast(list[str], d.pop("security_group_ids", UNSET))

        tap_dev = d.pop("tap_dev", UNSET)

        iface_input = cls(
            ip_address=ip_address,
            is_virtio=is_virtio,
            mac_address=mac_address,
            model=model,
            network_id=network_id,
            port_id=port_id,
            security_group_ids=security_group_ids,
            tap_dev=tap_dev,
        )

        iface_input.additional_properties = d
        return iface_input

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
