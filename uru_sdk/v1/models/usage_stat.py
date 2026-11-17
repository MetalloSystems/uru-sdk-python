from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageStat")


@_attrs_define
class UsageStat:
    """The CPU time the VM cost its node, as a share of what its CPU limit lets it use (0 to 1, where 1 is at the limit),
    summarized as avg, p95 and max. It is read against the limit and the node the VM has now. Omitted without a limit,
    with a limit its vCPUs could not reach anyway, while its node has not reported its CPU clock, or with no data.

        Attributes:
            avg (float | Unset): The mean over the window, in the unit of the field that holds the statistic.
            max_ (float | Unset): The highest value over the window.
            p95 (float | Unset): The 95th percentile over the window: the level the value stayed under for 95% of it.
    """

    avg: float | Unset = UNSET
    max_: float | Unset = UNSET
    p95: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avg = self.avg

        max_ = self.max_

        p95 = self.p95

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avg is not UNSET:
            field_dict["avg"] = avg
        if max_ is not UNSET:
            field_dict["max"] = max_
        if p95 is not UNSET:
            field_dict["p95"] = p95

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        avg = d.pop("avg", UNSET)

        max_ = d.pop("max", UNSET)

        p95 = d.pop("p95", UNSET)

        usage_stat = cls(
            avg=avg,
            max_=max_,
            p95=p95,
        )

        usage_stat.additional_properties = d
        return usage_stat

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
