from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.set_vmha_request_restart_priority import SetVMHARequestRestartPriority
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetVMHARequest")


@_attrs_define
class SetVMHARequest:
    """
    Attributes:
        restart_priority (SetVMHARequestRestartPriority): The VM's HA restart priority. cluster_default uses the
            cluster's default, disabled means the VM is never restarted elsewhere, and low, medium and high set the order
            vms are restarted in.
        balancer_enabled (bool | Unset): Whether the workload balancer may migrate this VM.
    """

    restart_priority: SetVMHARequestRestartPriority
    balancer_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restart_priority = self.restart_priority.value

        balancer_enabled = self.balancer_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restart_priority": restart_priority,
            }
        )
        if balancer_enabled is not UNSET:
            field_dict["balancer_enabled"] = balancer_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        restart_priority = SetVMHARequestRestartPriority(d.pop("restart_priority"))

        balancer_enabled = d.pop("balancer_enabled", UNSET)

        set_vmha_request = cls(
            restart_priority=restart_priority,
            balancer_enabled=balancer_enabled,
        )

        set_vmha_request.additional_properties = d
        return set_vmha_request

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
