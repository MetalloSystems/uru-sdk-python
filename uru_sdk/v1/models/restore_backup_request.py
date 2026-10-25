from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.restore_backup_request_networks import RestoreBackupRequestNetworks


T = TypeVar("T", bound="RestoreBackupRequest")


@_attrs_define
class RestoreBackupRequest:
    """
    Attributes:
        folder_id (str | Unset): Files the restored VM in a VM folder of its cluster; omitted, it goes where the
            backup's VM was. Needs vm.create there.
        networks (RestoreBackupRequestNetworks | Unset): Maps a frozen NIC's MAC address (as GET
            /backups/{bid}/interfaces lists it) to the id of the network the restored NIC goes on instead of its own. A NIC
            left out keeps its network. Each network must be in the cluster of the backup's VM while that VM exists.
        new_mac (bool | Unset): Gives the restored VM's nics new MAC addresses instead of the ones the backup froze.
    """

    folder_id: str | Unset = UNSET
    networks: RestoreBackupRequestNetworks | Unset = UNSET
    new_mac: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        folder_id = self.folder_id

        networks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.networks, Unset):
            networks = self.networks.to_dict()

        new_mac = self.new_mac

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if folder_id is not UNSET:
            field_dict["folder_id"] = folder_id
        if networks is not UNSET:
            field_dict["networks"] = networks
        if new_mac is not UNSET:
            field_dict["new_mac"] = new_mac

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.restore_backup_request_networks import RestoreBackupRequestNetworks

        d = dict(src_dict)
        folder_id = d.pop("folder_id", UNSET)

        _networks = d.pop("networks", UNSET)
        networks: RestoreBackupRequestNetworks | Unset
        if isinstance(_networks, Unset):
            networks = UNSET
        else:
            networks = RestoreBackupRequestNetworks.from_dict(_networks)

        new_mac = d.pop("new_mac", UNSET)

        restore_backup_request = cls(
            folder_id=folder_id,
            networks=networks,
            new_mac=new_mac,
        )

        restore_backup_request.additional_properties = d
        return restore_backup_request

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
