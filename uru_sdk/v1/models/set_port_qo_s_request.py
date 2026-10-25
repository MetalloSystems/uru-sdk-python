from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetPortQoSRequest")


@_attrs_define
class SetPortQoSRequest:
    """
    Attributes:
        egress_burst_mbps (float | Unset): The burst size allowed above egress_rate_mbps, in megabits. 0 sets no burst.
            It only applies when the rate is set.
        egress_rate_mbps (float | Unset): Limits the traffic the VM sends, in megabits per second. 0 means no limit.
        ingress_burst_mbps (float | Unset): The burst size allowed above ingress_rate_mbps, in megabits. 0 sets no
            burst. It only applies when the rate is set.
        ingress_rate_mbps (float | Unset): Limits the traffic the VM receives, in megabits per second. 0 means no limit.
    """

    egress_burst_mbps: float | Unset = UNSET
    egress_rate_mbps: float | Unset = UNSET
    ingress_burst_mbps: float | Unset = UNSET
    ingress_rate_mbps: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        egress_burst_mbps = self.egress_burst_mbps

        egress_rate_mbps = self.egress_rate_mbps

        ingress_burst_mbps = self.ingress_burst_mbps

        ingress_rate_mbps = self.ingress_rate_mbps

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if egress_burst_mbps is not UNSET:
            field_dict["egress_burst_mbps"] = egress_burst_mbps
        if egress_rate_mbps is not UNSET:
            field_dict["egress_rate_mbps"] = egress_rate_mbps
        if ingress_burst_mbps is not UNSET:
            field_dict["ingress_burst_mbps"] = ingress_burst_mbps
        if ingress_rate_mbps is not UNSET:
            field_dict["ingress_rate_mbps"] = ingress_rate_mbps

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        egress_burst_mbps = d.pop("egress_burst_mbps", UNSET)

        egress_rate_mbps = d.pop("egress_rate_mbps", UNSET)

        ingress_burst_mbps = d.pop("ingress_burst_mbps", UNSET)

        ingress_rate_mbps = d.pop("ingress_rate_mbps", UNSET)

        set_port_qo_s_request = cls(
            egress_burst_mbps=egress_burst_mbps,
            egress_rate_mbps=egress_rate_mbps,
            ingress_burst_mbps=ingress_burst_mbps,
            ingress_rate_mbps=ingress_rate_mbps,
        )

        set_port_qo_s_request.additional_properties = d
        return set_port_qo_s_request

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
