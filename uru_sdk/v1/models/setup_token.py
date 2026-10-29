from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_token_status import SetupTokenStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupToken")


@_attrs_define
class SetupToken:
    """
    Attributes:
        cluster_id (str | Unset): The cluster (UUID) the nodes the key enrolls join.
        created_at (str | Unset): When the key was created.
        expires_at (str | Unset): When the key stops working.
        id (str | Unset): The key's id (UUID).
        label (str | Unset): The label the key was created with.
        last_used_at (str | Unset): When a node last enrolled with the key. Omitted if it was never used.
        max_uses (int | Unset): How many nodes the key may enroll.
        revoked_at (str | Unset): When an admin revoked the key. Omitted if it was not revoked.
        status (SetupTokenStatus | Unset): "active" (still enrolls nodes), "expired" (past its lifetime), "revoked" (an
            admin revoked it) or "used" (every use is spent).
        uses (int | Unset): How many nodes the key has enrolled so far.
    """

    cluster_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    expires_at: str | Unset = UNSET
    id: str | Unset = UNSET
    label: str | Unset = UNSET
    last_used_at: str | Unset = UNSET
    max_uses: int | Unset = UNSET
    revoked_at: str | Unset = UNSET
    status: SetupTokenStatus | Unset = UNSET
    uses: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        created_at = self.created_at

        expires_at = self.expires_at

        id = self.id

        label = self.label

        last_used_at = self.last_used_at

        max_uses = self.max_uses

        revoked_at = self.revoked_at

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        uses = self.uses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if max_uses is not UNSET:
            field_dict["max_uses"] = max_uses
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if status is not UNSET:
            field_dict["status"] = status
        if uses is not UNSET:
            field_dict["uses"] = uses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        expires_at = d.pop("expires_at", UNSET)

        id = d.pop("id", UNSET)

        label = d.pop("label", UNSET)

        last_used_at = d.pop("last_used_at", UNSET)

        max_uses = d.pop("max_uses", UNSET)

        revoked_at = d.pop("revoked_at", UNSET)

        _status = d.pop("status", UNSET)
        status: SetupTokenStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SetupTokenStatus(_status)

        uses = d.pop("uses", UNSET)

        setup_token = cls(
            cluster_id=cluster_id,
            created_at=created_at,
            expires_at=expires_at,
            id=id,
            label=label,
            last_used_at=last_used_at,
            max_uses=max_uses,
            revoked_at=revoked_at,
            status=status,
            uses=uses,
        )

        setup_token.additional_properties = d
        return setup_token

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
