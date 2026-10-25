from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.windows_setup_step_name import WindowsSetupStepName
from ..types import UNSET, Unset

T = TypeVar("T", bound="WindowsSetupStep")


@_attrs_define
class WindowsSetupStep:
    """
    Attributes:
        detail (str | Unset): What was found, as the computer's name or an address it lacks.
        name (WindowsSetupStepName | Unset): computer_name, administrator, network or domain.
        ok (bool | Unset): True when Windows applied it as asked.
    """

    detail: str | Unset = UNSET
    name: WindowsSetupStepName | Unset = UNSET
    ok: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        name: str | Unset = UNSET
        if not isinstance(self.name, Unset):
            name = self.name.value

        ok = self.ok

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if detail is not UNSET:
            field_dict["detail"] = detail
        if name is not UNSET:
            field_dict["name"] = name
        if ok is not UNSET:
            field_dict["ok"] = ok

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        detail = d.pop("detail", UNSET)

        _name = d.pop("name", UNSET)
        name: WindowsSetupStepName | Unset
        if isinstance(_name, Unset):
            name = UNSET
        else:
            name = WindowsSetupStepName(_name)

        ok = d.pop("ok", UNSET)

        windows_setup_step = cls(
            detail=detail,
            name=name,
            ok=ok,
        )

        windows_setup_step.additional_properties = d
        return windows_setup_step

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
