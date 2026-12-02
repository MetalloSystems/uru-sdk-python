from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cpu_baseline_model import CPUBaselineModel
from ..models.cpu_baseline_vendor import CPUBaselineVendor
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cpu_baseline_node import CPUBaselineNode


T = TypeVar("T", bound="CPUBaseline")


@_attrs_define
class CPUBaseline:
    """
    Attributes:
        label (str | Unset): The CPU generation it is, for display. Example: AMD EPYC Zen 2.
        model (CPUBaselineModel | Unset): The CPU model, as cpu_baseline names it.
        unable (list[CPUBaselineNode] | Unset): The nodes of the cluster that cannot run it, empty when every node can.
        vendor (CPUBaselineVendor | Unset): The vendor whose CPUs run it.
    """

    label: str | Unset = UNSET
    model: CPUBaselineModel | Unset = UNSET
    unable: list[CPUBaselineNode] | Unset = UNSET
    vendor: CPUBaselineVendor | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        model: str | Unset = UNSET
        if not isinstance(self.model, Unset):
            model = self.model.value

        unable: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unable, Unset):
            unable = []
            for unable_item_data in self.unable:
                unable_item = unable_item_data.to_dict()
                unable.append(unable_item)

        vendor: str | Unset = UNSET
        if not isinstance(self.vendor, Unset):
            vendor = self.vendor.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if label is not UNSET:
            field_dict["label"] = label
        if model is not UNSET:
            field_dict["model"] = model
        if unable is not UNSET:
            field_dict["unable"] = unable
        if vendor is not UNSET:
            field_dict["vendor"] = vendor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cpu_baseline_node import CPUBaselineNode

        d = dict(src_dict)
        label = d.pop("label", UNSET)

        _model = d.pop("model", UNSET)
        model: CPUBaselineModel | Unset
        if isinstance(_model, Unset):
            model = UNSET
        else:
            model = CPUBaselineModel(_model)

        _unable = d.pop("unable", UNSET)
        unable: list[CPUBaselineNode] | Unset = UNSET
        if _unable is not UNSET:
            unable = []
            for unable_item_data in _unable:
                unable_item = CPUBaselineNode.from_dict(unable_item_data)

                unable.append(unable_item)

        _vendor = d.pop("vendor", UNSET)
        vendor: CPUBaselineVendor | Unset
        if isinstance(_vendor, Unset):
            vendor = UNSET
        else:
            vendor = CPUBaselineVendor(_vendor)

        cpu_baseline = cls(
            label=label,
            model=model,
            unable=unable,
            vendor=vendor,
        )

        cpu_baseline.additional_properties = d
        return cpu_baseline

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
