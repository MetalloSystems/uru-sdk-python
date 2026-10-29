from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreatedSetupToken")


@_attrs_define
class CreatedSetupToken:
    """The setup key that was minted and put in the file. Absent when none was requested. Its secret is shown only here.

    Attributes:
        cluster_id (str | Unset): The cluster (UUID) the nodes the key enrolls join.
        expires_at (str | Unset): When the key stops working.
        id (str | Unset): The key's id (UUID), used to list or revoke it.
        label (str | Unset): The label the key was created with.
        max_uses (int | Unset): How many nodes the key may enroll.
        token (str | Unset): The key itself, which a node sends to enroll. It is shown only in this response.
    """

    cluster_id: str | Unset = UNSET
    expires_at: str | Unset = UNSET
    id: str | Unset = UNSET
    label: str | Unset = UNSET
    max_uses: int | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        expires_at = self.expires_at

        id = self.id

        label = self.label

        max_uses = self.max_uses

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if max_uses is not UNSET:
            field_dict["max_uses"] = max_uses
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        expires_at = d.pop("expires_at", UNSET)

        id = d.pop("id", UNSET)

        label = d.pop("label", UNSET)

        max_uses = d.pop("max_uses", UNSET)

        token = d.pop("token", UNSET)

        created_setup_token = cls(
            cluster_id=cluster_id,
            expires_at=expires_at,
            id=id,
            label=label,
            max_uses=max_uses,
            token=token,
        )

        created_setup_token.additional_properties = d
        return created_setup_token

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
