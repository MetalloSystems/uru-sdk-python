from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSetupTokenRequest")


@_attrs_define
class CreateSetupTokenRequest:
    """Mints the file's setup key, for answers.enrollment, which then leaves its setup_key out.

    Attributes:
        cluster_id (str | Unset): The cluster (UUID) the nodes the key enrolls join. Required once the deployment has
            more than one cluster. Empty means its only cluster.
        label (str | Unset): A free-text name that helps tell the key from others in the list.
        lifetime_seconds (int | Unset): How long the key stays valid, in seconds. From 300 (5 minutes) to 2592000 (30
            days). Defaults to 900 (15 minutes).
        max_uses (int | Unset): How many nodes the key may enroll, from 1 to 1000. Defaults to 1.
    """

    cluster_id: str | Unset = UNSET
    label: str | Unset = UNSET
    lifetime_seconds: int | Unset = UNSET
    max_uses: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        label = self.label

        lifetime_seconds = self.lifetime_seconds

        max_uses = self.max_uses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if label is not UNSET:
            field_dict["label"] = label
        if lifetime_seconds is not UNSET:
            field_dict["lifetime_seconds"] = lifetime_seconds
        if max_uses is not UNSET:
            field_dict["max_uses"] = max_uses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        label = d.pop("label", UNSET)

        lifetime_seconds = d.pop("lifetime_seconds", UNSET)

        max_uses = d.pop("max_uses", UNSET)

        create_setup_token_request = cls(
            cluster_id=cluster_id,
            label=label,
            lifetime_seconds=lifetime_seconds,
            max_uses=max_uses,
        )

        create_setup_token_request.additional_properties = d
        return create_setup_token_request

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
