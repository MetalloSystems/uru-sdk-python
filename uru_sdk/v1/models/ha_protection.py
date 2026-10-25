from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HAProtection")


@_attrs_define
class HAProtection:
    """Whether HA would restart the VM on another node if its node failed now. Only a single-VM Get fills it in: it costs a
    few lookups per VM.

        Attributes:
            protected (bool | Unset): True when HA would restart the VM on another node if its node failed now.
            reason (str | Unset): Why not, as a clause to follow "because". Omitted when Protected is true.
    """

    protected: bool | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protected = self.protected

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if protected is not UNSET:
            field_dict["protected"] = protected
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        protected = d.pop("protected", UNSET)

        reason = d.pop("reason", UNSET)

        ha_protection = cls(
            protected=protected,
            reason=reason,
        )

        ha_protection.additional_properties = d
        return ha_protection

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
