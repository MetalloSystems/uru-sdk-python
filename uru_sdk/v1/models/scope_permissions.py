from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scope_permissions_kind import ScopePermissionsKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScopePermissions")


@_attrs_define
class ScopePermissions:
    """
    Attributes:
        cluster_id (str | Unset): The UUID of the cluster the scope is in: the cluster itself, or the cluster that owns
            the folder. Null for fleet scope.
        folder_ids (list[str] | Unset): Set for a folder scope: the folder and every folder below it.
        id (str | Unset): The UUID of the cluster or folder. Null for fleet scope.
        kind (ScopePermissionsKind | Unset): The kind of scope: fleet, cluster or folder.
        privileges (list[str] | Unset): The privileges held on this scope, such as vm.read.
    """

    cluster_id: str | Unset = UNSET
    folder_ids: list[str] | Unset = UNSET
    id: str | Unset = UNSET
    kind: ScopePermissionsKind | Unset = UNSET
    privileges: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_id = self.cluster_id

        folder_ids: list[str] | Unset = UNSET
        if not isinstance(self.folder_ids, Unset):
            folder_ids = self.folder_ids

        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        privileges: list[str] | Unset = UNSET
        if not isinstance(self.privileges, Unset):
            privileges = self.privileges

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cluster_id is not UNSET:
            field_dict["cluster_id"] = cluster_id
        if folder_ids is not UNSET:
            field_dict["folder_ids"] = folder_ids
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if privileges is not UNSET:
            field_dict["privileges"] = privileges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_id = d.pop("cluster_id", UNSET)

        folder_ids = cast(list[str], d.pop("folder_ids", UNSET))

        id = d.pop("id", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: ScopePermissionsKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = ScopePermissionsKind(_kind)

        privileges = cast(list[str], d.pop("privileges", UNSET))

        scope_permissions = cls(
            cluster_id=cluster_id,
            folder_ids=folder_ids,
            id=id,
            kind=kind,
            privileges=privileges,
        )

        scope_permissions.additional_properties = d
        return scope_permissions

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
