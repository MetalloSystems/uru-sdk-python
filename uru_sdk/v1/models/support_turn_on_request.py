from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.support_sealed_password import SupportSealedPassword


T = TypeVar("T", bound="SupportTurnOnRequest")


@_attrs_define
class SupportTurnOnRequest:
    """
    Attributes:
        sealed_root_password (SupportSealedPassword | Unset): Root's password on the node, sealed for accepting this
            request for duration_seconds. The node opens and checks it.
        window_seconds (int | Unset): How long Support Access stays on, in seconds: from an hour to a day.
    """

    sealed_root_password: SupportSealedPassword | Unset = UNSET
    window_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sealed_root_password: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sealed_root_password, Unset):
            sealed_root_password = self.sealed_root_password.to_dict()

        window_seconds = self.window_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sealed_root_password is not UNSET:
            field_dict["sealed_root_password"] = sealed_root_password
        if window_seconds is not UNSET:
            field_dict["window_seconds"] = window_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.support_sealed_password import SupportSealedPassword

        d = dict(src_dict)
        _sealed_root_password = d.pop("sealed_root_password", UNSET)
        sealed_root_password: SupportSealedPassword | Unset
        if isinstance(_sealed_root_password, Unset):
            sealed_root_password = UNSET
        else:
            sealed_root_password = SupportSealedPassword.from_dict(_sealed_root_password)

        window_seconds = d.pop("window_seconds", UNSET)

        support_turn_on_request = cls(
            sealed_root_password=sealed_root_password,
            window_seconds=window_seconds,
        )

        support_turn_on_request.additional_properties = d
        return support_turn_on_request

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
