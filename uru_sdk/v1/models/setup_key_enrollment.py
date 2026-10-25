from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.enrollment_ca import EnrollmentCA


T = TypeVar("T", bound="SetupKeyEnrollment")


@_attrs_define
class SetupKeyEnrollment:
    """
    Attributes:
        cas (list[EnrollmentCA] | Unset): The certificate authorities a node enrolling trusts.
        node_url (str | Unset): The URL nodes reach control at.
    """

    cas: list[EnrollmentCA] | Unset = UNSET
    node_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cas: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cas, Unset):
            cas = []
            for cas_item_data in self.cas:
                cas_item = cas_item_data.to_dict()
                cas.append(cas_item)

        node_url = self.node_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cas is not UNSET:
            field_dict["cas"] = cas
        if node_url is not UNSET:
            field_dict["node_url"] = node_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enrollment_ca import EnrollmentCA

        d = dict(src_dict)
        _cas = d.pop("cas", UNSET)
        cas: list[EnrollmentCA] | Unset = UNSET
        if _cas is not UNSET:
            cas = []
            for cas_item_data in _cas:
                cas_item = EnrollmentCA.from_dict(cas_item_data)

                cas.append(cas_item)

        node_url = d.pop("node_url", UNSET)

        setup_key_enrollment = cls(
            cas=cas,
            node_url=node_url,
        )

        setup_key_enrollment.additional_properties = d
        return setup_key_enrollment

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
