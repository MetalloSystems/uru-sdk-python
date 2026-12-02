from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mfa_policy_required import MFAPolicyRequired
from ..types import UNSET, Unset

T = TypeVar("T", bound="MFAPolicy")


@_attrs_define
class MFAPolicy:
    """
    Attributes:
        required (MFAPolicyRequired | Unset): none, fleet_admins (local users holding Fleet Admin over the fleet) or all
            (every local user).
    """

    required: MFAPolicyRequired | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        required: str | Unset = UNSET
        if not isinstance(self.required, Unset):
            required = self.required.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if required is not UNSET:
            field_dict["required"] = required

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _required = d.pop("required", UNSET)
        required: MFAPolicyRequired | Unset
        if isinstance(_required, Unset):
            required = UNSET
        else:
            required = MFAPolicyRequired(_required)

        mfa_policy = cls(
            required=required,
        )

        mfa_policy.additional_properties = d
        return mfa_policy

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
